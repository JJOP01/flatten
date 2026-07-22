from pathlib import Path


from .filesystem import pack, restore
from .format import read, write


def flatten(source: Path, destination: Path) -> None:
    snapshot = pack(source)
    destination.write_text(write(snapshot), encoding="utf-8")


def unflatten(source: Path, destination: Path) -> None:
    snapshot = read(source.read_text(encoding="utf-8"))
    restore(snapshot, destination)
