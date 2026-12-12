"""Entry writer for the make.fun bounty 'Funniest One-Line Excuse Your Wi-Fi Gave'.

Final-round challenger (12 Dec 2026): the round-2 Morse line landed
1340/4810, worse than the round-1 cat line at 514/3213, so this build
returns to a concrete household scene with a sharp spoken twist. It
replaced the standing line only after beating both earlier lines in a
dev pairwise set of twelve fresh candidates and again in a held-out
re-grade of the top three under reversed judge criteria (see the gate
record kept with the build).

The scene is deliberately domestic rather than technical: another
household machine steals the router's power for itself, then tidies
around the body. The excuse is stated outright in the first clause,
the culprit is concrete and visual, and the last three words reframe
the whole drop as a crime scene, which is the part that survives
being said out loud.
"""

import os
from pathlib import Path

ENTRY = (
    "Your robot vacuum unplugged me to charge itself, "
    "then cleaned around my body like a crime scene."
)

MAX_ENTRY_CHARS = 200


def check_gate(text):
    """Mirror the bounty gate: one line, 1-200 chars, not only whitespace."""
    assert text.strip(), "entry is only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, (
        f"entry is {len(text)} chars, outside 1-200"
    )
    assert text.isascii(), "entry must be plain ASCII"
    assert text.endswith("."), "entry must end with a sentence-ending period"
    # Guard the load-bearing beats so a careless edit cannot flatten
    # the joke: the domestic culprit, the stolen charge, and the
    # crime-scene landing in the final clause.
    assert "robot vacuum" in text, "entry must keep the household culprit"
    assert "unplugged me to charge itself" in text, (
        "entry must keep the stolen-charge excuse"
    )
    assert text.endswith("like a crime scene."), (
        "entry must land on the crime-scene twist"
    )


def main():
    check_gate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY + "\n"
    output_path.write_text(payload, encoding="utf-8", newline="\n")
    written = output_path.read_bytes().decode("utf-8")
    assert written == payload, "written output does not match ENTRY"
    check_gate(written.rstrip("\n"))


if __name__ == "__main__":
    main()
