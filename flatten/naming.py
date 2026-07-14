from pathlib import Path


FLAT_EXT = ".flat"
FLAT_SUFFIX = "-flat"


def get_cannon_name(path: Path) -> str:
    """ return cannonical project name """
    return path.resolve.name.removesuffix(FLAT_SUFFIX)

def snapshot_directory(directory: Path) -> Path:
    """ dir/ -> dir.flat, dir-flat/ -> dir.flat """
    name = get_cannon_name(directory)
    return directory.resolve().parent / f"{name}{FLAT_EXT}"


def restore_directory(snapshot: Path) -> Path:
    """ dir.flat -> dir-flat/ """
    if snapshot.suffix != FLAT_EXT:
        raise ValueError(f"[error] Expected a {FLAT_EXT} file")
    return snapshot.resolve().parent / f"{snapshot.stem}{FLAT_SUFFIX}
