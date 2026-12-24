# Alih Aksara Rejang

Kode sumber situs **[aksara.terus.in/rejang](https://aksara.terus.in/rejang/)**: alat gratis untuk menulis aksara Rejang (Ka Ga Nga).

- **Alih aksara**: ubah tulisan Latin ke aksara Rejang dan sebaliknya. Tanda vokal (i, u, é, o, ai, au, eu, ea), tanda akhir ng, n, r, dan h, serta virama untuk konsonan akhir lain dipasang otomatis. mb, nd, ngg, dan nj di depan vokal menjadi huruf ngimbang. Angka tetap 0–9 karena aksara Rejang tidak punya angka.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Rejang, sisipkan gambar, lalu cetak atau simpan PDF.
- **Semboyan**: semboyan dan ungkapan Rejang dalam aksaranya.
- **Tabel huruf**: huruf dasar, huruf ngimbang, tanda vokal, tanda akhir, virama, dan tanda bagian.

Aksara ditampilkan dengan font Noto Sans Rejang.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`window.AksaraRejang`). `index.html` dibangun oleh `_alat/buat-rejang.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
