ARG BUILD_VERSION=0.1.0
ARG BUILD_ARCH=amd64

FROM openhop/openhop-repeater:dev@sha256:7e3ec8f4a666d6ca518c7abd9294dcb875e7f7d46027d9b3e42b9c602d543962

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
  org.opencontainers.image.title="Home Assistant Add-on: openHop Repeater Dev" \
  org.opencontainers.image.description="Home Assistant wrapper for openHop Repeater dev channel" \
  org.opencontainers.image.source="https://github.com/openhop-dev/openhop_repeater"

STOPSIGNAL SIGTERM
ENTRYPOINT ["/run.sh"]
