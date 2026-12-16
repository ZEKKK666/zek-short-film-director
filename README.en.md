![ZEK Short Film Director](docs/cover.svg)

# ZEK Short Film Director

You might have a product and a running time, but no opening shot. Or you might already have a rough cut with one awkward transition. Start with the part you need help with.

[Download ZIP](https://github.com/ZEKKK666/zek-short-film-director/archive/refs/heads/main.zip) · [中文说明](README.md) · [Sample conversation in Chinese](examples/orange-jacket.md)

## Try it with a 36-second product film

Extract the ZIP, keep the hidden `.agents` folder and open the folder containing [AGENTS.md](AGENTS.md) in Codex or another AI assistant that can read local files.

These prompts are adapted from *Orange Jacket*, a personal film study featuring the UGREEN DXP4800 GT. The interface and search results are illustrative.

**Start with a brief.**

> Read AGENTS.md and answer in English. I have 36 seconds to show a photographer looking for a photo on a UGREEN DXP4800 GT. Landscape format, 3D product shots and an album interface. Give me two possible openings in a couple of sentences each.

**Pick the one you want to shoot.**

> Go with the photographer who remembers the orange jacket but can't remember the filename. No actors on screen. Give me a timed shot list with sound cues. End on a phone.

**Revise just one shot.** Attach a frame from each side of the cut if you have them.

> The jump from the star in the search box to the photos feels abrupt. Can we make it feel like one continuous camera move? Rewrite only seconds 17–22. Keep the music and the surrounding shots intact.

If you already have a script, paste the scene and say what needs to stay. You can skip the pitch entirely.

Your AI assistant supplies the model. The [director role](.agents/agents/zek-short-film-director.md) and [skill](.agents/skills/hollywood-director-writer-agent/SKILL.md) help with writing and shot planning. Rendering, animation and editing require separate tools.

## Optional local checks

For reference searches and data checks, run these commands from the repository root with Python 3.11+ and its standard library.

```sh
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/aesthetic_db.py retrieve --brief "memory emotional-distance" --limit 2
python -X utf8 .agents/skills/hollywood-director-writer-agent/scripts/validate_knowledge_base.py
```

Please share only anonymized examples in [Issues](https://github.com/ZEKKK666/zek-short-film-director/issues). Keep unreleased scripts and client materials private.

© 2026 ZEK. All rights reserved. This public repository has no open-source license. Contact [ZEK](https://github.com/ZEKKK666) for licensing. Referenced works belong to their respective rights holders.
