from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Iterable


@dataclass(frozen=True)
class SnapshotFile:
    path: PurePosixPath
    content: str


def write_snapshot(files: Iterable[SnapshotFile]) -> str:
    sections = ["<snapshot>\n"]

    for file in files:
        sections.append(f'<file path="{file.path.as_posix()}">\n')
        sections.append(file.content)
        sections.append("" if file.content.endswith("\n") else "\n")
        sections.append("</file>\n")

    sections.append("</snapshot>\n")
    return "".join(sections)


def read_snapshot(text: str) -> list[SnapshotFile]:
    snapshot_open, snapshot_close = "<snapshot>\n", "</snapshot>\n"

    if not text.startswith(snapshot_open):
        raise ValueError("Missing snapshot opening tag.")
    if not text.endswith(snapshot_close):
        raise ValueError("Missing snapshot closing tag.")

    files = []
    position = len(snapshot_open)
    snapshot_end = len(text) - len(snapshot_close)

    while position < snapshot_end:
        opening_start = text.find('<file path="', position)
        if opening_start == -1:
            break

        path_start = opening_start + len('<file path="')
        path_end = text.find('">\n', path_start)
        if path_end == -1:
            raise ValueError("Invalid file opening tag.")

        relative_path = text[path_start:path_end]
        content_start = path_end + len('">\n')
        content_end = text.find("</file>\n", content_start)

        if content_end == -1:
            raise ValueError(f"Missing closing tag for {relative_path}")

        content = text[content_start:content_end]
        files.append(SnapshotFile(PurePosixPath(relative_path), content.removesuffix("\n")))
        position = content_end + len("</file>\n")

    return files
