# XDUClassVideoDownloader

[![GitHub repo size](https://img.shields.io/github/repo-size/lsy223622/XDUClassVideoDownloader)](https://github.com/lsy223622/XDUClassVideoDownloader/archive/refs/heads/main.zip)
[![GitHub License](https://img.shields.io/github/license/lsy223622/XDUClassVideoDownloader)](https://github.com/lsy223622/XDUClassVideoDownloader?tab=GPL-3.0-1-ov-file)
[![GitHub Repo stars](https://img.shields.io/github/stars/lsy223622/XDUClassVideoDownloader)](https://github.com/lsy223622/XDUClassVideoDownloader/stargazers)

[![GitHub Tag](https://img.shields.io/github/v/tag/lsy223622/XDUClassVideoDownloader)](https://github.com/lsy223622/XDUClassVideoDownloader/tags)
[![GitHub Release Date](https://img.shields.io/github/release-date-pre/lsy223622/XDUClassVideoDownloader)](https://github.com/lsy223622/XDUClassVideoDownloader/releases)
[![GitHub Downloads (all assets, all releases)](https://img.shields.io/github/downloads/lsy223622/XDUClassVideoDownloader/total)](https://github.com/lsy223622/XDUClassVideoDownloader/releases)

![Static Badge](https://img.shields.io/badge/QQ-2413282135-white?logo=tencentqq&logoColor=white&labelColor=blue)
[![Static Badge](https://img.shields.io/badge/HOME-lsy223622.com-white?labelColor=396aa9)](https://lsy223622.com)
[![Static Badge](https://img.shields.io/badge/BLOG-blog.lsy223622.com-white?labelColor=a6c4c2)](https://blog.lsy223622.com)

[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/lsy223622/XDUClassVideoDownloader)

## 🎉🎉 5.0 版本重大更新：新增本地 WebUI，下载、播放、设置一体化 🎉🎉

5.0 在保留原有命令行下载方式的基础上，新增本地 WebUI。您可以直接在浏览器中完成单课程下载、批量下载、登录配置和本地视频播放；新版和旧版录直播平台的课程均可下载。

从源码运行时，`XDUClassVideoDownloader.py`、`Automation.py` 和 `WebUI.py` 负责设置运行目录并启动相应程序，实际实现位于 `xduclassvideodownloader/`。业务逻辑集中在 `core`，命令行前端位于 `cli`，Flask 前端位于 `web`；因此普通用户无需改变启动方式，开发者可以通过 Core facade 复用同一套认证、课程扫描和下载流程。

- [XDUClassVideoDownloader](#xduclassvideodownloader)
  - [🎉🎉 5.0 版本重大更新：新增本地 WebUI，下载、播放、设置一体化 🎉🎉](#-50-版本重大更新新增本地-webui下载播放设置一体化-)
  - [**使用须知**](#使用须知)
  - [**项目简介**](#项目简介)
  - [**核心功能**](#核心功能)
  - [**环境准备**](#环境准备)
  - [**使用方法**](#使用方法)
    - [**Windows 用户看这里！（懒人包）**](#windows-用户看这里懒人包)
    - [**本地 WebUI（推荐）**](#本地-webui推荐)
    - [**通过 Python 脚本运行**](#通过-python-脚本运行)
      - [**`XDUClassVideoDownloader.py`** (按 `liveId` 下载)](#xduclassvideodownloaderpy-按-liveid-下载)
      - [**`Automation.py`** (全自动下载)](#automationpy-全自动下载)
  - [**命令行参数详解**](#命令行参数详解)
    - [`WebUI.py` 参数](#webuipy-参数)
    - [`XDUClassVideoDownloader.py` 参数](#xduclassvideodownloaderpy-参数)
    - [`Automation.py` 参数](#automationpy-参数)
  - [**注意事项**](#注意事项)
  - [**依赖的二进制文件**](#依赖的二进制文件)

## **使用须知**

- 请先阅读此 README 再使用本项目。
- 如果遇到问题可以联系上面的 QQ。
- 欢迎提出建议和改进意见，能 PR 的话就更好啦。
- 如果觉得好用请给个 Star 哦。

## **项目简介**

本项目是为西安电子科技大学录播平台设计的课程视频下载工具，包含三个核心脚本：

- **`XDUClassVideoDownloader.py`**：基础下载脚本，通过课程的 `liveId` 来下载指定视频。您可以选择下载单节课（当日全部片段）、单集（半节课）或该课程的全部视频。

  > `liveId` 是课程直播的唯一标识，可以在课程直播页面的 URL 中找到。例如：`http://newes.chaoxing.com/xidianpj/live/viewNewCourseLive1?isStudent=1&liveId=12345678` 中的 `12345678`。

- **`Automation.py`**：使用登录账号的超星 `UID` 自动发现并下载当前学期的课程。

- **`WebUI.py`**：功能完整、操作方便的图形化 WebUI，整合单课程下载、批量下载、登录配置和本地视频查看功能，推荐优先使用。

## **核心功能**

- **全自动批量下载**：运行 `Automation.py`，登录后即可自动扫描并下载该学期的课程。
- **支持多种登录方式**：支持“统一身份认证登录（推荐，自动解决滑块验证码）”、“超星账号密码登录”、“学在西电 App 扫码登录”或“手动输入 Cookies”。详见 `AUTHENTICATION.md`。
- **智能化配置文件**：首次运行 `Automation.py` 会生成 `automation_config.ini` 文件，列出您的所有课程。您可以自由编辑此文件，决定哪些课程需要下载。
- **新课程自动发现**：自动化脚本能自动检测到您课表中的新课程，并将其添加到配置文件中，提醒您进行确认。
- **自动增量下载**：自动跳过已存在的视频文件，您可以随时运行脚本来下载新增的录播视频，无需担心重复下载。
- **灵活的视频类型选择**：支持选择下载 pptVideo（课件视频）、teacherTrack（教师视频），或两种视频都下载。默认为两种都下载。
- **视频智能合并**：自动对同一节课的上下半节或相邻节次（同一轨道）进行无损合并（FFmpeg `-c copy`），方便观看。
- **视频链接导出**：在下载的同时，会将所有视频的下载链接保存到对应的 `.csv` 文件中，方便您使用其他下载工具。
- **性能优化**：根据系统负载（CPU、内存）动态调整并发线程数，在保证系统稳定性的前提下，最大化下载效率。
- **自动更新检查**：启动时会检查项目是否有新版本，并给出提示。
- **本地 WebUI**：通过浏览器使用单课程下载、批量下载、逐节下载进度、登录设置和本地视频查看功能。
- **双视角同步播放**：可同时播放同一节课的 `pptVideo` 和 `teacherTrack`，使用公共进度条同步控制，并可切换声音轨道。
- **字幕支持**：自动识别本地 `.srt` / `.vtt` 字幕，支持字幕偏移、字号和粗体设置。
- **扫码登录**：支持使用学在西电 App 扫码登录并自动保存登录 Cookies。
- **访问控制与主题适配**：可设置 WebUI 访问密码和允许访问的客户端网段，并支持系统深色模式。

## **环境准备**

1. **Python**：需要 Python 3.11.5 及以上，推荐 Python 3.15。
2. **依赖**：在项目根目录使用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 按锁文件安装，并启动 WebUI。

   ```shell
   uv sync --locked --extra web
   uv run --no-sync python WebUI.py
   ```

   运行其他脚本时，把 `WebUI.py` 换成对应文件名即可。使用 pip 的用户也可在项目根目录执行 `python -m pip install -r requirements.txt`，pip 会按 `pyproject.toml` 的版本范围解析依赖。

   运行测试：

   ```shell
   uv sync --locked --extra web --extra dev
   uv run --no-sync python -m pytest -q
   ```

3. **FFmpeg (可选)**: 如果您需要下载 2024 学年及以前的课程，或者使用上下半节视频合并功能，则需要下载 [FFmpeg](https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.7z)（这是 Windows 版本下载链接），并将 `ffmpeg` 可执行程序放在下载程序同目录下或者添加到系统环境变量 `PATH` 中。也可以在 [Releases](https://github.com/lsy223622/XDUClassVideoDownloader/releases) 页面找到专门编译的超小体积版本 `ffmpeg_min.exe`。

## **使用方法**

### **Windows 用户看这里！（懒人包）**

您可以直接从项目的 [**Releases**](https://github.com/lsy223622/XDUClassVideoDownloader/releases/latest) 页面下载打包好的 `exe` 程序。该版本无需安装 Python 和任何依赖库，开箱即用。

**推荐运行 `WebUI.exe`**：它包含项目的全部主要功能，将单课程下载、批量下载、登录配置、本地视频播放和字幕控制集中在一个好用的图形化界面中，操作更直观。

- 首选：运行 `WebUI.exe` 使用图形化界面。
- 需要命令行下载特定课程时，运行 `XDUClassVideoDownloader.exe`。
- 需要命令行全自动下载所有课程时，运行 `Automation.exe`。

然后根据下方的说明操作即可。

### **本地 WebUI（推荐）**

WebUI 是 5.0 新增的浏览器界面，整合了 `XDUClassVideoDownloader.py` 和 `Automation.py` 的全部下载功能，并提供本地视频查看页面。

Windows Release 用户直接运行 `WebUI.exe` 即可；源码用户可以双击 `webui.bat`，或运行：

```shell
python WebUI.py
```

启动后浏览器会自动打开 WebUI，默认地址为 `http://127.0.0.1:5050/`。如果端口被占用，程序会自动尝试其他端口，请以控制台显示的地址为准。

WebUI 包含以下页面：

- **下载**：按 `LiveID` 下载单门课程，或根据 `automation_config.ini` 批量下载课程；可选择视频类型、跳过周数和合并方式。
- **查看**：扫描本地已下载视频，同时播放 `pptVideo` 和 `teacherTrack`，使用公共进度条同步播放，并显示字幕。
- **设置**：配置统一身份认证、超星账号密码、手动 Cookie 或学在西电扫码登录，也可设置 WebUI 访问密码。

如果需要局域网访问，可运行 `python WebUI.py --host 0.0.0.0`，并建议同时设置 WebUI 访问密码和 `allowed_clients`。完整的启动参数、页面操作和故障排除请参阅 [`WEBUI.md`](WEBUI.md)。

### **通过 Python 脚本运行**

#### **`XDUClassVideoDownloader.py`** (按 `liveId` 下载)

此脚本适用于下载特定的一门课或一节课。

- **交互模式**:
  1. 在 Windows 上双击 `windows_run.bat`，或在其他系统上运行 `python XDUClassVideoDownloader.py`。
  2. 根据提示输入 `liveId`。
  3. 选择下载范围:
     - `1` (或直接回车): 下载这门课的**所有视频**。
     - `2`: 下载该 `liveId` 对应的**单节课**（当日全部片段）。
     - `3`: 仅下载该 `liveId` 对应的**单集视频**（半节课）。
  4. 选择是否自动合并视频：
     - `1` (或直接回车): 自动合并视频。
     - `2`: 不自动合并视频。
  5. 选择要下载的视频类型:
     - `1` (或直接回车): 下载两种视频（pptVideo 和 teacherTrack，默认）。
     - `2`: 仅下载 pptVideo（课件视频）。
     - `3`: 仅下载 teacherTrack（教师视频）。
  6. 可选：输入要跳过的周数，支持以下格式（直接回车则不跳过）：
     - 单个周数：`5` （跳过第5周）
     - 范围：`1-5` （跳过第1到5周）
     - 逗号分隔：`1,3,5` （跳过第1、3、5周）
     - 组合：`1-3,7,9-11` （跳过1-3周、第7周、9-11周）
  7. 首次运行会进入认证向导：
     - 选择“统一身份认证登录（推荐）”输入学号和密码自动获取 Cookies，或
     - 选择“超星账号密码登录”输入超星账号密码获取 Cookies，或
     - 选择“学在西电 App 扫码登录”使用手机扫码确认后自动获取 Cookies，或
     - 选择“手动输入 Cookies”并依次输入 `_d`、`UID`、`vc3`。

#### **`Automation.py`** (全自动下载)

可以一劳永逸地管理您的所有课程视频。

- **使用流程**:
  1. 在 Windows 上双击 `automation.bat`，或在其他系统上运行 `python Automation.py`。
  2. **首次运行**:
     - 程序会先进行认证（可选统一身份认证登录、超星账号密码登录、学在西电 App 扫码登录或手动 Cookies）。
     - 程序使用登录信息中的超星 `UID` 扫描当前学期课程，生成 `automation_config.ini` 文件。
     - 您可以打开 `automation_config.ini`，将不希望下载的课程对应的 `download` 字段从 `yes` 改为 `no`。
     - 配置文件中的 `video_type` 字段控制全局视频类型（`both`/`ppt`/`teacher`），默认为 `both`。
     - 保存配置文件后，回到程序窗口按回车键，即可开始下载。
  3. **后续运行**:
     - 程序会自动读取 `automation_config.ini`，并检查是否有新课程加入。
     - 如果发现新课程，会将其添加到配置文件中并提示您修改。确认后即可开始增量下载。
     - 程序会自动检查并更新旧版本的配置文件，确保包含 `video_type` 参数。
     - 若要重新扫描所有课程或更换学期，只需删除 `automation_config.ini` 文件后重新运行脚本即可。

### **Docker 容器部署**

将 [docker-compose.yml](docker-compose.yml) 保存到空目录，在该目录执行以下命令。默认拉取对应版本的 GHCR 镜像，支持 Linux AMD64 和 ARM64。容器以 UID 1000 运行，需要对目录有读写和进入权限。以下命令适用于 Linux 上新建的空目录：

```shell
mkdir data
sudo chown 1000:1000 data
sudo chmod 700 data
```

已有目录请先检查权限。NAS 用户可在存储管理界面为 UID 1000 授权。启动服务：

```shell
docker compose up -d --wait
```

在宿主机访问 `http://127.0.0.1:5050/`。执行 `docker compose ps` 查看健康状态，`docker compose down` 停止服务。

如需运行未发布的源码版本，在仓库根目录准备好上述数据目录，执行：

```shell
docker build -t xdu-webui:local .
XDU_IMAGE=xdu-webui:local docker compose up -d --wait
```

后续执行 Compose 命令时请沿用相同的 `XDU_IMAGE` 设置。

- **数据目录**：`./data` 挂载到容器的 `/data`，保存视频、日志和包含认证信息的 `auth.ini`。请勿公开共享整个目录。
- **端口**：容器固定监听 5050。要改用宿主机的 8080 端口，将 Compose 映射改为 `127.0.0.1:8080:5050`，执行 `docker compose up -d` 即可。
- **远程访问**：默认仅宿主机可访问。远程服务器可先通过 SSH 端口转发访问。开放到局域网前，请先设置 WebUI 访问密码并限制客户端网段，再将映射中的 `127.0.0.1` 改为宿主机的局域网地址，重新执行 `docker compose up -d`。详见 [局域网访问](WEBUI.md#局域网访问)。

## **命令行参数详解**

三个核心脚本都支持命令行参数，方便进阶用户或自动化调用。打包的 `.exe` 程序同样支持这些参数。

### `WebUI.py` 参数

```shell
# 用法
python WebUI.py [--host HOST] [--port PORT] [--strict-port] [--no-browser]
```

- `--host HOST` (可选): 指定 WebUI 监听地址。默认读取 `auth.ini` 中的 `WEBUI.bind_host`；未配置时使用 `127.0.0.1`。
- `--port PORT` (可选): 指定起始端口，默认为 `5050`。如果端口被占用，程序会自动尝试后续端口。
- `--strict-port`：指定端口不可用时退出，默认仍会尝试后续端口。
- `--no-browser` (可选): 启动后不自动打开浏览器，适合远程或局域网访问。

**示例:**

```shell
# 使用默认配置启动 WebUI
python WebUI.py

# 使用 5060 作为起始端口启动，不自动打开浏览器
python WebUI.py --port 5060 --no-browser

# 允许局域网访问
python WebUI.py --host 0.0.0.0
```

### `XDUClassVideoDownloader.py` 参数

```shell
# 用法
python XDUClassVideoDownloader.py [LIVEID] [-s | -ss] [--no-merge] [--video-type {both,ppt,teacher}] [--skip-weeks WEEKS] [--debug]
```

- `LIVEID` (可选): 课程的 `liveId`。如果省略，将进入交互模式。
- `-s` (可选):
  - `-s`: 仅下载单节课视频。
  - `-ss`: 仅下载单集（半节课）视频。
- `--no-merge` (可选): 禁止自动合并上下半节课的视频。
- `--video-type` (可选): 选择要下载的视频类型:
  - `both`: 下载两种视频（pptVideo 和 teacherTrack，默认）
  - `ppt`: 仅下载 pptVideo（课件视频）
  - `teacher`: 仅下载 teacherTrack（教师视频）
- `--skip-weeks WEEKS` (可选): 跳过特定周数的视频，支持多种格式:
  - 单个周数：`--skip-weeks 5` （跳过第5周）
  - 范围：`--skip-weeks 1-5` （跳过第1到5周）
  - 逗号分隔：`--skip-weeks "1,3,5"` （跳过第1、3、5周）
  - 组合：`--skip-weeks "1-3,7,9-11"` （跳过1-3周、第7周、9-11周）
- `--debug` (可选): 启用调试日志（写入 `logs/debug.log`）。

**示例:**

```shell
# 使用 exe 下载 liveId 为 1234567890 的单节课，且不合并，仅下载课件视频
XDUClassVideoDownloader.exe 1234567890 -s --no-merge --video-type ppt

# 仅下载教师视频
XDUClassVideoDownloader.exe 1234567890 --video-type teacher

# 跳过前5周，下载所有视频
XDUClassVideoDownloader.exe 1234567890 --skip-weeks 1-5

# 跳过第1、3、5周和第7-9周
XDUClassVideoDownloader.exe 1234567890 --skip-weeks "1,3,5,7-9"
```

### `Automation.py` 参数

```shell
# 用法
python Automation.py [-u UID] [-y YEAR] [-t TERM] [--video-type {both,ppt,teacher}] [--debug]
```

- `-u UID` (可选): 指定超星 `UID`，默认使用登录账号的 `UID`。
- `-y YEAR` (可选): 指定学年（如 `2025`）。默认为当前学年。
- `-t TERM` (可选): 指定学期（`1` 代表上半学期，`2` 代表下半学期）。默认为当前学期。
- `--video-type` (可选): 选择要下载的视频类型:
  - `both`: 下载两种视频（pptVideo 和 teacherTrack，默认）
  - `ppt`: 仅下载 pptVideo（课件视频）
  - `teacher`: 仅下载 teacherTrack（教师视频）
- `--debug` (可选): 启用调试日志（写入 `logs/debug.log`）。

**示例:**

```shell
# 使用 exe 自动下载 2024 年秋季学期的课程，并指定 UID，仅下载课件视频
Automation.exe -u 123456789 -y 2024 -t 1 --video-type ppt

# 仅下载教师视频
Automation.exe --video-type teacher
```

## **打包**

Windows 和 Docker 共用 [FFmpeg 构建脚本](scripts/build-ffmpeg.sh)。脚本下载并校验 FFmpeg 9.1 源码，再编译本地 MP4、TS 片段合并和媒体时长读取所需的组件。Docker 构建时自动完成这一步。

在 Windows 上，从 MSYS2 MINGW64 终端进入项目根目录，执行以下命令生成 `ffmpeg_min.exe`。如果已有同名文件，请先备份。

```bash
pacman -S --needed mingw-w64-x86_64-gcc make nasm curl tar xz
bash scripts/build-ffmpeg.sh
```

Windows CI 使用 Python 3.15 和 `uv.lock` 中的依赖。将 UPX 5.3.1 加入 `PATH` 后，PyInstaller 会在打包时压缩适用的二进制文件。

在项目根目录运行 `uv sync --locked --python 3.15 --extra web --group windows-build`，双击 `build.bat` 即可依次构建三个程序。

脚本从 `xduclassvideodownloader/_version.py` 读取版本号。三个程序全部构建成功后，输出到 `dist/`，命名为 `XDUClassVideoDownloader_v版本号-beta.exe`、`Automation_v版本号-beta.exe` 和 `WebUI_v版本号-beta.exe`。如果本版本的任一目标文件已存在，脚本会在构建前停止，请先更新版本号。构建使用独立临时目录，保留 `dist/` 中已有程序。

### 更新依赖

修改 `pyproject.toml` 后运行 `uv lock`。主动升级单个依赖用 `uv lock --upgrade-package 包名`，升级全部依赖用 `uv lock --upgrade`。新版本发布满 7 天后才参与解析。检查 `uv.lock` 差异并运行测试后，一起提交依赖声明和锁文件。

### GitHub Actions

依赖声明或锁文件变化、每周定时检查及发行构建前，`Audit distribution dependencies` 会检查 Python 3.15 对应的运行依赖和 Windows 打包工具。可用 `uv audit --locked` 查看包括旧版 Python 在内的完整锁文件告警。

修改 `scripts/build-ffmpeg.sh` 时，**FFmpeg integration** 会使用完整版 FFmpeg 生成测试片段，再用精简版验证合并结果。本地复测时，将 `FFMPEG_BINARY` 设为精简版的绝对路径，确保 `PATH` 中有完整版 FFmpeg。

手动运行 **Build distributions** 会测试多架构镜像，并提供包含三个 EXE 和 `SHA256SUMS.txt` 的 `windows-x64` 构建产物。Windows 用户可在下载目录运行 `Get-FileHash *.exe -Algorithm SHA256` 核对校验值。

发行前同步更新 `_version.py` 和 Compose 默认镜像版本。推送与源码版本匹配的标签（例如 `v5.3.0-beta` 或 `v5.3.0`）后，工作流会推送同名 GHCR 镜像，验证双架构匿名拉取，再创建附带 EXE 和校验文件的 GitHub Release 草稿。首次发布如因镜像私有而失败，请将 GHCR 包的可见性设为公开后重新运行失败的任务。草稿标题自动填入北京时间的日期和版本号，正文按 [.github/release-template.md](.github/release-template.md) 填入下载说明、版本对比链接和 SHA-256。补全标题和更新内容后手动发布。

## **注意事项**

- 本项目下载的视频仅供个人学习使用，请勿用于任何商业用途或在公共平台传播。
- 请遵守相关法律法规及学校的规定。
- 开发者不对使用本项目可能导致的任何问题负责。

## **依赖的二进制文件**

- 合并 ts 片段（2024 学年及以前的课程需要）或者上下半节视频使用本地 `ffmpeg`（可在项目根目录放置 `ffmpeg` 可执行程序，或将系统 FFmpeg 加入 PATH）。也可以在 [Releases](https://github.com/lsy223622/XDUClassVideoDownloader/releases) 页面找到专门编译的超小体积版本 `ffmpeg_min.exe`。
