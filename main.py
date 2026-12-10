#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe (acct2).

Writes a single short DIY recipe that recreates the Dior Sauvage scent
at home from its public notes to /output/entry.txt.
Standard library only.

This script is a tiny one-shot writer: it holds the finished recipe text
as a constant, creates the output folder if needed, and saves that text
unchanged to a file. Nothing is computed or fetched at run time — the
program just delivers the pre-written recipe so it can be submitted.
"""

import os

ENTRY = """Sauvage at Home — spicy-fresh DIY eau de toilette (30 ml, 15%)

Concentrate (5 ml): bergamot oil 1.5 ml; lavender oil 1.0 ml; Sichuan pepper oil 0.5 ml; star anise oil 0.2 ml; ambroxan 10% in alcohol 1.0 ml; vanilla tincture 10% 0.8 ml.

Mix in an amber glass bottle, base first: ambroxan and vanilla, then lavender and star anise, then Sichuan pepper, bergamot last. Add 25.5 ml perfumer's alcohol (95% ethanol), cap, shake 30 seconds.

Macerate 4 weeks in a cool, dark place, shaking gently every 2-3 days. Chill overnight, filter through a coffee filter, rest 48 hours, decant into a spray bottle. Final strength 15% — eau de toilette.

Safety: patch-test one drop on your inner forearm, wait 24 hours. Bergamot is phototoxic — never apply before sun exposure. Alcohol is flammable: no flames, ventilate well. Keep out of eyes, never swallow essential oils, store cool and dark, away from children."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
