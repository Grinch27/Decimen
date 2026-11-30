Decimen Receiver v0.5.3｜Windows 7 SP1 x64 离线部署包

1. 将本 ZIP 与 Mozilla 官方 Firefox 115.46.0 ESR x64 简体中文离线安装包带到 Win7，并安装 Firefox。已有该版本时可直接复用。
2. 完整解压本 ZIP 到当前账户可写的目录。插上摄像头，双击 Start-Receiver.cmd，在页面点击启动并允许摄像头访问。
3. 对准 Decimen 0.5.x 播放的黑白动态二维码。接收完成后点击保存，在文件对话框中选择包内的 received 文件夹。

Mozilla 官方离线安装包
https://archive.mozilla.org/pub/firefox/releases/115.46.0esr/win64/zh-CN/Firefox%20Setup%20115.46.0esr.exe

自定义 Firefox 路径

使用非标准安装目录时，可在命令行运行 Start-Receiver.cmd "D:\Apps\Firefox\firefox.exe"。
使用已经解包的 Firefox 时，将完整运行文件放进 browser 文件夹。启动器会优先识别 browser\firefox.exe。
独立配置保存在包内的 profile 文件夹。移动部署目录前，请先关闭本包启动的浏览器窗口。

Win7 实机启动待验证。本轮按要求省略摄像头及二维码解码测试。
