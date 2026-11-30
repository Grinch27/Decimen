#!/usr/bin/env python3
# Pending: Verify live runner access, API permissions, and release download.
# Risk: Unreferenced blobs are not a durable archive; upload them just before use.
# Scope: Exact manifest inputs; never overwrite tags/assets or modify Git history.
# Follow-up: Parameterize request discovery only after the single-request route passes.
# Verification: Chunk Git SHA, chunk and final SHA-256, release metadata and actual downloads.

import base64
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def check_bytes(data, spec):
    require(len(data) == spec['size'], f"Size mismatch: {spec.get('name', spec.get('blob'))}")
    require(sha256(data) == spec['sha256'], f"SHA-256 mismatch: {spec.get('name', spec.get('blob'))}")


def gh(*args, capture=False):
    return subprocess.run(['gh', *args], check=True, stdout=subprocess.PIPE if capture else None).stdout


def api(endpoint, *args):
    return json.loads(gh('api', endpoint, *args, capture=True))


def safe_name(name):
    require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name), f'Invalid filename/tag: {name!r}')
    return name


def restore(manifest, directory, fetch_blob):
    primary = manifest['primary']
    primary_path = directory / safe_name(primary['name'])
    with primary_path.open('wb') as output:
        for index, chunk in enumerate(primary['chunks'], 1):
            blob = chunk['blob']
            require(re.fullmatch(r'[0-9a-f]{40}', blob), 'Invalid Git blob SHA')
            data = fetch_blob(blob)
            check_bytes(data, chunk)
            object_id = hashlib.sha1(f'blob {len(data)}\0'.encode('ascii') + data).hexdigest()
            require(object_id == blob, 'Git blob identity mismatch')
            output.write(data)
            print(f'Chunk {index}/{len(primary["chunks"])} verified: {blob}', flush=True)
    check_bytes(primary_path.read_bytes(), primary)
    specs = {primary['name']: primary}
    with zipfile.ZipFile(primary_path) as package:
        for spec in manifest.get('extract', []):
            name = safe_name(spec['name'])
            require(name not in specs, 'Duplicate asset name')
            require(package.namelist().count(spec['member']) == 1, 'Missing or duplicate ZIP member')
            # Read only the designated member; never extract arbitrary paths.
            data = package.read(spec['member'])
            check_bytes(data, spec)
            (directory / name).write_bytes(data)
            specs[name] = spec
    print('All original assets restored and verified.', flush=True)
    return specs


def release_by_tag(repo, tag):
    pages = api(f'repos/{repo}/releases?per_page=100', '--paginate', '--slurp')
    matches = [r for page in pages for r in page if r['tag_name'] == tag]
    require(len(matches) <= 1, 'Ambiguous release tag')
    return matches[0] if matches else None


def verify_release(release, specs, complete):
    require(release['prerelease'], 'Existing release is not a prerelease')
    names = set()
    for asset in release['assets']:
        name = asset['name']
        require(name in specs and name not in names, f'Unexpected asset: {name}')
        names.add(name)
        spec = specs[name]
        require(asset['state'] == 'uploaded', f'Asset not fully uploaded: {name}')
        require(asset['size'] == spec['size'], f'Existing asset size mismatch: {name}')
        digest = asset.get('digest')
        if digest:
            require(digest == f'sha256:{spec["sha256"]}', f'Existing asset digest mismatch: {name}')
    if complete:
        require(names == set(specs), 'Missing release assets')
    return names


def ensure_tag(repo, tag, target):
    ref = f'refs/tags/{tag}'
    refs = api(f'repos/{repo}/git/matching-refs/tags/{tag}')
    matches = [r for r in refs if r['ref'] == ref]
    if not matches:
        api(f'repos/{repo}/git/refs', '-X', 'POST', '-f', f'ref={ref}', '-f', f'sha={target}')
    result = api(f'repos/{repo}/git/ref/tags/{tag}')
    require(result['object']['type'] == 'commit' and result['object']['sha'] == target,
            'Tag already points elsewhere or is annotated; refusing to rewrite')


def verify_downloads(repo, tag, specs, directory):
    directory.mkdir()
    args = ['release', 'download', tag, '--repo', repo, '--dir', str(directory)]
    for name in specs:
        args.extend(['--pattern', name])
    gh(*args)
    for name, spec in specs.items():
        check_bytes((directory / name).read_bytes(), spec)
        print(f'Download verified: {name} {spec["size"]} bytes SHA-256 {spec["sha256"]}', flush=True)


def publish(manifest, directory, specs, repo, target):
    tag = safe_name(manifest['tag'])
    require(manifest['target'] == 'triggering_main_commit', 'Invalid tag target policy')
    release = release_by_tag(repo, tag)
    if release:
        verify_release(release, specs, complete=not release['draft'])
    ensure_tag(repo, tag, target)
    if release is None:
        notes = directory / 'release-notes.md'
        notes.write_text(manifest['notes'], encoding='utf-8')
        gh('release', 'create', tag, '--repo', repo, '--verify-tag', '--target', target,
           '--title', manifest['title'], '--notes-file', str(notes), '--draft', '--prerelease')
        release = release_by_tag(repo, tag)
        require(release is not None and release['draft'], 'Expected draft release missing')
    if release['draft']:
        existing = verify_release(release, specs, complete=False)
        for name in specs:
            if name not in existing:
                gh('release', 'upload', tag, str(directory / name), '--repo', repo)
        release = release_by_tag(repo, tag)
        require(release is not None and release['draft'], 'Draft state changed unexpectedly')
        verify_release(release, specs, complete=True)
        # If API does not provide digests, verify actual draft bytes before publication.
        if any(not a.get('digest') for a in release['assets']):
            for asset in release['assets']:
                data = gh('api', f'repos/{repo}/releases/assets/{asset["id"]}',
                          '-H', 'Accept: application/octet-stream', capture=True)
                check_bytes(data, specs[asset['name']])
        gh('release', 'edit', tag, '--repo', repo, '--draft=false')
    release = release_by_tag(repo, tag)
    require(release is not None and not release['draft'], 'Expected published release missing')
    verify_release(release, specs, complete=True)
    ensure_tag(repo, tag, target)
    verify_downloads(repo, tag, specs, directory / 'downloaded')
    print(f'Release verified: {release["html_url"]} (tag {tag}, commit {target})', flush=True)


def main():
    manifest = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    repo = os.environ['GITHUB_REPOSITORY']
    target = os.environ['GITHUB_SHA']
    require(manifest['repository'] == repo and os.environ['GITHUB_REF'] == 'refs/heads/main',
            'Repository or branch mismatch')
    require(os.environ['GITHUB_EVENT_NAME'] == 'push', 'Expected push event')
    require(re.fullmatch(r'[0-9a-f]{40}', target), 'Invalid triggering SHA')

    def fetch_blob(blob):
        result = api(f'repos/{repo}/git/blobs/{blob}')
        require(result['sha'] == blob and result['encoding'] == 'base64', 'Unexpected blob response')
        data = base64.b64decode(''.join(result['content'].split()), validate=True)
        require(result['size'] == len(data), 'Blob API size mismatch')
        return data

    with tempfile.TemporaryDirectory(prefix='decimen-release-') as tmp:
        directory = Path(tmp)
        specs = restore(manifest, directory, fetch_blob)
        publish(manifest, directory, specs, repo, target)


if __name__ == '__main__':
    main()
