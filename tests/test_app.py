import io
import unittest
from contextlib import redirect_stdout

from claude_practice_one import __version__
from claude_practice_one.app import main


class AppTest(unittest.TestCase):
    def test_version(self):
        self.assertEqual(__version__, "0.1.0")

    def test_main_prints_message(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            main()
        self.assertIn("Hello from claude_practice_one!", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
