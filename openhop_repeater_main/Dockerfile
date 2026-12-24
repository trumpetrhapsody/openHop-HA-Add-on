ARG BUILD_VERSION=0.1.0
ARG BUILD_ARCH=amd64

FROM openhop/openhop-repeater:main@sha256:a139e47b2ca8d5cb01ce799c1de075785e325776a309aa25846b2e24a7030665

ARG BUILD_VERSION
ARG BUILD_ARCH

USER root

# Apply available Debian security fixes to the pinned upstream base.
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

COPY --chmod=755 run.sh /run.sh
COPY rootfs /

# Bootstrap new installations from the template shipped by the exact upstream
# channel image instead of a potentially stale wrapper-repository copy.
RUN mkdir -p /usr/share/openhop-repeater \
  && cp /opt/openhop_repeater/config.yaml.example \
    /usr/share/openhop-repeater/config.yaml.example

LABEL \
  io.hass.version="${BUILD_VERSION}" \
  io.hass.type="app" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.title="Home Assistant Add-on: openHop Repeater Main" \
  org.opencontainers.image.description="Home Assistant wrapper for openHop Repeater main channel" \
  org.opencontainers.image.source="https://github.com/openhop-dev/openhop_repeater"

STOPSIGNAL SIGTERM
ENTRYPOINT ["/run.sh"]
