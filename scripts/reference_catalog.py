"""Resolve bundled reference images using Python's standard library."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--format', type=int)
    group.add_argument('--channel', choices=['orenmeetsworld', 'kallawaymarketing', 'aliabdaal'])
    group.add_argument('--board', type=int)
    group.add_argument('--search')
    group.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    data = json.loads((ROOT / 'references' / 'catalog.json').read_text(encoding='utf-8'))
    images = data['images']
    if args.verify:
        for row in images:
            path = ROOT / row['path']
            assert path.is_file(), row['path']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], row['path']
        assert len(images) == len({row['sha256'] for row in images}) == 77
        assert [row['number'] for row in data['formats']] == list(range(1, 101))
        covered = {n for row in images for n in row.get('format_numbers', [])}
        assert set(range(1, 101)) - covered == {69, 70, 71, 72}
        for row in data['formats']:
            if row.get('board_path'):
                assert (ROOT / row['board_path']).is_file()
        print('Verified 77 unique images, 100 formats and 96 visual format links.')
        return
    if args.format is not None:
        if not 1 <= args.format <= 100:
            parser.error('--format must be between 1 and 100')
        selected = dict(data['formats'][args.format - 1])
        if selected.get('board_path'):
            selected['resolved_board_path'] = str(ROOT / selected['board_path'])
        print(json.dumps(selected, indent=2, ensure_ascii=False))
        return
    if args.channel:
        selected = [row for row in images if row.get('channel') == args.channel]
    elif args.board is not None:
        selected = [row for row in images if row.get('kind') == 'example-board' and row['number'] == args.board]
    else:
        needle = args.search.casefold()
        selected = [row for row in images if needle in json.dumps(row, ensure_ascii=False).casefold()]
        matching = [row for row in data['formats'] if needle in row['title'].casefold()]
        print(json.dumps({'formats': matching}, indent=2, ensure_ascii=False))
    for row in selected:
        result = dict(row)
        result['resolved_path'] = str(ROOT / row['path'])
        print(json.dumps(result, ensure_ascii=False))
    if not selected and args.board is not None:
        parser.error('original board numbers must be 1–23')


if __name__ == '__main__':
    main()
