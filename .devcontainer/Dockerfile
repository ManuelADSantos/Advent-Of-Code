FROM python:3-slim

# Install git (+ vim, the core.editor in the host ~/.gitconfig; ssh for GitHub via the forwarded agent)
RUN apt-get update \
    && apt-get install -y --no-install-recommends git vim openssh-client \
    && rm -rf /var/lib/apt/lists/*

# System-level (~/.gitconfig is the read-only host mount)
RUN git config --system --add safe.directory '*' \
    && git config --system url."git@github.com:".insteadOf "https://github.com/"

# Copy entrypoint script
COPY entrypoint.sh /entrypoint.d/entrypoint.sh
RUN chmod +x /entrypoint.d/entrypoint.sh

ENTRYPOINT ["/bin/bash", "/entrypoint.d/entrypoint.sh"]
