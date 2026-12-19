"""Fungsi inti utilindo. Semua contoh memakai data dummy."""

import datetime
import re

_SATUAN = [
    "",
    "satu",
    "dua",
    "tiga",
    "empat",
    "lima",
    "enam",
    "tujuh",
    "delapan",
    "sembilan",
    "sepuluh",
    "sebelas",
]

_BULAN_ID = [
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]


def format_rupiah(nilai):
    """Format angka jadi Rupiah: 1500000 -> 'Rp1.500.000'.

    >>> format_rupiah(1500000)
    'Rp1.500.000'
    >>> format_rupiah(0)
    'Rp0'
    >>> format_rupiah(-25000)
    '-Rp25.000'
    """
    if not isinstance(nilai, (int, float)):
        raise TypeError("nilai harus angka")
    negatif = nilai < 0
    bulat = int(round(abs(nilai)))
    teks = f"{bulat:,}".replace(",", ".")
    return f"{'-' if negatif else ''}Rp{teks}"


def terbilang(nilai):
    """Ubah bilangan bulat 0..999.999.999 jadi kata Bahasa Indonesia.

    >>> terbilang(0)
    'nol'
    >>> terbilang(115)
    'seratus lima belas'
    >>> terbilang(2026)
    'dua ribu dua puluh enam'
    """
    if not isinstance(nilai, int) or isinstance(nilai, bool):
        raise TypeError("nilai harus bilangan bulat")
    if nilai < 0 or nilai > 999_999_999:
        raise ValueError("nilai harus 0 sampai 999.999.999")
    if nilai == 0:
        return "nol"
    hasil = []
    juta, sisa = divmod(nilai, 1_000_000)
    ribu, sisa = divmod(sisa, 1_000)
    if juta:
        hasil.append(_tiga_digit(juta) + " juta")
    if ribu:
        hasil.append("seribu" if ribu == 1 else _tiga_digit(ribu) + " ribu")
    if sisa:
        hasil.append(_tiga_digit(sisa))
    return " ".join(hasil)


def _tiga_digit(nilai):
    hasil = []
    ratus, sisa = divmod(nilai, 100)
    if ratus:
        hasil.append("seratus" if ratus == 1 else _SATUAN[ratus] + " ratus")
    if sisa:
        if sisa < 12:
            hasil.append(_SATUAN[sisa])
        elif sisa < 20:
            hasil.append(_SATUAN[sisa - 10] + " belas")
        else:
            puluh, satuan = divmod(sisa, 10)
            kata = _SATUAN[puluh] + " puluh"
            if satuan:
                kata += " " + _SATUAN[satuan]
            hasil.append(kata)
    return " ".join(hasil)


def normalisasi_hp(nomor):
    """Normalisasi nomor HP Indonesia ke format +62.

    >>> normalisasi_hp("0812-3456-7890")
    '+6281234567890'
    >>> normalisasi_hp("+62 812 3456 7890")
    '+6281234567890'
    """
    bersih = re.sub(r"[\s\-().]", "", str(nomor))
    if bersih.startswith("+62"):
        bersih = bersih[1:]
    elif bersih.startswith("0"):
        bersih = "62" + bersih[1:]
    if not bersih.isdigit() or not bersih.startswith("62"):
        raise ValueError("nomor HP tidak dikenal")
    return "+" + bersih


def validasi_format_hp(nomor):
    """True bila format nomor HP Indonesia masuk akal (08/+628, 10-14 digit).

    >>> validasi_format_hp("081234567890")
    True
    >>> validasi_format_hp("0211234567")
    False
    """
    try:
        normal = normalisasi_hp(nomor)
    except ValueError:
        return False
    digit = normal[1:]
    return digit.startswith("628") and 11 <= len(digit) <= 15


def validasi_format_plat(plat):
    """True bila format plat nomor Indonesia masuk akal, mis. 'B 1234 ABC'.

    >>> validasi_format_plat("B 1234 ABC")
    True
    >>> validasi_format_plat("1234 B")
    False
    """
    pola = r"^[A-Z]{1,2}\s?\d{1,4}\s?[A-Z]{0,3}$"
    return bool(re.match(pola, str(plat).strip().upper()))


def format_tanggal_id(tanggal):
    """Format date jadi '19 Desember 2026'.

    >>> import datetime
    >>> format_tanggal_id(datetime.date(2026, 12, 19))
    '19 Desember 2026'
    """
    if not isinstance(tanggal, datetime.date):
        raise TypeError("tanggal harus datetime.date")
    return f"{tanggal.day} {_BULAN_ID[tanggal.month - 1]} {tanggal.year}"
