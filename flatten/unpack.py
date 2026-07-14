from pathlib import Path

from .flat import read_snapshot
from .naming import restored_directory


def unpack(snapshot: Path) -> Path:
    snapshot = snapshot.resolve()

    if not snapshot.is_file():
        raise ValueError(f"Not a file: {snapshot}")

    destination = restored_directory(snapshot)

    if destination.exists():
        raise FileExistsError(f"Directory already exists: {destination}")

    files = read_snapshot(snapshot.read_text(encoding="utf-8"))
    destination.mkdir(parents=True)

    for file in files:
        output = destination.joinpath(*file.path.parts)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(file.content, encoding="utf-8")

    return destination
