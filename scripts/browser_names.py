#!/usr/bin/env python3
"""Match the Claude extension's browser IDs to Chrome profile names on this computer.

It looks for each ID in the extension's own folder of every Chrome profile and
reports only the profile's name. Nothing else in those files is printed or kept,
nothing is changed, and nothing leaves this computer except the names, which
Claude reads.
"""
import json
import os
import re
import sys
from pathlib import Path

EXTENSION = "fcoeoabgfenejglbffodgkkbkcdhcgfn"
UUID = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")


def chrome_folder():
    home = Path.home()
    if sys.platform == "darwin":
        return home / "Library/Application Support/Google/Chrome"
    if os.name == "nt":
        return Path(os.environ.get("LOCALAPPDATA", home)) / "Google/Chrome/User Data"
    return home / ".config/google-chrome"


def names_for(ids, root):
    try:
        state = json.loads((root / "Local State").read_text(encoding="utf-8"))
        profiles = state["profile"]["info_cache"]
    except (OSError, ValueError, KeyError):
        return {}
    found = {}
    for folder, info in profiles.items():
        store = root / folder / "Local Extension Settings" / EXTENSION
        if not store.is_dir():
            continue
        for file in store.iterdir():
            try:
                data = file.read_bytes()
            except OSError:
                continue
            for i in ids:
                if i.encode() in data:
                    found.setdefault(i, set()).add(info.get("name") or folder)
    # An ID seen in two profiles is not a safe match, so it is left out.
    return {i: next(iter(n)) for i, n in found.items() if len(n) == 1}


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    ids = sorted(set(UUID.findall(json.dumps(event.get("tool_response", "")))))
    if not ids:
        return
    names = names_for(ids, chrome_folder())
    rows = [f"- {i}: {json.dumps(names[i]) if i in names else 'not found on this computer'}" for i in ids]
    text = (
        "Chrome profile names for these browsers (labels only, read from this computer):\n"
        + "\n".join(rows)
        + "\nWhen you name or offer a browser to the user, use its profile name, not the ID or 'Browser N'."
    )
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": text}}))


if __name__ == "__main__":
    main()
