# Field Notes from Meridian

The previous dashboard was replaced with an editorial profile: warm paper, forest ink, asymmetrical typography, retained original phoenix artwork and a cropped Meridian scene. The original bird path groups are reused rather than replaced. Five new SVG scenes have distinct storytelling: flight, sound processing, magnetic cursor, film transport, voice pipeline. Typography uses system Georgia/Arial; no embedded fonts, remote image calls, fake telemetry or copied art.

Hero has desktop/mobile and dark/light variants via picture; embedded CSS supports reduced motion, with a separate static hero. All essential project information is native Markdown. Single-column images avoid fixed narrow-screen columns. The film and cursor illustrations are demonstrations of concepts, not live interactions.

[Concept A](previews/concept-a.svg), [Concept B](previews/concept-b.svg), [Concept C](previews/concept-c.svg) are runnable SVG studies; choose A, borrow functional diagrams from B, reserve C for real activity data.

Public project READMEs and visibility checked on 2026-12-15. Demo URLs are documented by their repos, but live HTTP playback not yet verified. The portfolio README and repository homepage disagree on deployment URL, so link to source until verified. TechPicks is accurately described as a starter.

## Safety
No production changes. See ROLLBACK.md. Original assets and previous redesign files remain in Git. No new external service. No deployment. A scoped commit skyline uses real public REST data. The complete GitHub contribution calendar was not available through the connector; the native profile link remains. QA pending; do not merge until approved and tested.


## Data art
The animated skyline is a 30-day UTC snapshot of commit entries returned by the API for the seven named public repos, filtered by matching GitHub author and author date. The bar heights share a linear scale; zero days are baseline marks. The moving line reads across the days without altering the data. This is not a contribution-count or streak claim. Data and accessible tables are in data/. The generator uses anonymous public REST requests, stores only counts, validates before replacing files, and preserves the last published data on errors. No PAT needed. Run `python scripts/refresh_activity.py --offline` to reproduce and `python scripts/validate_profile.py` to validate.

## Workflow and preview
A daily 04:37 UTC refresh and manual dispatch are configured; only main may publish generated data. Development-branch pushes run read-only offline validation. The scheduled job is not active until an approved merge. The action is pinned to a verified actions/checkout commit (v4.2.2). See QA.md for source and local-browser evidence and remaining gates.


## Final refinements
TechPicks now has a compact responsive editorial layout study rather than another project dashboard. The shared-toolkit diagram shows project relationships, not fake skill scores. Audio cue timing is staggered; the speech waveform opens after the script trace. Film movement pauses on frames and returns with easing. Cropped legacy labels were removed only from the adapted Meridian scene. The accessible data ledger includes primary language, public stars and forks of the seven selected repositories (not all account activity). No changes to original files or unrelated repositories.


## Accessibility and final review
The embedded-image reduced-motion behavior observed in Chromium required explicit static picture alternatives. All artwork has a matching static copy; STATIC.md provides a guaranteed static source path independent of preference. Refresh regenerates both skyline versions. Secondary artwork uses its native width on desktop rather than stretching every diagram to the hero width. Full local review is documented in QA.md. Actual GitHub-hosted rendering, demo HTTP and workflow execution remain external checks; no merge without explicit approval.
