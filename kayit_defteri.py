# kayit_defteri.py
# GEP1316 Kodlama Okuryazarlığı - Ödev 4
# BAU BUG Zone Oyun Geliştirme Kulübü - Etkinlik Katılım Defteri
# Her kayıt bir sözlüktür; tüm kayıtlar bir listede tutulur.

from datetime import datetime

TARIH_BICIMI = "%d.%m.%Y"

# Başlangıç için iki örnek kayıt (sözlüklerden oluşan liste)
kayitlar = [
    {"ad": "Deniz Kaya", "etkinlik": "Unity Atölyesi", "tarih": "12.11.2026", "sure": 3.0},
    {"ad": "Ece Demir", "etkinlik": "Game Jam Hazırlık", "tarih": "20.11.2026", "sure": 5.5},
]


def tarih_coz(metin):
    """'gg.aa.yyyy' biçimindeki metni datetime nesnesine çevirir.
    Biçim yanlışsa None döndürür."""
    try:
        return datetime.strptime(metin.strip(), TARIH_BICIMI)
    except ValueError:
        return None


def kayit_ekle(liste, ad, etkinlik, tarih, sure):
    """Listeye yeni bir kayıt (sözlük) ekler ve eklenen kaydı döndürür."""
    yeni_kayit = {"ad": ad, "etkinlik": etkinlik, "tarih": tarih, "sure": sure}
    liste.append(yeni_kayit)
    return yeni_kayit


def kayitlari_listele(liste):
    """Verilen listedeki kayıtları tablo gibi ekrana yazdırır."""
    if not liste:
        print("Gösterilecek kayıt yok.")
        return
    print(f"{'No':<4}{'Ad Soyad':<20}{'Etkinlik':<24}{'Tarih':<12}{'Süre (sa)':>9}")
    print("-" * 69)
    for i, kayit in enumerate(liste, start=1):
        print(f"{i:<4}{kayit['ad']:<20}{kayit['etkinlik']:<24}"
              f"{kayit['tarih']:<12}{kayit['sure']:>9.1f}")


def tarihten_sonra_filtrele(liste, baslangic):
    """Tarihi 'baslangic' tarihine eşit ya da ondan sonra olan kayıtları
    yeni bir liste olarak döndürür."""
    sonuc = []
    for kayit in liste:
        if tarih_coz(kayit["tarih"]) >= baslangic:
            sonuc.append(kayit)
    return sonuc


def ada_gore_ara(liste, aranan):
    """Adında 'aranan' metni geçen kayıtları döndürür (büyük/küçük harf duyarsız)."""
    aranan = aranan.lower()
    return [kayit for kayit in liste if aranan in kayit["ad"].lower()]


def ozet_hesapla(liste):
    """Toplam süre, ortalama süre ve en uzun katılımı içeren bir sözlük döndürür.
    Liste boşsa None döndürür."""
    if not liste:
        return None
    toplam = sum(kayit["sure"] for kayit in liste)
    en_uzun = max(liste, key=lambda kayit: kayit["sure"])
    return {
        "kayit_sayisi": len(liste),
        "toplam": toplam,
        "ortalama": toplam / len(liste),
        "en_uzun": en_uzun,
    }


def menu_goster():
    print("\n=== BUG Zone Etkinlik Katılım Defteri ===")
    print("1) Kayıt ekle")
    print("2) Kayıtları listele")
    print("3) Belirli bir tarihten sonraki kayıtlar")
    print("4) Ada göre ara")
    print("5) Özet (toplam / ortalama / en uzun)")
    print("0) Çıkış")


def main():
    while True:
        menu_goster()
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            ad = input("Ad Soyad: ").strip()
            etkinlik = input("Etkinlik adı: ").strip()
            tarih = input("Tarih (gg.aa.yyyy): ").strip()
            if not ad or not etkinlik:
                print("Hata: Ad ve etkinlik boş bırakılamaz.")
                continue
            if tarih_coz(tarih) is None:
                print("Hata: Tarih gg.aa.yyyy biçiminde olmalı (ör. 25.11.2026).")
                continue
            try:
                sure = float(input("Katılım süresi (saat): ").replace(",", "."))
            except ValueError:
                print("Hata: Süre bir sayı olmalı.")
                continue
            if sure <= 0:
                print("Hata: Süre 0'dan büyük olmalı.")
                continue
            kayit = kayit_ekle(kayitlar, ad, etkinlik, tarih, sure)
            print(f"Eklendi: {kayit['ad']} - {kayit['etkinlik']}")

        elif secim == "2":
            kayitlari_listele(kayitlar)

        elif secim == "3":
            baslangic = tarih_coz(input("Başlangıç tarihi (gg.aa.yyyy): "))
            if baslangic is None:
                print("Hata: Geçersiz tarih.")
                continue
            kayitlari_listele(tarihten_sonra_filtrele(kayitlar, baslangic))

        elif secim == "4":
            aranan = input("Aranacak ad: ").strip()
            kayitlari_listele(ada_gore_ara(kayitlar, aranan))

        elif secim == "5":
            ozet = ozet_hesapla(kayitlar)
            if ozet is None:
                print("Özet için kayıt yok.")
            else:
                print(f"Kayıt sayısı : {ozet['kayit_sayisi']}")
                print(f"Toplam süre  : {ozet['toplam']:.1f} saat")
                print(f"Ortalama süre: {ozet['ortalama']:.2f} saat")
                print(f"En uzun      : {ozet['en_uzun']['ad']} "
                      f"({ozet['en_uzun']['sure']:.1f} saat)")

        elif secim == "0":
            print("Çıkılıyor. Görüşmek üzere!")
            break

        else:
            print("Geçersiz seçim, lütfen 0-5 arası bir sayı girin.")


if __name__ == "__main__":
    main()
