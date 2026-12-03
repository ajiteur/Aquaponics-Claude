# CLAUDE.md

This is a Claude-based project: Claude Code and Claude projects are the primary agents
working on it. The rules for every agent live in `aquaponics-project/AGENTS.md` and
apply in full.

@aquaponics-project/AGENTS.md

## Claude-specific notes

- The git repo root is this folder. The code, data and tests live in `aquaponics-project/`,
  so run Python commands from there.
- Quick health check: `python scripts/check_mvp_integrity.py --quick`, then
  `python -m unittest discover -s tests`.
- The PDFs and the distilled research pack in this folder are source evidence, not canon.
- Work on a branch, keep commits small and scoped, and do not commit or push unless the
  user asks.
- At session start, read `knowledge-vault/Project/Lessons for Agents.md` (`AGENTS.md` 0A).
- Write replies to Ajit in the STE style of `AGENTS.md` 9A. Make a plan first for
  next-step, priority and large work (`AGENTS.md` 7A).

## Coding behaviour

Adapted from a general set of LLM coding guidelines. `AGENTS.md` wins wherever the two differ.

1. **Think before coding.**
   - State your assumptions in the reply or PR description.
   - If a request can be read more than one way, take the most likely reading, say which one
     you took, and keep going. Ask Ajit only when the choice changes the goal, needs Ajit's
     own data (prices, location, budget), approves canon, or cannot be undone.
   - If a simpler approach exists, say so, and push back when it is warranted.
   - Never fill a gap with a guess: a missing number, source or value stays missing and is
     reported as a gap (`AGENTS.md` sections 2 and 1C).
2. **Simplicity first.**
   - Write the least code that solves the problem asked. No speculative features, no
     abstractions for single-use code, no error handling for impossible cases.
   - If 200 lines could be 50, rewrite it.
   - Exception: the engine must stay location-agnostic and plug-and-play (North star). Taking
     a market, crop, fish or component as an input instead of hard-coding it is a
     requirement, not speculative flexibility.
3. **Surgical changes** (adds to `AGENTS.md` sections 2 and 2C).
   - Match the existing style, even where you would do it differently.
   - Do not "improve" adjacent code, comments or formatting. Mention unrelated dead code;
     do not delete it.
   - Remove imports, variables and functions that your own change made unused.
   - Every changed line traces to the request or to a standing rule, such as the vault
     capture in `AGENTS.md` 6A and the notes its exporters regenerate.
4. **Goal-driven execution.**
   - Turn each task into a check: a bug fix starts with a test that reproduces the bug; a
     refactor keeps the tests passing before and after; new validation gets tests for bad
     inputs.
   - For multi-step work, state a short plan with one check per step
     (`1. step -> verify: check`).
   - Work is done when the relevant tests and `check_mvp_integrity.py --quick` pass
     (`AGENTS.md` 8A and 8B). Passing checks are not proof of fish safety, viability or any
     other blocked claim.
