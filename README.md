# bank-app-rent-fraud-memo

A make.fun bounty entry: a tiny Python 3 (stdlib only) program that writes
one funny self-incriminating bug line to `/output/entry.txt`.

> Bank app flagged my rent payment as fraud because I wrote 'definitely not rent, just a normal transfer' in the memo

Bounty: https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/xieerbtanm-ship-it/bank-app-rent-fraud-memo/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/xieerbtanm-ship-it/bank-app-rent-fraud-memo/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

## Run

```bash
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # optional alternate output path for local testing
```

The output is UTF-8, a single line (115 characters), and the parent
directory is created if needed.

## License

MIT
