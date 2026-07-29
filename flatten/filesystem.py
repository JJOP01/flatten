from fnmatch import fnmatch
from pathlib import Path, PurePosixPath

from .format import read, write
from .model import Snapshot

IGNORE_FILE = Path(__file__).parent / ".flatignore"


def pack(folder: Path) -> Snapshot:
    ignore = IGNORE_FILE.read_text(encoding="utf-8").splitlines()
    files = {}
    for path in folder.rglob("*"):
        relative = PurePosixPath(path.relative_to(folder).as_posix())
        if not path.is_file() or any(fnmatch(part, pattern) for part in relative.parts for pattern in ignore):
            continue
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
    destination = destination or find_available_directory(source.parent / snapshot.root)
    restore(snapshot, destination)
    source.unlink()
    return destination


def find_available_directory(path: Path) -> Path:
    if not path.exists():
        return path
    number = 1
    while (candidate := path.with_name(f"{path.name}-{number}")).exists():
        number += 1
    return candidate


def add_to_ignore(pattern: str) -> None:
    ignore = IGNORE_FILE.read_text(encoding="utf-8").splitlines() if IGNORE_FILE.exists() else []
    if pattern not in ignore:
        ignore.append(pattern)
        IGNORE_FILE.write_text("\n".join(ignore) + "\n", encoding="utf-8")

        
def remove_from_ignore(pattern: str) -> None:
    ignore = IGNORE_FILE.read_text(encoding="utf-8").splitlines() if IGNORE_FILE.exists() else []
    if pattern in ignore:
        ignore.remove(pattern)
        IGNORE_FILE.write_text("\n".join(ignore) + "\n", encoding="utf-8")


def list_ignore() -> list[str]:
    return IGNORE_FILE.read_text(encoding="utf-8").splitlines() if IGNORE_FILE.exists() else []
