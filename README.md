# Typing Dots, Then Nothing: The One-Liner Contest — make.fun entry

[![make.fun · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/yangguang155/makefun-typing-dots/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/yangguang155/makefun-typing-dots/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

One-line entry for the make.fun bounty
"Typing Dots, Then Nothing: The One-Liner Contest"
(https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3):
the funniest thought while watching someone type, then stop — one line,
at most 140 characters, with a believable personal detail.

The long typing was a deleted airport pickup:

> At 11:40pm I texted 'landed, Gate B.' Dad typed 7 minutes, then sent 'ok.' The other 6:58 deleted the pickup offer; I took the $38 bus.

(135 characters.)

## Run

```sh
python3 main.py
```

Writes the entry, exactly one line with no trailing newline, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Judge order

(1) typing-dots twist > (2) personal detail > (3) clean first-read
landing. Concrete time/person/object, last-beat turn.

## Gate summary

Quality gate v2.3: a first set of 8 drafts plus 3 decoys (generic
anxiety, lyrical AI filler, strong polished benchmark) was blind-judged
anonymized by an independent judge; the strong decoy won, so the whole
set was scrapped and rewritten. The second set of 8 beat all decoys,
with the dad/airport-pickup draft first. Five mutations were then
blind-judged against the original and the strongest decoy; the variant
adding "11:40pm / Gate B" won. See `SESSION.md` for the full record.


Editor revision at submission time (2026-12-27): entrypoint rewritten
in a plainer style; the entry line is byte-identical to the blind-judged
final above.

## License

MIT — see `LICENSE`.
