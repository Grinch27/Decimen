# Decimen Android 发送端

## 官方 PWA（无需自行构建）

1. 在 Android Chrome 打开 https://decimen.app/send/ 。
2. 等待首次页面和离线资源加载完成。
3. 从浏览器菜单选择“安装应用”或“添加到主屏幕”（具体名称视 Chrome 版本而异）。
4. 打开发送端，选择文件或输入文本，显示动态黑白二维码。

PWA 首次加载需要联网。断网后能否正常运行取决于缓存是否完整，建议安装后实际断网验证。在线站点可能随上游升级。

## 固定版本独立 HTML

- 版本：v0.5.3
- 下载：[decimen-v0.5.3-sender.html](https://github.com/bashalarmistalt/decimen-optical-transfer/releases/download/v0.5.3/decimen-v0.5.3-sender.html)
- 大小：248862 字节
- SHA-256：`b3c1445849dcde2c8f0562de55b9ea9f8966a1eb37c04abdedf05da5ffb8efde`
- [上游 Release](https://github.com/bashalarmistalt/decimen-optical-transfer/releases/tag/v0.5.3)

下载后使用支持本地 HTML 的现代浏览器打开；Android 文件管理器及浏览器的本地文件打开方式可能不同。上游说明发送端为独立离线页面，不需要摄像头。

## APK 状态

官方 v0.5.3 Release 没有 APK 附件；本仓库当前也没有已编译 APK。PWA 不是 APK 安装包。暂不引入 Android 构建工程、签名或发布工作流。

## 验证边界

已确认官方版本、附件名称及摘要；尚未在 Android 实机验证 PWA 安装、离线运行或发送性能。
