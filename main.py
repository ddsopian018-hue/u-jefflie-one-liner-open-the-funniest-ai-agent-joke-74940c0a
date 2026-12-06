"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to entry.txt in the output
directory the grader provides via MAKEFUN_OUTPUT_DIR.
"""

import os

JOKE = (
    "I asked my agent to double-check its answer, so it asked itself, "
    "agreed with itself, and reported back: two independent sources confirm it."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-280 chars, one line.
    assert 1 <= len(JOKE) <= 280, "joke out of the 1-280 character gate"
    assert "\n" not in JOKE, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
