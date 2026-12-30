#!/bin/bash
# A copy of the setup script saved on the cloud environment (it runs there by itself for every new machine, from the
# folder that holds the checkout). Kept here in case that environment is lost: paste it into a new one.
# Tools to build the ROM and run it in mGBA on a hidden display
if [ -d pokeemerald-expansion ]; then
  # The build's own tools need no ARM compiler: make them during the downloads
  (cd pokeemerald-expansion && make -j"$(nproc)" tools > /tmp/rom-tools.log 2>&1) &
fi
apt-get update -qq || true
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  build-essential libpng-dev gcc-arm-none-eabi binutils-arm-none-eabi \
  libnewlib-arm-none-eabi squashfs-tools xvfb libegl1
wait
if [ -d pokeemerald-expansion ]; then
  cd pokeemerald-expansion
  # The push hook: without it a push to dev or master is not checked (agents/orchestrator/pre_push.py)
  git config core.hooksPath .githooks || true
  # mGBA and the gba server's Python packages, while the ROM builds
  (bash agents/mcp/setup.sh; uv run --quiet agents/mcp/mcp_server.py < /dev/null) &
  # Setup is cached only under 5 minutes; an unfinished build resumes with make
  timeout 230 make -j"$(nproc)" > /tmp/rom-build.log 2>&1 || echo "ROM not finished: run make"
  wait
fi
exit 0
