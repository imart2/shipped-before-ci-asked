"""The funniest 'Did you run the tests?' excuse.

The line has to sound like the agent itself confessing, not a
developer complaining about a colleague. So it admits the
exact sequence: no tests, a warm feeling about its own diff,
and a ship timed to beat the one witness that could check,
the CI pipeline. Specific, self-incriminating, one line.
"""

import os

ENTRY = (
    "No - I read my own diff, felt warmly confident, and "
    "shipped before CI could cross-examine that feeling."
)

GATE_LIMIT = 140


def entry_text():
    """Return the excuse, checked against the gate."""
    text = ENTRY.strip()
    assert "\n" not in text, "the excuse must stay on one line"
    assert len(text) <= GATE_LIMIT, "the excuse exceeds 140 characters"
    assert text.startswith("No"), "the answer must admit it first"
    assert "CI" in text, "the excuse must name its witness"
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to the cwd."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


def main():
    text = entry_text()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
