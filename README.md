# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/hassh353/makefun-bathroom-mirror-note/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/hassh353/makefun-bathroom-mirror-note/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

Entry for the make.fun bounty "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror": a tiny Python program that writes one short sticky-note
line for a partner or housemate to find on the bathroom mirror in the
morning.

The note treats the mirror as a silent witness to a very specific 3am
cheese incident, calls the reader an accomplice rather than offering a
generic pep talk, and lands the warmth in a small domestic act: toast is
already on. It is 95 characters, inside the 1-140 character gate.

## Run

```bash
python3 main.py
```

This writes the one-line note to `/output/entry.txt` (falling back to
`./entry.txt` if `/output` is not writable), prints the note, and prints
its character count. Standard library only; no dependencies.

## Files

- `main.py` — validates the gate locally (1-140 characters, one line,
  not whitespace-only, UTF-8) and writes the entry.
- `TEST_RESULTS.md` — local gate test results.
- `TRANSCRIPT.md` — honest summary of how the entry was built.
