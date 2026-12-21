# AGENTS.md

This repository is a teaching repo for a teen summer course on terminal basics, Git, local AI with Ollama, and coding agents.

## Primary rule

Optimize for beginner clarity over cleverness.

## Editing rules

1. Prefer small, local edits.
2. Do not rename lesson folders unless the numbering scheme is preserved.
3. Do not introduce advanced abstractions unless the lesson explicitly teaches them.
4. Ask before adding new dependencies or changing the course structure.
5. Keep explanations readable by a motivated fifteen-year-old.
6. Do not delete broad folders or rewrite multiple lessons unless requested.
7. Verify links when changing navigation docs.

## Safety rules

- Never add secrets or real credentials.
- Keep examples local-first.
- Treat agent permissions as part of the curriculum, not as invisible plumbing.
- If changing setup docs, preserve the distinction between local Ollama usage and cloud/provider-based agent usage.

## Preferred repo structure

- top-level framing docs at the root
- setup docs under `docs/setup/`
- lesson modules under `lessons/NN-name/`
- quick references and the glossary under `docs/reference/`
- instructor-only materials under `docs/instructors/`
- repository checks under `scripts/` and `.github/workflows/`

## Done definition for content changes

- links still resolve (`python3 scripts/check_links.py`)
- starter projects still compile (`python3 -m compileall -q starter-projects`)
- filenames remain consistent
- instructions match current lesson flow
- examples are safe for a student to follow
