#!/usr/bin/env python3

import os
import sys
import shutil
import subprocess
import pwd


def get_user_home():
    if os.geteuid() == 0 and "SUDO_USER" in os.environ:
        home = pwd.getpwnam(os.environ["SUDO_USER"]).pw_dir
        print(f"Debug: Running as sudo, user home = {home}")
        return home
    home = os.path.expanduser("~")
    print(f"Debug: Running as normal user, home = {home}")
    return home


# CONFIG_DIR danach definieren
CONFIG_DIR = os.path.join(get_user_home(), ".config/wlp")


BIN_DIR = "/usr/local/bin"
DATA_DIR = "/usr/share/wlp"


def install():
    print("📦 Installing Wlp...")

    shutil.copy2("wlp", os.path.join(BIN_DIR, "wlp"))
    os.chmod(os.path.join(BIN_DIR, "wlp"), 0o755)
    print(f"   → {BIN_DIR}/wlp")

    os.makedirs(DATA_DIR, exist_ok=True)
    shutil.copy2("wlp.css", os.path.join(DATA_DIR, "wlp.css"))
    print(f"  → {DATA_DIR}/wlp.css")

    if not os.path.exists(CONFIG_DIR):
        os.makedirs(CONFIG_DIR)
        shutil.copy2("wlp.css", os.path.join(CONFIG_DIR, "style.css"))
        print(f"  → {CONFIG_DIR}/style.css (copied)")
    else:
        print(f"  → {CONFIG_DIR}/style.css already exists, skipping")


def uninstall():
    print("🗑️ Uninstalling Wlp...")
    bin_path = os.path.join(BIN_DIR, "wlp")
    if os.path.exists(bin_path):
        os.remove(bin_path)
        print(f"  → {bin_path}")

    if os.path.exists(DATA_DIR):
        shutil.rmtree(DATA_DIR)
        print(f"  → {DATA_DIR}")

    if os.path.exists(CONFIG_DIR):
        answer = input(f"  Remove {CONFIG_DIR}? (y/N): ")
        if answer.lower() == "y":
            shutil.rmtree(CONFIG_DIR)
            print(f"  → {CONFIG_DIR}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "uninstall":
        uninstall()
    else:
        install()
