import unittest

import teks


class TestHitungKata(unittest.TestCase):
    def test_kosong(self):
        self.assertEqual(teks.hitung_kata(""), 0)

    def test_spasi_ganda(self):
        self.assertEqual(teks.hitung_kata("  satu dua   tiga "), 3)


class TestBalikKata(unittest.TestCase):
    def test_kosong(self):
        self.assertEqual(teks.balik_kata(""), "")

    def test_biasa(self):
        self.assertEqual(teks.balik_kata("aku suka kopi"), "kopi suka aku")


class TestPalindrom(unittest.TestCase):
    def test_kosong(self):
        self.assertTrue(teks.palindrom(""))

    def test_ya(self):
        self.assertTrue(teks.palindrom("Kasur ini rusak"))

    def test_tidak(self):
        self.assertFalse(teks.palindrom("kopi"))


if __name__ == "__main__":
    unittest.main()
