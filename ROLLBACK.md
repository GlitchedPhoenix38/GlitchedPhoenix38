# Profile rollback

Production at audit: `a816e24448e26d3479fcce2a558083a90a9d85fd`. Verified 2026-12-15.
- [Original backup](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/tree/backup/profile-before-rebirth) — same production SHA.
- [Timestamped production backup](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/tree/backup/profile-2026-12-15-1357-ist) — same production SHA.
- [Previous experiment](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/tree/design/phoenix-rebirth) — `0abeb4250e89814d73fb1d9465d1754620d5bc19`, PR #1 left untouched.
- [Ultimate development](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/tree/design/phoenix-ultimate-v1) — starts at the previous experiment.

## Reject before publication
Close the ultimate draft PR on GitHub; do not delete the branch. Main remains unchanged. Do not merge PR #1 unintentionally.

## Undo after publication
Open the merged ultimate PR, select Revert (when available), review the new revert PR and merge it. If GitHub cannot create a clean revert, resolve conflicts in a new branch/PR rather than resetting main.

## Restore a specific design
On GitHub, open the desired backup/experiment and inspect README.md and assets. From the current main, create a new restore branch using the branch selector. Copy the desired README contents into that branch using the file editor; use Add file > Upload files for any missing original assets downloaded from the target branch. Restore any workflow changes in the same branch, then open a PR to main and inspect the diff before merging. Original artwork paths are retained. Merely merging an ancestor backup branch will not undo newer changes.

## Automation
If a refresh workflow is later merged, go to Actions, select the workflow, use its menu to disable it. Re-enable via the same menu only after review. A revert PR can remove the workflow and generated assets. Never delete backup branches, rewrite history, or force-push.


## Ultimate preview and refresh files
The current redesign is [draft PR #2](https://github.com/GlitchedPhoenix38/GlitchedPhoenix38/pull/2). Closing it before merge leaves main unchanged. The workflow writes only generated activity JSON, summary, and animated/static skyline assets on main. Disable Profile artwork in Actions if needed; revert the approved redesign PR to restore the earlier complete tree. Do not merge PR #1 by mistake.
