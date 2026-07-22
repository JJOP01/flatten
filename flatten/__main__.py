import argparse
from pathlib import Path

from .filesystem import pack_file, restore_file


def main() -> None:
    parser = argparse.ArgumentParser(prog="flatten")
    commands = parser.add_subparsers(dest="command", required=True)

    pack = commands.add_parser("pack")
    pack.add_argument("source", type=Path)
    pack.add_argument("destination", type=Path, nargs="?")

    restore = commands.add_parser("restore")
    restore.add_argument("source", type=Path)
    restore.add_argument("destination", type=Path)

    args = parser.parse_args()

    if args.command == "pack":
        destination = args.destination or args.source.with_suffix(".flat")
        pack_file(args.source, destination)
        print(destination)

    elif args.command == "restore":
        restore_file(args.source, args.destination)
        print(args.destination)


if __name__ == "__main__":
    main()
