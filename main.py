#!/usr/bin/env python3
"""MOONPOOL: a four-line game pitch for The Hundred-Play Pitch Jam.

Pure standard library. Writes the pitch (four lines, under 120 words
and under 800 characters) to /output/entry.txt when /output exists,
otherwise ./entry.txt, and prints it.

The brief weighs, in order: all four lines present for one original
game; replayability (what changes between runs, what pulls you back);
originality (a concrete twist, not a generic genre label); clarity
(hook is one sentence, first 30 seconds vivid); buildability (a small
loop a small team could build).

The pitch is built to that order on purpose. It names the game in its
first word (MOONPOOL) and its hook in the same breath (stealing the
moon's reflection from a tide pool). The replay reason is concrete,
not promised: every night the tide deals a new pool -- different
depth, different crabs, a different moon -- and the jar you fill
tonight is the bait that lures tomorrow's rarest catch, so no two
nights ever play the same. The twist
is original: a thief who steals reflections, hunted by the sea itself.
The first 30 seconds are vivid on a first read: wade in, scoop
moonlight, slip past the crabs. And the scope is one pool, one jar,
one night -- small enough to build.
"""

PITCH = (
    "MOONPOOL\n"
    "Steal the moon's reflection from a tide pool before dawn, "
    "and try not to wake the sea.\n"
    "In the first 30 seconds you wade into the glowing shallows, "
    "scoop moonlight into your jar, and slip past the crabs that "
    "stir whenever the light dims.\n"
    "Every night the tide deals a new pool -- different depth, "
    "different crabs, a different moon -- and the jar you fill "
    "tonight is the bait that lures tomorrow's rarest catch, so no "
    "two nights ever play the same."
)

# The gate refuses any entry.txt outside 1-800 characters, so fail loudly
# here rather than shipping a pitch the judge never sees.
assert 1 <= len(PITCH) <= 800, f"pitch is {len(PITCH)} chars, must be 1-800"
assert len(PITCH.split()) <= 120, f"pitch is {len(PITCH.split())} words, must be <=120"
assert len(PITCH.strip().splitlines()) == 4, "pitch must be exactly 4 lines"
assert PITCH == PITCH.strip(), "pitch must not start or end with whitespace"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"Wrote {len(PITCH)} characters, {len(PITCH.split())} words to {path}")


if __name__ == "__main__":
    main()
