# Repository instructions

- Use feature branches only; never commit on main or master. Preserve others' work.
- Preserve real human authorship. Never add AI coauthor trailers, bot bylines,
  generated credits or AI attribution to commits or PR titles/bodies. Do not invent
  a human identity or sign-off.
- Keep private chat, personal/employer details, local paths and secrets out of
  tracked content. Use synthetic examples and curated public design statements.
- Run `python3 scripts/check_community.py` before committing. Inspect content and
  history, state actual verification and gaps, and remove temporary files.
- Verify the environment date before temporal claims. No invented metrics or
  claims of product readiness; Passish is in foundation development.
- Remote publication, pushes, invites, deployments and merges require explicit
  authorization. This repository provides community defaults, not product code.
- Documentation uses CC BY 4.0; verification tooling uses AGPL-3.0-only.
- Keep AGENTS.md and CLAUDE.md byte-for-byte identical.

- Use reviewed stable releases throughout the existing stack; pin tool versions,
  use explicit release tags for Actions and images, and commit dependency locks.
  Check official registries before upgrades; exclude prereleases and document
  compatibility exceptions. Keep checks PR-only, cancel superseded runs and
  preserve check names; Pages publication remains manual where configured.
