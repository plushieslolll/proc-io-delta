import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('proc-io-delta.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        result = subprocess.run(
            [sys.executable, SCRIPT, *['1']], input='read_bytes: 0\nread_bytes: 1024\n',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['inf']], input='read_bytes: 0\nwrite_bytes: 0\nread_bytes: 1024\nwrite_bytes: 0\n',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '2']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='read_bytes: 1\nwrite_bytes: 10\nread_bytes: 12\nwrite_bytes: 10',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'counter': 'read_bytes', 'delta_bytes': 11, 'interval_seconds': 2},
         {'counter': 'write_bytes', 'delta_bytes': 0, 'interval_seconds': 2}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['1'], 'read_bytes: 0\nwrite_bytes: 0\nread_bytes: 2048\nwrite_bytes: 0', 'read_bytes 2.00 KiB/s\nwrite_bytes 0.00 KiB/s')
        self.check(['1'], '', None)

if __name__ == '__main__':
    unittest.main()
