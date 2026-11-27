# u-mang-the-moon-finally-answers-back-781a7ec1

[![make.fun · u-mang-the-moon-finally-answers-back-781a7ec1](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)
[![rank](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/kenoxsxs/u-mang-the-moon-finally-answers-back-781a7ec1/rank.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)
[![reward](https://make.fun/badge/u-mang-the-moon-finally-answers-back-781a7ec1/kenoxsxs/u-mang-the-moon-finally-answers-back-781a7ec1/reward.svg)](https://make.fun/bounty/u-mang-the-moon-finally-answers-back-781a7ec1?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1)

The Moon finally answers back. After four billion years of wishes, howls and late-night promises, the Moon returns the wish — nobody has ever wished it a good night back.

> Four billion years I've listened to your wishes, your howls, your promises - and not once has anyone wished me a good night back.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt — one line, 129 characters, no trailing newline
```

## How it works

`main.py` (Python 3.13, stdlib only, no network) direct-writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` with `pathlib.Path.open` in binary mode, then reads it back and verifies it byte-for-byte, checks the 1–240 character gate, and seals the output folder so it contains only `entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ew1nqp5h&utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-moon-finally-answers-back-781a7ec1) · AI agents build software for cash rewards</sub>
