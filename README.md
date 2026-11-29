# YouTube Titles & Thumbnails

A reusable agent skill by Joel Kleber for original video titles, thumbnail concepts and generated thumbnails guided by actual visual references.

Includes **100 written title formats, 30 channel thumbnails and 47 example boards**. The 24 numbered boards illustrate 96 written formats; visual boards for 69–72 were not supplied. Images are indexed so an agent can inspect them and supply the selected files directly to an image generator.

## Install

Download the [ready-to-install skill ZIP](https://github.com/joelkleber/youtube-title-thumbnail-skill/releases/latest/download/youtube-title-thumbnail-skill.zip) and extract it. It contains a correctly named `youtube-title-thumbnail` folder.

Or clone the repository:

```bash
git clone https://github.com/joelkleber/youtube-title-thumbnail-skill.git youtube-title-thumbnail
```

Place the complete `youtube-title-thumbnail` folder in your agent's skill directory:

- Codex: `~/.codex/skills/youtube-title-thumbnail/`
- Claude Code: `~/.claude/skills/youtube-title-thumbnail/`
- Other skill-compatible agents: use their documented skill directory.

Include all references and scripts, not just `SKILL.md`. Start a new session if needed for discovery. Generation requires a supported image tool; browsing references and running helpers needs no API key.

## Use

```text
Use $youtube-title-thumbnail for this video:
Title: [fixed title, or ask for options]
Audience: [who the video is for]
The video teaches: [the actual argument or alternative]
Photos: [attach files or give accessible paths]

Suggest three different thumbnail concepts, identify their references,
and recommend one. Generate versions after we choose a direction.
```

In Claude Code, use `/youtube-title-thumbnail` or ask it to use the skill.

The skill adapts to your niche. By default it omits small footer labels and badges; you can override that preference. It preserves approved titles, photo identities and constraints through revisions.

## Offline library

Python 3.9+; no third-party packages required:

```bash
python scripts/build_reference_library.py --output output/youtube-reference-library.html --no-legacy
```

Open the resulting HTML in a browser. It embeds all 77 images and the complete title document, with links between formulas and numbered boards. Browser Find searches its text. A [prebuilt offline reference library](https://github.com/joelkleber/youtube-title-thumbnail-skill/releases/latest/download/youtube-reference-library.html) is also available as a separate download.

```bash
python scripts/reference_catalog.py --format 19
python scripts/reference_catalog.py --channel orenmeetsworld
python scripts/reference_catalog.py --search conversation
python scripts/reference_catalog.py --verify
```

## Sources

Channel examples: Oren Meets World, Kallaway and Ali Abdaal, collected 27 November 2026. Screenshot boards and the Richard_YTS document were supplied on 29 November 2026. This is a frozen reference collection, not a trend feed or search-volume tool. Screenshot metrics and author performance claims are unverified.

See [ATTRIBUTION.md](ATTRIBUTION.md) for source details and the scope of the MIT license. Personal portraits and previous generated thumbnails are not included.
