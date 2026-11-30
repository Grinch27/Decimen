# AGENTS.md

## 项目目标
维护 Windows 7 Professional SP1 x64 离线环境使用的 Decimen Optical Transfer v0.5.3 接收端。保留独立 Firefox Profile、标准黑白动态二维码、Wire Protocol v3、原始 HTML 与系统安全设置。

## 当前发布任务
- 仓库：`Grinch27/Decimen`（Public，用户已调整）；分支：`main`。
- Tag：`v0.5.3-win7-x64`；标题：Decimen Receiver v0.5.3 for Windows 7 SP1 x64。
- 最终状态：Pre-release，非 Draft。
- 2026-11-30 最新用户指令：最后一个大型源码归档改为 Release 附件，不再提交到 Git。原版成品 ZIP 不变。
- 发布时只允许以下两个手动附件：

| 附件 | 字节数 | SHA-256 |
| --- | ---: | --- |
| Decimen-Receiver-v0.5.3-Win7-x64.zip | 5005118 | 21c6d24aadaa259c10a646008079a7f5d12a70c199aef3f98183764e9faaaddc |
| decimen-optical-transfer-0.5.3.tar.gz | 4621271 | 86549b466a290b46865325f912d573c69152315c406cbf90a0e4e1a8d7cceb17 |

## Git 历史与输入
原源码根提交 `49cd8fe58ed89dcedefc2d5be427411f671f366c` 保存在原 Git Bundle（6106383 字节，SHA-256 1d210a949e5e3eabf50522651459bf5ba5fffbb58f5df99c928970058605da3a）。远端 main 已通过 GitHub 插件归档其中 21/22 个原始文件，原始大归档上传失败。最新路线不合并原 Bundle 根提交，因为会使该大型归档进入远端 Git 历史；保留已有 Git 历史及原 Bundle 作为本地证据。Release 应指向包含本文件及 Release 存储说明的已验证 main 提交，不能使用旧交接脚本推送大归档。

输入：原始维护归档 Decimen-v0.5.3-Win7-x64-Maintenance.zip（11124583 字节），其中 repo/receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz 为应用源码归档，release/Decimen-Receiver-v0.5.3-Win7-x64.zip 为原成品，release/RELEASE-NOTES-v0.5.3-win7-x64.md 为文案。也可从原成品 ZIP 内提取同名源码归档；校验字节数及 SHA-256 后复用，禁止重新压缩。通过用户提供的文件或已授权 Library 获取，不假定其他会话的临时路径存在。

## 执行与验收
1. 检查 main HEAD、Tree、目标 tag 和 Release 状态；核对两份附件原始大小及 SHA-256。不得将认证失败误判为对象不存在。
2. 优先使用原生 GitHub 插件作为唯一外部 GitHub 操作入口。2026-11-30 已通过最小 Actions 探针验证插件写入工作流、push 触发及 Runner 读取未引用 Blob（Run 46382294847）。正式发布使用 `.github/workflows/release.yml`、`.release/scripts/publish_release.py`、`.release/requests/v0.5.3-win7-x64.json`；提交指定请求即触发 Runner，Runner 内部使用 GITHUB_TOKEN（contents: write）执行下述发布及下载校验。分块独立 Blob 不加入 Git Tree，不创建 staging 分支，不使用额外 PAT。下述 gh 命令仅作为 Runner 内部实现参考，禁止直接使用旧交接脚本推送归档。禁止输出凭据。
3. 在已验证的 main 提交上创建 tag，已有正确 tag 则复用；错误 tag 停止，不重打标签。以已批准的 Release 标题和文案创建草稿，文案应说明两份附件的用途、摘要及 Win7 实测未完成。
4. 通过现有认证通道上传两个原始附件。示例（变量使用实际路径及已核对的 main SHA）：
   ```bash
   gh release create "$release_tag" "$asset_path" "$source_archive_path" \
     --repo "$repo" --verify-tag --target "$approved_commit" \
     --title "Decimen Receiver v0.5.3 for Windows 7 SP1 x64" \
     --notes-file "$release_notes" --draft --prerelease
   ```
   已有草稿只补齐缺失的正确附件，不覆盖不同内容。确认 tag、草稿、预发行状态、两个附件名称、大小及可用 digest 后发布（gh release edit --draft=false）。
5. 在新目录实际下载两份附件，逐一验证上表大小与 SHA-256，核对最终非 Draft、Pre-release、tag 与 main 目标一致。未实际上传或下载不得报告成功。
6. 成品保持原字节，不重新打包。跳过 Win7、Firefox、摄像头、二维码及文件传输实测。新 clone 重建前按 README 恢复源码归档到 `receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz`；构建脚本与 release.json 不变。

## 维护与授权
- 默认中文，区分事实、假设、未知项、实际结果；优先 rg 定位。
- Commit 前缀：`[gpt-chat]`、`[gpt-work]`、`[codex]`；已有提交不改写。
- 仅按用户明确授权执行外部写入及发布；禁止强推、删除/覆盖现有 Release 附件、修改仓库权限或可见性、泄漏凭据、无关工作流、定时任务或第三方托管。
- GitHub 插件传输：文本/二进制按原字节生成 Blob；本地二进制可先 Base64 TXT、Files 分段读取后程序化拼接；核对 Blob SHA 再批量 Tree/Commit/Ref。大请求失败检查远端对象，有限重试，不截断或伪造。
- 不上传 Firefox、完整维护归档或 Git Bundle 作为 Release 附件。
- Firefox 官方安装包：https://archive.mozilla.org/pub/firefox/releases/115.46.0esr/win64/zh-CN/Firefox%20Setup%20115.46.0esr.exe

## 交付
报告实际 main SHA、tag、Release URL、两份附件下载链接及下载验收结果。Release 预期地址：https://github.com/Grinch27/Decimen/releases/tag/v0.5.3-win7-x64。发布完成前不得声明该地址可用。
