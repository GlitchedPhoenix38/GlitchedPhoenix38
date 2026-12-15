# Handoff — Glitched Phoenix ultimate profile

Repository: https://github.com/GlitchedPhoenix38/GlitchedPhoenix38
Production: main, audit SHA a816e24448e26d3479fcce2a558083a90a9d85fd.
Development: design/phoenix-ultimate-v1. Starting parent: 0abeb4250e89814d73fb1d9465d1754620d5bc19. Read the current branch tip for latest SHA.
Backups: backup/profile-before-rebirth and backup/profile-2026-12-15-1357-ist (both at original production SHA).
Previous design: design/phoenix-rebirth, PR #1, leave unchanged.

## Objective
Create an original animated editorial profile focused on Abdullah's public projects; use AI as development tool, not aesthetic. No merge or deployment without explicit approval. Preserve every asset and branch. See ROLLBACK.md, DESIGN_RESEARCH.md, DEVELOPMENT_PROGRESS.md.

## Current checkpoint
Audit and reference source research done; no redesign assets added yet. Choose from three prototypes, favor an illustrated editorial direction. Next inspect source SVGs and project metadata; develop and validate assets, then commit checkpoint. Use native links, static meaningful frames and reduced-motion CSS; do not invent data or claim browser tests without performing them. For real stats use public-only data and document limitations. Scheduled actions run from default branch only after approved merge. Keep generated art separate. Update this file at each milestone and open draft PR, never merge.

## Tests
Check XML, reference paths, size, safe external links, inspect static and animated renders at specified widths and themes, confirm reduced motion; document any missing tests. Do not publish private information.


## Checkpoint 2
Parent checkpoint: 0beceb0c7ca02396cc38518a22044c9189b80f43. Branch tip is the latest commit; use GitHub History to identify this checkpoint. Read PROFILE-DESIGN.md for the chosen editorial design and previews/ for alternatives. Visible art under assets/ultimate; all earlier assets intact. Source project descriptions verified. Next implement honest public activity data and validation, run browser tests if possible, update docs and create draft PR. Do not treat deployment URLs as tested; portfolio homepage and README differ. Main and backups unchanged.

## Checkpoint 3
Parent checkpoint: a553baa21733d6ee376c4dd53562620e31f1279c. Real public selected-repository activity snapshot committed, along with the standard-library scripts. Read data/PUBLIC-ACTIVITY.md for counts and date range. Use python scripts/refresh_activity.py --offline and python scripts/validate_profile.py from root. Future network refresh uses public REST, pagination, matching author and date; no tokens or private details stored. Workflow and QA remain open. Main and backups untouched.

## Checkpoint 4
Parent efaa377c779b10fa6df80be224fd8ac6de1eb875. Read QA.md for exact local tests and remaining checks. Daily workflow configured at .github/workflows/profile-artwork.yml: only main refresh can commit; preview job validates offline. If workflow upload or run is blocked, inspect permissions and record status, do not change production. Before final approval check actual GitHub branch preview at all widths, confirm remaining animations and demo URLs, ensure offline generator reproduces, and review contribution scope. Main and both backups must remain intact. Do not merge either PR without explicit approval.

## Checkpoint 5
Parent tip dd23220de2742e2cc8a1274f94898bff9687e6e9. Offline generator and representative local browser tests passed as detailed in QA.md. Draft review is the next step. GitHub renderer/playback for all sections, demo URL status and workflow runs are still unverified. Compare branch with main before merging and seek explicit approval. Do not delete backup or design branches.

## Checkpoint 6
Parent 65727a684ed0d4fdb3c7a9aa17d4cf7980d63781. Added remaining TechPicks illustration, toolkit map, refined motion and metadata ledger; all in assets/ultimate and data. The anonymous refresh will update the ledger as well as activity. Full browser test next. Current draft review: https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/pull/2. Do not merge without explicit approval.
