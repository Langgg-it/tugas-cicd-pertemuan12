import pytest

from src.calculator import bagi, kali, kurang, tambah


def test_operasi_dasar() -> None:
    assert tambah(2, 3) == 5
    assert kurang(5, 2) == 3
    assert kali(3, 4) == 12
    assert bagi(10, 2) == 5.0


def test_bagi_nol() -> None:
    with pytest.raises(ValueError, match="Tidak dapat membagi dengan nol"):
        bagi(10, 0)
