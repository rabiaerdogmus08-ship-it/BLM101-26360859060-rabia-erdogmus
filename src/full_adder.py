# Bu fonksiyon tek bir ikilik girişi tersine çevirir (0 -> 1, 1 -> 0).
def NOT(a):
    return 1 if a == 0 else 0


# Bu fonksiyon iki girişin ikisi de 1 ise 1, aksi durumda 0 döndürür.
def AND(a, b):
    return 1 if (a == 1 and b == 1) else 0


# Bu fonksiyon girişlerden en az biri 1 ise 1, ikisi de 0 ise 0 döndürür.
def OR(a, b):
    return 1 if (a == 1 or b == 1) else 0

# Bu fonksiyon XOR kapısını NOT, AND ve OR kapılarını bağlayarak kurar.
def XOR(a, b):
    sol = AND(a, NOT(b))
    sag = AND(NOT(a), b)
    return OR(sol, sag)


# Bu fonksiyon iki tek biti toplayıp (Toplam, Elde) ikilisini döndürür.
def half_adder(a, b):
    toplam = XOR(a, b)
    elde = AND(a, b)
    return toplam, elde


# Bu fonksiyon gelen eldeyi (cin) de katarak üç biti toplar ve (Toplam, Cout) döndürür.
def full_adder(a, b, cin):
    ara_toplam, elde1 = half_adder(a, b)
    son_toplam, elde2 = half_adder(ara_toplam, cin)
    cout = OR(elde1, elde2)
    return son_toplam, cout


# Bu fonksiyon girilen metnin yalnızca '0' ve '1' içeren 4 haneli bir ikilik sayı olduğunu doğrular.
def gecerli_dort_bit_mi(metin):
    if len(metin) != 4:
        return False
    for karakter in metin:
        if karakter != "0" and karakter != "1":
            return False
    return True

# Bu fonksiyon kullanıcıdan 4 haneli geçerli bir ikilik sayı alır, giriş akışı biterse None döndürür.
def dort_bit_al(mesaj):
    while True:
        try:
            deger = input(mesaj).strip()
        except EOFError:
            return None
        if gecerli_dort_bit_mi(deger):
            return deger
        print("Hata: Sadece 0 ve 1 rakamlarından oluşan 4 haneli bir sayı giriniz.")

# Bu fonksiyon iki 4-bit ikilik sayıyı sağdan sola (LSB -> MSB) Ripple-Carry yöntemiyle toplar.
def dort_bit_topla(sayi1, sayi2):
    sonuc_bitleri = ["0", "0", "0", "0"]
    elde = 0
    adimlar = []
    # İndeks 3 en sağdaki biti (LSB), indeks 0 ise en soldaki biti (MSB) gösterir.
    for basamak, indeks in enumerate((3, 2, 1, 0)):
        a = int(sayi1[indeks])
        b = int(sayi2[indeks])
        toplam, yeni_elde = full_adder(a, b, elde)
        sonuc_bitleri[indeks] = str(toplam)
        adimlar.append((basamak, a, b, elde, toplam, yeni_elde))
        elde = yeni_elde  # Çıkan elde bir sonraki basamağa aktarılır.
    sonuc_4bit = "".join(sonuc_bitleri)
    sonuc_5bit = f"{elde}{sonuc_4bit}"
    return sonuc_4bit, elde, sonuc_5bit, adimlar

# Bu fonksiyon basamak tablosunu ve nihai 4-bit / 5-bit toplam sonuçlarını ekrana yazdırır.
def sonucu_yazdir(sayi1, sayi2, sonuc_4bit, nihai_elde, sonuc_5bit, adimlar):
    print(f"\nGiriş A: {sayi1} (Onluk: {int(sayi1, 2)})")
    print(f"Giriş B: {sayi2} (Onluk: {int(sayi2, 2)})")
    print("-" * 55)
    print("Basamak | A | B | Gelen Elde | Toplam | Çıkan Elde")
    print("-" * 55)

    for basamak, a, b, cin, toplam, cout in adimlar:
        print(f" Bit {basamak}  | {a} | {b} |     {cin}      |   {toplam}    |     {cout}")

    tasma_durumu = "Var (Taşma oluştu)" if nihai_elde == 1 else "Yok"
    print("-" * 55)
    print(f"4-Bit Sonuç        : {sonuc_4bit} (Onluk: {int(sonuc_4bit, 2)})")
    print(f"Nihai Elde / Taşma : {nihai_elde} ({tasma_durumu})")
    print(f"Tam 5-Bit Sonuç    : {sonuc_5bit} (Onluk: {int(sonuc_5bit, 2)})")

# Bu fonksiyon kullanıcıdan sayıları alır, simülasyonu çalıştırır ve tekrar isteğini kontrol eder.
def main():
    print("=== 4-Bit Tam Toplayıcı (Full Adder) Simülatörü ===")
    while True:
        sayi1 = dort_bit_al("\n1. 4-bit ikilik sayıyı giriniz (örn. 1011): ")
        if sayi1 is None:
            break
        sayi2 = dort_bit_al("2. 4-bit ikilik sayıyı giriniz (örn. 0110): ")
        if sayi2 is None:
            break

        sonuc_4bit, nihai_elde, sonuc_5bit, adimlar = dort_bit_topla(sayi1, sayi2)
        sonucu_yazdir(sayi1, sayi2, sonuc_4bit, nihai_elde, sonuc_5bit, adimlar)

        try:
            devam = input("\nYeni bir toplama işlemi yapmak ister misiniz? (E/H): ").strip().upper()
        except EOFError:
            break
        if devam not in ("E", "EVET"):
            break

if __name__ == "__main__":
    main()