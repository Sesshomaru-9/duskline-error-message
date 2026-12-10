#!/usr/bin/env python3
"""Duskline Error Message — make.fun bounty
u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

Writes a single funny error message for an everyday human problem
(one sentence, 15 words) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from the kit's competition.yaml): /output/entry.txt must be UTF-8
text of 1 to 180 characters, not only whitespace.

Deterministic, Python 3.13 standard library only, no network. Never writes
into the repo directory: if the resolved output dir is the repo dir or
inside it, refuse and exit 0. Never raises: any failure exits 0 without
writing anything.
"""

import os
import sys
import tempfile

ENTRY = (
    "ERR_WIFI_404: Router restarted, password forgotten, the internet is "
    "fine but your memory is not responding."
)
# Joke idea: the router restarts, the Wi-Fi password is gone, and the
# deadpan diagnosis is that the network is healthy — the failing component
# is the human's memory. "Not responding" is the exact phrase a real
# system prints about a dead process, here applied to the user. One
# sentence, 15 words, the punchline lands last, good-natured throughout.

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def _is_in_repo(path):
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(REPO_DIR)
    return resolved == repo or resolved.startswith(repo + os.sep)


def main():
    try:
        if not (1 <= len(ENTRY) <= 180):
            return 0
        if not ENTRY.strip():
            return 0
        if "\n" in ENTRY or "\r" in ENTRY:
            return 0
        # One sentence, at most 25 words, per the bounty spec.
        if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
            return 0
        if len(ENTRY.split()) > 25:
            return 0
        ENTRY.encode("utf-8")

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
        if not out_dir:
            out_dir = tempfile.mkdtemp(prefix="duskline-error-message-")
        if _is_in_repo(out_dir):
            return 0

        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _is_in_repo(target):
            return 0
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        with open(target, "r", encoding="utf-8") as f:
            back = f.read()
        if back != ENTRY:
            try:
                os.remove(target)
            except Exception:
                pass
            return 0
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
