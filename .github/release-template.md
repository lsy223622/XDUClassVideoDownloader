- Windows 用户什么环境都不用配，直接下载运行就行
  - 除了 [Visual C++ Runtime](https://aka.ms/vs/17/release/VC_redist.x64.exe)，但 Windows 一般都会装了的
- 展开下面的 `Assets` 下载 `WebUI_@TAG@.exe`（WebUI 图形化全功能版本）或 `Automation_@TAG@.exe`（命令行自动下载版本）或 `XDUClassVideoDownloader_@TAG@.exe`（命令行单次下载版本）
- 效果和配置好环境下载源码双击 `webui.bat` 或 `automation.bat` 或 `windows_run.bat` 相同
- Docker 用户可以直接用 [docker-compose.yml](@URL@/raw/@TAG@/docker-compose.yml)，镜像为 `ghcr.io/@IMAGE@:@TAG@`
- 没有经过严格测试，差不多能用就行，有啥问题发 Issue 或者 QQ 联系
- 具体使用方法请看 [README](@URL@/blob/@TAG@/README.md)
- WebUI 使用方法请看 [WEBUI](@URL@/blob/@TAG@/WEBUI.md)
- 手动获取 Cookies 具体操作请看 [AUTHENTICATION](@URL@/blob/@TAG@/AUTHENTICATION.md)（不推荐）

---

更新内容：

- 待填写

**Full Changelog**: @URL@/compare/@PREVIOUS@...@TAG@

---

SHA256：
