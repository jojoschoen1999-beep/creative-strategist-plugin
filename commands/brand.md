---
description: Set up a new brand, switch brands, or list the brands you have.
argument-hint: [new <name> | switch <name> | list]
---
Arguments: $ARGUMENTS

- `new <name>` or a brand name that doesn't exist yet: use the brand-intake skill.
- `switch <name>`: use the brand-workspace skill to find that brand and say in one line which brand is now active and what its workspace has (strategy, voice, last X-ray).
- `list` or nothing: list the brands in the workspace with one line each on what's filled in and what's missing. If there are none, offer to X-ray any brand's website as a start (brand-xray skill).
