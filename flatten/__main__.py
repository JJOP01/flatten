import argparse
import shutil
from pathlib import Path

from .filesystem import pack_file, restore_file, add_to_ignore, remove_from_ignore, list_ignore


def main() -> None:
    parser = argparse.ArgumentParser(prog="flatten")
    parser.add_argument("target", help="directory to flatten or restore")
    parser.add_argument("path", nargs="?", type=Path, help=".flat file or output path")
    parser.add_argument("destination", nargs="?", type=Path, help="optional restore destination")
    parser.add_argument("--replace", action="store_true", help="replace the source directory with the .flat archive")

    ignore = parser.add_mutually_exclusive_group()
    ignore.add_argument("--add", metavar="PATTERN", help="add an ignore pattern")
    ignore.add_argument("--remove", metavar="PATTERN", help="remove an ignore pattern")
    ignore.add_argument("--list", action="store_true", help="list ignore patterns")
    args = parser.parse_args()

    if args.target == "ignore":
        if args.add:
            add_to_ignore(args.add)
            print(f"[info] Added '{args.add}'.")
        elif args.remove:
            remove_from_ignore(args.remove)
            print(f"[info] Removed '{args.remove}'.")
        elif args.list:
            for pattern in list_ignore():
                print(pattern)
        else:
            parser.error("[error] Use --add, --remove, or --list.")
    elif args.add is not None or args.remove is not None or args.list:
        parser.error("[error] --add, --remove, and --list require the 'ignore' target.")
        
    elif args.target == "restore":
        if args.path is None:
            parser.error("[error] Missing .flat file.")

        restored = restore_file(args.path, args.destination)
        print(f"[info] Restored to '{restored}'.")
    else:
        source = Path(args.target)
        destination = args.path or source.with_suffix(".flat")
        if args.replace and destination.resolve().is_relative_to(source.resolve()):
            parser.error("[error] Output file cannot be inside the source directory when using --replace.")
            
        pack_file(source, destination)
        if args.replace:
            shutil.rmtree(source)
            print(f"[info] Replaced '{source}' with '{destination}'.")
        else:
            print(f"[info] Created '{destination}'.") 

if __name__ == "__main__":
    main()
