# Kapori sitesi

`https://ugur-oz.github.io/kapori/` adresinde yayınlanır (GitHub Pages, `main` dalı).

- Metinler: `tools/content.py` ve ekran görüntülü tanıtım `tools/tour.py` (EN, PT-BR, TR, ES). Kaynak: uygulama reposundaki `docs/buyume/ozellikler.md`; orada olmayan özellik buraya yazılmaz.
- Üretim: `python3 tools/build.py` (ana sayfalar, fiyat hesaplayıcı sayfaları, `llms.txt`, `sitemap.xml`).
- Hesaplayıcı: `assets/calc.js`, uygulamadaki `lib/domain/pricing.dart` ile aynı formül.
- Uygulama Google Play'de herkese açılınca `tools/content.py` içinde `PLAY_LIVE = True` yapıp yeniden üret: "yakında" rozeti mağaza düğmesine döner.
- `privacy.html` ve `store/` elle tutulur; üretici dokunmaz.
- PT ve ES metinlerini anadili biri kontrol etmedi.
- Ekran görüntüleri: uygulama reposundaki `store-shots.yml` iş akışının `kapori-store-shots` çıktısından (`play/<dil>/`), 540×960 webp.
