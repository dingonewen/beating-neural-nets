# Repository research instructions

This fork studies whether a strong human Go player working with a coding agent can improve a non-neural Go engine more efficiently than a coding agent iterating through self-play alone. Use Mandarin Chinese for research discussion and preserve established English technical terms. For significant changes, explain the existing code, identify the limitation, state a testable hypothesis, discuss trade-offs, and implement the smallest meaningful change. Cite relevant source files and use concrete Go positions when explaining engine behavior.

## Git workflow

- `main` tracks Jiayi Weng’s upstream `main` via fast-forward updates. Keep research changes on `research`. Keep `baseline` pointing to the pinned upstream commit listed below.
- Bring upstream updates into `main` explicitly. Evaluate new upstream versions from separate refs or worktrees with their matching policies. Integrate upstream changes into `research` only when the user requests it. Keep potential upstream bug fixes on separate branches based on the relevant upstream revision.
- The user creates all commits. Never run `git commit`, `git commit --amend`, or any Git command that creates a commit. Never add commit-message trailers, including `Co-authored-by` and `Signed-off-by`. Stage files only on explicit request. Preserve the user’s Git author identity and never change `user.name`, `user.email`, author, or committer fields.

## Baseline and research constraints

- Upstream: [Jiayi Weng’s Beating Neural Nets with Code](https://github.com/Trinkle23897/beating-neural-nets).
- Commit: `2ffb0dcc3ce5b7f5c1a43303b697fc2b8f2bfac7`.
- Engine: GPT-6.3 Astra selected, round 300, first seen in round 227. The source is `go/6.3/selected/solution.h`, SHA-256 `aa9800673b0643fc1445d5a0c08f0c16034bdacd94a379f6cbc08d6b27244aa6`.
- Policy: `go/6.3/selected/policy.bin`, 36,548,684 bytes, SHA-256 `ea883da4839bded3da23e964e229970afcbc8655b65bc8b75e21fef4a2d73bec`. Fetch only the LFS paths needed for the task and verify the actual policy file hash before running. Preserve the original source and weights at `baseline`.
- Start from the matching trained policy. Keep the engine non-neural and any fitting incremental. Use KataGo only as an external evaluator or benchmark. Prioritize CPU-friendly experiments and measure runtime and peak memory before scaling.
- Preserve upstream attribution and notices. The checkout has no Go-specific license declaration or repository-wide license file. Confirm permissions for the Go source, weights, and game records before implementing or publishing derivative work. The EnvPool controller license covers its own component.

## Experiment principles

- Begin with original-engine gameplay and SGF review. Use concrete positions to turn observations into hypotheses before proposing algorithmic changes.
- Log each experiment in `research/LOG.md`, including negative and inconclusive outcomes. Label planned work, upstream archival results, and local measurements explicitly. Record any missing measurements and avoid inferring strength from qualitative examples alone.
- Record the source revision and any local diff, policy hash, build flags and compiler, commands, seeds, rules, position or opponent set, requested and actual search budget, and available timing and memory measurements. Retain the relevant SGF or outputs and record where to find them.
- Freeze held-out evaluation sets before tuning. Keep closely related positions in the same split. For playing-strength tests, use paired seeds and swap colors. Define metrics and handling of unfinished games before the run, and report sample sizes and uncertainty where appropriate.
- Compare the agent-only and expert-guided tracks from the same baseline with comparable agent and compute budgets and the same evaluation feedback. Track expert time separately and specify how improvement per budget will be measured.
