# image
FROM python:3.11-slim

# directory
WORKDIR /app

# dependency tools
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# dependency packages
COPY pyproject.toml .

RUN pip install --upgrade pip setuptools wheel && \
    pip install faster-whisper typer fastapi uvicorn python-multipart

# command
CMD ["/bin/bash"]
