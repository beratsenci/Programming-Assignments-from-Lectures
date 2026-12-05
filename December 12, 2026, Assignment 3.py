import random

tutulan_sayi = random.randint(1, 20)
kalan_hak = 5

print("\nBir ile Yirmi Arasında Bir Sayı Tuttum, Bu Sayıyı Tahmin Etmek İçin Hakkınız Bulunuyor.")

while kalan_hak > 0:
    try:
        tahmin = int(input(f"\nTahmininiz Nedir? (Kalan Hakkınız: {kalan_hak}): "))
    except ValueError:
        print("Lütfen Geçerli Bir Tam Sayı Giriniz.")
        continue

    if tahmin < 1 or tahmin > 20:
        print("Lütfen Bir ile Yirmi Arasında Bir Sayı Giriniz.")
        continue

    if tahmin == tutulan_sayi:
        print(f"Tebrikler! Tuttuğum {tutulan_sayi} Sayısını Doğru Bildiniz.")
        break
    elif tahmin < tutulan_sayi:
        print("Lütfen Daha Büyük Bir Sayı Deneyiniz.")
    else:
        print("Lütfen Daha Küçük Bir Sayı Deneyiniz.")

    kalan_hak -= 1

if kalan_hak == 0:
    print("\nTahmin Etme Hakkınız bitti, Tuttuğum Sayıyı Bilemediniz.")
