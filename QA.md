# Design and QA audit

## Design decisions

The original brief required originality rather than an amalgam of reference profiles. Chosen direction: Field Notes from Meridian, an editorial opening with original emerald bird and a warm ink/paper palette. It is intentionally not a fake futuristic OS.

| Section | Anti-template decision | Audit |
| --- | --- | --- |
| Hero | Reuse original detailed bird; restrained serif typography; asymmetrical desktop and vertical mobile variant. | Local light desktop and dark mobile stills inspected; meaningful static state. |
| Meridian | Existing city art cropped to a wide illustration rather than another identical card. | Original scene preserved; source checked; browser playback not yet tested. |
| Sound | Illustrate actual opposite workflows with waveform, timing cues and script; avoid stats or generic badge rows. | Source structurally checked; browser playback not yet tested. |
| Cursor | Pointer/target choreography, not a fake interactive control. | Local Chromium motion and reduced-motion behavior verified; still inspected. |
| Film | The moving frames represent a scroll-scrub sequence; explicitly not actual portfolio footage. | Source structurally checked; browser playback not yet tested. |
| Voice | Simple, meaningful speech pipeline; correct route after visual review to avoid crossing labels. | Local Chromium initial version rendered and animated; corrected source to be retested. |
| Activity | Actual dated public commit entries drive skyline heights; no invented streaks or counts. | Data from seven public repository endpoints; source checked; exact full-profile contribution graph unavailable. |

No generic HUD, badges, artificial online state, invented qualifications, random particles, glowing dividers or duplicated project cards. TechPicks remains a concise text entry rather than adding decoration for its own sake. Essential descriptions are Markdown. Mobile diagrams have small nonessential in-image labels; the surrounding text explains their meaning.

## Tests executed

- Confirmed main and both backup refs at original production commit prior to editing.
- Confirmed seven featured repositories public/unarchived and read their README sources.
- Checked ten README image sources against the Git tree; all existed. Initial image payload from tree sizes ~43.5 KB for one hero variant plus other images; all alternate hero sources combined ~70.5 KB before the small voice adjustment. This excludes Markdown, GitHub chrome and HTTP overhead.
- Source tag balance, internal URL/ID references, script/external-source absence and reduced-motion declarations checked for 14 new/prototype SVGs. This is a structural check, not a full XML parser for every asset.
- Exact Git blob hashes matched for all four locally reconstructed hero variants, cursor and original voice SVGs. Parsed those six files with Python XML parser.
- Offline Chromium harness using actual hero variants plus cursor and voice illustration: 320, 375, 390, 430, 768, 1024, 1440, 1920 px, both themes. Correct picture source selected, images loaded and no horizontal overflow in 16 combinations.
- Chromium inline SVG computed styles changed over time for hero (desktop light and mobile dark), pointer and voice route; reduced-motion setting disabled those animations; text bounding boxes within each viewBox. This verifies representative motion, not every entire loop or actual GitHub-rendered animation.
- Inspected light desktop and dark mobile screenshots. Noticed voice route crossing labels; corrected route between label positions.
- Public author-filtered commit API responses for Nov 15–Dec 14 UTC had 18 matching entries over 3 days, each repo under the first 100 results.

## Open QA gates

Full GitHub-rendered profile and demo HTTP access unavailable from this environment; local file navigation blocked and GitHub DNS unavailable in the execution container. Used offline data-URI test harness instead. Complete visual playback and whole-profile responsive QA, visual tests for remaining assets, full contribution graph and scheduled refresh execution remain outstanding. Do not merge until Abdullah reviews the actual GitHub draft preview. The source-only statistics generator uses public REST without a token; if rate-limited it fails without publishing. No live deployment enabled.

## Final representative local retest
- Exact SHA match for corrected voice SVG (94997411a7599bfd34e879eef59a57f48c654c3c), snapshot JSON, generator source, regenerated skyline and accessible summary. Python generator reproduced all three committed generated files byte-for-byte; XML parsing succeeded for the generated art.
- Repeated the local responsive harness (all eight widths, both themes) with corrected voice and actual activity skyline included; 16/16 combinations loaded without horizontal overflow and selected the expected hero variant. Checked computed animation changes and reduced-motion for representative hero desktop/mobile, pointer, corrected voice, and skyline; text bounding boxes remained inside the viewBoxes.
- Inspected updated dark mobile screenshot: voice labels no longer crossed by the alternate route. Remaining small diagram labels on narrow screens are redundant with Markdown/alt descriptions. Local screenshots cover selected sections, not the full GitHub profile.
- Branch comparison against main found no deleted files. Both backups and main verified unchanged. Preview workflow file successfully committed; GitHub reported zero workflow runs at time of query, so CI and scheduled execution are unverified. Production remains untouched.
