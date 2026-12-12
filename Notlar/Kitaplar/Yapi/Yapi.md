# Yapi

Bölüm kitabı: yapının kendisi. Şu an: [[Durum]] · Zemin: [[Temel]]

## Bu bölümün kitapları
Şimdilik yalnızca bu kitap. Araç ya da kurulum bilgisi büyürse ayrı kitap açılır ve buraya bağlanır.

## Dört katman
Analoji: doktor ve hasta dosyaları. Doktor her sabah bütün dosyaları okumaz; gelen hastanın dosyasını açar.
| Katman | Nerede | Ne zaman okunur | Tavan |
|---|---|---|---|
| Sabit sayfa | `AGENTS.md` | Her sohbette | 40 satır |
| Durum | `Notlar/Durum.md` | Her sohbette (açılış yazdırır) | 20 satır |
| Kitaplar | `Notlar/Kitaplar/<bölüm>/` | Yalnızca işi gelince | Bölümde 15 kitap; kitap 32 KB (24 KB'de sarı) |
| Kayıtlar ve arşiv | `Notlar/Kayitlar/`, `Arsiv/` | Okunmaz; aranır | Sınırsız |

- Ana harita `AGENTS.md`'dedir ve yalnızca bölümleri tutar (en çok 15 satır). Her bölümün haritası kendi bölüm kitabındadır (`<Bolum>/<Bolum>.md`).
- Kitap: iş nasıl yapılır (yavaş büyür). Kayıt: ne yapıldı (sınırsız büyür, haritaya girmez, adıyla ya da arayarak bulunur).
- Bir bilgi tek yerde durur; diğer yerler bağlantı verir.
- Büyük dosyalar ve kod notların dışında durur; Obsidian kasası yalnızca `Notlar/`.
- Her model ve uygulama aynı sayfayı okur: `CLAUDE.md` ve `GEMINI.md` yalnızca `AGENTS.md`'yi çağırır. Araçlar düz Python'dır.

## Ders nereye girer
1. Kendiliğinden çalışan yere: araç, betik, denetim (en sağlamı; okunması gerekmez).
2. Olmuyorsa işin kitabında var olan satırın yerine.
3. Hiçbirine girmiyorsa yazılmaz (arşivde zaten durur).
- Kitabın "şu anki cevap"ı her zaman geçerli olandır; eskisi silinir (yedeğin geçmişinde kalır).
- Yeni kalıcı kural kullanıcının kararıyla girer; [[Kararlar]]'a tek satır yazılır (tarih, karar, neden).

## Erken Uyarı Sistemi
Analoji: arabanın gösterge paneli. Sormadan yanar. Araç: `Yapi/erken_uyari.py` (açılış ve kapanış kendisi çalıştırır).
| Gösterge | Ölçtüğü | Kırmızı olursa |
|---|---|---|
| Yük | Sabit sayfa, Durum, kitap ve günlük tavanları | O an kısalt ya da böl |
| Harita | Haritadaki her dosya yerinde mi; haritasız kitap var mı | Haritayı ya da dosyayı düzelt |
| Emanet | Yedek gitti mi, gizli dosya yedek dışında mı, sohbet dökümü alındı mı | Yedeği al, dökümü al |
| Hız (eğilim) | Ölçülen işlerin ve kapanışın süresi | Sarı: nedeni konuşulur |
| İletişim (eğilim) | Aynı düzeltmenin ikinci kez söylendiği yerler | Sarı: kitap düzeltilir |

- Kırmızı: bugün düzeltilebilen yapısal sorun; iş bekler. Sarı: eğilim; iş durmaz, kullanıcıya söylenir.
- En çok sekiz gösterge. Yenisi girerse biri çıkar. Her gösterge gerçekten yaşanmış bir sorunu ölçer.
- Tavanlar ve eşikler `erken_uyari.py`'nin başında, tek yerde. İlk haftalarda gerçek rakamlarla ayarlanır.

## Bildirim (isteğe bağlı eklenti)
Durum: kurulu değil
- Kuruluysa: uzun bir iş bitince `python Yapi/bildir.py "<kısa yazı>"`. Yalnızca yazı gider; dosya, gizli bilgi ve müşteri verisi gitmez.
- "GONDERILEMEDI" yazarsa kullanıcıya söylenir; "haber verdim" denmez. Bildirim işi asla durdurmaz.
- Kurulum ve anahtar kullanıcının işidir: `python Yapi/bildir.py --kur`. Anahtar `.gizli/` içinde durur, yedeğe girmez.

## Günlük, karar, ölçüm, yedek
- Günlük (`Notlar/Kayitlar/Gunluk/<tarih>.md`): günde en çok 12 satır; yalnızca biten iş ve açık kalan. Hikâye arşivde.
- Ölçüm: `python Yapi/olc.py basla <iş>-<no>` ve `bitir <iş>-<no>`; kayıt `Yapi/olcum.csv`. Aynı türdeki işler aynı ön adla yazılır (örnek: `yazi-12`).
- Yedek: `python Yapi/yedek.py "<mesaj>"`. Depo özeldir; "GITMEDI" yazarsa "yedeklendi" denmez.
- Arşiv: `Arsiv/Sohbetler/` konuşmaların dökümüdür. Okunmaz; içinde aranır.
