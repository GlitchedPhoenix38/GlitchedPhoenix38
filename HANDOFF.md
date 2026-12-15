# Handoff — Glitched Phoenix: Field Notes from Meridian

Repository: https://github.com/GlitchedPhoenix38/GlitchedPhoenix38
Production: main, original SHA a816e24448e26d3479fcce2a558083a90a9d85fd.
Development: design/phoenix-ultimate-v1; read current branch tip for exact latest SHA.
Backups: backup/profile-before-rebirth and backup/profile-2026-12-15-1357-ist (both original SHA).
Previous experiment: design/phoenix-rebirth at 0abeb4250e89814d73fb1d9465d1754620d5bc19, PR #1.
Current draft: https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/pull/2. Do not merge either PR until explicit user approval.

## Objective and architecture
An original animated editorial profile grounded in actual public projects. README.md selects 12 animated and 12 static SVG sources; STATIC.md is the full motion-free version. Original artwork and experimental assets remain intact. Hand-authored figures live under assets/ultimate, their deterministic static copies under assets/static, and public-only generated skyline variants under assets/generated. data/ stores only scoped counts and public metadata. Three prototypes are in previews/. DESIGN_RESEARCH.md, PROFILE-DESIGN.md, QA.md and DEVELOPMENT_PROGRESS.md document decisions and tests. ROLLBACK.md explains safe restoration.

## Completed work
Audit/backup, reference-source research, three concept studies, editorial hero variants, all seven project stories and diagrams (audio projects share a purposeful illustration), toolkit, public skyline/metadata, daily workflow, explicit static alternatives and full local QA. Parent of review checkpoint: efa9739266a2cce640dbad30f54ec0ebbd29b8c5. The exact current commit is the branch tip (a commit cannot contain its own hash).

## Reproduce and test
From repo root:
- python3 scripts/static_artwork.py
- python3 scripts/refresh_activity.py --offline
- python3 scripts/validate_profile.py
- git diff --exit-code -- data assets/generated assets/static
- Optional offline Chromium preview: install playwright and markdown-it-py in a local virtualenv, install Chromium with python -m playwright install chromium, then python scripts/preview_browser.py. It tests all 32 width/theme/motion combinations and 24 image sources; saves four full-page screenshots to preview-output/. The network-free harness approximates GitHub's README column, not GitHub sanitizer.
- Network refresh (public REST only): python3 scripts/refresh_activity.py. GitHub workflow is configured for daily 04:37 UTC and manual refresh, write job only on main. Do not publish generated changes from the preview.
- Check QA.md for actual tests and limitations.

## Next action
Open the draft PR and actual GitHub branch preview; visually verify GitHub renderer and demo URLs, then obtain user approval before production merge. Live GitHub rendering and demo network access were blocked in the development environment. Full-account contribution graph unavailable: scoped real public activity is labeled and native calendar linked. After approved merge verify actual public profile and first refresh. Preserve both backups, all design branches and history. Do not enable external services or change unrelated repositories. To reject, close PR #2; to undo an approved merge, use a revert PR and ROLLBACK.md.


## Confirmed GitHub Actions validation
At code-bearing commit `265ec2e837ac62d855886295974cc00b7de172f2`, both [push validation](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/actions/runs/49503822557) and [pull request validation](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/actions/runs/49503831672) completed successfully. Job details confirm the Validate and reproduce offline step passed, including full-tree XML and deterministic generated/static files; the main-only refresh job was skipped as intended. Live scheduled/public network refresh remains untested until an approved merge. This follow-up checkpoint changes documentation only.
