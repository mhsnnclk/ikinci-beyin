# İkinci Beyin

Yapay zekâ asistanınla (Claude Code, Codex, Gemini CLI ya da `AGENTS.md` okuyan herhangi biri) uzun süre, yük biriktirmeden çalışmak için boş bir proje iskeleti.

## Hangi sorunu çözer
Asistan sohbetler arasında hiçbir şey hatırlamaz. Bildiği her şey, o gün okuduğu yazıdır. İnsan tecrübe kazandıkça hızlanır; asistan okuyacak yazı arttıkça yavaşlar ve dağılır.

Çoğu projede olan şudur: her düzeltme yeni bir kurala dönüşür, kurallar tek dosyada birikir, birkaç gün sonra asistan her sohbette yüzlerce satır okur. İşler yavaşlar, kalite düşer, kimse nedenini fark etmez.

Bu iskelet tecrübeyi "okunacak yazı" olarak değil, "kısalan yol" olarak biriktirir.

## Nasıl çalışır
Analoji: doktor ve hasta dosyaları. Doktor her sabah on bin dosyayı okumaz; kapıdan giren hastanın dosyasını açar.

| Katman | Nerede | Ne zaman okunur | Tavan |
|---|---|---|---|
| Sabit sayfa | `AGENTS.md` | Her sohbette | 40 satır |
| Durum | `Notlar/Durum.md` | Her sohbette | 20 satır |
| Kitaplar | `Notlar/Kitaplar/<bölüm>/` | Yalnızca o iş gelince | Bölümde 15 kitap |
| Kayıtlar ve arşiv | `Notlar/Kayitlar/`, `Arsiv/` | Okunmaz; aranır | Sınırsız |

Üç demir kural:
1. Her ders yolu kısaltır: bir araca girer ya da var olan bir satırın yerini alır. Yeni yazı olarak eklenmez.
2. Her listenin tavanı vardır. Taşan bölünür.
3. Kırmızıda önce onarım, sonra iş.

**Erken Uyarı Sistemi** (`Yapi/erken_uyari.py`) arabanın gösterge paneli gibidir: sen sormadan yanar. Her açılışta ve kapanışta tavanları, haritayı, yedeği ve süreleri ölçer. Sorun küçükken yakalanır.

## Kurulum
Gerekenler: Python 3.10 ya da üstü, git, bir yapay zekâ asistanı. İsteğe bağlı: GitHub CLI (`gh`), Obsidian.

1. Bu deponun sayfasında **Use this template** düğmesiyle kendi deponu aç. **Private (özel) seç**: klasör konuşmalarının dökümünü ve kişisel notlarını tutacak.
2. Depoyu bilgisayarına indir ve klasörü asistanınla aç.
3. Şunu yaz: `selam`
4. Asistan `KURULUM.md`'yi görür, sana birkaç soru sorar (adı, projen, düzenli işlerin) ve yapıyı senin işine göre doldurur.

Bundan sonra her sohbet "selam" ile açılır, "görüşürüz" ile kapanır.

## Klasörler
```
AGENTS.md          sabit sayfa: kurallar ve harita (CLAUDE.md ve GEMINI.md yalnızca bunu çağırır)
KURULUM.md         ilk sohbette okunur, sonra silinir
Notlar/            Obsidian kasası olarak açılabilir
  Durum.md         şu an neredeyiz
  Temel.md         değişmeyen zemin
  Kitaplar/        her iş bir bölüm, her bölümün kitapları
  Kayitlar/        günlük (günde en çok 12 satır) ve karar günlüğü
Arsiv/Sohbetler/   konuşmaların dökümü (okunmaz, aranır)
Yapi/              araçlar: açılış, kapanış, erken uyarı, ölçüm, yedek, sohbet dökümü
```

## Komutlar
Asistan kendisi çalıştırır; elle de çalışır.

| Komut | Ne yapar |
|---|---|
| `python Yapi/acilis.py` | Sağlık satırı ve Durum |
| `python Yapi/kapanis.py` | Sohbet dökümü, sağlık, kapanış adımları |
| `python Yapi/erken_uyari.py` | Yalnızca göstergeler |
| `python Yapi/olc.py basla <iş>` · `bitir <iş>` | Bir işin süresini ölçer |
| `python Yapi/olc.py tekrar "<konu>"` | Aynı düzeltmeyi ikinci kez söylediğinde kaydeder |
| `python Yapi/yedek.py "<mesaj>"` | Kaydeder, gizli bilgi izine bakar, depoya gönderir |

## Bilmen gerekenler
- Tavanlar (40 satır, 20 satır, 32 KB) başlangıç değeridir; `Yapi/erken_uyari.py`'nin başında durur, kendi işine göre ayarlarsın.
- Sohbet dökümü şimdilik yalnızca Claude Code konuşmalarını alır. Başka uygulamanın kayıt yeri `Yapi/sohbet_dok.py` içindeki listeye eklenir.
- Kendi işine özel gösterge (örneğin kalite) eklemek için `erken_uyari.py`'ye bir işlev yazman yeter. En çok sekiz gösterge: fazlasına kimse bakmaz.
- Asistana söylediğin her şey kural olmaz. Düzeltme o işe uygulanır; aynı şey ikinci kez yaşanırsa kitaba girer.

## Lisans
MIT. İstediğin gibi kullan, değiştir, paylaş.
