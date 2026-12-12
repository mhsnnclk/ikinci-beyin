# Yapi

Bölüm kitabı: yapının kendisi. Şu an: [[Durum]] · Zemin: [[Temel]]

## Bu bölümün kitapları
| İş | Kitap |
|---|---|
| Yardımcı (alt ajan) ve model kullanmak | [[Yardimcilar]] |
| Kurulu program, kütüphane, betik | [[Araclar]] |
| Yedekten geri kurma | [[Geri Kurma]] |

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
- Büyük dosyalar, kod ve üretim hattı notların dışında, kökte kendi klasöründe durur; Obsidian kasası yalnızca `Notlar/`.
- Her model ve uygulama aynı sayfayı okur: `CLAUDE.md` ve `GEMINI.md` yalnızca `AGENTS.md`'yi çağırır. Araçlar düz Python'dır.
- Yeni not `Notlar/Sablonlar/` içindeki kalıptan açılır; şablonlara bağlantı verilmez.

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
| Emanet | Yedek gitti mi, depo özel mi, gizli dosya yedek dışında mı, sohbet dökümü ve derin denetim zamanında mı | Yedeği al, dökümü al |
| Hız (eğilim) | Ölçülen işlerin ve kapanışın süresi | Sarı: nedeni konuşulur |
| Kalite (eğilim) | Son altı işin kaçıncı denemede onaylandığı | Sarı: nedeni konuşulur |
| İletişim (eğilim) | Aynı düzeltmenin ikinci kez söylendiği yerler | Sarı: kitap düzeltilir |
| Askı | Yedi günden uzun bekleyen ya da tarihi geçen kayıt; dolu defter | Sarı: kullanıcıyla karara bağlanır |

- Kırmızı: bugün düzeltilebilen yapısal sorun; iş bekler. Sarı: eğilim; iş durmaz, kullanıcıya söylenir.
- En çok sekiz gösterge. Yenisi girerse biri çıkar. Her gösterge gerçekten yaşanmış bir sorunu ölçer.
- Tavanlar ve eşikler `erken_uyari.py`'nin başında, tek yerde. İlk haftalarda gerçek rakamlarla ayarlanır.

## Askı defteri ve pano
Analoji: uçağın teknik kayıt defteri. Fark edilen yazılır; her kayıt bir kararla kapanır. Araçlar: `Yapi/aski.py`, `Yapi/pano.py`.
- Durduran (devam edersem iş yanlış ya da boşa çıkar): iş o an durur, kullanıcıya tek soru sorulur.
- Bekleyen (işi etkilemiyor): deftere yazılır, işe devam edilir; iş bitiminde panoda görünür.
- Her kayıt üç karardan biriyle kapanır: çözüldü, tarihe bağlandı, bilerek bırakıldı (nedeniyle). Tavan yedi kayıt.
- Pano iki listedir: askıdakiler ve yapılacaklar. Yapılacaklar ayrı tutulmaz, [[Durum]]'dan okunur. Panoyu araç üretir, asistan aynen ekler.
- Öncelik listede: sıradaki iş panodan seçilir; yeni iş listeyi kapatmanın önüne geçmez (liste şişmesin, birikmesin). Kullanıcıyı ya da bir tarihi bekleyen madde kapatılamaz; açılışta hatırlatılır.
- Her mesajın sonunda tek satır; tam pano iş bitiminde, açılışta, kapanışta ve kullanıcı "pano" deyince.

## Günlük, karar, ölçüm
- Günlük (`Notlar/Kayitlar/Gunluk/<tarih>.md`): günde en çok 12 satır; yalnızca biten iş ve açık kalan. Hikâye arşivde.
- İş kaydı (`Notlar/Kayitlar/Isler/<ad>.md`): bir işin durumu, güncel sürümü ve ayrıntısı tek notta.
- Süre: `python Yapi/olc.py basla <tür>-<no>` ve `bitir <tür>-<no>` (örnek: `teklif-12`).
- Onay: kullanıcı bir işi onaylayınca `python Yapi/olc.py onay <tür>-<no> <kaçıncı deneme>`. Hedef ilk denemede onay.
- Derin denetim haftada bir: `python Yapi/kapanis.py --derin` (`Yapi/derin.py`). Gecikirse Emanet sarı yanar.

## Bildirim (isteğe bağlı eklenti)
Durum: kurulu değil
- Kuruluysa: uzun bir iş bitince `python Yapi/bildir.py "<kısa yazı>"`. Yalnızca yazı gider; dosya, gizli bilgi ve müşteri verisi gitmez.
- "GONDERILEMEDI" yazarsa kullanıcıya söylenir; "haber verdim" denmez. Bildirim işi asla durdurmaz.
- Kurulum ve anahtar kullanıcının işidir: `python Yapi/bildir.py --kur`. Anahtar `.gizli/` içinde durur, yedeğe girmez.

## Yedek
- Depo özeldir; asla herkese açık yapılmaz. `yedek.py` "GITMEDI" ya da "GONDERILMEDI" yazarsa "yedeklendi" denmez.
- Yedeğe girmeyen büyük dosyaların ikinci kopyası kullanıcıdadır; liste [[Geri Kurma]]'da güncel tutulur.
- Yeni araç ya da program eklenince [[Araclar]] ve [[Geri Kurma]] o an güncellenir; kurulan söylenir.
- Yedekte olmayan dosya sorulmadan silinmez.

## Karar katmanları (geri dönüş)
Bir şey tutmadığında sorulur: sorun hangi katmanda? Oraya dönülür; üstü yerinde kalır. Üst katman cevaplanmadan alt katman konuşulmaz.
- Yön tümden yanlışsa: [[Temel]]. İş yanlış yapılıyorsa: o işin bölüm kitabı. Tek bir iş kötü çıktıysa: o işin kaydı.
