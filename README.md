# Rive App skill for Codex

A production-oriented Codex skill for designing, animating, scripting, integrating, automating, and auditing interactive [Rive](https://rive.app/) experiences.

![Orbit Control authored in the Rive editor with the pulse-loop timeline visible](assets/rive-skill-showcase-editor.jpg)

The skill was built from a live, authenticated exploration of Rive's in-editor learning catalog plus a structured review of the [official Rive documentation index](https://rive.app/docs/llms.txt). It is intentionally broader than a tutorial prompt: it preserves the designer-developer contract, routes to focused reference material, and requires real editor and runtime evidence before work is called complete.

> [!NOTE]
> This is an independent community project. It is not affiliated with, endorsed by, or maintained by Rive, Inc. Rive product names and artwork belong to their respective owners. The screenshot shows an original editor artifact authored for this repository; account controls are not shown.

## Real skill showcase

`Orbit Control - Skill Showcase` is a native Rive editor file created while following this skill. Its `OrbitControl` artboard contains a telemetry control built from Rive rectangles and ellipses. The named `EnergyCore` is keyed at 100%, 112%, and 100% scale on frames 0, 20, and 40 of the looping `pulse-loop` timeline.

The hero deliberately retains editor context: it proves the finished stage visual, named hierarchy objects, active timeline, loop mode, frame-20 playhead, and keyed object row. A second evidence capture proves that the default state machine enters a state whose Inspector targets `pulse-loop`; a third shows the `OrbitControlVM.active` Boolean in the bound `Instance 1` schema.

![Default state machine connected to the pulse-loop timeline](assets/rive-skill-showcase-interaction.jpg)

![OrbitControlVM with the active Boolean property](assets/rive-skill-showcase-data.jpg)

These captures do **not** claim a listener, semantic action, responsive layout, runtime integration, accessibility, or performance verification. The full build record and recovery notes are in [`case-study-orbit-control.md`](skills/rive-app/references/case-study-orbit-control.md). The original SVG concept is preserved at [`assets/showcase/orbit-control-source.svg`](assets/showcase/orbit-control-source.svg), although the editor artifact was recreated with native shapes after browser upload could not be verified.

## What it covers

| Area | Coverage |
|---|---|
| Editor operations | Browser-based Rive editor control, canvas interaction, modes, hierarchy, Inspector, revision discipline |
| Design | Artboards, shapes, paths, fills/strokes, text, assets, imports, components, libraries, organization |
| Animation and rigging | Timelines, keys, easing, draw order, layers, mixing, bones, meshes, joysticks, constraints, clipping, trim paths, solos, feathering |
| Interaction and data | State machines, states, transitions, listeners, View Models, instances, bindings, converters, lists, property groups, migration |
| Responsive and accessible UI | Layouts, hug/fill, reflow, scrolling, N-slicing, semantics, screen readers, reduced motion |
| Scripting | Luau, script protocols, inputs, data access, debugging, tests, GPU APIs, WGSL shaders |
| Runtime handoff | `.riv` export, renderer and feature support, naming contracts, assets, caching, lifecycle, performance |
| Runtime integration | Web, React, React Native, Flutter, Apple, Android, Unity, Unreal, C++, and embeds |
| QA | Failure diagnosis, compatibility, real target testing, accessibility, performance, completion evidence |

## Install

Copy the distributable skill folder into the Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/rive-app ~/.codex/skills/rive-app
```

Restart or refresh Codex if the skill does not appear immediately.

Invoke it explicitly:

```text
Use $rive-app to build a responsive interactive checkout button in the logged-in Rive editor, define its View Model contract, and prepare the React integration.
```

The metadata also allows Codex to select the skill for Rive editor, `.riv`, state-machine, data-binding, scripting, runtime-integration, and audit requests.

## Repository layout

```text
.
├── README.md
├── TODO.md
├── assets/
├── scripts/validate_repo.py
├── tests/
└── skills/rive-app/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── scripts/create_runtime_contract.py
```

`SKILL.md` stays compact and routes to the exact reference needed. The installable skill contains no repository README or process clutter.

## Runtime contract generator

Create a versionable designer-developer handoff contract:

```bash
python3 skills/rive-app/scripts/create_runtime_contract.py \
  --name "Checkout button" \
  --runtime react \
  --renderer rive \
  --artboard Checkout \
  --state-machine Interaction \
  --view-model CheckoutVM \
  --output rive-contract.json
```

The tool refuses to overwrite an existing contract unless `--force` is passed.

## Validate

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/rive-app
```

The first two commands are dependency-free and run in GitHub Actions. The last command uses Codex's canonical skill validator when available locally.

## Research and maintenance

Volatile information is intentionally routed to official sources rather than frozen as unqualified truth. Before a production decision, refresh:

- runtime versions and minimum platforms;
- renderer requirements and feature support;
- migration guidance and deprecated APIs;
- early-access/experimental status;
- editor UI, pricing, and export availability.

See [`official-sources.md`](skills/rive-app/references/official-sources.md) for the primary-source map and [`TODO.md`](TODO.md) for the research/validation ledger.

The earlier privacy-sanitized survey image remains available at [`assets/rive-learning-catalog.png`](assets/rive-learning-catalog.png). The repository hero now uses the real editor-authored showcase.

## Contributing

Contributions should improve real task performance, keep the core skill under 500 lines, preserve progressive disclosure, and cite current official Rive sources for volatile claims. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code and original documentation are available under the [MIT License](LICENSE). Third-party names, trademarks, screenshots, and product artwork are excluded from that license and remain the property of their owners.
