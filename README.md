# Decimen Receiver for Windows 7 SP1 x64

此项目归档 Decimen Optical Transfer v0.5.3 的 Win7 接收端。解压 Release 附件后，双击 `Start-Receiver.cmd`。启动器使用 Firefox 115 ESR x64 和包内独立的 Profile，打开上游官方单文件接收页。

## 部署

1. 下载 Release 的 `Decimen-Receiver-v0.5.3-Win7-x64.zip`，另取 Firefox 简体中文离线安装包。
2. 在 Win7 SP1 x64 上离线安装 Firefox，完整解压 ZIP 到当前账户可写的目录。已有 Firefox 115 ESR x64 时可复用。双击 `Start-Receiver.cmd` 后，在接收页启动并允许摄像头访问。
3. 对准 Decimen 0.5.x 的黑白动态二维码。页面显示接收完成后点击保存，选择 `received/` 或其他可写目录。

[Mozilla 官方 Firefox 115.46.0 ESR x64 简体中文离线安装包](https://archive.mozilla.org/pub/firefox/releases/115.46.0esr/win64/zh-CN/Firefox%20Setup%20115.46.0esr.exe)

## 发送端部署（Ubuntu / Android）

### Ubuntu Docker

使用 Docker Hub 官方 `python:latest`，无需自定义 Dockerfile 或预构建镜像。Compose 自动获取上游 v0.5.3 发送页并校验大小和 SHA-256。

```bash
sudo docker compose -f sender/docker/decimen.yml up -d
```

打开 [http://localhost:8080/](http://localhost:8080/)。单文件配置：[decimen.yml](sender/docker/decimen.yml)（[直接下载](https://raw.githubusercontent.com/Grinch27/Decimen/main/sender/docker/decimen.yml)）。配置默认仅监听宿主机回环地址；局域网使用需可信 HTTPS。首次启动需要访问 GitHub。尚未实测容器运行。

### Android

打开 [官方发送端](https://decimen.app/send/)，在 Chrome 菜单选择安装应用（PWA）；也可[下载官方单文件 Sender HTML](https://github.com/bashalarmistalt/decimen-optical-transfer/releases/download/v0.5.3/decimen-v0.5.3-sender.html)。官方 v0.5.3 未发布 APK，本仓库暂未提供 APK 成品。[Android 部署说明](sender/android/README.md)。

## 源码和构建

| 路径 | 用途 |
| --- | --- |
| `receiver/Start-Receiver.cmd`、`receiver/profile/user.js` | 启动脚本和独立浏览器配置 |
| `receiver/app/decimen-receiver.html` | 官方 Release 接收页原始字节 |
| `receiver/licenses/Decimen/` | 许可声明；对应应用源码归档作为独立 Release 附件，构建前恢复到此目录 |
| `upstream/` | 对应 WASM 解码器、zxing-cpp 的固定提交源码归档和来源清单 |
| `build_receiver.py`、`release.json` | 用 Python 标准库从仓库及固定 Release 附件重建和验证部署 ZIP |
| `docs/maintenance.md` | 源码定位、升级规则和验证边界 |

从仓库根目录执行。Python 3.11 以上用于打包机。Win7 只需运行浏览器。应用源码归档不进入 Git 历史，发布后从同一版本的 Release 下载原始归档并校验；发布前可从原始维护归档或部署 ZIP 恢复相同文件。私有仓库下载需要认证。

```bash
gh release download v0.5.3-win7-x64 --repo Grinch27/Decimen \
  --pattern decimen-optical-transfer-0.5.3.tar.gz --dir receiver/licenses/Decimen
test "$(wc -c < receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz)" -eq 4621271
printf '%s  %s\n' '86549b466a290b46865325f912d573c69152315c406cbf90a0e4e1a8d7cceb17' \
  'receiver/licenses/Decimen/decimen-optical-transfer-0.5.3.tar.gz' | sha256sum --check -
python3 build_receiver.py
```

已下载或恢复且校验通过的归档无需重复下载。直接运行成品 ZIP 无需单独下载源码归档；成品已内含原始应用源码。

构建结果为 `dist/Decimen-Receiver-v0.5.3-Win7-x64.zip`。发布时使用已经交付的原版 ZIP，并用 `python3 build_receiver.py --verify <下载的部署ZIP>` 核对。

## 验证状态

已静态检查 ZIP 结构、CRC 及上游接收页身份。本地从维护源码重建的 ZIP 与原附件逐字节一致。Win7 实机启动、摄像头和文件接收等待实测。

[Decimen Optical Transfer v0.5.3](https://github.com/bashalarmistalt/decimen-optical-transfer/releases/tag/v0.5.3) · [Firefox 115.46.0 ESR 系统要求](https://www.firefox.com/en-US/firefox/115.46.0/system-requirements/)
