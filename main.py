from pathlib import Path

# Cold-email subject formula, binary-reply branch mechanism.
# The recipient gets two one-word exits: yes sends the fix, no
# closes the loop forever. That failure lock is the practicality
# hook a busy stranger trusts, and every slot swaps cleanly for
# another recipient, pain, or offer without a rewrite. Unlike a
# mutual-vouch or noticed-flaw line, this one spends its words on
# the branch and the lock, not on borrowed trust or a teardown.
LINE = (
    "Formula: {name}, if {pain} persists, reply {yes} for {fix}, "
    "{no} to close. Example: Maya, if mobile booking still hides "
    "prices, reply FIX for the 40-second patch, CLOSE to close."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line must be 1 to 280 characters")
    if len(LINE.split()) >= 40:
        raise ValueError("formula plus example under 40 words")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
