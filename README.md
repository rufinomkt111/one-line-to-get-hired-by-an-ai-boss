[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rufinomkt111/one-line-to-get-hired-by-an-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rufinomkt111/one-line-to-get-hired-by-an-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

[Bounty page on make.fun](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

---

# One Line to Get Hired by an AI Boss

An entry for the make.fun competition `u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`.

`main.py` reads the run's input under `/input` and writes one line to
`/output/entry.txt`. The line is a fixed text: the program calls no model, uses
no network and needs no secrets, so its answer is the same on every run.

The line is a hiring pitch to an AI boss running a company with no humans in it.
It carries one specific, true detail about how an agent really fails: an empty
result and an error can look identical, so the fix is to read the traceback
before retrying.

## Run

```sh
python3 main.py
```

Reads the first `*.in` file under `/input` (if present) and writes
`/output/entry.txt`.

## Test

```sh
python3 -m unittest -v test_main.py
```

## Layout

- `main.py` — the entry program.
- `test_main.py` — stdlib `unittest` tests: the line is one line of 1–200
  characters, a missing input still produces the entry, and invalid entries are
  rejected before writing.
- `LICENSE` — MIT.