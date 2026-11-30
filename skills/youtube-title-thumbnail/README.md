# YouTube Titles & Thumbnails

Part of [AI Marketing Skills](../../README.md) by Joel Kleber. A reusable agent skill for original video titles, thumbnail concepts and generated thumbnails guided by actual visual references.

Includes **100 written title formats, 30 channel thumbnails and 47 example boards**. The 24 numbered boards illustrate 96 written formats; visual boards for 69–72 were not supplied. Images are indexed so an agent can inspect them and supply the selected files directly to an image generator.

## Start with what you have

**A rough idea is enough. You do not need a finished title or a personal photo to start.**

| What you want | What to provide |
| --- | --- |
| Improve my title | A topic or working title and the video's main point |
| Create thumbnails for this title | The fixed title and what the video actually teaches |
| Develop both | A rough video idea |

The skill uses information you already provide. If needed, it asks who the video is for and what viewers will learn. A photo is needed only when you want a particular real person's likeness in the generated thumbnail. Product, diagram, scene and faceless concepts work without a portrait. Brand colours and style preferences are optional.

See a [complete worked example](examples/franchisee-podcast/README.md): the brief, selected reference images, three concepts, final thumbnails and feed-size previews.

| Conversation | Graphic explanation | Editorial portrait |
| --- | --- | --- |
| ![The New Testimonial, conversation layout](examples/franchisee-podcast/images/10-oren-reference-new-testimonial-clean-preview-320.jpg) | ![The New Testimonial, blue graphic layout](examples/franchisee-podcast/images/11-kallaway-reference-podcast-clean-preview-320.jpg) | ![Let Them Talk, editorial layout](examples/franchisee-podcast/images/12-ali-reference-let-them-talk-clean-preview-320.jpg) |

## Install

Download the [ready-to-install skill ZIP](https://github.com/joelkleber/ai-marketing-skills/releases/latest/download/youtube-title-thumbnail.zip) and extract it. It contains a correctly named `youtube-title-thumbnail` folder.

Or clone the collection and copy this skill's folder:

```bash
git clone https://github.com/joelkleber/ai-marketing-skills.git
cp -r ai-marketing-skills/skills/youtube-title-thumbnail ~/.claude/skills/
```

Place the complete `youtube-title-thumbnail` folder in your agent's skill directory:

- Codex: `~/.codex/skills/youtube-title-thumbnail/`
- Claude Code: `~/.claude/skills/youtube-title-thumbnail/`
- Other skill-compatible agents: use their documented skill directory.

Include all references and scripts, not just `SKILL.md`. Start a new session if needed for discovery. Generation requires a supported image tool; browsing references and running helpers needs no API key.

## Use

```text
Use $youtube-title-thumbnail for this video:
My idea is to explain how long-form franchisee podcasts build trust
beyond short testimonials. Help me develop both the title and thumbnail.

Show three concepts with their actual visual references and recommend one.
```

Other starting requests:

```text
Improve my title: [working title]. The video teaches [main point].
```

```text
Create three faceless thumbnail concepts for this fixed title: [title].
The audience is [viewer] and the video explains [main point].
```

```text
Generate the selected concept using my attached photo. Keep my face
recognisable and supply the selected reference image to the generator.
```

In Claude Code, use `/youtube-title-thumbnail` or ask it to use the skill.

The skill adapts to your niche. By default it omits small footer labels and badges; you can override that preference. It preserves approved titles, photo identities and constraints through revisions.

## Finished images and previews

Generated versions should include a full-size finished image, a small feed preview, their reference mapping and a recommendation. Actual image generation requires the host's supported image tool; concepts and reference selection work without one.

An optional exporter creates a convenient 1280 × 720 JPEG plus 320px and 160px previews from a finished landscape image. It checks aspect ratio, file size and output dimensions, preserves the original, and does no creative editing:

```bash
python -m pip install -r requirements-export.txt
python scripts/export_thumbnails.py finished.png --output-dir output/exports
```

Only this export helper needs Pillow. The catalogue and offline library builder still use Python's standard library. See [export guidance](references/export-guidance.md) for options and the current official platform source.

## Offline library

Python 3.9+; no third-party packages required. Run from this skill's folder:

```bash
python scripts/build_reference_library.py --output output/youtube-reference-library.html --no-legacy
```

Open the resulting HTML in a browser. It embeds all 77 images and the complete title document, with links between formulas and numbered boards. Browser Find searches its text. A [prebuilt offline reference library](https://github.com/joelkleber/ai-marketing-skills/releases/latest/download/youtube-reference-library.html) is also available as a separate download.

```bash
python scripts/reference_catalog.py --format 19
python scripts/reference_catalog.py --channel orenmeetsworld
python scripts/reference_catalog.py --search conversation
python scripts/reference_catalog.py --verify
```

## Sources

Channel examples: Oren Meets World, Kallaway and Ali Abdaal, collected 27 November 2026. Screenshot boards and the Richard_YTS document were supplied on 29 November 2026. This is a frozen reference collection, not a trend feed or search-volume tool. Screenshot metrics and author performance claims are unverified.

See [ATTRIBUTION.md](ATTRIBUTION.md) for source details and the scope of the MIT license. Original personal photos are not included. The worked example includes three AI-assisted finished thumbnails published for demonstration, with no claims about measured performance.
