"""Tiny greeting helper with a command-line entry point."""

import sys

DEFAULT_NAME = "World"


def hello(name: str = DEFAULT_NAME) -> str:
    """Return a greeting for ``name``, falling back to "World" if blank."""
    cleaned = (name or "").strip()
    if not cleaned:
        cleaned = DEFAULT_NAME
    return f"Hello, {cleaned}!"


def main(argv=None) -> int:
    """CLI entry point: greet the space-joined arguments, or the world."""
    if argv is None:
        argv = sys.argv[1:]
    name = " ".join(argv) if argv else DEFAULT_NAME
    print(hello(name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
