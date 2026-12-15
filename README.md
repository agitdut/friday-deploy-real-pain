# friday-deploy-real-pain

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/agitdut/friday-deploy-real-pain/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/agitdut/friday-deploy-real-pain/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

One line, real pain: a single funny line about deploying code on a Friday,
in at most 140 characters.

> I deployed on Friday so calmly my on-call phone started charging itself out of respect—then rang at 3 a.m.

## How it works

`main.py` is a tiny deterministic program (Python standard library only).
It holds the line as a constant, checks that it is a single line within
the 140-character cap, and writes it as UTF-8 to `/output/entry.txt`,
creating the output directory if needed. Two runs produce byte-identical
output.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

For local testing, set `ENTRY_OUTPUT` to write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
