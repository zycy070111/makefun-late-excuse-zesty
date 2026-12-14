"""The Funniest One-Line Late Excuse — make.fun entry.

Writes one single-sentence late excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt), capped at 140 characters.
"""
import os

MAX_CHARS = 140

# The excuse: blame the satnav, but make the detour personal — the
# traffic was inside the driver's own life choices all along.
LINE = (
    "Sorry I'm late — my GPS rerouted me through my own bad "
    "decisions, and traffic there was terrible."
)


def validate(text):
    assert text == text.strip(), "excuse must not have padding"
    assert "\n" not in text and "\t" not in text, "excuse must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "excuse must be 1-140 chars"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    assert "bad decisions" in text, "excuse must keep its detour"
    assert "traffic there was terrible" in text, "excuse must keep its punchline"
    return text


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the excuse"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
