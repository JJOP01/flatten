from dataclasses import dataclass
from pathlib import PurePosixPath


@dataclass
class Snapshot:
    root: str
    files: dict[PurePosixPath, str]
    version: int = 1
