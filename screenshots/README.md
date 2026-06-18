# Screenshots

This folder holds the screenshots that prove the system ran successfully. They are
referenced from the root `README.md` (Screenshots section).

## Current screenshots

| File | Status |
|------|--------|
| `01-run-verbose.png` | Added — demo-mode run summary |
| `02-completion.png` | Optional — terminal SUCCESS message (can capture separately) |
| `03-output-file.png` | Added — generated campaign package in editor |

## What to capture (if adding more)

1. `01-run-verbose.png` - the terminal during a run, showing CrewAI **verbose** output:
   the five agents executing in **sequential** order and passing context.
   - Command: `python main.py` (demo mode) or `python main.py --mode llm`.
2. `02-completion.png` - the terminal at the end of the run, showing the success message
   and the path to the generated file (`outputs/campaign_package.md`).
3. `03-output-file.png` - the generated `outputs/campaign_package.md` opened in an editor,
   showing the assembled campaign package.

## How to capture (macOS)

- Full screen: `Shift + Cmd + 3`
- Selected area: `Shift + Cmd + 4` (then drag)
- Screenshots save to the Desktop by default; move them into this folder and rename them
  to match the names above.

## Note

Placeholders are listed above so the repository structure is complete. Replace these
instructions with the actual `.png` files before final submission, and confirm the
filenames match the references in the root `README.md`.
