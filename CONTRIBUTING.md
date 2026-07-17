# Contributing

Contributions are welcome when they make the skill more reliable on real Rive tasks.

## Principles

- Keep `skills/rive-app/SKILL.md` under 500 lines.
- Put detailed or runtime-specific material in a directly linked reference.
- Do not duplicate the same guidance in the core and references.
- Use imperative instructions written for another Codex agent.
- Verify volatile claims with official Rive sources and include the source in `official-sources.md` when it is newly relevant.
- Preserve the preference for View Models/data binding in new work while keeping accurate legacy compatibility guidance.
- Do not add private account data, exported user files, credentials, or unsanitized screenshots.

## Validate changes

```bash
python3 scripts/validate_repo.py
python3 -m unittest discover -s tests -v
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/rive-app
```

For behavior changes, forward-test the skill on a realistic authoring, integration, or debugging request with minimal leaked context. Include the prompt, outcome, and evidence in the pull request description.

## Scope

Keep repository-facing documentation at the repository root. Do not add a README, changelog, installation guide, or other process document inside the installable skill folder.
