from pathlib import Path, PurePosixPath
from typing import Iterator

from .flat import SnapshotFile, write_snapshot
from .naming import snapshot_path


def walk(directory: Path) -> Iterator[Path]:
    for entry in sorted(directory.iterdir(), key=lambda path: path.name.casefold()):
        if entry.is_dir():
            yield from walk(entry)
        elif entry.is_file():
            yield entry


def pack(directory: Path) -> Path:
    directory = directory.resolve()

    if not directory.is_dir():
        raise ValueError(f"Not a directory: {directory}")

    destination = snapshot_path(directory)

    if destination.exists():
        raise FileExistsError(f"Snapshot already exists: {destination}")

    files = [
        SnapshotFile(PurePosixPath(path.relative_to(directory).as_posix()), path.read_text(encoding="utf-8"))
        for path in walk(directory)
    ]

    destination.write_text(write_snapshot(files), encoding="utf-8")
    return destination
