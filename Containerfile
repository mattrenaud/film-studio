FROM node:22-trixie-slim AS base
ENV DEBIAN_FRONTEND=noninteractive PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 PATH=/opt/venv/bin:$PATH
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates git git-lfs ripgrep make python3 python3-venv sqlite3 \
    blender ffmpeg fonts-dejavu-core libsndfile1 espeak-ng libgl1 libgomp1 \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /studio
COPY requirements.txt .
RUN python3 -m venv /opt/venv && pip install --no-cache-dir -r requirements.txt && pip check
ARG OPENCODE_VERSION=1.2.10
RUN npm install -g opencode-ai@${OPENCODE_VERSION} && npm cache clean --force
RUN chown node:node /studio
COPY --chown=node:node . .
USER node
RUN opencode --version && python -m unittest discover -s tests && python -c "import studio.server"
CMD ["python","-m","studio","plan","productions/tudor-dynasty/S01E01/episode.json"]

FROM base AS voice
RUN pip install --no-cache-dir --target /home/node/voice --extra-index-url https://download.pytorch.org/whl/cpu "kokoro>=0.9,<1"
ENV PYTHONPATH=/home/node/voice
RUN python -c "import kokoro"

FROM base AS studio
