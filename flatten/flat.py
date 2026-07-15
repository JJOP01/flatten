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
        sections.append(f'<file path="{file.path.as_posix()}" chars="{len(file.content)}">\n')
        sections.append(file.content)
        sections.append("\n</file>\n")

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
        path_end = text.find('" chars="', path_start)
        if path_end == -1:
            raise ValueError("Invalid file opening tag.")

        relative_path = text[path_start:path_end]
        chars_start = path_end + len('" chars="')
        chars_end = text.find('">\n', chars_start)
        if chars_end == -1:
            raise ValueError(f"Invalid file opening tag for {relative_path}")

        try:
            char_count = int(text[chars_start:chars_end])
        except ValueError as error:
            raise ValueError(f"Invalid character count for {relative_path}") from error

        content_start = chars_end + len('">\n')
        content_end = content_start + char_count
        closing_tag = "\n</file>\n"

        if content_end > snapshot_end:
            raise ValueError(f"Truncated content for {relative_path}")
        if not text.startswith(closing_tag, content_end):
            raise ValueError(f"Missing closing tag for {relative_path}")

        files.append(SnapshotFile(PurePosixPath(relative_path), text[content_start:content_end]))
        position = content_end + len(closing_tag)

    return files
