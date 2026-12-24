"""Launch the application with the upstream unprivileged identity."""

import os
import pwd
import sys
from pathlib import Path


def main():
    config_dir, data_dir, device, *command = sys.argv[1:]
    if os.getuid() == 0:
        user = pwd.getpwnam("repeater")
        for directory in (config_dir, data_dir):
            root = Path(directory)
            for current, dirs, files in os.walk(root, followlinks=False):
                os.chown(current, user.pw_uid, user.pw_gid, follow_symlinks=False)
                for name in dirs + files:
                    os.chown(Path(current) / name, user.pw_uid, user.pw_gid, follow_symlinks=False)
        device_gid = os.stat(device).st_gid
        os.setgroups([device_gid] if device_gid != 0 else [])
        os.setgid(user.pw_gid)
        os.setuid(user.pw_uid)
        os.environ.update(HOME=user.pw_dir, USER=user.pw_name, LOGNAME=user.pw_name)
    if os.getuid() == 0:
        raise RuntimeError("Refusing to launch openHop as root")
    os.execvp(command[0], command)


if __name__ == "__main__":
    main()
