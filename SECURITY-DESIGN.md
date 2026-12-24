# Restricted deployment design

## Verified Supervisor behavior

Current Supervisor main: `supervisor/apps/app.py` extracts devices from validated options; `supervisor/docker/app.py` constructs device cgroup rules for selected devices and static manifest devices. Broad UART, USB, GPIO and unprotected full access add additional rules. `supervisor/apps/model.py` distinguishes these permissions. AppArmor defaults to Docker confinement when enabled and no custom profile exists, subject to host support.

## Wrapper audit

Both channels request full_access, host networking and disabled AppArmor. Root startup bootstraps private configuration and creates a runtime symlink. Existing bootstrap generates secrets and writes mode 0600. Existing validator requires broad privileges; update alongside any manifest changes. Host networking is documented as supporting dynamic companion ports. No explicit HA config, NAS, Docker socket or HA API grant in manifests. Mutable upstream image tags remain a supply-chain concern.

## Implementation direction

Prefer a shared restricted manifest if all supported backends can retain compatibility without broad grants. Use a Supervisor device schema option for serial selection, not a hardcoded tty path. Confirm exact schema syntax and supported Supervisor versions. Read selected option at startup and ensure the runtime radio configuration uses the same device; fail closed on mismatch. Do not grant broad UART/USB/GPIO permissions merely to resolve startup errors. If direct SPI/GPIO requires broad access, retain legacy packages and introduce a protected serial/network package rather than silently breaking existing installations. Disable host networking for restricted deployment; publish only required fixed ports, with companion ports disabled by default. Keep private config/data mounts, cold backup, credential generation and lifecycle handling. Evaluate non-root runtime and immutable image digest separately.

## Validation gates

Test schema validation, selected device mapping, missing-device behavior, startup config migration, channel parity, container build, effective AppArmor and cgroup rules, USB reconnect, room server and companion telemetry. Verify no unintended listeners or public access. No production deployment before hardware validation.

## Status

Source inspection only; no runtime security claims. Exact schema compatibility, upstream radio configuration, dependency scan and implementation tests outstanding.

CI is configured for native AMD64 and ARM64 builds on the experimental branch. Hardware validation remains required.
