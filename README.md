# Duskline Gold or Bitcoin

Entry for make.fun bounty **Gold or Bitcoin: One Line, One Year Out**
(`u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223`).

One line of plain text answering: a year from today, will gold or Bitcoin
be the better store of value, and why?

## The entry

> Bitcoin: new supply grows 0.8% a year versus 1.7% for mined gold, so as real yields fall the scarcer asset wins, if risk appetite holds.

136 characters (gate: 1–140), one line, ASCII.

## The case

- **Pick: Bitcoin.** Post-halving issuance runs about 0.8% a year, against
  roughly 1.7% a year of new mined gold added to the above-ground stock.
- **Mechanism:** with real yields falling, the scarcer asset has the
  stronger claim on store-of-value demand over a year.
- **The risk, faced head-on:** Bitcoin is still a risk asset — the call
  only holds if risk appetite holds.

## How it runs

Python 3.13, standard library only, deterministic, no network. `main.py`
writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` and nothing else; if
that directory cannot be written it falls back to a temporary directory
and never crashes, and it never writes into the repository directory.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Competition facts

- Prize: $2, winner takes all (1st place only)
- Deadline: 6 Dec 2026 23:15 WIB; results: 29 Dec 2026 03:15 WIB
- Entry fee: none
- Judge: house judge, pairwise comparisons on the published brief
- Anchor: `makefun anchor 7328f9b67be0eed3afef4e16d600f78921e568a5 round 34564608`

## License

MIT — see `LICENSE`.
