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
- Prefer the src layout when initializing a new project.

## Shell and Configuration

- Use the target shell's syntax and quote expansions unless splitting or globbing is intentional.
- Make setup safe to rerun; check prerequisites and report actionable errors.
- Preserve symlink targets and configuration load order.
- Put machine-specific settings in local overrides.
- Use shell syntax checks or application validators; avoid sourcing configuration just to validate it.

<!-- context7 -->
Use the `ctx7` CLI to fetch current documentation whenever the user asks about a library, framework, SDK, API, CLI tool, or cloud service — even well-known ones like React, Next.js, Prisma, Express, Tailwind, Django, or Spring Boot. This includes API syntax, configuration, version migration, porting code between libraries, platforms, or SQL dialects, library-specific debugging, setup instructions, and CLI tool usage. Use even when you think you know the answer — your training data may not reflect recent changes. Prefer this over web search for library docs.

Do not use for: refactoring, debugging, or reviewing code that does not depend on a library or platform API, or general programming concepts.

## Steps

1. Resolve library: `npx ctx7@latest library <name> "<what to look up>"` — use the official library name with proper punctuation (e.g., "Next.js" not "nextjs", "Customer.io" not "customerio", "Three.js" not "threejs")
2. Pick the best match (ID format: `/org/project`) by: exact name match, description relevance, code snippet count, source reputation (High/Medium preferred), and benchmark score (higher is better). If results don't look right, try alternate names or queries (e.g., "next.js" not "nextjs", or rephrase the question)
3. Fetch docs: `npx ctx7@latest docs <libraryId> "<what to look up>"` — run a separate `docs` command per distinct concept if the question spans multiple topics, unless it's about how they interact
4. Answer using the fetched documentation

You MUST call `library` first to get a valid ID unless the user provides one directly in `/org/project` format. Be specific about what to look up in the library's documentation — specific and detailed queries return better results than vague single words, but keep each query to a single concept unless the question is about how concepts interact; combined multi-topic queries dilute ranking and return shallow results for each topic. Do not run more than 3 commands per question. Do not include sensitive information (API keys, passwords, credentials) in queries.

For version-specific docs, use `/org/project/version` from the `library` output (e.g., `/vercel/next.js/v16.2.9`).

If a command fails with a quota error, inform the user and suggest `npx ctx7@latest login` or setting `CONTEXT7_API_KEY` env var for higher limits. Do not silently fall back to training data.
Run Context7 CLI requests outside Codex's default sandbox. If a Context7 CLI command fails with DNS or network errors such as ENOTFOUND, host resolution failures, or fetch failed, rerun it outside the sandbox instead of retrying inside the sandbox.
<!-- context7 -->