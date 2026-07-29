from pathlib import PurePosixPath


from .model import Snapshot


def write(snapshot: Snapshot) -> str:
    lines = [f'<snapshot root="{snapshot.root}" version="{snapshot.version}">\n\n']

    for path, content in snapshot.files.items():
        lines.append(f'<file path="{path}">\n')
        lines.append(content)
        if not content.endswith("\n"):
            lines.append("\n")
        lines.append("\n</file>\n\n")

    return "".join(lines)


def read(text: str) -> Snapshot:
    header, text = text.split("\n", 1)
    
    root = _attribute(header, "root")
    version = int(_attribute(header, "version"))
    snapshot = Snapshot(root=root, files={}, version=version)

    text = text.lstrip("\n")
    while text:
        file_header, text = text.split("\n", 1)
        path = PurePosixPath(_attribute(file_header, "path"))
        content, text = text.split("\n</file>", 1)
        snapshot.files[path] = content
        text = text.lstrip("\n")

    return snapshot


def _attribute(tag: str, name: str) -> str:
    prefix = f'{name}="'
    start = tag.index(prefix) + len(prefix)
    end = tag.index('"', start)
    return tag[start:end]
