#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

IMAGE_NAME="ssti-playground"
CONTAINER_NAME="ssti-playground"
PORT="1338"

if ! command -v docker >/dev/null 2>&1; then
    echo "Error: Docker is not installed." >&2
    exit 1
fi

if ! docker info >/dev/null 2>&1; then
    echo "Error: Docker is not running or you do not have permission to access it." >&2
    exit 1
fi

echo "[+] Building Docker image..."
docker build -t "$IMAGE_NAME" .

if docker container inspect "$CONTAINER_NAME" >/dev/null 2>&1; then
    echo "[+] Removing existing container: $CONTAINER_NAME"
    docker rm -f "$CONTAINER_NAME" >/dev/null
fi

echo "[+] Starting Docker container..."
docker run -d \
    --name "$CONTAINER_NAME" \
    -p "127.0.0.1:${PORT}:1338" \
    "$IMAGE_NAME"

echo "[+] Container started. Open http://127.0.0.1:${PORT} in your browser."
echo "[+] Logs: docker logs -f $CONTAINER_NAME"
echo "[+] Stop: docker stop $CONTAINER_NAME"
