import ast
from pathlib import Path
from full_adder import (
    AND,
    NOT,
    OR,
    XOR,
    dort_bit_topla,
    full_adder,
    gecerli_dort_bit_mi,
    half_adder,
)

# Bu fonksiyon NOT, AND, OR ve XOR kapılarının doğruluk tablolarını test eder.
def test_temel_kapilar():
    assert NOT(0) == 1 and NOT(1) == 0
    assert AND(0, 0) == 0
    assert AND(0, 1) == 0
    assert AND(1, 0) == 0
    assert AND(1, 1) == 1
    assert OR(0, 0) == 0
    assert OR(0, 1) == 1
    assert OR(1, 0) == 1
    assert OR(1, 1) == 1
    assert XOR(0, 0) == 0
    assert XOR(0, 1) == 1
    assert XOR(1, 0) == 1
    assert XOR(1, 1) == 0


# Bu fonksiyon Half Adder ve Full Adder doğruluk tablolarını eksiksiz doğrular.
def test_toplayicilar():
    assert half_adder(0, 0) == (0, 0)
    assert half_adder(0, 1) == (1, 0)
    assert half_adder(1, 0) == (1, 0)
    assert half_adder(1, 1) == (0, 1)

    beklenen_full = {
        (0, 0, 0): (0, 0),
        (0, 0, 1): (1, 0),
        (0, 1, 0): (1, 0),
        (0, 1, 1): (0, 1),
        (1, 0, 0): (1, 0),
        (1, 0, 1): (0, 1),
        (1, 1, 0): (0, 1),
        (1, 1, 1): (1, 1),
    }
    for (a, b, cin), beklenen in beklenen_full.items():
        assert full_adder(a, b, cin) == beklenen

# Bu fonksiyon geçerli ve hatalı 4-bit giriş metinlerinin doğru ayırt edildiğini test eder.
def test_giris_kontrolu():
    for gecerli in ("0000", "1011", "0110", "1111"):
        assert gecerli_dort_bit_mi(gecerli) is True
    for hatali in ("", "101", "10101", "1021", "abcd", "10 1"):
        assert gecerli_dort_bit_mi(hatali) is False

# Bu fonksiyon 1011 ve 0110 örneğinin adım adım toplamasını ve tüm 256 ikili çifti test eder.
def test_dort_bit_toplama():
    sonuc_4bit, nihai_elde, sonuc_5bit, adimlar = dort_bit_topla("1011", "0110")
    assert sonuc_4bit == "0001"
    assert nihai_elde == 1
    assert sonuc_5bit == "10001"
    assert adimlar == [
        (0, 1, 0, 0, 1, 0),
        (1, 1, 1, 0, 0, 1),
        (2, 0, 1, 1, 0, 1),
        (3, 1, 0, 1, 0, 1),
    ]

    for sayi_a in range(16):
        for sayi_b in range(16):
            ikilik_a = format(sayi_a, "04b")
            ikilik_b = format(sayi_b, "04b")
            beklenen_5bit = format(sayi_a + sayi_b, "05b")
            s4, elde, s5, _ = dort_bit_topla(ikilik_a, ikilik_b)
            assert s5 == beklenen_5bit
            assert elde == int(beklenen_5bit[0])
            assert s4 == beklenen_5bit[1:]

 
# Bu fonksiyon full_adder.py kaynak kodunda hiç '+' operatörü kullanılmadığını AST ile doğrular.
def test_arti_operatoru_yok():
    kaynak_yolu = Path(__file__).resolve().parent / "full_adder.py"
    kaynak_kod = kaynak_yolu.read_text(encoding="utf-8")
    agac = ast.parse(kaynak_kod)
    for dugum in ast.walk(agac):
        assert not isinstance(dugum, (ast.Add, ast.UAdd)), "full_adder.py içinde '+' operatörü bulunmamalıdır!"


if __name__ == "__main__":
    test_temel_kapilar()
    test_toplayicilar()
    test_giris_kontrolu()
    test_dort_bit_toplama()
    test_arti_operatoru_yok()
    print("Tüm testler başarıyla geçti:")
    print("- NOT, AND, OR, XOR doğruluk tabloları: OK")
    print("- Half Adder (4 durum) ve Full Adder (8 durum): OK")
    print("- Giriş doğrulama kontrolleri: OK")
    print("- 1011 + 0110 adım izleme testi: OK")
    print("- 0000..1111 arası tüm 256 ikili çift: OK")
    print("- full_adder.py AST '+' yasağı kontrolü: OK")
