---
description: Build a brand's voice skill from real samples, or check a draft against it.
argument-hint: [build | check <text or file>]
---
Arguments: $ARGUMENTS

- `build`, or no arguments and the brand has no voice skill yet: use the voice-builder skill.
- `check` followed by text or a file, or any pasted draft: use the voice-check skill on it.
- No arguments and a voice skill exists: say in two lines what the voice is (its core move) and offer build (to rebuild) or check.
