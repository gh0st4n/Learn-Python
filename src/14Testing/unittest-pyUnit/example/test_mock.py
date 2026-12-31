"""Contoh mocking dengan unittest.mock."""

import unittest
from unittest.mock import patch, MagicMock


def ambil_tahun():
    import datetime

    return datetime.datetime.now().year


class TestMock(unittest.TestCase):
    @patch("datetime.datetime")
    def test_tahun(self, mock_dt):
        mock_dt.now.return_value.year = 2025
        self.assertEqual(ambil_tahun(), 2025)

    def test_magic_mock(self):
        m = MagicMock()
        m.hitung.return_value = 42
        self.assertEqual(m.hitung(1, 2), 42)
        m.hitung.assert_called_once_with(1, 2)


if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
