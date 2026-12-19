import datetime

import pytest

from utilindo import (
    format_rupiah,
    format_tanggal_id,
    normalisasi_hp,
    terbilang,
    validasi_format_hp,
    validasi_format_plat,
)


def test_format_rupiah():
    assert format_rupiah(1500000) == "Rp1.500.000"
    assert format_rupiah(0) == "Rp0"
    assert format_rupiah(-25000) == "-Rp25.000"
    with pytest.raises(TypeError):
        format_rupiah("seribu")


def test_terbilang():
    assert terbilang(0) == "nol"
    assert terbilang(11) == "sebelas"
    assert terbilang(115) == "seratus lima belas"
    assert terbilang(1000) == "seribu"
    assert terbilang(2026) == "dua ribu dua puluh enam"
    assert terbilang(1_500_000) == "satu juta lima ratus ribu"
    with pytest.raises(ValueError):
        terbilang(-1)


def test_hp():
    assert normalisasi_hp("0812-3456-7890") == "+6281234567890"
    assert validasi_format_hp("081234567890") is True
    assert validasi_format_hp("+6281234567890") is True
    assert validasi_format_hp("0211234567") is False
    assert validasi_format_hp("bukan nomor") is False


def test_plat():
    assert validasi_format_plat("B 1234 ABC") is True
    assert validasi_format_plat("F 99 Z") is True
    assert validasi_format_plat("1234 B") is False


def test_tanggal():
    assert format_tanggal_id(datetime.date(2026, 12, 19)) == "19 Desember 2026"
