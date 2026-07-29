from pathlib import Path, PurePosixPath

from .format import read, write
from .model import Snapshot


def pack(folder: Path) -> Snapshot:
    folder = folder.resolve()
    files = {}

    for path in folder.rglob("*"):
        if path.is_file():
            relative = PurePosixPath(path.relative_to(folder).as_posix())
            files[relative] = path.read_text(encoding="utf-8")

    return Snapshot(root=folder.name, files=files)


def pack_file(source: Path, destination: Path) -> None:
    destination.write_text(write(pack(source)), encoding="utf-8")


def restore(snapshot: Snapshot, folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)

    for path, content in snapshot.files.items():
        destination = folder / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")

        
def restore_file(source: Path, destination: Path | None = None) -> Path:
    snapshot = read(source.read_text(encoding="utf-8"))
    destination = find_available_directory(source.parent / snapshot.root)
    restore(snapshot, destination)
    return destination


def find_available_directory(path: Path) -> Path:
    if not path.exists():
        return path
    number = 1
    while (candidate := path.with_name(f"{path.name}-{number}")).exists():
        number += 1
    return candidate
