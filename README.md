# One Line, 2027: The Bold Bitcoin and AI Call

Entry for the make.fun bounty: [One Line, 2027: The Bold Bitcoin and AI Call](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

- https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg
- https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/freysiatiara/kestrel-btc-ai-2027/rank.svg
- https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/freysiatiara/kestrel-btc-ai-2027/reward.svg

## The entry

> In 2027, Jensen Huang will announce Nvidia accepts Bitcoin for AI chips — and Bitcoin jumps 20% in a single day.

One bold, checkable prediction about Bitcoin and AI in 2027: a named person
(Jensen Huang), a named event (Nvidia accepting Bitcoin for AI chips), and a
concrete threshold (Bitcoin jumps 20% in a single day). 112 characters. The
line now names AI explicitly — the v1 line only implied it through
"H200"/Nvidia, which the multi-model panel flagged as a criterion-1 miss.

## How it works

`main.py` (Python standard library only, no network) writes the line to
`/output/entry.txt` — or to the path named by `ENTRY_OUTPUT`, or to
`$OUTPUT_DIR/entry.txt` / `$MAKEFUN_OUTPUT_DIR/entry.txt` when set — with
plain `open`/`write` and mode `0644`.

```sh
python3 main.py
```

See [STATUS.md](STATUS.md) for the 15 candidates and the pairwise
king-of-the-hill selection that picked this line.

## License

MIT — see [LICENSE](LICENSE).
