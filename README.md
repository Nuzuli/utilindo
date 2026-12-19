# utilindo 🇮🇩

Utilitas Indonesia ramah pemula — kumpulan fungsi Python kecil yang sering
dibutuhkan aplikasi Indonesia, dengan penjelasan Bahasa Indonesia dan
tanpa dependensi sama sekali.

Repo ini **terbuka untuk kolaborasi**. Baru belajar GitHub? Justru kamu
yang kami cari. Lihat [CONTRIBUTING.md](CONTRIBUTING.md) dan issue berlabel
`good first issue`.

## Fungsi yang sudah ada

| Fungsi | Contoh | Hasil |
| --- | --- | --- |
| `format_rupiah` | `format_rupiah(1500000)` | `'Rp1.500.000'` |
| `terbilang` | `terbilang(2026)` | `'dua ribu dua puluh enam'` |
| `normalisasi_hp` | `normalisasi_hp("0812-3456-7890")` | `'+6281234567890'` |
| `validasi_format_hp` | `validasi_format_hp("081234567890")` | `True` |
| `validasi_format_plat` | `validasi_format_plat("B 1234 ABC")` | `True` |
| `format_tanggal_id` | `format_tanggal_id(date(2026, 12, 19))` | `'19 Desember 2026'` |

## Cara pakai

```python
from utilindo import format_rupiah, terbilang

print(format_rupiah(1500000))  # Rp1.500.000
print(terbilang(1500000))      # satu juta lima ratus ribu
```

## Menjalankan tes

```bash
pip install pytest
pytest
```

## Ikut berkontribusi

1. Pilih issue berlabel `good first issue`, komentar "izin ambil ya".
2. Fork repo ini, buat perubahan kecilmu, tambah tes.
3. Kirim pull request. Maintainer akan review dengan ramah.

Semua contoh memakai data dummy. Jangan masukkan data pribadi asli
(nomor HP, NIK, plat asli) ke kode, tes, atau issue.

## Lisensi

MIT — bebas dipakai, termasuk untuk proyek komersial.
