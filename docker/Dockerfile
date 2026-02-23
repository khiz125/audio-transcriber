# image
FROM python:3.11-slim

# directory
WORKDIR /app

# dependency tools
RUN apt-get upgate && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# dependency packages
COPY pyproject.toml .

RUN pip install --upgrade pip setuptools wheel
RUN pip install -r <(echo "faster-whisper\ntyper\nfastapi\nuvicorn\npython-multipart")

# command
CMD ["/bin/bash"]
