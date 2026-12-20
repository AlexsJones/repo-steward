"""decide.sh must tell its session that its own launcher is not a competitor.

On 2026-12-20 an executor saw decide.sh (its own parent, also in .decide.pid)
in the process list, took it for a second executor, and did nothing.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


class DecidePromptTest(unittest.TestCase):
    def test_prompt_names_its_own_launcher(self):
        script = (ROOT / "decide.sh").read_text(encoding="utf-8")
        prompt = re.search(r'^PROMPT="(.*)"$', script, re.M).group(1)
        self.assertIn("PID $$", prompt)
        self.assertIn("YOUR OWN launcher", prompt)
        self.assertIn(".decide.pid", prompt)


if __name__ == "__main__":
    unittest.main()
