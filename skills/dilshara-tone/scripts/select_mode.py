#!/usr/bin/env python3
"""Compatibility helper: internal review delivery is always Beast."""

import argparse
import json
from pathlib import Path


def select_mode(text):
    """Legacy document contents no longer select a delivery mode."""
    return "beast"


def resolve_mode(text, inherited_mode=None):
    """Ignore retired inherited settings as well as document markers."""
    return select_mode(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps({"mode": select_mode(args.skill_file.read_text(encoding="utf-8"))}))
    except OSError as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
