import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Açık",
    1: "Çoğunlukla açık",
    2: "Parçalı bulutlu",
    3: "Kapalı",
    45: "Sisli",
    48: "Kırağılı sis",
    51: "Hafif çisenti",
    53: "Orta çisenti",
    55: "Yoğun çisenti",
    61: "Hafif yağmur",
    63: "Orta yağmur",
    65: "Şiddetli yağmur",
    71: "Hafif kar",
    73: "Orta kar",
    75: "Yoğun kar",
    80: "Hafif sağanak",
    81: "Orta sağanak",
    82: "Şiddetli sağanak",
    95: "Gök gürültülü fırtına",
}


def sehir_koordinati_bul(sehir):
    """Şehir adından enlem, boylam ve resmi adı döndürür."""
    cevap = requests.get(
        GEOCODING_URL,
        params={"name": sehir, "count": 1, "language": "tr", "format": "json"},
        timeout=10,
    )
    cevap.raise_for_status()
    sonuclar = cevap.json().get("results")

    if not sonuclar:
        return None

    sonuc = sonuclar[0]
    return sonuc["latitude"], sonuc["longitude"], sonuc["name"]


def hava_durumu_getir(enlem, boylam):
    """Güncel hava durumu ve 3 günlük tahmini döndürür."""
    cevap = requests.get(
        FORECAST_URL,
        params={
            "latitude": enlem,
            "longitude": boylam,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "daily": "temperature_2m_max,temperature_2m_min,weather_code",
            "timezone": "auto",
            "forecast_days": 3,
        },
        timeout=10,
    )
    cevap.raise_for_status()
    return cevap.json()


def kodu_metne_cevir(kod):
    return WEATHER_CODES.get(kod, "Bilinmeyen durum")


def sonuclari_goster(sehir_adi, veri):
    guncel = veri["current"]
    print(f"\n📍 {sehir_adi}")
    print("-" * 40)
    print(f"Durum      : {kodu_metne_cevir(guncel['weather_code'])}")
    print(f"Sıcaklık   : {guncel['temperature_2m']} °C")
    print(f"Nem        : %{guncel['relative_humidity_2m']}")
    print(f"Rüzgar     : {guncel['wind_speed_10m']} km/s")

    print("\n3 Günlük Tahmin")
    print("-" * 40)
    gunluk = veri["daily"]
    for i, tarih in enumerate(gunluk["time"]):
        durum = kodu_metne_cevir(gunluk["weather_code"][i])
        endusuk = gunluk["temperature_2m_min"][i]
        enyuksek = gunluk["temperature_2m_max"][i]
        print(f"{tarih}  {durum:<20} {endusuk}° / {enyuksek}°")


def main():
    print("Hava Durumu Uygulaması")
    print("Çıkmak için 'q' yazın.\n")

    while True:
        sehir = input("Şehir adı: ").strip()
        if sehir.lower() == "q":
            print("Görüşmek üzere!")
            break
        if not sehir:
            continue

        try:
            konum = sehir_koordinati_bul(sehir)
            if konum is None:
                print("Şehir bulunamadı, lütfen başka bir ad deneyin.\n")
                continue

            enlem, boylam, resmi_ad = konum
            veri = hava_durumu_getir(enlem, boylam)
            sonuclari_goster(resmi_ad, veri)
            print()

        except requests.RequestException as hata:
            print(f"Bağlantı hatası: {hata}\n")


if __name__ == "__main__":
    main()