![ZEK Short Film Director](docs/cover.svg)

# ZEK Short Film Director

[中文](README.md) · [Download ZIP](https://github.com/ZEKKK666/zek-short-film-director/archive/refs/heads/main.zip) · [Feedback](https://github.com/ZEKKK666/zek-short-film-director/issues)

A director and screenwriter agent for short films. Bring a location, a cast and a constraint. Work through alternate endings, dialogue, blocking, shot timing and sound with a file-aware AI assistant.

## One More Mark

A woman has to paint the room white before she moves out. One actor, sixty seconds, no dialogue or flashbacks. How do we see that she wants to stay?

The roller stops at a pencil mark. There are years of height marks on the wall. She copies them onto a long strip of paper. At seventeen, she runs out of marks.

She takes off her shoes. Back to the wall, a book flat on her head. She tries to peek. The book slips.

This time she draws the line by feel.

The roller goes straight through the spot where it stopped.

[Read the seven-shot plan in Chinese](examples/one-more-mark.md). Ask the agent for an English version or cut the scene to four shots while keeping the slip.

## Try the scene

Download and extract the whole project, including the hidden `.agents` folder. Open the directory containing [AGENTS.md](AGENTS.md) in Codex or another assistant with local file access. Send this prompt.

```text
Read AGENTS.md and follow the director role. Answer in English.
One woman must repaint a room before moving out. She wants to stay.
One minute, one actor, no dialogue, no flashbacks.
Pitch two endings. Choose one and give me a timed shot list.
For each shot, include the action, sound and what the viewer learns.
```

The [skill](.agents/skills/hollywood-director-writer-agent/SKILL.md) includes story and visual references, output templates and optional Python tools. Your assistant supplies the model. Script development requires no Python. Rendering and editing tools are separate.

## Optional local checks

Run from the repository root with Python 3.11+ and its standard library.

```sh
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/aesthetic_db.py retrieve --brief "memory emotional-distance" --limit 2
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/validate_knowledge_base.py
```

Keep unreleased scripts, personal references and client materials out of public issues. Please share only anonymized examples.

© 2026 ZEK. All rights reserved. This public repository has no open-source license. Contact [ZEK](https://github.com/ZEKKK666) for licensing. Referenced works belong to their respective rights holders.
