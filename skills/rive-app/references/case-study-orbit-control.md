# Orbit Control browser-authoring case study

## Contents

- Brief
- Build record
- Verified evidence
- Failure recovery
- Honest boundary
- Reuse checklist

## Brief

Create an original telemetry control in the logged-in Rive web editor, using native editor shapes rather than a mockup. The repository screenshot must demonstrate real work performed with this skill and must not expose account details.

Acceptance criteria:

- dedicated Rive file and artboard;
- coherent dark telemetry visual with status, core, progress, and controls;
- at least one intentional keyed animation;
- stable names for runtime-relevant objects;
- privacy-safe editor screenshot;
- exact limitations recorded.

## Build record

| Entity | Value |
| --- | --- |
| File | `Orbit Control - Skill Showcase` |
| Artboard | `OrbitControl` |
| Artboard size | `220 x 460` |
| Animated object | `EnergyCore` |
| Supporting object | `OrbitalCore` |
| Timeline | `pulse-loop` |
| Loop behavior | Loop |
| Scale keys | frame 0: 100%; frame 20: 112%; frame 40: 100% |
| State machine | `State Machine 1` (default) |
| Default state | `pulse-loop` |
| State timeline | `pulse-loop` |
| View Model | `OrbitControlVM` |
| Instance | `Instance 1` |
| Property | `active`: Boolean, default `false` |

The composition was authored with native rectangles and ellipses. It uses a dark navy background, a live-status chip, abstract title/subtitle bars, a two-layer energy core, a telemetry card, a signal-progress bar, and three color-coded controls.

## Verified evidence

The saved editor evidence captures show:

- the named Rive file and `OrbitControl` artboard;
- the finished visual on the stage;
- `EnergyCore` and `OrbitalCore` hierarchy rows;
- the selected looping `pulse-loop` timeline;
- the playhead at frame 20;
- the `EnergyCore` animation row.
- the default state machine's Entry connection to the `pulse-loop` state;
- the selected state's Inspector target of the `pulse-loop` timeline at `1x` speed;
- active preview mode, shown by the pause control and highlighted state node;
- `OrbitControlVM.active` as a Boolean on `Instance 1` with a `false` default.

This is sufficient evidence for native editor authoring, keyed timeline work, default state-machine playback, and a minimal View Model schema. It is not runtime evidence.

## Failure recovery

An original SVG design source was prepared first. The Rive canvas Upload command did not expose a usable browser file-chooser event, and no asset row appeared. The import was therefore treated as failed. The composition was recreated with native Rive shapes, with visual checks after every creation and style change.

Other recoveries:

- a drag performed with the wrong tool moved the artboard; its original `X 38`, `Y 25` position was restored through Inspector fields;
- a failed text-edit attempt produced a stray object; it was removed through the contextual Delete command after keyboard deletion did not work;
- the playhead was moved through the time popover because the period shortcut did not advance while focus was ambiguous.
- the state-machine graph was raised to 100% zoom before selecting its state node; the Inspector then exposed the exact timeline target and speed;
- a rename shortcut acted on the wrong canvas focus, so the generic state-machine name was retained instead of claiming an unverified rename;
- the View Model and its Boolean were renamed in separate, visibly selected hierarchy rows to avoid repeating that focus error.

## Honest boundary

Not verified:

- the default `State Machine 1` retains its generic name even though its Entry, state, timeline target, and preview were verified;
- `OrbitControlVM.active` is defined and available on `Instance 1`, but no listener, visual data binding, or semantic action consumes it yet;
- no `.riv` runtime export or target-runtime integration was tested;
- no device, screen-reader, reduced-motion, or performance test was run;
- a small number of decorative shapes retain generic editor names because they are not runtime-addressed.

Do not describe this artifact as production-ready or fully interactive. It is a real editor-authored visual, timeline, state-machine, and minimal View Model case study.

## Reuse checklist

- [ ] Start in a dedicated file.
- [ ] Name the file and artboard before drawing.
- [ ] Verify the active tool through the hierarchy after the first shape.
- [ ] Name every runtime-addressed object immediately.
- [ ] Key the default pose before changing the playhead.
- [ ] Set the timeline loop/one-shot intent explicitly.
- [ ] Capture the editor panel that proves the claimed work.
- [ ] State which interaction, data, runtime, accessibility, and performance layers remain untested.
