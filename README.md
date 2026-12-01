# Decimen Receiver for Windows 7 SP1 x64

此项目归档 Decimen Optical Transfer v0.5.3 的 Win7 接收端。解压 Release 附件后，双击 `Start-Receiver.cmd`。启动器使用 Firefox 115 ESR x64 和包内独立的 Profile，打开上游官方单文件接收页。

## 项目架构

### 运行与光学传输

```mermaid
flowchart TB
    subgraph Sender["发送端 · 浏览器"]
        D(["Ubuntu Docker<br/>python:latest · SHA-256<br/>127.0.0.1:8080"])
        A(["Android<br/>PWA 或固定 HTML"])
        S(["Sender HTML<br/>文件 / 文本 → Fountain 编码"])
        D -->|固定 v0.5.3 HTML| S
        A -->|浏览器加载| S
    end
    U(["上游 v0.5.3<br/>Sender Release"])
    F(["本地文件 / 文本"])
    U -->|下载| D
    F -->|输入| S
    S -->|黑白动态二维码 · Wire v3| Q(("●"))
    subgraph Receiver["Win7 SP1 x64 · 离线接收"]
        L(["Start-Receiver.cmd<br/>Firefox ESR · 独立 Profile"])
        C(["摄像头<br/>采集图像"])
        R(["Receiver HTML<br/>Worker / WASM 解码"])
        V(["Fountain 重组<br/>SHA-256 校验"])
        L -->|本地页面| R
        C -->|图像帧| R
        R -->|有效编码帧| V
    end
    Q -->|光学单向通道| C
    V -->|保存对话框| O(["received/ 或其他目录"])
    classDef source fill:#e4e8ee,stroke:#8492a6,color:#172333
    classDef send fill:#dce8f4,stroke:#7494b5,color:#172333
    classDef receive fill:#dcebe4,stroke:#789b89,color:#172333
    classDef optical fill:#d6b871,stroke:#aa8a49,color:#332811
    class U,F,L source
    class D,A,S send
    class C,R,V,O receive
    class Q optical
    style Sender fill:#dce8f4,fill-opacity:0.16,stroke:#7494b5
    style Receiver fill:#dcebe4,fill-opacity:0.16,stroke:#789b89
    linkStyle default stroke-width:1.3px
```

- 发送端： [Docker 下载、校验与 HTTP 服务](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/sender/docker/decimen.yml#L20-L65)、[Android 部署入口](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/sender/android/README.md#L3-L28)。Docker 仅分发 HTML，编码在浏览器执行；在线 PWA 版本可能变化，暂无 APK。
- 接收端： [启动器](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/receiver/Start-Receiver.cmd#L11-L48)、[Profile](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/receiver/profile/user.js#L6-L14)、[接收页与 WASM 说明](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/receiver/diagnostics/COMPATIBILITY.md#L1-L5)、[上游协议与完整性校验](https://github.com/bashalarmistalt/decimen-optical-transfer/blob/5301fc2020716b5a97d4edf6e1793c3dedbf6e17/docs/technical/protocol.md#L3-L40)。Win7 启动、摄像头、Docker、Android 及实际文件传输均待实测。

### 源码维护与部署包重建

```mermaid
flowchart TB
    subgraph Inputs["固定输入"]
        H(["receiver/<br/>原始 HTML / 启动器 / Profile / 许可"])
        M(["release.json<br/>文件清单 / 摘要 / ZIP 时间"])
        A(["应用源码 tar.gz<br/>Release 附件"])
        C(["upstream/<br/>Codec 与 zxing-cpp 源码"])
    end
    A -->|恢复至 licenses/Decimen| H
    H -->|打包文件| B(["build_receiver.py<br/>HTML SHA-256 / 清单 / ZIP CRC"])
    M -->|构建参数| B
    B -->|重建| Z(["dist/Receiver ZIP"])
    Z -->|大小 / SHA-256| V(["原始附件身份比较<br/>--verify 强制一致"])
    M -->|期望值| V
    C -.->|维护参考| W(["上游 HTML / WASM 重编译<br/>尚未独立验收"])
    W -.->|非日常打包步骤| H
    classDef input fill:#e4e8ee,stroke:#8492a6,color:#172333
    classDef process fill:#dce8f4,stroke:#7494b5,color:#172333
    classDef output fill:#dcebe4,stroke:#789b89,color:#172333
    classDef pending fill:#eee5d3,stroke:#b49a6a,color:#332811,stroke-dasharray:4 3
    class H,M,A,C input
    class B process
    class Z,V output
    class W pending
    style Inputs fill:#e4e8ee,fill-opacity:0.12,stroke:#8492a6
    linkStyle default stroke-width:1.3px
```

依据： [打包与验证实现](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/build_receiver.py#L24-L95)、[文件清单](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/release.json#L1-L38)、[固定依赖与来源](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/upstream/SOURCES.json)、[维护边界](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/docs/maintenance.md#L9-L34)。普通构建只报告原始 ZIP 是否一致；Firefox 安装包单独下载，不进入部署 ZIP。虚线表示独立维护路线，不代表已完成上游编译。

### 原始资产发布桥接

```mermaid
flowchart TB
    subgraph Plugin["ChatGPT GitHub 插件"]
        O(["已授权原版 ZIP"])
        B(["create_blob<br/>分块与摘要"])
        M(["main 提交<br/>固定发布请求 JSON"])
        O -->|原始字节| B
        B -->|Blob SHA / 顺序| M
    end
    subgraph Runner["GitHub Actions · ubuntu-latest"]
        T(["release.yml<br/>仅匹配请求 JSON"])
        R(["publish_release.py<br/>恢复 ZIP / 提取指定源码"])
        P(["校验 Tag / Release ID<br/>上传缺失附件并发布"])
        V(["重新下载<br/>大小 / SHA-256"])
        T -->|固定提交的脚本与清单| R
        R -->|原始资产| P
    end
    B -->|Git Blob API| R
    M -->|push 路径触发| T
    P -->|Pre-release| G(["GitHub Release<br/>Receiver ZIP + 应用源码 tar.gz"])
    G -->|实际下载| V
    classDef input fill:#e4e8ee,stroke:#8492a6,color:#172333
    classDef process fill:#dce8f4,stroke:#7494b5,color:#172333
    classDef output fill:#dcebe4,stroke:#789b89,color:#172333
    class O,B,M input
    class T,R,P process
    class G,V output
    style Plugin fill:#e4e8ee,fill-opacity:0.12,stroke:#8492a6
    style Runner fill:#dce8f4,fill-opacity:0.16,stroke:#7494b5
    linkStyle default stroke-width:1.3px
```

依据： [插件传输与恢复协议](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/.release/README.md#L3-L11)、[工作流触发与权限](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/.github/workflows/release.yml#L5-L33)、[恢复及发布实现](https://github.com/Grinch27/Decimen/blob/05188e5de194176f49019f93f9041ab8f6794595/.release/scripts/publish_release.py#L49-L195)。[Run 46383452067](https://github.com/Grinch27/Decimen/actions/runs/46383452067) 已成功发布并下载复验两份原始附件；[v0.5.3-win7-x64](https://github.com/Grinch27/Decimen/releases/tag/v0.5.3-win7-x64) 保留原标签提交，早于发送端配置。此发布路径不运行 Win7 或摄像头测试，未引用 Blob 也不保证长期可用。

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
