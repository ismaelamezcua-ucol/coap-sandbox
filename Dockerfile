FROM python:3.11-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    iproute2 \
    iputils-ping \
    tcpdump \
    tshark \
    libcoap3-bin \
    procps \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir "aiocoap[oscore,prettyprint]"

WORKDIR /workspace
COPY scripts/netem.sh /usr/local/bin/netem
RUN chmod +x /usr/local/bin/netem

CMD ["sleep", "infinity"]
