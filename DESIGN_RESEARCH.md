# Design research — working notes

## Reference profiles (README source review, 2026-12-15)

- [wildanniam](https://github.com/wildanniam/wildanniam): four responsive/theme hero variants; lead with a readable introduction and substantive product outcomes.
- [pedrocatalao](https://github.com/pedrocatalao/pedrocatalao): generated theme-specific analytics; adopt repository-owned data art, not the four-card layout.
- [Jenesyx](https://github.com/Jenesyx/Jenesyx): self-generated ASCII identity and daily contribution art; keep only the principle of an unmistakable signature and independent generation.
- [andriidrok1](https://github.com/andriidrok1/andriidrok1): concise project descriptions and self-rendered data; preserve readable text instead of replacing everything with SVG.
- [aw-snap](https://github.com/aw-snap/aw-snap): a time-aware globe and link interactions; adopt honest periodic updates, not visitor tracking or server-dependent pet.
- [13rianVargas](https://github.com/13rianVargas/13rianVargas): consistent gold/ivory/black accents and custom assets; limit our palette without repeating badges or panels.
- [moiz-codez](https://github.com/moiz-codez/moiz-codez): ecosystem and timeline graphics; tie our graphics to concrete project workflows instead of invented telemetry.
- [Original profile](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/tree/main): emerald phoenix, Meridian City, local audio tools, cursor experiments and personal, specific writing. These already supply a real artistic identity.
- Previous experiment: repeating 48% panels plus duplicate original illustrations make work appear twice; dense numbered sections and decorative index compete with the projects.

## Motion and creative direction
[SVGator motion principles](https://www.svgator.com/blog/motion-design-basics-guide/) and [organic motion](https://www.svgator.com/blog/motion-graphic-design-tips-and-tricks/) suggest staggered action, anticipation and follow-through. [Miranda Paper Portfolio](https://www.globalwebdesignawards.com/sites/miranda-paper-portfolio) demonstrates that editorial typography and a coherent material metaphor can be more distinctive than a dashboard. [GitHub picture syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) supports theme variants; [MDN reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) informs motion fallback.

These are source observations, not claims of rendered playback testing. Additional library/source review and visual testing remain open.

## Three directions to prototype
A. Field notes from Meridian — illustrated editorial opening; retain the emerald bird; an engraved city, sound and interface studies.
B. Workbench — paper/ink diagrams of actual software pipelines; no fake boot logs or terminal diagnostics.
C. Night atlas — constellations derived from real contribution dates; no fake stars/data.

Preference: A with the functional diagrams of B, and C only if real data can drive it. Typography, story and artwork first; no gratuitous badges, glows, floating shapes or duplicate cards.

## Extended source review (checkpoint 2)
Reviewed README sources/excerpts for pretty-github, HsiaoJ0629, VKRT-HTML-to-Overview, Het161, animated-github-profile, ryme.md, svg-readme, ascii-profile-kit, snk, contribution-fx, pacman-contribution-graph, github-profile-3d-contrib, metrics, github-profile-summary-cards, github-cool-readme and live-readme. github-readme-stats README fetch returned 404; no dependency on it. These suggest self-hosted SVG, browser export only where necessary, and real data-driven graphics instead of generic games. We intentionally use no third-party template or art. SVGator's motion design basics and easing guidance support lagging secondary motion and meaningful transition curves; Miranda's paper portfolio supports an editorial material metaphor. GitHub docs distinguish visible private contribution counts from public repository activity. Rendered reference animation playback remains unverified.

## Concept decisions
Three actual SVG studies are under previews/. A uses the existing bird and asymmetry, B prioritizes a functional audio flow, C is an explicitly empty data layout (not fake contributions). The chosen hero is A with project-level B diagrams. Keep the old artwork intact. Remove generic cards, duplicate visuals, fake system labels and arbitrary glowing effects. Do not add decorative motion without a story.


## Additional verification and polish
Read [SVGator's motion design basics](https://www.svgator.com/blog/motion-design-basics-guide/) and [Miranda's portfolio](https://www.niccolomiranda.com/) alongside the [2021 award evaluation](https://www.globalwebdesignawards.com/sites/miranda-paper-portfolio). Easing, secondary action and clear staging inform the refined cue sequence, film holds and phoenix follow-through. Editorial hierarchy remains the primary design choice. GitHub's [profile documentation](https://docs.github.com/en/account-and-profile/concepts/personal-profile) confirms that the README and native contribution history are different profile elements. All public demo URLs and live GitHub rendering were attempted through the browser lookup tool, but could not be accessed. No new external runtime dependency was introduced.
