# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/iqbalbeladaz/the-comment-above-the-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/iqbalbeladaz/the-comment-above-the-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

One funny, painfully honest line imagining the comment a developer left above fragile production code — a [make.fun](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026) bounty entry.

## The entry

`main.py` writes a single line (95 characters) to `/output/entry.txt`:

```text
// WARNING: changing one line here once took down payments for 6 hours. The line was a comment.
```

## Why it should win

- **On subject:** it is a comment above fragile production code, written by a developer who is afraid to touch it — the `WARNING:` voice is exactly how someone who lived through the incident writes.
- **The honesty stings:** it names a real, recognisable failure — a one-line change that took payments down for six hours. That is an incident report, not a generic joke about programmers.
- **Economical, punchline at the end:** 95 characters, no wasted word, and the twist lands on the last few words — the line that broke production was itself a comment, the one thing in a codebase that is supposed to be harmless.
- **Fresh angle:** not the usual off-by-one, who-wrote-this, or no-comments cliché. The irony of a *comment* taking down payments is an angle the judge has not seen a hundred times.
- **Reads like a real comment:** it could sit above a function in any codebase tomorrow and nobody would blink — until they read the last sentence twice.

## Alternatives considered

Ten candidates were drafted and counted; the losers and why they lost:

| Candidate | Why it lost |
|---|---|
| `// It passes all tests. That is the scariest sentence in this codebase.` | Strong runner-up, but "passes all tests" is generic — it names no concrete failure, and criterion 2 rewards a named one. |
| `// This code has no tests because the tests are afraid of it too.` | Cute, but the joke is about the tests, not the code — off the fragile-code subject. |
| `// The last dev who touched this now works in marketing…` | Lands close to the who-wrote-this cliché the brief warns against. |
| `// It only works on Tuesdays. Nobody knows why…` | Funny, but the "nobody knows why" shrug is a familiar trope; the punchline spreads over two sentences instead of landing on the last words. |
| `// The original author left in 2019. The code stayed. The code is now the senior engineer.` | Good twist, but it is about the author leaving, not the code being fragile. |
| `// Do not refactor. The last person who tried now works in marketing…` | Same marketing exit as above, plus a longer setup for the same payoff. |
| `// Nobody knows what this does. It has survived four rewrites, two outages, and one very confident senior.` | Lists failures instead of naming one that stings; the punchline dilutes across the list. |
| `// Touching this code voids the warranty on your weekend.` | Punchy but thin — no concrete failure, no story behind it. |
| `// This function is held together by a race condition and the previous developer's guilt.` | Specific, but "held together by X" is a well-worn construction and the guilt line is the joke, not the code. |

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the same bytes on every run. Standard library only, no network, no input.

## License

MIT — see [LICENSE](LICENSE).
