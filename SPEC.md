# Hello World — Specification

## Goal

Implement a tiny greeting helper and a command-line entry point.

## Implementation

### `src/hello.py`

Provide a function:

```python
def hello(name: str = "World") -> str:
    ...
```

Behavior:

- Return `"Hello, <name>!"` where `<name>` is the given name.
- Strip surrounding whitespace from `name` before use.
- If `name` is missing, empty, or whitespace-only after stripping, fall back to `"World"`.
- The default argument is `"World"`, so `hello()` returns `"Hello, World!"`.

### CLI

Running:

```bash
python3 -m src.hello [name]
```

must print the greeting followed by a newline.

- With no argument: print `Hello, World!`
- With an argument: pass that argument to `hello()` and print the result.
- If multiple arguments are given, join them with a single space and treat that as the name (so `python3 -m src.hello Ada Lovelace` prints `Hello, Ada Lovelace!`).

## Tests

Put tests in `tests/test_hello.py` using the Python standard library `unittest` module (no third-party test runner).

Add `src/__init__.py` and `tests/__init__.py` if needed so imports and discovery work.

### Required coverage

Tests must cover at least:

1. Default call: `hello()` == `"Hello, World!"`
2. Named greeting: `hello("Ada")` == `"Hello, Ada!"`
3. Surrounding whitespace is stripped: `hello("  Ada  ")` == `"Hello, Ada!"`
4. Empty string falls back to World: `hello("")` == `"Hello, World!"`
5. Whitespace-only falls back to World: `hello("   ")` == `"Hello, World!"`
6. CLI with no args prints `Hello, World!` (and a trailing newline)
7. CLI with a name argument prints the corresponding greeting

## Test command

```bash
python3 -m unittest discover -s tests -v
```

All tests must pass.

## Constraints

- Edit only files under `src/` and `tests/`.
- Use the standard library only. Do not add package dependencies.
- Do not modify this SPEC.md file.
