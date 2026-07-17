# Research and release checklist

Legend: `[x]` complete, `[~]` materially covered but still time-sensitive, `[ ]` not complete.

## Live Rive exploration

- [x] Connect to the already-authenticated in-app Rive Editor.
- [x] Complete the blocking Home onboarding tour.
- [x] Inspect the top-level editor Home, workspace navigation, and learning surface.
- [x] Inventory the ten visible first-party learning tracks.
- [x] Inspect lower Home content and Marketplace example surface.
- [x] Observe the external-resource/select behavior of tutorial and Marketplace cards.
- [x] Capture the displayed editor beta version for provenance (`0.8.5165` on 2026-07-17).
- [x] Produce a privacy-sanitized learning-catalog image for the repository.
- [x] Inspect the full first-party Quick Start video chapter map and project-file link in the logged-in browser.
- [ ] Re-run the live catalog survey when Rive changes the learning cards or editor navigation.

## Real showcase artifact

- [x] Define screenshot acceptance criteria: real Rive work, visible editor evidence, no account details, honest claim boundary.
- [x] Create the dedicated `Orbit Control - Skill Showcase` Rive file.
- [x] Create and name the `OrbitControl` artboard at `220 x 460`.
- [x] Author the telemetry composition with native Rive rectangles and ellipses.
- [x] Name the runtime-relevant `EnergyCore` and `OrbitalCore` objects.
- [x] Create the `pulse-loop` timeline.
- [x] Key `EnergyCore` scale at frames 0/20/40 as 100%/112%/100%.
- [x] Set the timeline to loop and verify the frame-20 pose.
- [x] Capture a privacy-safe editor screenshot that proves stage, hierarchy, timeline, playhead, and keyed object.
- [x] Replace the repository hero with the real editor-authored screenshot.
- [x] Preserve the original SVG concept and document that its browser upload was not verified.
- [x] Add a worked case study with failure recovery and evidence boundaries.
- [x] Verify the default state machine entry is wired to a `pulse-loop` state targeting the `pulse-loop` timeline.
- [x] Test state-machine playback and capture the active preview state.
- [x] Add the `OrbitControlVM` View Model with an `active` Boolean property and bound `Instance 1`.
- [ ] Rename the default `State Machine 1` when a focus-safe editor rename path is confirmed.
- [ ] Add a listener, semantic action, responsive Layout, reduced-motion behavior, and runtime integration in a future full capstone.

## Tutorial curriculum coverage

- [x] Quickstart Tutorial.
- [x] Scripting.
- [x] Responsive Layouts.
- [x] Data Binding.
- [x] Vector Feathering.
- [x] Design Mode vs Animate Mode.
- [x] State Machine.
- [x] Animation Mixing.
- [x] Events.
- [x] Run Anywhere.
- [x] Define a practical completion gate for every track.
- [ ] Repeat hands-on gates after major Rive editor releases and record changed behavior.

## Official documentation map

- [x] Use the official `llms.txt` index to enumerate editor, scripting, runtime, and integration docs.
- [x] Cover interface, artboards, paths, assets, text, components, hierarchy, revision history, and best practices.
- [x] Cover timelines, keys, easing, draw order, mixing, rigs, constraints, clipping, solos, and feathering.
- [x] Cover state machines, listeners, View Models, instances, properties, bindings, converters, lists, and migration.
- [x] Cover Layouts, scrolling, N-slicing, semantics, screen readers, and reduced motion.
- [x] Cover Luau scripting, protocols, inputs, data access, debugging, unit tests, GPU, and WGSL.
- [x] Cover runtime export, feature support, renderer choice, assets, caching, lifecycle, and performance.
- [x] Cover Web, React, React Native, Flutter, Apple, Android, Unity, Unreal, C++, and embeds.
- [~] Refresh time-sensitive versions, renderer support, and early-access status at the moment of use.

## Skill implementation

- [x] Initialize with the canonical `skill-creator` scaffold.
- [x] Keep `SKILL.md` under 500 lines and use imperative instructions.
- [x] Put all trigger conditions in the frontmatter description.
- [x] Route detailed material through one-level references.
- [x] Add browser-specific Rive editor operation guidance.
- [x] Require a stable designer-developer runtime contract.
- [x] Add a dependency-free runtime-contract generator.
- [x] Add current official-source routing for volatile facts.
- [x] Generate `agents/openai.yaml` with a `$rive-app` default prompt.
- [x] Run canonical `quick_validate.py` after final edits.
- [x] Run an independent browser-authored forward task and iterate on observed failures.
- [x] Document canvas file-chooser failure recovery, focus-safe playhead editing, and screenshot evidence calibration.

## Repository quality

- [x] Clear README with purpose, capability matrix, install, usage, validation, maintenance, and disclaimer.
- [x] Privacy-safe visual asset.
- [x] MIT license with third-party asset clarification in README.
- [x] Contribution guide.
- [x] Dependency-free repository validator.
- [x] Unit tests for the runtime-contract generator.
- [x] GitHub Actions validation workflow.
- [x] `.gitignore` and clean repository layout.
- [x] Run validation and tests locally.
- [x] Initialize Git, inspect the exact diff, and commit intentionally.
- [x] Create the public GitHub repository and push `main`.
- [x] Verify public repository reachability, image reachability, default branch, license detection, and published skill contents.
- [x] Add repository description and topics.

## Installation

- [x] Install `skills/rive-app` into `~/.codex/skills/rive-app`.
- [x] Re-run canonical skill validation on the installed copy.
- [x] Confirm the installed copy matches the validated repository skill metadata.

## Future maintenance

- [ ] Review official docs monthly or after significant Rive releases.
- [ ] Add regression prompts from real failures without bloating core context.
- [ ] Update runtime references when APIs or renderer defaults change.
- [x] Re-capture the showcase after adding state-machine and View Model evidence.
- [ ] Re-capture again when the artifact gains listener, responsive-layout, or runtime evidence.
- [ ] Keep legacy input/event guidance clearly separated from preferred View Model/data-binding patterns.
