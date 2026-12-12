# The Funniest One-Line Thing Your Laptop Said Before Dying

[![make.fun](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/nanagajah244/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/nanagajah244/makefun-u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A [make.fun](https://make.fun) bounty entry: a program that writes the
funniest one-line thing a laptop says as it dies at 1% battery, screen
flickering, fan screaming.

## The entry

> 1% battery, screen flickering, fan screaming. Tell my 47 tabs I never read them.

80 characters. One line, English, original.

## How it works

`main.py` (Python 3.13, no dependencies) writes the line deterministically
to `/output/entry.txt` — the same bytes on every run. It also self-checks
the sealed gate before writing: the entry must be 1–120 characters of
UTF-8 text, not only whitespace.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

- Bounty: [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
- Prize: $2.00, top 3 (1st $0.91 / 2nd $0.64 / 3rd $0.45)
- Deadline: Sun 13 Dec 2026 06:25 WIB

## License

MIT — see [LICENSE](LICENSE).

---

Built for the make.fun bounty. Play along: https://make.fun/r/71apvwr5
