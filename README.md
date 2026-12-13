# BLM101 Dönem Projesi - 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

## Öğrenci Bilgileri

- Ad Soyad: Rabia Erdoğmuş
- Öğrenci Numarası:26360859060
- Bölüm / Sınıf:Bilgisayar Mühendisliği - 1. Sınıf (Şube 1)
- Ders: BLM101 - Bilgisayar Mühendisliğine Giriş
- Üniversite: Bursa Teknik Üniversitesi

## Proje Konusu

1. Proje - Sayısal Mantık ve Aritmetik Devreler (Sanal Kapılar ile 4-Bit Tam Toplayıcı Simülatörü)

- Kitap Referansı: Chapter 2 - 2.1 Computer Architecture: Gates and Circuits

Bu projede Python dilinin hazır + operatörü kullanılmadan, temel mantık kapıları (NOT, AND, OR, XOR) fonksiyonlar halinde tanımlanmış ve bu kapılar birbirine bağlanarak iki adet 4-bitlik ikilik sayıyı sağdan sola toplayan bir dijital devre simülatörü hazırlanmıştır.

## Dosya Yapısı


BLM101_26360859060_RabiaErdogmus/
├── src/
│   ├── full_adder.py        # Mantık kapıları, Half/Full Adder ve 4-bit toplayıcı programı
│   └── test_full_adder.py   # Doğruluk tabloları, 256 ikili çift ve '+' yasağı testleri
├── sunum.docx               # 28 sayfalık düzenlenebilir Word sunumu (teslim öncesi PDF'e çevrilebilir)
└── README.md                # Proje dokümantasyonu


## Kurulum ve Çalıştırma

Program yalnızca standart Python özelliklerini kullanır, ek bir paket kurulumu gerektirmez. Python 3.6 veya üzeri herhangi bir sürümle çalışır.

Proje ana dizinindeyken terminalde şu komutla simülatör başlatılabilir:


python src/full_adder.py


Program çalıştırıldığında kullanıcıdan 4 haneli iki ikilik sayı ister. Hatalı bir giriş yapılırsa (örneğin 4 haneden kısa/uzun veya 0 ve 1 dışında karakter içeriyorsa) uyarı vererek sayıyı tekrar sorar. İşlem tamamlandıktan sonra yeni bir toplama yapmak isteyip istemediğinizi sorar; giriş akışı sona erdiğinde (EOF) hata vermeden kapanır.

Birim testlerini çalıştırmak için:


python src/test_full_adder.py

## Proje ve Algoritma Açıklaması

### 1. Temel Mantık Kapıları

Bilgisayar işlemcilerinde aritmetik işlemler mantık kapıları üzerinden yürütülür. Kod içinde ^ veya + gibi hazır operatörler yerine şu dört kapı fonksiyonu yazılmıştır:

- NOT(a): Giriş 0 ise 1, 1 ise 0 döndürür.
- AND(a, b): Her iki giriş 1 olduğunda 1, aksi durumda 0 döndürür. İkilik toplamada elde (carry) üretiminde kullanılır.
- OR(a, b): Girişlerden en az biri 1 olduğunda 1, ikisi de 0 ise 0 döndürür.
- XOR(a, b): Girişler farklıysa 1, aynıysa 0 döndürür. Kodda doğrudan ^ yazmak yerine OR(AND(a, NOT(b)), AND(NOT(a), b)) şeklinde temel kapılardan kurulmuştur.

| A | B | NOT A | AND(A, B) | OR(A, B) | XOR(A, B) |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 0 |

### 2. Half Adder ve Full Adder

-Half Adder (half_adder(a, b)): İki tek biti toplar. Basamak toplamınıXOR(a, b), elde bitini ise AND(a, b) ile hesaplayıp (toplam, elde) olarak döndürür. Önceki basamaktan gelen elde girişini alamadığı için tek başına çok basamaklı toplamada yetersiz kalır.
-Full Adder (full_adder(a, b, cin)):Önceki basamaktan gelen eldeyi (cin) de hesaba katar. İki adet half_adder ve bir OR kapısı bağlanarak oluşturulur:
  1. İlk half_adder(a, b) çağrısı ile ara_toplam ve elde1 hesaplanır.
  2. İkinci half_adder(ara_toplam, cin) çağrısı ile basamağın son_toplam değeri ve elde2 hesaplanır.
  3. İki aşamadan herhangi birinde elde oluştuysa bunu sonraki basamağa aktarmak için cout = OR(elde1, elde2) döndürülür.

### 3. 4-Bit Ripple-Carry (Dalgalanan Elde) Mantığı

dort_bit_topla(sayi1, sayi2) fonksiyonu, 4 karakterli iki ikilik metni sağdan sola doğru işler:

1. Başlangıçta elde = 0 atanır ve 4 elemanlı sonuc_bitleri listesi hazırlanır.
2. Döngü enumerate((3, 2, 1, 0)) sırasıyla ilerler. Metinde indeks 3 en sağdaki biti (en anlamsız bit - LSB), indeks 0 ise en soldaki biti (en anlamlı bit - MSB) temsil eder. Bu sayede döngü sayacı artırmak için bile `+` kullanılmaz.
3. Her adımda ilgili bitler full_adder(a, b, elde) fonksiyonuna gönderilir. Çıkan toplam biti sonuç listesinin aynı indeksine yazılır, yeni_elde ise bir sonraki basamağa aktarılır.
4. İşlem tamamlandığında .join(sonuc_bitleri) ile 4-bit sonuç ve f-string ile en baştaki nihai eldeyi içeren 5-bitlik sonuç elde edilir. Son basamaktan 1 elde çıkarsa 4-bit sınırı (15) aşıldığı için taşma oluştuğu gösterilir.

### 4. Fonksiyon Özeti (`src/full_adder.py`)

- NOT(a), AND(a, b), OR(a, b), XOR(a, b): Temel mantık kapısı fonksiyonları.
- half_adder(a, b): İki bitlik yarı toplayıcı.
- full_adder(a, b, cin): Üç girişli tam toplayıcı.
- gecerli_dort_bit_mi(metin): Girilen değerin 4 haneli ikilik sayı olup olmadığını kontrol eder.
  dort_bit_al(mesaj): Kullanıcıdan geçerli bir 4-bit sayı alır.
- dort_bit_topla(sayi1, sayi2): 4 basamağı sağdan sola full_adder ile toplar ve adım listesini oluşturur.
- sonucu_yazdir(...): Basamak tablosunu ve sonuç özetini ekrana basar.
- main(): Program akışını yönetir.

## Örnek Çalışma Çıktısı

1011 (11) ve 0110 (6) sayıları girildiğinde alınan konsol çıktısı:


=== 4-Bit Tam Toplayıcı (Full Adder) Simülatörü ===

1. 4-bit ikilik sayıyı giriniz (örn. 1011): 1011
2. 4-bit ikilik sayıyı giriniz (örn. 0110): 0110

Giriş A: 1011 (Onluk: 11)
Giriş B: 0110 (Onluk: 6)
-------------------------------------------------------
Basamak | A | B | Gelen Elde | Toplam | Çıkan Elde
-------------------------------------------------------
 Bit 0  | 1 | 0 |     0      |   1    |     0
 Bit 1  | 1 | 1 |     0      |   0    |     1
 Bit 2  | 0 | 1 |     1      |   0    |     1
 Bit 3  | 1 | 0 |     1      |   0    |     1
-------------------------------------------------------
4-Bit Sonuç        : 0001 (Onluk: 1)
Nihai Elde / Taşma : 1 (Var (Taşma oluştu))
Tam 5-Bit Sonuç    : 10001 (Onluk: 17)

Yeni bir toplama işlemi yapmak ister misiniz? (E/H): H


src/test_full_adder.py çalıştırıldığında alınan çıktı:


Tüm testler başarıyla geçti:
- NOT, AND, OR, XOR doğruluk tabloları: OK
- Half Adder (4 durum) ve Full Adder (8 durum): OK
- Giriş doğrulama kontrolleri: OK
- 1011 + 0110 adım izleme testi: OK
- 0000..1111 arası tüm 256 ikili çift: OK
- full_adder.py AST '+' yasağı kontrolü: OK


