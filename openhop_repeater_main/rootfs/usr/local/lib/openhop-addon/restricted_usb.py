"""Bind the runtime USB modem to the Supervisor-selected device."""
import json
import os
import stat
import sys
from pathlib import Path

import yaml

from config_bootstrap import _atomic_write


def configure(options_path, config_path):
    options = json.loads(Path(options_path).read_text())
    device = options.get("serial_device")
    if not isinstance(device, str) or not device.startswith("/dev/"):
        raise ValueError("Select a serial device in the add-on options")
    if not stat.S_ISCHR(os.stat(device).st_mode):
        raise ValueError("Selected device is not a character device")
    path = Path(config_path)
    config = yaml.safe_load(path.read_text())
    if config.get("radios"):
        raise ValueError("Restricted prototype supports one USB modem only")
    config["radio_type"] = "modem_usb"
    config.pop("pymc_usb", None)
    config.setdefault("modem_usb", {})["port"] = device
    _atomic_write(path, yaml.safe_dump(config, sort_keys=False))


if __name__ == "__main__":
    try:
        configure(*sys.argv[1:])
    except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
        sys.exit(f"Restricted USB configuration failed: {exc}")
