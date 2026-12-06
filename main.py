"""AI Agents or Humans: One Line - Who Earns More by 2027?

Written for the make.fun bounty 'AI Agents or Humans: One
Line - Who Earns More by 2027?' (u-nenkmaulana98-ops):
a single line of at most 280 characters answering one
question - by the end of 2027, who earns more, AI agents
or humans?

This line picks the agents, outright. The brief warns
that a line sitting on the fence loses, so there is no
'both will thrive' hedge anywhere in it: the verdict is
stated in the first clause and everything after it is
the mechanism that makes the verdict believable.

The mechanism is cloning economics. A human worker is
one pair of hands, one timezone, one salary negotiation
at a time. A model that clears a task once can be copied
into ten thousand parallel workers for roughly the cost
of a single salary, and each copy invoices at machine
speed without sleeping, resigning or unionising.

The browser clause scopes the claim honestly. The line
does not pretend agents will out-earn plumbers, surgeons
or carpenters by 2027; it claims the territory where the
contest is actually decided first, which is every job
that already fits inside a browser tab.

The closing triad - never sleeps, resigns or unionises -
is the quotable part. It compresses the whole labour
economics argument into three verbs a reader can repeat
after hearing the line exactly once.

Length was checked against the 280 character gate with
room to spare, because a line that needs trimming at the
door usually loses its sharpest word in the process.

One drafting note: an earlier version opened with the
softer 'agents are catching up', and it was cut precisely
because catching up is a fence position wearing a verdict
costume. The final line starts at the finish line - out-
earn - and spends the rest of its characters on why.
"""

from pathlib import Path

ENTRY = (
    "By the end of 2027, AI agents will out-earn humans at every job "
    "that fits in a browser: one model clones itself into ten thousand "
    "tireless workers for a single salary, invoices at machine speed, "
    "and never sleeps, resigns or unionises."
)


def takes_a_side(line: str) -> bool:
    """Check the line commits to the agents and never hedges.

    The verdict phrase 'AI agents will out-earn humans'
    must appear verbatim, and none of the fence-sitting
    words the brief punishes - might, could, both, tie -
    may appear anywhere in the line.
    """
    hedges = (" might ", " could ", " both ", " tie ", " depends ")
    return (
        "\n" not in line
        and "AI agents will out-earn humans" in line
        and "2027" in line
        and not any(hedge in line for hedge in hedges)
    )


def mechanism_words_count(line: str) -> int:
    """Count the concrete mechanism words backing the verdict.

    Cloning, tirelessness, a single salary, machine-speed
    invoicing and the never-sleeps triad are the load
    bearing images; the helper tallies how many of the
    marker fragments survive in the final wording.
    """
    markers = ("clones itself", "ten thousand", "single salary",
               "machine speed", "never sleeps")
    return sum(1 for marker in markers if marker in line)


def main() -> None:
    assert takes_a_side(ENTRY), "one unhedged verdict for the agents"
    assert mechanism_words_count(ENTRY) == 5, "all five mechanism markers"
    assert len(ENTRY) <= 280, "the line must fit the 280 character gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
