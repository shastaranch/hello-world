# Hello World — AI Dev Loop (Claude + Codex)

This repo is a tiny demo of an AI development loop: Claude Code writes the code, the OpenAI Codex CLI reviews it in a read-only sandbox, and an orchestrator runs those rounds until Codex returns PASS (at most 3 rounds). The task is a `hello(name)` function with unit tests.

## How it works

Each round makes two commits: one with Claude's work, then one with the test results and Codex's verdict. That lets you see exactly who did what with `git show <hash>`.

```mermaid
flowchart LR
  A[SPEC.md<br/>task + tests + rules] --> B[Claude<br/>claude -p, edit tools only]
  B -->|writes src/ and tests/| C[git commit]
  C --> D[Run tests<br/>python3 -m unittest]
  D -->|test.log| E[Codex<br/>codex exec, read-only]
  E -->|REVIEW.md| F{VERDICT?}
  F -->|PASS| G[Stop and report]
  F -->|FAIL, round < 3| B
```

1. **Spec.** `SPEC.md` is written from the owner's request. It has the behavior, the 7 required test cases, the test command, and constraints such as standard library only. It is the contract both AIs work from.
2. **Claude writes.** `claude -p` runs headless in the repo and can only read and edit files. It created `src/hello.py` and `tests/test_hello.py` with 9 tests. Its prompt and output are saved in `.loop/round-N/` so you can see exactly what it was asked.
3. **Tests run.** Python's built-in test runner ran all 9 tests and they passed. The output goes to `test.log`.
4. **Codex reviews.** `codex exec` runs in a read-only sandbox, so it can look but cannot change anything. It reads the spec, the diff, and the test log, then writes `REVIEW.md` starting with `VERDICT: PASS` or `VERDICT: FAIL`.
5. **Orchestrator reads the verdict.** On FAIL, the review goes back to Claude for the next round, up to 3 rounds. On PASS, the loop stops.

### What happened in this demo

In round 1, Codex failed with a single complaint. The commit had added files under `.loop/`, while the spec said to edit only files under `src/` and `tests/`. Codex said the code and tests themselves fully matched the spec. That was a spec wording issue, not a code bug.

In round 2, Claude correctly decided there was nothing to fix. The only thing that commit picked up was Python cache files, which happened because the repo had no `.gitignore`. Codex then passed it with no issues.

The loop worked as designed, and it showed something useful: Codex enforces the spec literally, so the spec has to be precise. Specs should exempt `.loop/` bookkeeping from the edit-only rule, and the repo should include a `.gitignore` (now added) so `__pycache__` files are not committed.

## Commits

The repo has these commits, newest first:

```
150a40e  Round 2: tests (exit 0) and Codex review (PASS)
7f7fdf1  Round 2: Claude fixes per prior review (only __pycache__, no code change)
c958dc1  Round 1: tests (exit 0) and Codex review (FAIL)
6e85f59  Round 1: Claude implementation of hello() and tests
3c52333  Initial commit: SPEC.md and loop state
```

## Repo layout

- `SPEC.md` — the task contract: behavior, required tests, and constraints
- `src/` — implementation (`hello.py`)
- `tests/` — unit tests
- `.loop/STATE.md` — orchestrator state
- `.loop/round-N/` — artifacts for each round:
  - `claude-prompt.txt`
  - `claude.log`
  - `test.log`
  - `codex-prompt.txt`
  - `codex.log`
  - `REVIEW.md`

## Run the tests

```bash
python3 -m unittest discover -s tests -v
```
