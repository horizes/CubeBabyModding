"""Run from repository root: python -m unittest discover -s tests."""
import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from patch_v3518 import patch, check, COPY
class PatchTests(unittest.TestCase):
    def test_wrong_base(self):
        with self.assertRaises(ValueError):
            patch(bytes(504600))
    def test_wrong_size(self):
        with self.assertRaises(ValueError):
            check(b'')
    def test_payload_size(self):
        self.assertEqual(len(COPY),120)
    def test_crc_rejection(self):
        with self.assertRaises(ValueError):
            check(bytes(504600))
if __name__ == '__main__':
    unittest.main()
