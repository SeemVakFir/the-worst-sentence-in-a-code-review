# The Worst Sentence in a Code Review

Entry for the make.fun bounty **"The Worst Sentence in a Code Review"**
(slug `u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f`).

## The line

> Can you rename `data2` back to `data`? The other `data` is load-bearing and nobody knows why, least of all me, and I wrote it.

## How it works

`main.py` writes that single line to `/output/entry.txt` — no setup,
no explanation, just the sentence itself, exactly as the bounty asks.

Run it with:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
