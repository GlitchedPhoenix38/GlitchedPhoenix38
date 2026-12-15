# Final design and QA audit — Field Notes from Meridian

## Editorial direction and anti-template audit
The design uses original emerald phoenix and Meridian art, a warm ink/paper palette, calm serif typography and real project stories. No invented system status, decorative badges, generic HUD, artificial streaks, neon overlays, stock illustrations, or random particles. The hero and city lead at full width; smaller technical figures retain their native maximum widths on desktop and scale on mobile, reducing unnecessary scrolling. Every essential project description and link remains native Markdown.

| Section | Decision and audit |
| --- | --- |
| Hero | Original detailed bird adapted to an editorial composition, wing/tail follow-through and one typography entrance. Four theme/size variants. Static version remains complete. |
| Meridian | Wide city scene and purposeful scarf, birds and haze motion, based on the user's existing art. Off-canvas legacy labels removed; original file untouched. |
| Sound | Two inverse real workflows in one illustration; staggered subtitle cues and script-to-speech waveform expansion. Avoids duplicate cards. |
| Cursor | Magnetic pointer/target study, with a native link to the real lab; never claims image-level interactivity. |
| Film | Eased frame transport and holds illustrate scroll scrubbing; not represented as real site footage. |
| Voice | Concrete Mustaqeem speech pipeline with local/offline details; corrected alternate route to avoid crossing labels. |
| TechPicks | A compact desktop/mobile editorial reflow study, not a fake screenshot or review. |
| Toolkit | Three actual project/technology connections, not invented skills or telemetry. |
| Activity | Date-based selected-public-commit skyline with honest scope, accessible daily and repository tables, primary-language/stars/forks ledger. Native full contribution calendar linked. |

## Executed checks — 2026-12-15
- Main and both backups verified at original production SHA; existing experiment and original assets retained.
- Seven featured repository metadata and README sources verified public; public commit endpoint results: 18 matching entries, three active days (2026-11-15 through 2026-12-14 UTC). Metadata snapshot 2026-12-15. Counts are selected default-branch entries, not full account contributions.
- Exact Git blob SHA matches for the full README and all visible animated/static image sources reconstructed locally; final README layout and image sources tested in the offline Chromium harness. All 24 image sources parsed as XML, and every visible SVG text bounding box remained inside its viewBox. Earlier source checks passed on the prototype and preserved artwork inventory.
- Whole README rendered using actual repository SVG data URIs and a local Markdown renderer: 320, 375, 390, 430, 768, 1024, 1440 and 1920 px; light/dark; ordinary and reduced motion. All 32 combinations loaded nine visible images, selected the expected hero and animated/static sources, had descriptive alt text and no horizontal overflow. Final four full-page screenshots produced and inspected at 390 and 1440 px; this is a local approximation of GitHub's content column, not a live GitHub screenshot.
- Sampled four deterministic animation phases for each of 12 animated sources. All changed visually; all 12 explicit static sources stayed unchanged. All text stayed within the SVG bounds and reduced motion disabled inline CSS animations.
- Image-embedding test caught a real issue: Chromium did not propagate the emulated reduced-motion preference inside SVG image documents. Added explicit picture sources for every asset, and a complete STATIC.md fallback that is static regardless of visitor preference. Repeated responsive tests and tested all 24 files as actual embedded images at 0, 3.2 and 6.4 seconds in normal-motion mode: exactly the 12 animated images changed pixels; all 12 static images remained pixel-identical. This is evidence of playback and static behavior, not a proof of every frame or browser engine.
- Reproduced the activity JSON, animated skyline, accessible summary and static skyline offline; SHA checks matched the committed generated files. Generator and validation scripts use standard library only. Source-based validator also checks local images, IDs and budget.
- Raw image payload: at most 47,570 bytes for an animated view, 48,623 bytes for a static view; all 24 alternative sources together 150,416 bytes (excluding HTTP and GitHub chrome). Well below 2 MB target. No external image service.
- Reviewed actual final light/dark mobile/desktop stills. Reduced secondary diagram widths on desktop; mobile stays within its column. No cropped visible text, duplicated project cards or fake stats. Some diagram captions are small at 320 px but have redundant native text or alt descriptions. Added motion-free link at the top.

## Remaining external verification (not claimed passed)
- GitHub-rendered profile, GitHub sanitizer/picture behavior, other browser engines, and actual live demo pages cannot be reached from available browser/network environment. The demo URLs are documented in project sources; portfolio deployment URL conflict remains, so link to the verified repository instead. The local preview is not the actual site.
- Full GitHub contribution calendar unavailable through connector/browser; use native calendar link rather than reconstructing private/unknown activity. No fake counts.
- Scheduled/manual refresh cannot be live-tested before merge; the read-only preview workflow passed both push and pull request validation on the code-bearing commit (see confirmed runs below). Main write job is gated to schedule/manual dispatch on main; no credentials embedded, pinned checkout, non-force push, validated changes only. Public REST errors fail without publishing.
- PR #2 is a draft for review. User approval is required before merge. PR #1 remains unchanged.

## Confirmed GitHub Actions validation
At code-bearing commit `265ec2e837ac62d855886295974cc00b7de172f2`, both [push validation](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/actions/runs/49503822557) and [pull request validation](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/actions/runs/49503831672) completed successfully. Job details confirm the Validate and reproduce offline step passed, including full-tree XML and deterministic generated/static files; the main-only refresh job was skipped as intended. Live scheduled/public network refresh remains untested until an approved merge. This follow-up checkpoint changes documentation only.
