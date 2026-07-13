import argparse
from pathlib import Path

from .pack import pack
from .unpack import unpack


def main() -> None:
    parser = argparse.ArgumentParser(prog="flatten", description="Create and restore readable directory snapshots.")

    commands = parser.add_subparsers(dest="command", required=True,)

    pack_parser = commands.add_parser("pack", help="Create a .flat snapshot.")
    pack_parser.add_argument("directory", nargs="?", type=Path, default=Path("."))
    
    unpack_parser = commands.add_parser("unpack", help="Restore a .flat snapshot.")
    unpack_parser.add_argument("snapshot", type=Path)

    args = parser.parse_args()

    if args.command == "pack":
        snapshot = pack(args.directory)
        print(f"Created snapshot: {snapshot}")

    elif args.command == "unpack":
        directory = unpack(args.snapshot)
        print(f"Restored snapshot: {directory}")
