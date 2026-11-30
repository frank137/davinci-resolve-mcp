---
name: house-style
description: The editorial and finishing preferences this project's work is judged against — cut rhythm, shot selection, delivery conventions, and the corrections that have already been given. Load before assembling, restructuring, or refining any cut so the same note does not have to be given twice.
user-invocable: false
---

# House Style

The craft guides in `docs/guides/` describe editing in general. This file
describes **how this editor wants it done** — the accumulated, specific
corrections that would otherwise have to be repeated every session.

Read it before any edit task. Append to it whenever a correction is given.

## The capture protocol

This file is only worth what gets written into it. When the user corrects an
editorial decision — rejects a cut, changes a shot choice, adjusts a duration,
says "not like that" — do not just fix it. Fix it, then add the rule here.

A useful entry has three parts:

- **The rule**, stated as an instruction, not an observation.
- **Why**, in the user's terms — what it was in service of.
- **The trap**, if there is one: what makes it easy to get wrong.

Write rules that are falsifiable. "Cut on motion" is a rule; "make it feel
dynamic" is not. If a correction is one-off and situational, it does not belong
here — this file is for what generalizes.

When an entry turns out to be wrong or too broad, edit it. A stale rule
confidently followed is worse than no rule.

---

## Pacing and rhythm

<!-- Hold lengths, when to cut early, what "too long" means for this material. -->

- Limit every stationary traffic-light wait to a maximum of five seconds.
  Keep the approach and useful
  filtering; atmospheric lights alone do not justify a long stationary wait.

- Shorts must contain no stationary waits. Use moving filtering, approaches,
  landmarks and ride-throughs; the five-second allowance applies only to the
  main film. Verify motion before including a short's source range.

- For this London ride edit, remove footage above 24 mph using verified FIT
  timing where available and dashboard readings elsewhere. Record gaps in
  verification explicitly; sparse dashboard samples cannot certify every frame.

- Let a strong ride assembly reach roughly 15 minutes when visually distinct,
  atmospheric stretches earn the extra time. Do not compress it to a shorter
  target merely for numerical neatness; longer clips are welcome when forward
  motion, rain, traffic interaction, or a landmark keeps developing.

  Why: the viewer should experience the night ride rather than only see a
  highlight montage. The trap is retaining uneventful road simply because the
  source is continuous; duration still has to be earned on screen.

- Preserve complete moving turns and crossings at landmark and bridge junctions.
  Remove traffic-light waits separately, and shorten connecting straights before
  trimming the junction itself. Why: the turn and crossing establish the route;
  a straight near a bridge does not show the bridge junction.

- Check traffic-light lulls visually even when FIT reports slow movement.
  Remove near-static creeping when it plays as a wait. The trap is treating a
  nonzero speed sample as proof that the shot contains useful action.

## Shot selection

- For the London main film's 16:9 framing, retain only the top of the dashboard
  near the bottom edge and bring back more monuments and sky. Why: keeping the
  full dashboard made the crop too low and road-heavy. Do not lower an entire
  shot to retain the full display during a brief head turn; camera movement can
  naturally take the dashboard out of view. This supersedes full-dashboard
  priority.

- Start portrait filtering crops centred and move sideways only as needed after
  reviewing the composition. Keeping left-side traffic visible does not justify
  pushing the riding line to the frame edge. Why: a strong left bias made the
  London filtering Short feel too far to the side; the user requested a simply
  centred view for comparison.

- Filtering Shorts must show the rider advancing past queued same-direction
  vehicles visibly on the rider's left. Oncoming traffic alone, following a
  vehicle, and ordinary open-road riding do not qualify. Keep the complete pass
  through trucks and tight traffic gaps, then cut as the queue clears.
  Why: the subject is actual filtering, not merely riding in traffic.

<!-- What earns a place in the cut; what gets dropped even when it's a good shot. -->

- Verify landmark identity before labelling arrival footage. For this project,
  the user identified 0007 as the Harrods stretch and 0008 as the Oxford Street
  Christmas-light arrival; do not substitute one for the other.

- When two ride moments are editorially comparable, prefer the source range
  with verified FIT telemetry coverage. Image, action, atmosphere, and pacing
  remain the primary tests; FIT availability is a tie-breaker, not permission
  to keep an otherwise weaker shot.

  Why: telemetry-supported moments can carry the ride-overlay treatment later
  without sacrificing the cut. The trap is assuming a FIT file covers every
  clip in its folder — verify timestamp overlap before selecting on that basis.

- Give location-defining arrival moments enough screen time to register,
  especially illuminated storefronts, landmark lighting and colour reflected
  on wet roads. Preserve the developing approach and arrival rather than
  cutting away as soon as the location first becomes recognisable.

  Why: the atmospheric destination reveal is part of the ride's payoff. The
  trap is judging only by forward motion and discarding visually rich urban
  detail because traffic temporarily slows.

## Cut points

<!-- Cut on motion vs on rest, handles, how much air before and after a beat. -->

_Not yet captured._

## Structure and openings

<!-- How a piece starts, what the first frames have to do, how it lands. -->

- Keep each ride and travel direction leg coherent. For paired outbound/return
  footage, order the outbound material chronologically, then the return material
  chronologically; finish one dated ride before starting the next. Do not
  intercut outward and return legs simply to vary the scenery.

  Why: direction changes make a continuous ride feel geographically confused.
  The trap is treating visually compatible London night footage as
  interchangeable when its journey direction and capture date establish the
  story structure.

## Rejected by default

Things not to add unless explicitly asked. Seeded from the rough-cut deliverable
contract in the `resolve-rough-cut` skill, which exists because this work gets
thrown away:

- Titles, captions, and text cards
- Transitions (an assembly is hard cuts)
- Effects and speed ramps
- Music beds
- Grading on a cut that was asked for as an assembly

## Delivery conventions

<!-- Aspect ratios, timeline naming, versioning, where renders go. -->

_Not yet captured._

---

## Where personal grading taste lives

Colour and look preferences are **not** kept here — this file travels with the
repository. Grading taste lives in the user-level `colorist-assistant` skill and
in persistent memory. Load those for look selection, grade transfer, and the
Resolve API traps around them.

If any entry below would be specific to one person rather than to this project's
work, it belongs in the user-level skill instead, and this file should be
gitignored rather than committed.
