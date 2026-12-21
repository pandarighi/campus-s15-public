# AGENTS.md

- Stack: Python 3 standar, tanpa dependensi dan tanpa internet.
- Install: tidak ada. Dev: edit `teks.py` dan `test_teks.py` di root repo.
- Test: `PYTHONPYCACHEPREFIX=/tmp/pyc python3 -m unittest discover -v`
- Build: `PYTHONPYCACHEPREFIX=/tmp/pyc python3 -m compileall -q .`
- Konvensi: fungsi murni kecil; satu kelas `unittest.TestCase` per fungsi; nilai harapan literal; branch `agent/<id>/<nama>`, commit lokal setelah tes lulus; satu PR per langkah.
- Larangan: dependensi baru, `str.title()`, regex rumit, `eval`, I/O/jaringan, rahasia/NIK/kartu di kode, mengubah `.github/`, hook, `.gitattributes`, `.gitmodules`, mengurangi tes lama, merge sendiri (hanya CEO).
