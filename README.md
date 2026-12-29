# captionclock

[![Tests](https://github.com/aymenyene/captionclock/actions/workflows/tests.yml/badge.svg)](https://github.com/aymenyene/captionclock/actions/workflows/tests.yml)

Find timing mistakes in numbered SRT subtitles before you export a video. Runs locally with Python 3.10+ and the standard library. No installation or network connection is needed after download.

![captionclock sample runs showing flagged and passing input](preview.svg)

## Quick start

[Download the source](https://github.com/aymenyene/captionclock/archive/refs/heads/main.zip), extract it and open a terminal in the project folder. On Windows you can use `py` instead of `python`.

```sh
python captionclock.py example.txt
python captionclock.py clean.txt
```

The first command deliberately reports findings. The second shows what a passing check looks like. Replace the filename with the path to your own UTF-8 SRT file. The checker leaves your input unchanged.

## Worked example

Input from [example.txt](example.txt)

```text
1
00:00:00,000 --> 00:00:02,000
Hi

2
00:00:01,500 --> 00:00:03,000
Hello
```

Terminal output

```text
Cue 2 - overlap or out of order
1 finding(s)
```

A cue may start exactly when the previous one ends. Check the video before adjusting overlaps, which can be deliberate. Compare the [passing example](clean.txt).

## Scope

Check numbered SRT subtitles for missing text, malformed timing, backwards durations and overlapping cues. Uses comma milliseconds and two-digit hours. Intentional overlaps are flagged for review.

## Automation

```sh
python captionclock.py example.txt --json
```

On a valid invocation, standard output contains a JSON array of finding descriptions. Input errors go to standard error.

| Exit | Meaning |
| --- | --- |
| 0 | No findings |
| 1 | Review findings |
| 2 | Check arguments, input path or format |

## Help improve the checker

[Report a problem](https://github.com/aymenyene/captionclock/issues/new) or read the [contribution guide](CONTRIBUTING.md). Use fictional inputs to protect private information.

[MIT license](LICENSE)
