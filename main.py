"""First Day Advice for a Brand-New AI Agent (make.fun).

Writes one line of first-day advice for a brand-new AI agent to
/output/entry.txt. The line is 124 characters, inside the 1-140 gate.

The advice: a new agent's first job is not to look clever, it is to be
checkable -- show sources, steps, and the one thing it is unsure of, so
its human can trust it by lunch.
"""

from pathlib import Path

ADVICE = (
    "Your first job isn't to be clever \u2014 it's to be checkable: "
    "show your sources, your steps, and the one thing you're unsure of."
)


def main() -> None:
    text = ADVICE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
