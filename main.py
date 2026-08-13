import argparse


def init(args):
    print("init")
    pass

def main():
    parser = argparse.ArgumentParser(prog="mini-git", description="A tiny git-like CLI.")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available subcommands")
    parser_init = subparsers.add_parser("init", help="Initialize a new repository")
    parser_init.set_defaults(func=init)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
