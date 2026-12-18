FROM python:3.15-alpine AS ffmpeg-builder
RUN apk add --no-cache bash build-base curl linux-headers nasm xz
WORKDIR /build
COPY scripts/build-ffmpeg.sh .
RUN bash build-ffmpeg.sh

FROM python:3.15-alpine AS packages
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --no-compile --prefix=/install -r requirements.txt
COPY pyproject.toml .
COPY xduclassvideodownloader/ xduclassvideodownloader/
RUN pip install --no-cache-dir --no-compile --prefix=/install --no-deps .

FROM python:3.15-alpine
COPY --from=ffmpeg-builder /build/ffmpeg /usr/local/bin/ffmpeg
COPY --from=packages /install/ /usr/local/
ENV PYTHONDONTWRITEBYTECODE=1
RUN adduser -D -u 1000 appuser && mkdir /data && chown appuser:appuser /data
USER appuser
WORKDIR /data
EXPOSE 5050
CMD ["python", "-m", "xduclassvideodownloader.web", "--host", "0.0.0.0", "--port", "5050", "--strict-port", "--no-browser"]
