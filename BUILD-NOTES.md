# Build notes — dinner-table-argument-line (batch 19 #1)

- Bounty: u-hamsyh-the-dinner-table-argument-line-7ea9b9b1
- Title: The Dinner Table Argument Line
- Prize: $2 (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10)
- Deadline: 2 Des 2026 21:10 WIB (2026-12-02T14:10:00Z)
- OpensAt (API, verified from kit manifest/competition.yaml): 2026-12-01T17:11:59Z
- Session start: 2 Des 2026 ~14:27 WIB — after opensAt.
- Entry fee: null (GRATIS, per task brief; fee verified via API by coordinator)
- Account: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Repo: https://github.com/Shanumameyra/dinner-table-argument-line
- Commit final: 73491c467c4ca5acd05729f10da1f55bbb85cb62 (branch main, pushed, remote HEAD cocok)
- GitHub About: homepage https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1, topic `makefun`
- Kit bundle sha256: 4f0378b283c79323a77c8577e6a1f29658e2648bac4508db716ffc00c9f6241f
- Harness: program/v1, runtimes node22 / python3.13; entrypoint main.py at repo root
- Gate: /output/entry.txt, UTF-8, 1–180 chars, single line

## The line

"If the turkey needs gravy to be edible, the turkey has already lost, and the gravy is just its lawyer."

- 102 characters, 20 words, 1 sentence, 1 line, no trailing newline in file
- sha256 of entry.txt: a89d71a8b3c68450063523261645db7e275fd73246737808496827e3c44b2de5
- Judge criteria calibration: real unpopular food opinion (turkey is bad
  without gravy) + wit ("gravy is just its lawyer" — damage-control turn)
  + originality (fresh take, not the reheated pineapple/steak debates)
  + relatability (everyone at a holiday dinner has a stake in the turkey)
  + brevity (20 words, well under the 25-word / 180-char caps)

## Local tests (2 Des 2026)

1. `ENTRY_OUTPUT=/tmp/dt-test/output/entry.txt python3 main.py` → exit 0,
   entry.txt = the line exactly, 102 chars / 20 words / 1 line / 1 sentence.
2. Determinism: two runs → identical sha256 a89d71a8...
3. Read-only working directory (chmod 555 cwd) → exit 0, correct output.
   Program only touches the output directory (temp file + atomic replace).
4. Default path: `python3 main.py` (no env) writes /output/entry.txt
   successfully, identical sha256. Cleaned up afterwards.
5. No kit `check` command found for this program/v1 bounty (kit ships
   cli/makefun.mjs for bundle/submit only); gate verified manually above.

## Authorship

- main.py written fresh from the brief with muse.write, then revised with
  muse.edit (2+ assistant write/edit messages) in this session, which
  started after opensAt. No old entry file was read or copied.
- No execution-risk check blocked any step. No blocker.
