# Hava Durumu Uygulaması

Python ve Open-Meteo API kullanarak şehir bazlı güncel hava durumu ve 3 günlük tahmin gösteren komut satırı uygulaması.

## Özellikler
- Şehir adına göre konum bulma (geocoding)
- Güncel sıcaklık, nem ve rüzgar bilgisi
- 3 günlük en düşük/en yüksek sıcaklık tahmini
- API anahtarı gerektirmez

## Kullanılan Teknolojiler
- Python 3
- requests kütüphanesi
- Open-Meteo API

## Kurulum
1. Repoyu klonla:
   `git clone https://github.com/kullanici-adi/hava-durumu-uygulamasi.git`
2. Bağımlılıkları yükle:
   `pip install -r requirements.txt`
3. Uygulamayı çalıştır:
   `python hava_durumu.py`

## Örnek Kullanım