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

    def test_examples(self):
        self.check(['1'], 'read_bytes: 0\nwrite_bytes: 0\nread_bytes: 2048\nwrite_bytes: 0', 'read_bytes 2.00 KiB/s\nwrite_bytes 0.00 KiB/s')
        self.check(['1'], '', None)

if __name__ == '__main__':
    unittest.main()
