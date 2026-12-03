import os
import subprocess
import sys
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from src.hello import hello  # noqa: E402


class TestHelloFunction(unittest.TestCase):
    def test_default(self):
        self.assertEqual(hello(), "Hello, World!")

    def test_named(self):
        self.assertEqual(hello("Ada"), "Hello, Ada!")

    def test_strips_surrounding_whitespace(self):
        self.assertEqual(hello("  Ada  "), "Hello, Ada!")

    def test_empty_falls_back_to_world(self):
        self.assertEqual(hello(""), "Hello, World!")

    def test_whitespace_only_falls_back_to_world(self):
        self.assertEqual(hello("   "), "Hello, World!")


class TestHelloCLI(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "src.hello", *args],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )

    def test_cli_no_args(self):
        result = self.run_cli()
        self.assertEqual(result.stdout, "Hello, World!\n")

    def test_cli_with_name(self):
        result = self.run_cli("Ada")
        self.assertEqual(result.stdout, "Hello, Ada!\n")

    def test_cli_multiple_args_joined(self):
        result = self.run_cli("Ada", "Lovelace")
        self.assertEqual(result.stdout, "Hello, Ada Lovelace!\n")

    def test_cli_whitespace_arg_falls_back_to_world(self):
        result = self.run_cli("   ")
        self.assertEqual(result.stdout, "Hello, World!\n")


if __name__ == "__main__":
    unittest.main()
