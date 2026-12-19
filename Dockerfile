FROM python:3.15-alpine AS ffmpeg-builder
RUN apk add --no-cache bash build-base curl linux-headers nasm xz
WORKDIR /build
COPY scripts/build-ffmpeg.sh .
RUN bash build-ffmpeg.sh

FROM python:3.15-alpine AS packages
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_PROJECT_ENVIRONMENT=/opt/venv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --extra web --no-install-project
COPY xduclassvideodownloader/ xduclassvideodownloader/
RUN uv sync --locked --extra web --no-editable

FROM python:3.15-alpine
COPY --from=ffmpeg-builder /build/ffmpeg /usr/local/bin/ffmpeg
COPY --from=packages /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
RUN adduser -D -u 1000 appuser && mkdir /data && chown appuser:appuser /data
USER appuser
WORKDIR /data
EXPOSE 5050
HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD ["python", "-c", "import http.client; c=http.client.HTTPConnection('127.0.0.1', 5050, timeout=5); c.request('GET', '/'); exit(c.getresponse().status not in (200, 403))"]
CMD ["python", "-m", "xduclassvideodownloader.web", "--host", "0.0.0.0", "--port", "5050", "--strict-port", "--no-browser"]
