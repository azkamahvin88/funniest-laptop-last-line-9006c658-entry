# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-7c3aed)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![prize](https://img.shields.io/badge/prize-%242-16a34a)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![entry](https://img.shields.io/badge/entry-free-2563eb)](https://make.fun/c/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

A program that writes one line (1–120 characters, English): the last
words of a laptop dying at 1% battery, screen flickering, fan screaming.

> Death by blanket: you blocked my vents, then blamed the battery.

## Run

```sh
python3 main.py
cat entry.txt        # local fallback
cat /output/entry.txt  # where the harness reads it
```

`main.py` validates the line (single line, 1–120 chars, non-blank)
before writing it.

## Why this line

See [STUDY.md](STUDY.md): 32 candidates scored against the judge's
criteria, avoiding the crowded clichés (browser history, dozens of
tabs, charger romance, unsaved documents). The winner opens with a
coroner-report hook, names a specific lived sin — vents suffocated
by a blanket on the bed — and lands its punchline on the battery
that took the blame.

## License

MIT — see [LICENSE](LICENSE).
