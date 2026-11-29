"""Resize and encode finished landscape thumbnails; no creative image changes."""
import argparse
import hashlib
import io
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('images', nargs='+', type=Path)
    parser.add_argument('--output-dir', required=True, type=Path)
    parser.add_argument('--size', default='1280x720')
    parser.add_argument('--max-bytes', type=int, default=2_000_000)
    parser.add_argument('--background', default='#111111')
    parser.add_argument('--allow-upscale', action='store_true')
    parser.add_argument('--overwrite', action='store_true')
    args = parser.parse_args()
    try:
        from PIL import Image, ImageColor, ImageOps
    except ImportError:
        parser.error('Export needs Pillow. Install requirements-export.txt in your chosen Python environment.')
    try:
        width, height = map(int, args.size.lower().split('x'))
        background = ImageColor.getrgb(args.background)
    except (ValueError, TypeError):
        parser.error('use a valid WIDTHxHEIGHT size and background colour')
    if width < 640 or height <= 0 or width * 9 != height * 16:
        parser.error('size must be exactly 16:9 and at least 640 pixels wide')
    if args.max_bytes <= 0:
        parser.error('--max-bytes must be positive')
    args.output_dir.mkdir(parents=True, exist_ok=True)
    input_paths = {path.resolve() for path in args.images}
    plans = []
    targets = set()
    for source in args.images:
        if not source.is_file():
            parser.error(f'input does not exist: {source}')
        names = [f'{source.stem}-upload.jpg', f'{source.stem}-preview-320.jpg',
                 f'{source.stem}-preview-160.jpg', f'{source.stem}-export.json']
        destinations = [args.output_dir / name for name in names]
        for target in destinations:
            resolved = target.resolve()
            if resolved in input_paths or resolved in targets:
                parser.error(f'output name collision: {target}')
            if target.exists() and not args.overwrite:
                parser.error(f'output exists; choose a new folder or use --overwrite: {target}')
            targets.add(resolved)
        with Image.open(source) as opened:
            oriented = ImageOps.exif_transpose(opened)
            source_size = oriented.size
            if abs(oriented.width / oriented.height / (16 / 9) - 1) > 0.01:
                parser.error(f'{source.name} is not 16:9; reframe it with your image tool before exporting')
            if not args.allow_upscale and (oriented.width < width or oriented.height < height):
                parser.error(f'{source.name} is smaller than the requested export; use a smaller size or --allow-upscale')
            rgba = oriented.convert('RGBA')
            rgb = Image.new('RGB', rgba.size, background)
            rgb.paste(rgba, mask=rgba.getchannel('A'))
        output = rgb.resize((width, height), Image.Resampling.LANCZOS)
        upload = None
        for quality in [95, 92, 88, 84, 80, 75, 70, 60, 50, 40]:
            buffer = io.BytesIO()
            output.save(buffer, format='JPEG', quality=quality, optimize=True, subsampling=0)
            if buffer.tell() < args.max_bytes:
                upload = buffer.getvalue()
                break
        if upload is None:
            parser.error(f'{source.name} cannot meet the size target at this resolution')
        records = []
        payloads = [upload]
        for size in [(320, 180), (160, 90)]:
            buffer = io.BytesIO()
            output.resize(size, Image.Resampling.LANCZOS).save(buffer, format='JPEG', quality=90, optimize=True)
            payloads.append(buffer.getvalue())
        for destination, payload, size in zip(destinations[:3], payloads, [(width, height), (320, 180), (160, 90)]):
            records.append(dict(filename=destination.name, width=size[0], height=size[1],
                                bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest()))
        metadata = dict(source=source.name, source_dimensions=list(source_size),
                        resized=True, creative_changes=False, jpeg_quality=quality,
                        upscaled=source_size[0] < width or source_size[1] < height, files=records)
        payloads.append((json.dumps(metadata, indent=2) + '\n').encode('utf-8'))
        plans.append((destinations, payloads))
    for destinations, payloads in plans:
        for destination, payload in zip(destinations, payloads):
            destination.write_bytes(payload)
        print(f'Exported {destinations[0]} plus 320px/160px previews and verification manifest.')


if __name__ == '__main__':
    main()
