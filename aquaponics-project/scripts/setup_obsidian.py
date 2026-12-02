"""Copy the shared Obsidian settings into the vault.

Obsidian rewrites `knowledge-vault/.obsidian/` whenever it is open, so that folder is
not tracked by git (a tracked copy made `git pull` fail). The shared starting
settings, such as the graph colours and the `-tag:#truth` filter, live in
`obsidian-defaults/`. This script copies each one in when it is missing.

Usage:
    python scripts/setup_obsidian.py           copy only files the vault doesn't have yet
    python scripts/setup_obsidian.py --force   overwrite with the shared defaults
                                               (close Obsidian first)
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULTS_DIR = PROJECT_ROOT / "obsidian-defaults"
VAULT_SETTINGS_DIR = PROJECT_ROOT / "knowledge-vault" / ".obsidian"


def setup(force: bool = False, target: Path = VAULT_SETTINGS_DIR) -> list[str]:
    target.mkdir(parents=True, exist_ok=True)
    copied = []
    for src in sorted(DEFAULTS_DIR.glob("*.json")):
        dest = target / src.name
        if force or not dest.exists():
            shutil.copyfile(src, dest)
            copied.append(src.name)
    return copied


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="overwrite existing settings with the defaults")
    args = parser.parse_args()
    copied = setup(force=args.force)
    print("Copied: " + ", ".join(copied) if copied else "Nothing to copy; the vault already has every settings file.")


if __name__ == "__main__":
    main()
