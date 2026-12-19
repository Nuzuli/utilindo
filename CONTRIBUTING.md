# Panduan Kontribusi utilindo

Halo, terima kasih sudah mampir! Repo ini memang dibuat supaya pemula
bisa merasakan pull request pertamanya. Tidak perlu sungkan, tidak ada
pertanyaan bodoh di sini.

## Langkah pemula (15 menit)

1. **Pilih issue** berlabel `good first issue`. Baca baik-baik, lalu
   komentar: "Halo kak, izin ambil issue ini ya 🙏"
2. **Fork** repo ini (tombol Fork di kanan atas), lalu clone fork-mu:
   `git clone https://github.com/USERNAME/utilindo.git`
3. **Buat perubahan kecil** sesuai issue. Satu issue = satu perubahan.
4. **Tambah tes** di folder `tests/` dan jalankan `pytest` sampai hijau.
5. **Format kode** dengan black: `pip install black && black .`
6. **Commit dan push** ke fork-mu, lalu buka **Pull Request** ke repo ini.
   Isi template PR-nya, sebut nomor issue-nya (mis. `Menjawab issue #3`).

Maintainer akan review. Kalau ada yang perlu diperbaiki, itu wajar —
kami bantu arahkan, bukan menolak mentah-mentah.

## Aturan main

- Penjelasan dan komentar kode memakai **Bahasa Indonesia**.
- Tanpa dependensi baru (stdlib saja).
- Semua contoh **data dummy** — jangan data pribadi asli.
- Fungsi baru wajib ada tes + contoh di README.
- Bersikap ramah. Kita semua pernah jadi pemula.
