# Phase-7, for a tester

> **NOT YET RE-AUDITED.** No independent auditor has read this version. The last one to read the
> whole engine did so on 4 October 2026, and the engine was rebuilt on 22 November. The rebuild fixed
> two faults rated Critical, and nobody independent has checked those fixes. The project's release
> gate is therefore closed: do not base a real trade on anything this engine prints. No backtest has
> been run either, so nothing shows that its signals are any good.

What to test comes from Viktor and is not on this page. The page says what you have, how to install
it on a computer that has none of it, and how to run it.

## What you have

- **The newest version,** which goes on being changed. Write down which one you have, since a finding is about
  that one and not about a later one: `git rev-parse HEAD`, in the folder, prints its name.
- **An engine that reads and reports.** It reads the closed 4-hour candles of one crypto pair from the
  exchange OKX and prints a panel: LONG, SHORT, WAIT or NO-TRADE, the entry, the stop, three targets,
  and the reasons. It is for the spot market, where SHORT means sell and wait.
- **It cannot trade.** It needs no account and no key, and nothing in it can place an order. It reads
  public prices from `eea.okx.com` and connects to nothing else.
- **Its tests, and its record:** what it has decided on ten pairs since October, one line a run, in
  [`decision_log_backups/`](../decision_log_backups/). Until the end of December 2026 it read another
  exchange, MEXC.

To find faults, look on your own first: the last section on this page names the papers that tell what is
known already.

## Installing it

For Windows (Intel or AMD), a Mac, or Linux, with about 1 GB free. Type the commands in PowerShell on
Windows, in Terminal on the others. If a step fails, stop there, and send Viktor the command and what it
answered.

**1. Git,** from [git-scm.com/downloads](https://git-scm.com/downloads). You have it if this answers with
a version:

```
git --version
```

**2. uv,** which fetches the right Python by itself. On Windows:

```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

On a Mac or Linux:

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then close the window and open a new one.

**3. The project.**

```
git clone https://github.com/CaroluxRex1987/phase7-engine.git
```

**4. Its folder.** Every command from here on is given there.

```
cd phase7-engine
```

**5. Python 3.12.10,** the version the project uses, kept in the folder:

```
uv venv --python 3.12.10
```

**6. The packages,** each at the version the project uses:

```
uv pip install -r requirements.txt -r requirements-dev.txt
```

**7. The tests,** a few minutes. The last line must say `passed`, and not `failed`. On a Mac it says
`failed`; what that means there stands under the command:

```
uv run pytest -q -n 4
```

> **On a Mac some tests fail, and that is known.** The run on made-up candles, below, gives the right
> answer there all the same.
>
> - **With an Intel processor, one:** `test_importing_main_does_not_change_folder`. It compares a
>   folder's name with itself, and a Mac has two names for that folder.
> - **With an Apple processor, that one and two more:** `test_decision_object_matches_snapshot` and
>   `test_the_trade_decision_matches_its_snapshot`. They compare a whole run with a stored one. Some of
>   their made-up Bitcoin prices are 16 or 17 digits long, and pandas, the library that reads them
>   from a file, gets another last digit there. The decision is the same; the fingerprint of those
>   prices is not. OKX's real prices are far shorter.
>
> Any other test that fails is news: send Viktor its name.

Take the clone and not GitHub's ZIP file: some of the tests read the project's history, which a ZIP
does not have, and they fail without it.

## Running it

**First on made-up candles** that come with the project, so the answer is the same on every computer.
The panel must say `DECISION      : NO-TRADE (TARGET TOO CLOSE)`:

```
uv run --env-file tests/fixtures/pinned.env python -X utf8 main.py AEROUSDT
```

**Then on the market as it is now,** on SUIUSDT, the pair it runs when none is named:

```
uv run python -X utf8 main.py
```

**Or on other pairs,** any that OKX trades on the spot market against USDT, in capital letters:

```
uv run python -X utf8 main.py ETHUSDT SOLUSDT
```

- Nearly every run says WAIT or NO-TRADE. That is how it is built, and not a fault.
- A coin that OKX does not also trade against USDC is analysed, and the answer is never a trade: whether
  enough is traded is read from its USDC pair.
- In the first minute after a 4-hour candle closes (00, 04, 08, 12, 16 and 20 UTC) a run is refused as
  "not yet final". Run it again a minute later.
- Keep `-X utf8`. Without it, a panel sent to a file (`> panel.txt`) can be lost on Windows.

Each run on the market adds a line to `logs/phase7_decision_log_<pair>.jsonl`: what it read, what it
decided and why, and which code it was. The candles go to `logs/archive/` and the chart to
`logs/charts/`. The run on made-up candles keeps its line and its candles apart, in `logs/pinned/`.

## When you find something

Tell Viktor what you did, what you saw, and what you had expected. If it is about a run, send the panel,
the last line of that pair's decision log, and the file in `logs/archive/` that the line names. They hold
prices and settings, and nothing about you or your computer.

## Removing it

Delete the folder. What uv fetched goes with these two:

```
uv python uninstall 3.12.10
```

```
uv cache clean
```

## Reading, when you have looked for yourself

These describe faults that are known, so they come last: the [README](../README.md) for the state of the
project, and [what is open or already known](PHASE7_NEXT.md). [What each part is
for](audit_package/phase7_parts_list.md) and [the rules it is held to](Phase7_Constitution_v1.1_full_text.txt)
can be read at any time.
