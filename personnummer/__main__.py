"""Command line entry point: python -m personnummer ..."""
import argparse
import json
import sys

from . import validate_personnummer


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="personnummer", description='Swedish personnummer validator')
    parser.add_argument('number', help='10 or 12 digits, with or without - or +')
    args = parser.parse_args(argv)

    result = validate_personnummer(_text(args.number))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
