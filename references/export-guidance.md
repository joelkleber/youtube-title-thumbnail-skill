# Thumbnail exports

The optional export helper converts an existing finished image into a convenient upload JPEG and two small feed previews. It does not generate imagery, alter expressions, replace text or perform creative edits.

## Use

Install the optional dependency in your chosen Python environment:

```bash
python -m pip install -r requirements-export.txt
python scripts/export_thumbnails.py finished.png --output-dir output/exports
```

For each input it writes:

- A 1280 × 720 JPEG, below a conservative 2 MB target, suitable for a standard landscape video thumbnail.
- A 320 × 180 preview and a 160 × 90 preview to assess legibility.
- A JSON manifest recording the source dimensions, final dimensions, file sizes and SHA-256 hashes.

These are convenience defaults, not a claim about YouTube's current recommended resolution or maximum upload size. Preserve the original high-resolution master separately. Larger exports can be requested with `--size 3840x2160` when the source supports it. The script refuses upscaling by default; `--allow-upscale` permits it explicitly but does not create native detail. If the source is already below 1280 × 720, select another supported 16:9 size of at least 640 pixels wide.

The helper accepts JPEG, PNG or WebP inputs, applies stored orientation, and composites transparency onto a configurable background. Small aspect-ratio rounding differences are normalised; a visibly different aspect ratio is rejected rather than silently cropping important faces or words. Outputs never overwrite an input, and existing named exports require an explicit `--overwrite`.

## Platform scope

This skill's default output is a landscape video thumbnail, including a video discussing podcasts. A square podcast-playlist cover and a vertical Shorts thumbnail are different deliverables; confirm that target and follow the applicable requirements.

YouTube's guidance checked 29 November 2026 recommends 16:9 for videos, 9:16 for Shorts, and 1:1 for podcast-playlist artwork. Recommended video resolution and upload limits may change; consult the [official thumbnail guidance](https://support.google.com/youtube/answer/72431?co=GENIE.Platform%3DDesktop&hl=en) before promising platform-specific maxima.
