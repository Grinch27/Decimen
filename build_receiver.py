#!/usr/bin/env python3
# Pending: Windows 7 startup, camera authorization, and file reception.
# Compatibility: ZIP bytes can vary across zlib versions.
# Follow-up: Record real-machine results in docs/maintenance.md.
# Optimization: Keep the standalone upstream receiver and stdlib build.
# Verification: Compare the original artifact size, SHA-256, and ZIP CRC.

import argparse
import hashlib
import json
from pathlib import Path
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


PROJECT = Path(__file__).resolve().parent
RECEIVER = PROJECT / "receiver"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def receiver_payload(metadata: dict) -> dict[str, bytes]:
    files = {}
    for name in metadata["receiver_files"]:
        path = (RECEIVER / name).resolve()
        if not path.is_relative_to(RECEIVER) or not path.is_file():
            raise ValueError(f"Missing or invalid receiver input: {name}")
        files[name] = path.read_bytes()
    if sha256(files["app/decimen-receiver.html"]) != metadata["receiver_sha256"]:
        raise ValueError("Receiver HTML SHA-256 does not match the upstream pin.")
    checksums = [
        f"{sha256(files[name])}  {name}\n"
        for name in metadata["checksummed_members"]
    ]
    files["SHA256SUMS.txt"] = "".join(checksums).encode("ascii")
    return files


def check_crc(path: Path) -> None:
    with ZipFile(path) as package:
        failed = package.testzip()
        if failed is not None:
            raise ValueError(f"ZIP CRC failed for {failed}")


def build(output: Path, metadata: dict) -> None:
    files = receiver_payload(metadata)
    name = metadata["package_name"]
    stamp = tuple(metadata["zip_file_timestamp"])
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="decimen-", dir=output.parent) as tmp:
        pending = Path(tmp) / output.name
        with ZipFile(pending, "w", ZIP_DEFLATED, compresslevel=6, allowZip64=False) as package:
            package.mkdir(name)
            package.mkdir(f"{name}/browser")
            package.mkdir(f"{name}/received")
            for source, data in sorted(files.items()):
                entry = ZipInfo(f"{name}/{source}", stamp)
                entry.create_system = 3
                package.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=6)
        check_crc(pending)
        pending.replace(output)


def report_artifact(path: Path, metadata: dict, require_original: bool) -> None:
    size = path.stat().st_size
    digest = sha256(path.read_bytes())
    expected = metadata["original"]
    matches = size == expected["size_bytes"] and digest == expected["sha256"]
    if require_original and not matches:
        raise ValueError(f"Original ZIP identity mismatch: {size} bytes, SHA-256 {digest}")
    print(f"{path} ({size} bytes)")
    print(f"SHA-256 {digest}")
    print("Original ZIP identity matched." if matches else "ZIP differs from the original release.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the Win7 Decimen receiver or verify the original ZIP.")
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--output", type=Path, help="Write a ZIP to this path.")
    actions.add_argument("--verify", type=Path, help="Verify the original ZIP against release.json.")
    args = parser.parse_args()
    metadata = json.loads((PROJECT / "release.json").read_text(encoding="ascii"))
    try:
        if args.verify is not None:
            report_artifact(args.verify, metadata, require_original=True)
            check_crc(args.verify)
        else:
            output = args.output or PROJECT / "dist" / f"{metadata['package_name']}.zip"
            build(output, metadata)
            report_artifact(output, metadata, require_original=False)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
