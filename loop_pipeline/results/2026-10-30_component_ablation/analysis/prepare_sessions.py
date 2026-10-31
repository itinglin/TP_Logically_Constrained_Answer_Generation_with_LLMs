"""Restore checked Xi/Zheng archives into new local folders; offline, no inference."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import zipfile

EXPERIMENT = Path(__file__).resolve().parents[1]


def members(archive):
    with zipfile.ZipFile(archive) as stream:
        bad = stream.testzip()
        if bad:
            raise ValueError(f'Corrupt archive member: {bad}')
        for item in stream.infolist():
            name = PurePosixPath(item.filename)
            if name.is_absolute() or '..' in name.parts or '\\' in item.filename:
                raise ValueError('Unsafe archive path')
            if stat.S_ISLNK(item.external_attr >> 16):
                raise ValueError('Archive symlinks are not supported')
            if item.is_dir() or '__MACOSX' in name.parts or name.name in {'.DS_Store'} or name.name.startswith('._'):
                continue
            yield name, stream.read(item)


def save(target, data):
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(data)


def restore(output):
    raw = EXPERIMENT / 'raw'
    checksums = json.loads((raw / 'archive_checksums.json').read_text())
    for name, expected in checksums.items():
        if hashlib.sha256((raw / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f'Archive checksum mismatch: {name}')
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    xi = raw / 'xi'
    file_checksums = json.loads((xi / 'raw_session_checksums.json').read_text())
    seen = set()
    for name, data in members(xi / 'llama_gemma_complete_session.zip'):
        if str(name) not in file_checksums or hashlib.sha256(data).hexdigest() != file_checksums[str(name)]:
            raise ValueError(f'Xi source checksum mismatch: {name}')
        save(output / 'xi' / name, data)
        seen.add(str(name))
    if seen != set(file_checksums):
        raise ValueError('Xi archive is missing source files')
    zheng = raw / 'zheng'
    run = json.loads((zheng / 'run.json').read_text())
    session_id = run['session_id']
    if Path(session_id).name != session_id:
        raise ValueError('Invalid session ID')
    destination = output / 'zheng' / session_id
    destination.mkdir(parents=True)
    for name in ('run.json', 'finished.json'):
        shutil.copyfile(zheng / name, destination / name)
    for model in run['models']:
        for name, data in members(zheng / f'{model}.zip'):
            if name.parts[0] != model:
                raise ValueError('Archive model differs from run manifest')
            save(destination / 'models' / name, data)
    print(f'Restored immutable working copies: {output}')
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=EXPERIMENT / '.sessions', help='new output directory')
    args = parser.parse_args()
    restore(args.out)


if __name__ == '__main__':
    main()
