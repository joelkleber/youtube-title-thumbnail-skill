# AI Marketing Skills

Free, open-source skills for Claude and other AI agents, built by [Joel Kleber](https://github.com/joelkleber), CMO of Jim's Group and founder of [The Franchise Marketer](https://www.franchisemarketer.co).

A skill is a folder of instructions, references and scripts that an AI agent loads when the job calls for it. Install one and the agent does that marketing job the same careful way every time. These are the skills I use to run marketing, shared as I build them.

**Here from a "comment the word" post?** Find your skill below and click **Download**.

## Skills

| Skill | What it does | Download |
| --- | --- | --- |
| [YouTube Titles & Thumbnails](skills/youtube-title-thumbnail) | Develops titles and thumbnail concepts from 100 title formats and 77 visual references, then generates the thumbnails | [ZIP](https://github.com/joelkleber/ai-marketing-skills/releases/latest/download/youtube-title-thumbnail.zip) |

Want everything? [Download all skills](https://github.com/joelkleber/ai-marketing-skills/releases/latest/download/ai-marketing-skills.zip).

## Install

1. Download the skill's ZIP. It contains one correctly named folder.
2. Add it to your agent:
   - **Claude.ai:** upload the ZIP in Settings, under Skills.
   - **Claude Code:** extract it so you get `~/.claude/skills/<skill-name>/SKILL.md`.
   - **Codex:** extract it so you get `~/.codex/skills/<skill-name>/SKILL.md`.
3. Start a new chat and ask the agent to use the skill.

Each skill's folder has its own README with example prompts.

Or clone everything:

```bash
git clone https://github.com/joelkleber/ai-marketing-skills.git
cp -r ai-marketing-skills/skills/* ~/.claude/skills/
```

## Get new skills first

New skills go to the newsletter before anywhere else: [franchisemarketer.co](https://www.franchisemarketer.co)

If a skill saves you time, a ⭐ on this repo helps other marketers find it.

## License

MIT. See [LICENSE](LICENSE). Some skills include third-party reference material with its own terms; see each skill's `ATTRIBUTION.md`.
