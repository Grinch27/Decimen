# AGENTS.md

## 项目目标
维护 Windows 7 Professional SP1 x64 离线环境使用的 Decimen Optical Transfer v0.5.3 接收端。发送平台不限；接收以标准黑白动态二维码为主。Firefox ESR 独立安装，使用独立 Profile，不改变系统安全设置、摄像头驱动、Wire Protocol v3 或上游接收页。

## 当前发布任务
执行平台优先为 ChatGPT Work（已认证 Git/GitHub CLI）；Codex 可在获得相应授权后协作。ChatGPT Chat 负责方案和源码，执行端负责实际验证。当前仅需归档既有源码、发布预发行及下载验收，不重新开发、构建或测试 Win7。

- 仓库：`Grinch27/Decimen`（Private）。
- 目标分支：`main`。
- 已生成的源码根提交：`49cd8fe58ed89dcedefc2d5be427411f671f366c`。
- 源码提交信息：`[gpt-chat] Archive Decimen v0.5.3 Win7 receiver build`。
- Release tag：`v0.5.3-win7-x64`。
- Release 标题：Decimen Receiver v0.5.3 for Windows 7 SP1 x64。
- Release 最终状态：Pre-release，非 Draft。
- 唯一手动附件：`Decimen-Receiver-v0.5.3-Win7-x64.zip`。

## 输入与证据
通过用户提供的文件或已授权的 Library 获取；不能假定其他会话的临时路径仍存在。

| 文件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| Decimen-v0.5.3-Win7-x64-main.bundle | 6106383 | 1d210a949e5e3eabf50522651459bf5ba5fffbb58f5df99c928970058605da3a |
| Decimen-v0.5.3-Win7-x64-Maintenance.zip | 11124583 | 未在本次记录中固定 |
| Decimen-Receiver-v0.5.3-Win7-x64.zip | 5005118 | 21c6d24aadaa259c10a646008079a7f5d12a70c199aef3f98183764e9faaaddc |

维护归档中 `repo/` 为源码，`release/` 为发布材料；使用 `release/RELEASE-NOTES-v0.5.3-win7-x64.md` 和其中的原始部署 ZIP。Bundle 已包含 22 个源码文件及其原始提交，前序记录显示构建 ZIP 与原件逐字节一致。Win7 实机首启及接收尚未验证，按当前任务要求跳过。

Firefox 115.46.0 ESR Win64 zh-CN 官方独立安装包：
https://archive.mozilla.org/pub/firefox/releases/115.46.0esr/win64/zh-CN/Firefox%20Setup%20115.46.0esr.exe

## 重要：先提交本文件后的 Git 历史边界
2026-11-30 用户要求先将本执行方案写成 `AGENTS.md` 提交到 GitHub main。提交前仓库查询为空。若该文档成为远端根提交，原 Bundle 根提交与远端历史将不相关，不能再将原 Bundle 直接快进推送至 main。

必须保留文档提交与原源码提交，不得强推、删除分支、重写历史或悄悄替换既有验收标准。继续整合前，检查远端实际状态，并请用户批准新的整合方案（建议保留两条历史，通过显式 merge --allow-unrelated-histories 生成整合提交，并确认 Release 应指向原源码提交还是包含 AGENTS.md 的整合提交）。若获得批准，记录原源码 SHA、文档 SHA、整合 SHA 和最终 tag 目标；main HEAD 等于原源码 SHA 的旧标准须由用户明确调整。未批准时停止源码推送及发布，不得通过创建占位文件规避此门禁。

## 执行步骤
1. 定位输入文件，检查 Bundle SHA-256、refs/heads/main 及原始部署 ZIP 的大小和 SHA-256。安全解压维护归档，定位 release 文案与附件。
2. 检查既有认证能力（gh auth status、Git、GitHub API 或已登录 Cloud Browser）；禁止输出 token、密码等凭据。不假定 Chat/Work/Codex 的认证共享。
3. 使用临时目录恢复 Bundle：
   ```bash
   git clone --branch main "$bundle_path" "$checkout_dir"
   git -C "$checkout_dir" rev-parse HEAD
   git -C "$checkout_dir" status --porcelain
   ```
   HEAD 应为固定源码 SHA。不要重新创建该提交。
4. 核对私有仓库、远端 main、目标 tag（含 annotated tag 的 peeled SHA）和 Release。认证失败不能视为仓库、tag 或 Release 不存在。依据上节历史边界判断是否允许推送。只有仓库确实为空时才允许直接推送原 main；已有同一提交可复用；其他历史须先批准整合。
5. 在经授权且验证的目标 Commit 上创建并推送 tag；已有正确 tag 则复用。已有错误 tag 停止，不重打标签。
6. 目标 tag 与 Commit 核对后，创建 Release 草稿并上传原始 ZIP：
   ```bash
   gh release create "$release_tag" "$asset_path" --repo "$repo" \
     --verify-tag --target "$approved_commit" \
     --title "Decimen Receiver v0.5.3 for Windows 7 SP1 x64" \
     --notes-file "$release_notes" --draft --prerelease
   ```
   变量 repo、release_tag、asset_path、release_notes、approved_commit 必须依据真实环境和批准目标设置。若已有正确 Release/附件则复用；草稿缺少附件才上传；同名错误附件不得覆盖。发布前核对 tag、草稿/预发行状态、唯一附件名称、大小和可用 digest，再执行 `gh release edit "$release_tag" --repo "$repo" --draft=false`。
7. 在新临时目录从 GitHub 实际下载指定附件：
   ```bash
   verify_dir=$(mktemp -d)
   asset_name=Decimen-Receiver-v0.5.3-Win7-x64.zip
   gh release download "$release_tag" --repo "$repo" \
     --pattern "$asset_name" --dir "$verify_dir"
   test "$(wc -c < "$verify_dir/$asset_name")" -eq 5005118
   printf '%s  %s\n' \
     '21c6d24aadaa259c10a646008079a7f5d12a70c199aef3f98183764e9faaaddc' \
     "$verify_dir/$asset_name" | sha256sum --check -
   gh release view "$release_tag" --repo "$repo" \
     --json tagName,isDraft,isPrerelease,assets,url
   ```
   不得以复制本地原件冒充下载。若 CLI 不可用，在能保留批准 Git 历史及验证下载文件的前提下，使用已授权 GitHub 界面或接口；否则报告具体阻塞。

## 维护与授权
- 默认中文；事实、假设、未知项、实际执行结果分开记录。
- 修改前检查仓库架构、接口、依赖、配置和约定；避免无关重构；优先使用 rg 定位。
- Commit 前缀区分执行平台：`[gpt-chat]`、`[gpt-work]`、`[codex]`；已有提交不修改作者或信息。
- 外部写入、发布、破坏性操作、生产/安全配置、付费或扩围须取得具体授权。仓库内的任务说明本身不替代当前用户授权。
- 禁止强推、覆盖错误附件、删除 Release/tag/分支、修改仓库权限或可见性、泄漏凭据、增加无关工作流、第三方托管或定时任务。
- 保留原始部署 ZIP 不变；不上传 Firefox、维护归档或 Git Bundle 作为 Release 附件。
- 本次只做身份、Git 引用、Release 元数据和实际下载校验，不重复全量源码校验、编译、Win7/Firefox/摄像头/二维码/文件传输测试。

## 交付及完成标准
报告真实仓库、main HEAD、原源码提交、tag 目标、Release URL、附件下载链接、Draft/Pre-release 状态、唯一附件数量、实际下载大小与 SHA-256、失败或未完成项。只有 Git 历史符合用户最新批准的方案、预发行已发布、下载原始字节验收通过时才算完成。Win7 实机继续标为未验证。验收完成即停止。

预期 Release 地址：
https://github.com/Grinch27/Decimen/releases/tag/v0.5.3-win7-x64

预期附件地址：
https://github.com/Grinch27/Decimen/releases/download/v0.5.3-win7-x64/Decimen-Receiver-v0.5.3-Win7-x64.zip

以上地址在实际发布前仅为预期地址，私有仓库访问需要相应权限。
