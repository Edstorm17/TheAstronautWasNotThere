from pathlib import Path


def read_file(path: Path):
    return path.read_text(encoding='utf-8')