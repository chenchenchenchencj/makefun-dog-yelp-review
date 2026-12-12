"""make.fun entry: a dog's one-line Yelp review of its owner.

The review is deliberately small: a one-star rating, one question the
owner asks in front of both dogs, and the daily abandonment that
follows. This program writes that exact line to /output/entry.txt,
with no trailing newline. It uses only the standard library, makes no
network calls, and always produces the same bytes. ENTRY_OUTPUT is a
testing hook that redirects the output to a local file. The dog has
reviewed the arrangement and remains unimpressed.
"""

from pathlib import Path

REVIEW = (
    "1/5 stars. Asked 'Who's a good boy?' in front of both of us, "
    "then left for work."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"
CHARACTER_GATE = 199


def pick_destination() -> Path:
    """Return where the review goes: override first, else default."""
    import os

    chosen = os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET)
    return Path(chosen)


def render_review() -> str:
    """Return the dog's review exactly as entered, one line."""
    return REVIEW


def check_gate(line: str) -> None:
    """Stop unless the line is a single ASCII line inside the gate."""
    if not line.isascii() or "\n" in line:
        raise SystemExit("entry must be a single ASCII line")
    if not 1 <= len(line) <= CHARACTER_GATE:
        raise SystemExit("entry is outside the character gate")


def publish_review() -> Path:
    """Write the review to disk and return the path written."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_review().encode("utf-8"))
    return destination


def confirm_review(destination: Path) -> None:
    """Read the file back and stop unless it holds exactly the review."""
    stored = destination.read_bytes()
    wanted = render_review().encode("utf-8")
    if stored != wanted:
        raise SystemExit("entry file does not match the expected review")


def main() -> None:
    check_gate(render_review())
    target = publish_review()
    confirm_review(target)


if __name__ == "__main__":
    main()
