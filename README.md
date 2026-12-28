# AI Git Commit Writer: Staged Diff to Commit Message, Honest Limits

A small Python sketch: read the staged git diff, ask a model for three Conventional Commit options, pick one in the terminal, and commit it directly. Read the limits before letting it write your history.

Write-up with honest limits: https://muhammadrauf.com/ai-git-commit-writer-conventional-commits/

## Honest scope

- Credit: staged diff only, verified in a real temporary repository, git invoked as argument lists never through a shell, Conventional Commits prompt rules, temperature 0.3, truncation warning, missing key and empty reply exit with failure, quit always available.
- One unstaged file is invisible: status output is stripped before parsing, deleting the leading space that marks an unstaged modification. One file reports no unstaged changes, two report true, and the committed test for the single case fails, all verified. Untracked files count as unstaged, typechange is missed, verified. The check never runs when something is staged, so mixed states get no warning, static trace.
- The first 10,000 characters speak for the whole change, verified. No name-status, diffstat, per-file budget, generated or binary exclusion. Secrets upload verbatim with no masking, preview or warning, verified in a captured prompt. The diff is unfenced prompt input, static trace.
- Reply lines are trusted completely: numbered, markdown-wrapped, duplicated, prose and over-length options all become selectable, verified. No Conventional Commits shape, length, distinctness or count validation. A negative option count reached the prompt, verified. Reply truncation unchecked, missing reply content crashes, verified.
- Selecting commits immediately: no edit option, no confirmation with staged files, no print-only mode, no body or footer. Unknown arguments proceed anyway, verified. Regeneration is unlimited and billed, empty regeneration hides quit, verified. End of input crashes, verified.
- A failed commit prints failure and exits as success, verified. Git errors return an empty diff indistinguishable from nothing staged, verified.
- README and licence were empty, now MIT holder Muhammad Rauf. Three of four committed tests pass when run directly, the unstaged test fails, verified.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Git-Commit-Writer.git
cd AI-Git-Commit-Writer
pip install -r requirements.txt
python -m src
```

Stage your changes first. Set OPENAI_API_KEY in the environment or a local .env file. The staged diff is uploaded to the model provider verbatim, so confirm your data policy allows it and never stage secrets.

## Testing

Checked 28 December 2026. All four Python files compile. Behaviour exercised with model and environment libraries stubbed, subprocess results stubbed for status parsing, and a real temporary git repository: single unstaged file invisible, two detected, untracked counted, typechange missed, git errors returning empty, unvalidated options accepted, empty reply returning none, missing content crashing, secret-shaped line in the captured prompt with the tail cut, negative option count reaching the prompt, missing key exiting with failure, unknown arguments proceeding, failed commit returning normally, end of input crashing, empty regeneration hiding quit. Three of four committed tests pass when run directly, the unstaged test fails. The suite was not run as a suite because pytest, the model library and the environment library are not installed in the check environment. No live model call was made and no real repository was committed to.

## Build order

1. Fix porcelain parsing, warn on mixed staged and unstaged states with file names.
2. Distinguish git errors from empty results, honest exit codes everywhere.
3. Summarise large diffs structurally, mask secrets before upload, fence the diff.
4. Validate options for shape, length, distinctness and count.
5. Add edit, confirmation, print-only mode and strict argument parsing.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
