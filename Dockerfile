FROM ghcr.io/ggml-org/llama.cpp:server-cuda

USER root
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    age \
    build-essential \
    ca-certificates \
    curl \
    git \
    jq \
    nginx \
    openssh-client \
    python3 \
    python3-pip \
    python3-venv \
    rclone \
    sqlite3 \
    sudo \
    zstd \
    && rm -rf /var/lib/apt/lists/*

# Create unprivileged UID 1000 operator (`agent`) with scoped package-install sudo only
RUN if id -u 1000 >/dev/null 2>&1; then \
        existing_user="$(id -nu 1000)" && \
        if [ "${existing_user}" != "agent" ]; then \
            usermod -l agent -d "/opt/agent-home" -m "${existing_user}" && \
            (groupmod -n agent "${existing_user}" || true); \
        fi; \
    else \
        useradd -m -d "/opt/agent-home" -u 1000 -s /bin/bash agent; \
    fi \
    && echo "agent ALL=(root) NOPASSWD: /usr/bin/apt-get" > /etc/sudoers.d/agent-apt \
    && chmod 0440 /etc/sudoers.d/agent-apt \
    && mkdir -p /workspace /run/pod-tls /opt/agent-home/.local/bin \
    && chown -R agent:agent /workspace /run/pod-tls /opt/agent-home

USER agent
WORKDIR /workspace

ENV HOME=/opt/agent-home
ENV VIRTUAL_ENV=/opt/agent-home/.pod-venv
RUN python3 -m venv "${VIRTUAL_ENV}" \
    && "${VIRTUAL_ENV}/bin/pip" install --no-cache-dir --upgrade pip uv \
    && "${VIRTUAL_ENV}/bin/uv" pip install --no-cache \
       "open-webui==0.14.3" \
       "open-terminal==0.19.4" \
       "mcpo==0.0.23" \
       "ddgs==9.14.4" \
       "mcp-server-fetch" \
       "huggingface_hub" \
       "gguf==0.19.0" \
       "openpyxl" \
       "psutil==7.2.2" \
       "cryptography" \
       "httpx" \
       "asn1tools==0.169.0" \
       "z3-solver==5.5.0" \
       "networkx" \
       "xmlschema==4.3.2" \
       "lxml==6.2.1"

ENV PATH="${VIRTUAL_ENV}/bin:/opt/agent-home/.local/bin:${PATH}"
COPY --chown=agent:agent . /opt/unchained-agent-harness

EXPOSE 8443
CMD ["python3", "/opt/unchained-agent-harness/pod_runtime/bootstrap_glassbox_pod.py"]
