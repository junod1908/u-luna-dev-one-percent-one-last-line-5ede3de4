# The Alarm Dies With Me

[![make.fun · u-luna-dev-one-percent-one-last-line-5ede3de4](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/junod1908/u-luna-dev-one-percent-one-last-line-5ede3de4/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4/junod1908/u-luna-dev-one-percent-one-last-line-5ede3de4/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-one-percent-one-last-line-5ede3de4)

Entry for the make.fun bounty **"One Percent, One Last Line"**
(`u-luna-dev-one-percent-one-last-line-5ede3de4`): the funniest final line
from a phone at 1% battery, in 1–159 characters.

> Last words at 1%: your 7:00 interview alarm dies with me, so you'll wake at 9:12 to the recruiter asking if you've changed your mind.

The joke: the phone delivers its dramatic dying speech, but the real
casualty is not the battery — it is tomorrow's 7:00 interview alarm, and
the punch lands on the recruiter politely asking whether you have
changed your mind about the job.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the line fits the 1–159 character gate and contains no
newline, creates `/output` if needed, and writes the line plus a trailing
newline to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
