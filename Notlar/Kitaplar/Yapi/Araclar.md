# Araclar

Bölüm: [[Yapi]]. Bu projede kurulu her program, kütüphane ve betik: ne, sürümü, ne için, nasıl kuruldu. Yeni araç eklendiği an buraya yazılır.

## Yapı araçları (`Yapi/`)
Düz Python, ek kurulum yok; her model ve uygulama aynı komutu çalıştırır. Tavanlar ve eşikler `erken_uyari.py`'nin başında (tek yer).
| Komut | Ne yapar |
|---|---|
| `python Yapi/acilis.py` | Sağlık satırı (Erken Uyarı) ve Durum |
| `python Yapi/erken_uyari.py` | Yalnızca göstergeler; kırmızı varsa çıkış 1 |
| `python Yapi/olc.py basla\|bitir <iş>` · `onay <iş> <N>` · `tekrar "<konu>"` | Süre, kaçıncı denemede onay, ikinci kez söylenen düzeltme |
| `python Yapi/yedek.py "<mesaj>"` | Kaydeder; gizli bilgi izine, büyük dosyaya ve deponun özel olduğuna bakar; gönderir. Yapı aracı değiştiyse önce `sinama.py` çalışır |
| `python Yapi/sinama.py` | Yapı araçlarını geçici bir kopyada baştan sona dener; asıl dosyalara dokunmaz |
| `python Yapi/aski.py ekle "<konu>"` · `liste` · `kapat <no> ...` · `tarih <no> <gün>` | Askı defteri: fark edilen ama o an çözülmeyenler |
| `python Yapi/pano.py` (`--kisa`) | Mesaj sonu panosu: askıdakiler ve yapılacaklar |
| `python Yapi/sohbet_dok.py` | Konuşmaların dökümü `Arsiv/Sohbetler/` içine (kapanış kendisi çağırır) |
| `python Yapi/kapanis.py` (`--derin`) | Döküm, geçici klasör temizliği, sağlık; `--derin` haftada bir `derin.py`'yi de çalıştırır |
| `python Yapi/derin.py` | Kırık dosya atfı, büyük dosya, gizli bilgi izi, depo görünürlüğü, uzun süredir dokunulmayan kitap |
| `python Yapi/bildir.py "<yazı>"` | Telegram'a yazı (eklenti kuruluysa) |

- Geçici dosyalar yalnızca `Yapi/gecici/` içinde tutulur; kapanış yalnızca o klasörün içini siler.

## Programlar ve kütüphaneler
| Ne | Sürüm | Ne için | Nasıl kuruldu |
|---|---|---|---|

## Bilinen ayrıntılar
- Henüz yok.
