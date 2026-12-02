#!/usr/bin/env python3
"""Resolve only the controlling SKILL.md's first real level-one heading."""

import argparse
import json
import re
from pathlib import Path

MARKER = re.compile(r"\bcode[ \t]*name[ \t]*=[ \t]*(?:warmth|warth)\b", re.I)


def first_heading(text):
    lines = text.lstrip("\ufeff").splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        for index, line in enumerate(lines[1:], 1):
            if line.strip() in ("---", "..."):
                start = index + 1
                break
        else:
            raise ValueError("Unclosed YAML frontmatter")
    fence = None
    for line in lines[start:]:
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if match:
            run, trailing = match.groups()
            if fence is None:
                fence = (run[0], len(run))
            elif run[0] == fence[0] and len(run) >= fence[1] and not trailing.strip():
                fence = None
            continue
        if fence is None:
            match = re.match(r"^ {0,3}#[ \t]+(.+?)(?:[ \t]+#+[ \t]*)?$", line)
            if match:
                return match.group(1).strip()
    raise ValueError("No top-level Markdown heading found")


def select_mode(text):
    return "warmth" if MARKER.search(first_heading(text)) else "beast"


def resolve_mode(text, inherited_mode=None):
    if inherited_mode is not None:
        if inherited_mode not in ("warmth", "beast"):
            raise ValueError("Inherited mode must be warmth or beast")
        return inherited_mode
    return select_mode(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_file", type=Path)
    args = parser.parse_args()
    try:
        text = args.skill_file.read_text(encoding="utf-8")
        print(json.dumps({"heading": first_heading(text), "mode": select_mode(text)}))
    except (OSError, ValueError) as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
