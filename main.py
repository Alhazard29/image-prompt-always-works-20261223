#!/usr/bin/env python3
"""Write the two-line image-prompt entry to /output/entry.txt.

Line 1 is a reusable prompt: swap [subject] for a person, animal or
object and the doorway, the warm/cool light split and the camera stay
put. Line 2 names the one concrete detail the prompt forces.
"""

import os
import tempfile
from pathlib import Path

# The single forced detail, named on line 2 and planted on line 1.
DETAIL = "a peeling paint curl"

PROMPT_PARTS = (
    "[subject] in an open doorway",   # slot any subject can fill
    "warm lamplight behind",          # interior light source
    "cool dusk ahead",                # exterior light, opposite colour
    "one peeling paint curl on the frame",  # the forced detail
    "35mm photo",                     # camera, instead of quality words
)

GENERIC_WORDS = ("beautiful", "stunning", "realistic", "highly detailed",
                 "8k", "masterpiece")


def build_entry() -> str:
    prompt = ", ".join(PROMPT_PARTS)
    entry = f"{prompt}\n{DETAIL}"
    # Self-checks against the brief before anything is written.
    assert len(entry.splitlines()) == 2, "entry must be exactly two lines"
    assert len(prompt) <= 140, "prompt line over 140 characters"
    assert len(entry) <= 140, "whole entry over the 140-character gate"
    assert "peeling paint curl" in prompt, "detail not forced by prompt"
    lowered = entry.lower()
    assert not any(word in lowered for word in GENERIC_WORDS)
    return entry


def main() -> None:
    entry = build_entry()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(entry)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, output_dir / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
