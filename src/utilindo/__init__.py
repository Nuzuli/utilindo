"""utilindo — utilitas Indonesia ramah pemula.

Kumpulan fungsi kecil yang sering dibutuhkan aplikasi Indonesia:
format Rupiah, terbilang, validasi format nomor HP dan plat nomor.
Tanpa dependensi, penjelasan Bahasa Indonesia, terbuka untuk kontribusi.
"""

from utilindo.core import (
    format_rupiah,
    format_tanggal_id,
    normalisasi_hp,
    terbilang,
    validasi_format_hp,
    validasi_format_plat,
)

__all__ = [
    "format_rupiah",
    "format_tanggal_id",
    "normalisasi_hp",
    "terbilang",
    "validasi_format_hp",
    "validasi_format_plat",
]

__version__ = "0.1.0"
