# AGENTS.md

General coding defaults. Project-specific instructions and conventions take precedence.

## General Rules

- Read relevant code and instructions first; follow local patterns.
- Keep changes small and focused. Avoid unnecessary abstractions and unrelated cleanup.
- Reuse existing tools and dependencies; justify additions.
- Preserve user changes and existing behavior unless the task requires otherwise.
- Update affected documentation and configuration when behavior changes.
- Keep secrets out of code, logs, and command output.
- Make data contracts explicit, validate external inputs, and preserve useful error context. Do not hide failures.
- Favor readability, avoid obvious waste, and measure before complex optimization.

### Verification

- Test non-trivial behavior changes and bug fixes, including relevant failure cases.
- Keep tests deterministic; use live services only for required integration tests.
- Run affected tests and relevant lint, format, and type checks.
- Match verification to risk. Experiments, visual changes, and work in progress need only appropriate focused checks.
- Report checks performed, skipped checks, and remaining limitations accurately.

## Python

- Prefer `uv`: use `uv sync` for project setup and `uv run <command>` for execution.
- Use virtual environments, never global dependency installs. Keep dependency manifests and lockfiles current.
- Type new or changed function signatures, including returns. Avoid unnecessary `Any` and type suppressions.
- Catch specific exceptions; keep imports free of unnecessary side effects.
- Prefer Ruff for linting/formatting and `ty` for type checking.
- Respect the supported Python version and existing tooling; do not replace tools just to match these defaults.

## Shell and Configuration

- Use the target shell's syntax and quote expansions unless splitting or globbing is intentional.
- Make setup safe to rerun; check prerequisites and report actionable errors.
- Preserve symlink targets and configuration load order.
- Put machine-specific settings in local overrides.
- Use shell syntax checks or application validators; avoid sourcing configuration just to validate it.
