import argparse
from pathlib import Path

from .filesystem import pack_file, restore_file, add_to_ignore, remove_from_ignore, list_ignore


def main() -> None:
    parser = argparse.ArgumentParser(prog="flatten")
    parser.add_argument("target", help="directory to flatten or restore")
    parser.add_argument("path", nargs="?", type=Path, help=".flat file / output path")
    parser.add_argument("destination", nargs="?", type=Path, help="optional restore destination")
    
    parser.add_argument("--add", help="add an ignore pattern")
    parser.add_argument("--remove", action="store_true", help="remove an ignore pattern")
    parser.add_argument("--list", action="store_true", help="list ignore patterns")
    args = parser.parse_args()

    if args.target == "ignore":
        if args.add:
            add_to_ignore(args.add)
            print(f"Added '{args.add}'.")
        elif args.remove:
            remove_from_ignore(args.remove)
            print(f"Removed '{args.remove}'.")
        elif args.list:
            for pattern in list_ignore():
                print(pattern)
        else:
            parser.error("Use --add, --remove, or --list.")
        
    elif args.target == "restore":
        if args.path is None:
            parser.error("Missing .flat file.")

        restored = restore_file(args.path, args.destination)
        print(f"Restored to '{restored}'.")
    else:
        source = Path(args.target)
        destination = args.path or source.with_suffix(".flat")

        pack_file(source, destination)
        print(f"Created '{destination}'.")
 

if __name__ == "__main__":
    main()
