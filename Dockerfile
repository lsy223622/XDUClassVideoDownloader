# XDUClassVideoDownloader WebUI 容器镜像
# 构建:   docker build -t xdu-class-video-downloader .
# 运行:   docker compose up -d   （见 docker-compose.yml）
FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 依赖与代码分层安装，代码改动不触发依赖重装；_version.py 供 pyproject 动态读取版本号
COPY requirements.txt pyproject.toml ./
COPY xduclassvideodownloader/_version.py xduclassvideodownloader/
RUN pip install --no-cache-dir -r requirements.txt

COPY xduclassvideodownloader/ xduclassvideodownloader/
RUN pip install --no-cache-dir --no-deps .

RUN mkdir -p /data \
    && useradd -m -u 1000 appuser \
    && chown -R appuser:appuser /data
USER appuser

WORKDIR /data

EXPOSE 5050

CMD ["python", "-m", "xduclassvideodownloader.web.app", "--host", "0.0.0.0", "--port", "5050", "--strict-port", "--no-browser"]