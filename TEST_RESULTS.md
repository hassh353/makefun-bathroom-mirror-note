# Test Results

Local gate tests run on 2026-12-13 with `python3 main.py`
(Python standard library only).

## First run (before revision)

Draft line: "This mirror saw you at 3am eating cheese. It has agreed to
say nothing. I, however, made toast."

- Exit code: 0
- Output file: `/output/entry.txt`
- Characters (excluding trailing newline): 95
- Lines: 1

## Revision

After the first run the line was sharpened to the final version below
and validation was extracted into `validate()` with edge-whitespace
and UTF-8 round-trip checks.

## Final run

```
$ python3 main.py
/output/entry.txt
Morning, accomplice: this mirror saw the 3am cheese incident and will say nothing. Toast is on.
95
```

- Exit code: 0
- Output file: `/output/entry.txt`
- File contents repr: `'Morning, accomplice: this mirror saw the 3am cheese incident and will say nothing. Toast is on.\n'`
- Characters (excluding trailing newline): 95
- UTF-8 bytes (excluding trailing newline): 95
- Lines: 1
- Gate 1-140 characters: pass
- Not whitespace only: pass

## Negative checks on `validate()`

- Empty string: rejected ("note length 0 outside 1-140")
- Whitespace only (`"   "`): rejected ("note must not be whitespace only")
- 141 characters: rejected ("note length 141 outside 1-140")
- Two lines (`"a\nb"`): rejected ("note must be one line")
- Final note: `validate_final: ok 95`
