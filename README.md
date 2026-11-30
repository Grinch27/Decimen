# Decimen Receiver for Windows 7 SP1 x64

此项目归档 Decimen Optical Transfer v0.5.3 的 Win7 接收端。解压 Release 附件后，双击 `Start-Receiver.cmd`。启动器使用 Firefox 115 ESR x64 和包内独立的 Profile，打开上游官方单文件接收页。

## 部署

1. 下载 Release 的 `Decimen-Receiver-v0.5.3-Win7-x64.zip`，另取 Firefox 简体中文离线安装包。
2. 在 Win7 SP1 x64 上离线安装 Firefox，完整解压 ZIP 到当前账户可写的目录。已有 Firefox 115 ESR x64 时可复用。双击 `Start-Receiver.cmd` 后，在接收页启动并允许摄像头访问。
3. 对准 Decimen 0.5.x 的黑白动态二维码。页面显示接收完成后点击保存，选择 `received/` 或其他可写目录。

[Mozilla 官方 Firefox 115.46.0 ESR x64 简体中文离线安装包](https://archive.mozilla.org/pub/firefox/releases/115.46.0esr/win64/zh-CN/Firefox%20Setup%20115.46.0esr.exe)

## 源码和构建

| 路径 | 用途 |
| --- | --- |
| `receiver/Start-Receiver.cmd`、`receiver/profile/user.js` | 启动脚本和独立浏览器配置 |
| `receiver/app/decimen-receiver.html` | 官方 Release 接收页原始字节 |
| `receiver/licenses/Decimen/` | Decimen v0.5.3 对应源码归档及许可声明 |
| `upstream/` | 对应 WASM 解码器、zxing-cpp 的固定提交源码归档和来源清单 |
| `build_receiver.py`、`release.json` | 用 Python 标准库从受版本控制的输入重建和验证部署 ZIP |
| `docs/maintenance.md` | 源码定位、升级规则和验证边界 |

从仓库根目录执行。Python 3.11 以上用于打包机。Win7 只需运行浏览器。

```bash
python3 build_receiver.py
```

构建结果为 `dist/Decimen-Receiver-v0.5.3-Win7-x64.zip`。发布时使用已经交付的原版 ZIP，并用 `python3 build_receiver.py --verify <下载的部署ZIP>` 核对。

## 验证状态

已静态检查 ZIP 结构、CRC 及上游接收页身份。本地从维护源码重建的 ZIP 与原附件逐字节一致。Win7 实机启动、摄像头和文件接收等待实测。

[Decimen Optical Transfer v0.5.3](https://github.com/bashalarmistalt/decimen-optical-transfer/releases/tag/v0.5.3) · [Firefox 115.46.0 ESR 系统要求](https://www.firefox.com/en-US/firefox/115.46.0/system-requirements/)
