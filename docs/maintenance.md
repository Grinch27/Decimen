# 维护说明

## 部署包的构成

`Start-Receiver.cmd` 以自身位置解析相对目录，并以 `-no-remote -profile -file` 启动 Firefox。优先使用包内 `browser/firefox.exe`，然后查找常见的 Firefox 安装位置。用户可传入自定义的 `firefox.exe` 完整路径。浏览器配置位于 `profile/`，接收页由 Firefox 从本地文件加载。

当前包覆盖 Win7 SP1 x64 和 Firefox 115 ESR x64。Firefox 安装程序由 Mozilla 单独提供。部署包保留原样的上游 HTML、独立配置、部署说明、许可声明及对应应用源码。Firefox 安装文件、运行生成的 Profile 内容、用户文件和凭据在部署及归档步骤之外。

## 重建和维护发布

1. 按 README 从 Release 下载 `decimen-optical-transfer-0.5.3.tar.gz` 到 `receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz`，或从原维护归档/部署 ZIP 恢复原件；核对 4,621,271 字节及 SHA-256 `86549b466a290b46865325f912d573c69152315c406cbf90a0e4e1a8d7cceb17`。随后在仓库根目录运行 `python3 build_receiver.py`。当前以 Python 3.13.5、zlib 1.2.13 验证，与原 ZIP 字节一致。DOS 元数据时间在 `release.json`，用于保留原包格式。
2. 如果只是更新启动脚本或独立配置，修改 `receiver/` 对应源文件再构建。构建脚本重算包内 `SHA256SUMS.txt`。变更后建立新的发布版本，记录对应的附件身份。
3. 升级上游时，固定 tag 与解析后的提交，取得官方 Standalone Receiver 以及对应源码和许可。记录新 HTML 摘要，审视 Firefox 115 ESR 所需 API 及 Wire Protocol 兼容性，再更新 `release.json` 的文件清单和版本资料。
4. 若打包环境的压缩器产生不同字节，继续使用原 Release 附件进行发布与下载验收。发布原件的大小为 5,005,118 字节，SHA-256 为 `21c6d24aadaa259c10a646008079a7f5d12a70c199aef3f98183764e9faaaddc`。

`.gitattributes` 保持接收端源文件的原始换行和字节。注意 `Start-Receiver.cmd` 使用 CRLF 和 ASCII，`README.txt` 使用 CRLF 和 UTF-8 BOM，便于旧版 Windows 打开。

## 上游源码定位

应用源码原件以同版 Release 附件 `decimen-optical-transfer-0.5.3.tar.gz` 保存（发布前尚不可下载），构建时恢复到 `receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz`，该恢复路径由 .gitignore 排除，勿将归档再次提交到 Git 历史。上游在 Node.js 24.18.0 环境使用 `npm ci` 和 `npm run build:standalone`。本项目的部署构建直接使用官方 HTML，应用源码的再编译属于独立维护步骤。

维护 Worker 或 WASM 时，依次核对上游的 `vite.config.ts`、`receive/main.ts`、`receive/worker.ts`、`receive/worker-factory.inline.ts`、`receive/wasm-url.inline.ts`、`build/inline-codec-wasm.ts`、`shared/protocol.ts` 与 `vendor/decimen-codec/`。解码器使用 decimen-codec v0.2.0，固定到 `dc2b8c5a4c1b84c1b31d28566fb11dc84f704e4c`。其 `third_party/zxing-cpp` 固定到 `3e09874a9ca7c191d67101f302a1f53c71a118cc`。源码存档和摘要见 `upstream/SOURCES.json`。

该解码器设置 `ZXING_READERS=ON`、`ZXING_WRITERS=OFF` 并构建 zxing-cpp 的 `core/`。zxing-cpp 的 Zint 子模块用于写码器。本版记录该可选子模块的提交 `55541e139e62b9209b71cd9b0ba9010cec28b1d9`，三个源码归档分别由 Git 仓库中的两个解码器相关归档和 Release 中的应用源码归档覆盖。

修改解码器时，使用固定提交的 Git checkout 和固定子模块。上游 `build.sh` 使用 Emscripten 6.0.6、CMake 和 Ninja。运行脚本前读取其下载工具链、版本标识及输出目录逻辑。应用源码归档已包含本版实际使用的 JavaScript 和 WASM。重新编译上游应用及 WASM 尚未在本次交接中执行。

应用和 decimen-codec 的许可为 AGPL-3.0-or-later。zxing-cpp 使用 Apache-2.0。保留对应许可、NOTICE 及本版源码入口。

[Decimen v0.5.3](https://github.com/bashalarmistalt/decimen-optical-transfer/tree/5301fc2020716b5a97d4edf6e1793c3dedbf6e17) · [decimen-codec 提交](https://github.com/bashalarmistalt/decimen-codec/tree/dc2b8c5a4c1b84c1b31d28566fb11dc84f704e4c) · [固定 zxing-cpp 提交](https://github.com/zxing-cpp/zxing-cpp/tree/3e09874a9ca7c191d67101f302a1f53c71a118cc)

## 验证边界

本版验证的是部署归档、包内文件以及从维护源码重新打包的能力。Firefox 115.46.0 ESR 的 Win7 支持依据 Mozilla 官方系统要求。此前尝试的 Linux 同版本无头页面加载进程退出 139。根据用户指示，摄像头和二维码解码测试跳过。Win7 实机首次启动、中文路径、摄像头授权、分辨率和接收后的保存仍待验证。
