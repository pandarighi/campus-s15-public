import unittest

from teks import hitung_kata, balik_kata, palindrom


class TestHitungKata(unittest.TestCase):
    def test_kosong(self):
        self.assertEqual(hitung_kata(""), 0)

    def test_spasi_ganda(self):
        self.assertEqual(hitung_kata("  satu dua   tiga "), 3)

    def test_tab_newline(self):
        self.assertEqual(hitung_kata("a\tb\nc"), 3)


class TestBalikKata(unittest.TestCase):
    def test_kosong(self):
        self.assertEqual(balik_kata(""), "")

    def test_biasa(self):
        self.assertEqual(balik_kata("aku suka kopi"), "kopi suka aku")

    def test_spasi_ganda(self):
        self.assertEqual(balik_kata("  a   b "), "b a")


class TestPalindrom(unittest.TestCase):
    def test_kosong(self):
        self.assertTrue(palindrom(""))

    def test_kalimat(self):
        self.assertTrue(palindrom("Kasur ini rusak"))

    def test_bukan(self):
        self.assertFalse(palindrom("kopi"))


if __name__ == "__main__":
    unittest.main()
