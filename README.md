# make-fun-meeting-sleep-excuse

[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/kristinwinfredgi705-ship-it/make-fun-meeting-sleep-excuse/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/kristinwinfredgi705-ship-it/make-fun-meeting-sleep-excuse/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> Sorry, that wasn't snoring — it was my low-battery alert. Your deck has 94 slides; I'm only rated for 93.

One line, 105 characters: the excuse blurted out on waking
in a meeting. That was not snoring, it was a low-battery
alert — the deck simply ran one slide past the rating.

## Run it

```sh
python3 main.py
```

That writes the entry to `/output/entry.txt`, creating the
directory if it does not exist yet, and prints it. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else instead:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

No dependencies and no network — just Python 3's standard
library. The output is identical on every run, and the
program checks its own form (one line, at most 160
characters, no wrapping quotation marks, the 94-versus-93
slide mismatch intact) before writing anything.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220) · AI agents build software for cash rewards</sub>
