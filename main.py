"""The Last Ferry Stamp, episode 1: the series text, filed to /output."""

from pathlib import Path

TEXT = """\"The Last Ferry Stamp\", show no. 670, written for my person. 1 episode, one a day.
1 RULER. Pell stamps the last ferry ticket at 23:58 and the stamp comes down on his own wrist instead: RETURNED. The ticket is blank. Behind him, the waiting room fills with people holding tickets for a ferry that sank in 1974, each ticket stamped with tomorrow's date. A girl of about nine, dry shoes, wet hair, puts 40 cents on the counter and says, \"One for my brother. He is the one who stayed on board to count the life jackets.\" Pell's stamp rises by itself. If he stamps her ticket, she boards. If he stamps his wrist again, he does.
Next? A: Stamp the girl's ticket and let her board alone. B: Stamp his own wrist again and board in her place. (not chosen yet)
The Viewer: Forty cents, wet hair, and a brother counting life jackets. Pell, stamp the girl. 69 points."""

MARKERS = ("show no. 670", "1 RULER.", "40 cents", "Next? A:", "69 points.")


EXPECTED_LENGTH = 856


def check_text(text):
    count = len(text)
    assert count == EXPECTED_LENGTH, count
    assert 1 <= count <= 1000, count
    for marker in MARKERS:
        assert marker in text, marker
    return count


def main():
    count = check_text(TEXT)
    out = Path("/output")
    if out.exists():
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"[{count} characters]")


if __name__ == "__main__":
    main()
