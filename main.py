"""Late-to-work excuse one-liner entry for make.fun.

One English line, at most 140 characters, spoken by an employee to
their boss as the excuse for being late. The frozen winning line is
child extortion with paperwork: seven-year-old June runs a toll
booth on the speaker's own street, impounds the bike that would
have got them to work, and sets the ransom at $12 plus a five-star
lemonade review. The wording is final.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

Why the line works: every specific is causal. June's age is what
makes the toll booth absurd rather than a parking dispute; the
impounded bike is the mechanism that actually makes the speaker
late, not decoration; the $12 is a real, petty cost the speaker
pays; and the five-star lemonade review is the second currency
only a seven-year-old toll operator would demand, landing as the
punchline. Remove the review and it is a cute-kid story; remove
the impounded bike and nothing explains the lateness. The
mechanism deliberately avoids the crowded late-excuse clusters --
no traffic, alarm clock, cat on the shoes, spilled coffee, stuck
elevator, dead phone, or weather -- because a child running a
toll booth with impound powers is a scene none of those stock
excuses can produce, delivered deadpan in one read.
"""

import hashlib
import os

ENTRY = (
    "Sorry I'm late: June, age seven, impounded my bike at her "
    "toll booth until I paid $12 and left her lemonade a "
    "five-star review."
)
MAX_ENTRY_CHARS = 140  # bounty gate: one line, 1-140 characters
# SHA-256 of the frozen winning line, checked on every run so an
# accidental edit to ENTRY fails loudly instead of shipping a
# different, unjudged sentence to the bounty harness.
ENTRY_SHA256 = "359a32528a1c5cbbc324eb2ab6dc3fc805cb2d94e8456b8ec7e3a1ea2273ab44"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, and the SHA-256 pin are all checked
    here so any drift from the judged wording stops the run before
    entry.txt is written, rather than silently shipping a variant.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside gate limits")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry no longer matches the frozen winning line")


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder;
    an unset or empty value falls back to /output so a plain
    ``python3 main.py`` still lands entry.txt where the bounty
    gate reads it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    """Validate the frozen line, then write it for the harness.

    Validation runs before any file is touched, so a broken edit
    to ENTRY fails without leaving a stale entry.txt behind for
    the harness to grade by mistake.
    """
    check_entry()
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    # Binary write: exactly the frozen bytes, no trailing newline
    # and no platform newline translation on any system.
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
