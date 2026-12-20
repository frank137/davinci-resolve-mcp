# DaVinci Resolve MCP Server — Agent Instructions

This is the canonical short operating brief for AI coding agents working in this
repository. Keep it durable: do not duplicate version numbers, tool counts,
kernel-action counts, release notes, or long reference tables here.

## Non-Negotiable Source Media Safety

Never modify, transcode, convert, proxy, relink, replace, or create derivatives
of source media unless the user explicitly asks for that exact operation.

Analysis workflows may read source media, but file outputs must go to sidecar
files, session scratch space, or the configured
`davinci-resolve-mcp-analysis` project root. Resolve-target analysis should run
visual analysis, transcription, metadata writeback, and Media Pool marker
writeback by default unless the user opts out; those writes are Resolve project
database changes, not source-media changes. Preserve the chain from camera
original to final delivery.

When the user has not named an analysis root, use a dedicated `Analysis/`
subdirectory inside the primary footage folder for that project, following the
established Richmond/London convention. Pass the explicit `analysis_root` and
`allow_source_subdirectory=true`; never reuse a saved preferred analysis root
from a different project. For footage spanning several folders, use the lead
folder identified by the user and record that choice in the current edit
manifest. If no primary folder can be determined safely, ask before persisting.

See `docs/guides/media-analysis-guide.md` for the full source-safe workflow.

## Portable Editing Context

Keep a concise `HANDOFF.md` in the current editing project's `Analysis/`
directory on the media drive. Read it and the current edit manifest before
resuming work, including in a new chat or on another computer. Create the
handoff if it is missing and refresh it at the end of each project turn.

Record the latest user decisions, current Resolve project and timeline names,
completed work, review or approval status, and the next step or blocker.
Link to the edit manifest and relevant review files using project-relative
paths. Keep exact source ranges and timeline IDs in the manifest. Update the
handoff in place, preserve decisions that still apply, and keep transcripts
and credentials out of it.

## Finished Export Folder Convention

Before finished-video export, activate each intended timeline before reading
track state. Require its expected overlay track/clips to be enabled and their
generated media files to exist; fail rather than silently exporting missing
graphics. Still/grade-preview capture must activate the timeline before saving
track-enabled flags and restore those flags before switching away. Inactive
timeline state reads can be incorrect on this user's Resolve build.

Use actual video frames for this user's thumbnails, with typography and
non-generative colour/layout adjustments. Do not reconstruct or alter the scene
with generative AI unless explicitly requested.

Default finished-video delivery to high-quality H.265/HEVC in MP4, preserving
native frame rate and approved timeline resolution. Use ProRes masters only
when explicitly requested; "full quality" alone does not override this default.

Put authorized finished-video exports in an `Exports/` directory inside the
project's primary footage folder, following the bicycle/Richmond convention.
For multi-folder rides, use the same lead folder as `Analysis/`. Keep finished
videos directly in `Exports/`; thumbnails and publishing text can live in
`Exports/Thumbnails/` and `Exports/Text/`. Keep analysis, render plans and logs
in `Analysis/`. Never overwrite an existing delivery without authorization.

## LRF / Proxy-First Creative Decisions

For ride overlay requests, use `docs/overlay-standard.md` in the `ride-overlay`
repository. Record explicit user overrides in the ride's `Analysis/` configs.
Ask for unspecified journey-bar labels and other user-facing wording before
rendering; do not invent labels or infer approval from route geography. Reuse
wording already approved for the current ride.
Agree journey places and stage timestamps before rendering; reset the bar per
stage using FIT distance, leaving the distance gauge cumulative.

For ride-overlay iterations, save declarative review configs under the ride's
`Analysis/` directory, including place labels, explicit clock/edit references,
creation timestamp, quality/resolution, layout and output destinations. Reuse
the renderer instead of authoring a new script per revision. Start requested
renders in the background, report output/log/status paths, then end the chat;
do not poll unless asked. Never apply review renders to timelines until the
user reviews them and explicitly asks to apply. Rendering does not authorize
finished-video export. A stop request means stop and do not restart that turn.
User-operated jobs can use `render-job --config <job.json> --follow` to launch
detached and watch logs; Ctrl+C stops watching only. `stop-job --config
<job.json>` stops the matching renderer. Map refresh is independently configured
by `render.update_fps` for the whole overlay (25 fps approved); output retains
native FPS. `route.map.update_fps` remains a separate map-only option.

Before rendering final-quality overlays or exporting finished files containing
them, require a low-resolution overlay alignment test against the edited video.
Use a section where the bike is stationary and then starts moving: pause/scrub
around that transition and confirm FIT speed and map position respond when the
visible bike movement begins, within the telemetry's sampling resolution, with
no unexplained lead or lag. Check each distinct camera/FIT clock pairing used
in the edit. Record the tested video timecodes, clock offsets and review result
in Analysis; resolve any mismatch before final rendering. Repeat after changes
to timing, clock offsets or source-to-edit mapping. Use existing lightweight
media or an explicitly requested low-resolution overlay test; this requirement
does not authorize creating source-media proxies or starting an unrequested
render. User playback review can provide the alignment sign-off.

When an edit already uses lightweight LRF or proxy media and the user wants to
defer full-resolution work, use that existing lightweight media for editorial
decisions and representative framing proposals. This includes crop previews,
shot selection, pacing review, and proposed Short sequences. Do not create new
proxies or derivatives unless the user explicitly requests them.

Treat these as proposal stages unless the user explicitly authorizes LRF/proxy
timeline assembly. Preview approval alone does not authorize conforming media
or proceeding to another stage. Explicitly approved provisional aspect-ratio
timelines may be assembled using existing lightweight media. Conform to the
camera originals before final framing sign-off and before color-profile
verification, grading, overlay-alignment sign-off, delivery QC, or export.
Recheck representative frames after conform because resolution, scaling,
stabilization, lens correction, or source metadata can change the effective
framing even when the recorded field of view appears to match.

When moving from LRF/proxy media to full-quality camera originals, verify the
original main video's native frame rate and preserve it in the full-quality
timelines, generated overlays and export settings unless the user explicitly
chooses another frame rate. Do not silently carry forward a lower proxy/edit
frame rate. Identify any mismatch before conforming; preserve real-time shot
durations, source moments and telemetry synchronization when adapting timelines.
Increasing only the export frame rate does not restore native source motion.

Timeline frame rate and playback frame rate are separate. The playback UI may
already display the desired value while the stored value is different; retype
it and press Save, then confirm the API readback matches. The API cannot write
`timelinePlaybackFrameRate`. Keep the user-corrected project instead of creating
another project with the default playback rate. Do not dismiss this mismatch as
cosmetic or rebuild clips to fix slow playback/deep audio before resolving it.

For this user's editing projects, default to a clean current-only project.
Update/overwrite the existing current timeline in place, preserving its stable
ID whenever supported; do not create a new timeline for every revision.
If replacement is technically necessary, save and verify it, then remove the
superseded timeline. Retain revisions only when the user explicitly requests them.
Keep one current timeline
per deliverable and replace the revision it supersedes. Temporary recovery
copies may exist during a mutation, but remove superseded/archive/test timelines
and history bins after the replacement is saved. Resolve dependencies before
removing generated Analysis assets; retain source media, FIT inputs, active
aliases, current edit/configuration plans and every referenced dependency.

When updating a current timeline, replace its timestamp suffix with
`updated YYYY-MM-DD HH-MM-SS TZ` using the user's timezone. Save and read back
the timeline name, report the exact timestamp, and record it with the stable
timeline ID in the current edit manifest. A new timestamp does not require a
new timeline or retained history copy.

## Media Analysis Defaults Are Mandatory

Do not translate source-safe into underpowered, read-only, no-writeback analysis.
When the user asks to analyze Resolve media, run the requested analysis directly
with visual analysis, transcription, persisted artifacts, metadata writeback, and
Media Pool marker writeback enabled by default. Do not add
`include_visuals=false`, `include_transcription=false`,
`publish_metadata=false`, `timed_markers=no`, `session_only=true`, or
`dry_run=true` unless the user explicitly asks for that opt-out, the target is a
raw file path that cannot receive Resolve project writeback. Vision uses
`host_chat_paths` by default — analyze actions return a deferred payload with
absolute `frame_paths` and a JSON schema; the host chat must read those frames
as local images, produce JSON per the schema, and call
`media_analysis(action="commit_vision", params={clip_id, visual, vision_token})`
to merge the result and trigger metadata + Media Pool clip-marker writeback.
Not completing `commit_vision` leaves the analysis in
`pending_host_vision_analysis` — that is a failure mode, not a success. Users
must explicitly opt out with `include_visuals=false` for a technical-only run.

## Frame-Referenced Color Work

Before applying a grade, look, shot match, LUT, CDL, DRX, or copied grade to an
existing Resolve timeline, inspect representative Resolve-rendered frames for
the target shot or shots. Use thumbnails, contact sheets, Gallery stills, marker
frames, or visual analysis reports written only to scratch/analysis locations.
When the API can safely provide them, compare matched untreated/bypass, current,
and after frames at the same timecodes; restore the previous active version or
node-enabled state after any temporary bypass capture.

Do not grade only from clip metadata, graph availability, or a requested style
label unless the user explicitly asks for a blind/global pass. Preserve or create
a recoverable grade version, and report which frame references informed the
change. Do not describe Resolve's default one-node graph as an existing creative
grade unless active grade tools, LUTs, or other grade state are present.

When the user asks to build on or adjust an existing grade, treat the current
grade as creative work to preserve. Inspect the active grade version and node
graph first, create or switch to a recoverable adjustment version, and make
incremental changes only through supported controls. Do not reset grades, replace
graphs, or apply whole-grade artifacts unless the user explicitly asks for that
semantics.

## Source Of Truth

- Public overview, current stats, and docs map: `README.md`
- Historical release notes: `CHANGELOG.md`
- AI assistant operating reference: `docs/SKILL.md`
- Craft guidance for remote clients: the `knowledge` tool serves
  `.agents/skills/`, `docs/guides/`, and `docs/kernels/` as resolved prose over
  MCP. When you add a skill, guide, or kernel it is indexed automatically — a
  drift guard fails the suite if anything in those directories is unreachable
- Release checklist and validation rules: `docs/process/release-process.md`
- Kernel workflow support maps: `docs/kernels/`
- API coverage and live-test status: `docs/reference/api-coverage.md`
- Blackmagic-facing API gaps/bugs (generated from `api_truth`):
  `docs/reference/api-limitations.md` — when you document a new Resolve API
  limitation, add a `submit`-tagged entry to `src/utils/api_truth.py` and
  regenerate with `scripts/gen_api_limitations.py` (a drift guard enforces it)
- Bundled Resolve API text: `docs/reference/resolve_scripting_api.txt` — refresh
  it by copying the shipped scripting README over it wholesale, never by
  hand-adding the lines you already know about. The file's only value is that a
  diff against it is trustworthy; a hand-patch carries a newer `Last Updated:`
  header while still hiding everything you did not know to look for. That is
  exactly how it sat eight weeks stale at 26 May 2026 while ten documented
  21.0.4 methods went unwired (PR #139).
  **The shipped README moved in 21.1.** `Developer/Scripting/README.txt` is
  gone; the pack is now `README.md`, a typed `DaVinciResolveScript.pyi` (the
  full signature surface, which the old README never carried) and a
  `CHANGELOG.md` of per-version additions. Copying `README.md` over the bundled
  file is still the right refresh, but it renumbers every line — and
  `scripts/audit_api_parity.py`, `tests/test_resolve_bridge.py` and a few dozen
  `resolve_scripting_api.txt line N` comments in `src/` read it. Re-run the
  parity audit and re-anchor those comments in the same change, or leave the
  file at its 21.0 revision and cite the `.pyi` for new work

## Key Paths

- Compound server: `src/server.py`
- Granular server entrypoint: `src/resolve_mcp_server.py`
- Local control panel launcher: `src/control_panel.py`
- Granular implementation: `src/granular/`
- Utilities: `src/utils/`
- Installer: `install.py`
- Tests: `tests/`
- Examples: `examples/`
- Portable agent assets: `.agents/skills/`, `.agents/roles/`, `.agents/hooks/`
- Client adapters: `.claude/` and `.codex/`. Skills are byte-identical in
  `.claude/skills/` (edit either copy, then run
  `scripts/agent-rules/sync_portable_assets.py`); hooks are canonical in
  `.agents/hooks/` with thin shims; `.claude/agents/*` keep their frontmatter
  (tools/model pins) over the shared `.agents/roles/*` bodies

## Common Commands

```bash
python src/server.py
python src/server.py --full
venv/bin/python -m src.control_panel
python install.py
venv/bin/python tests/test_import.py
venv/bin/python scripts/audit_api_parity.py
```

Python 3.10+ is required (the MCP SDK floor). 3.10-3.12 is the lowest-risk range
for Resolve scripting; 3.13/3.14 are accepted and verified on Resolve Studio
20.3.2, but older Resolve builds may fail to connect on 3.13+.

## Development Notes

- Prefer the compound server unless a task specifically needs granular tools.
- Use existing action-dispatch patterns and helper functions before adding new
  abstractions.
- All Resolve-facing temp or export paths should use the repo's safe path
  helpers; do not invent ad hoc temp paths for files Resolve writes.
- For changes touching Resolve behavior, update focused tests and follow the
  live-validation guidance in `docs/process/release-process.md`.
- For docs changes, keep the README concise and move durable detail into
  dedicated files under `docs/`.

<!-- BEGIN GENERATED: domain-routing -->
<!-- GENERATED by scripts/agent-rules/generate.mjs — edit that, not this file. -->
## Domain Routing

Per-domain routers pair the live tools with their offline (advanced-server)
counterparts. Every domain is available on demand in ANY MCP client as a slash
prompt (`/color_grade_workflow`, `/timeline_edit_workflow`, `/conform_workflow`,
`/delivery_workflow`, `/analyze_media`) and as canonical skills in
`.agents/skills/` (Claude Code loads content-complete `.claude/skills/` copies
kept byte-identical by `scripts/agent-rules/sync_portable_assets.py` and its
parity guard). Full per-action depth lives in `docs/kernels/`.

- **Color / Grade** (`/color_grade_workflow`, skill `resolve-color`) — grading, correcting, shot matching, developing looks, or applying/modifying LUTs, CDLs, DRX grades, or copied grades. Live: timeline_item_color. Offline: drx. Depth: docs/kernels/color-grade-kernel.md + docs/guides/color-decision-guide.md.
- **Timeline Edit** (`/timeline_edit_workflow`, skill `resolve-edit`) — cutting, trimming, pacing, duplicating/moving clips, copying ranges, building variants, tightening a cut, or generating an editorial changelist. Live: timeline. Offline: editorial. Depth: docs/kernels/timeline-edit-kernel.md + docs/guides/editorial-decision-guide.md.
- **Conform / Interchange** (`/conform_workflow`, skill `resolve-conform`) — importing/relinking editorial, checking a conform against a reference, repairing reversed/retimed subclips, tracing grades across a re-conform, or QCing a conformed timeline. Live: timeline. Offline: conform. Depth: docs/kernels/timeline-conform-interchange-kernel.md.
- **Delivery / Deliverable QC** (`/delivery_workflow`, skill `resolve-delivery`) — preparing render jobs, validating render settings, QCing a finished render vs spec, building render manifests, expanding texted/textless/stems deliverables, verifying media ingest, or producing a provenance/episode report. Live: render. Offline: deliverable. Depth: docs/kernels/render-deliver-kernel.md.
- **Fusion Composition** (`/fusion_workflow`, skill `resolve-fusion`) — building or editing Fusion comps — titles, motion graphics, VFX, merges, masks, trackers. Live: fusion_comp. Offline: fusion. Depth: docs/kernels/fusion-composition-kernel.md.
- **Audio / Fairlight** (`/audio_workflow`, skill `resolve-audio`) — setting audio properties, syncing audio, isolating voice, generating subtitles, planning Fairlight tracks/buses, checking loudness, routing buses, or splitting/trimming/converting audio. Live: timeline. Offline: audio_plan. Depth: docs/kernels/audio-fairlight-kernel.md.
- **Media Pool / Ingest** (`/media_pool_workflow`, skill `resolve-media-pool`) — importing media, building multicam timelines, organizing/relinking clips, normalizing metadata, or verifying/inventorying a card before ingest. Live: media_pool. Offline: media. Depth: docs/kernels/media-pool-ingest-kernel.md + docs/guides/multicam-setup-guide.md.
- **Media Analysis** (`/analyze_media`, skill `resolve-media-analysis`) — reading or analyzing source media (technical, visual, or transcription) to inform Resolve actions. Live: media_analysis. Offline: media. Depth: docs/kernels/README.md + docs/guides/media-analysis-guide.md.
<!-- END GENERATED: domain-routing -->
