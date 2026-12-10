#!/usr/bin/env python3
"""SessionStart-Hook: docs/STATUS.md (Jetzt, Blockiert) als Kontext auf stdout."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WANTED = ("Jetzt", "Als Nächstes", "Blockiert")


def sections(text):
    out, keep = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            keep = line[3:].strip().startswith(WANTED)
        if keep and line.strip():
            out.append(line)
    return out


def main():
    status = ROOT / "docs" / "STATUS.md"
    out = ["## Beer Club (vom Sessionstart-Hook)"]
    out.extend(sections(status.read_text(encoding="utf-8")) if status.exists() else ["docs/STATUS.md fehlt."])
    out.append("Vollständiger Backlog: docs/BACKLOG.md. Session-Ende: /dev-workflow:project-kb end")
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
