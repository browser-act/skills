import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('get-challenge-id.py')


def run_script(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
    )


class GetChallengeIdTest(unittest.TestCase):
    def test_valid_hashtag_prints_js(self):
        result = run_script('fitness_2025')
        self.assertEqual(result.returncode, 0)
        self.assertIn('challengeName=fitness_2025', result.stdout)
        self.assertIn('(async () =>', result.stdout)

    def test_unicode_hashtag_prints_js(self):
        result = run_script('美食')
        self.assertEqual(result.returncode, 0)
        self.assertIn('(async () =>', result.stdout)

    def test_shell_metacharacters_are_rejected(self):
        result = run_script("'; echo pwn")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertIn('letters, digits, or underscores', result.stderr)

    def test_quote_is_rejected(self):
        result = run_script('a"b')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')

    def test_whitespace_is_rejected(self):
        result = run_script('a b')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')

    def test_empty_hashtag_is_rejected(self):
        result = run_script('')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')


if __name__ == '__main__':
    unittest.main()
