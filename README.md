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

**Askı defteri** (`Yapi/aski.py`) kulak arkası edilen şeyler içindir: asistan fark edip o an çözemediğini deftere yazar; her mesajın sonunda sayısını, iş bitiminde listesini görürsün. Her kayıt bir kararla kapanır: çözüldü, tarihe bağlandı ya da bilerek bırakıldı.

**Erken Uyarı Sistemi** (`Yapi/erken_uyari.py`) arabanın gösterge paneli gibidir: sen sormadan yanar. Her açılışta ve kapanışta tavanları, haritayı, yedeği ve süreleri ölçer. Sorun küçükken yakalanır.

## Kurulum
Gerekenler: Python 3.8 ya da üstü, git, dosya okuyup komut çalıştırabilen bir yapay zekâ asistanı. Önerilen: GitHub CLI (`gh`). İsteğe bağlı: Obsidian.
Komutlar `python` diye yazılıdır; macOS ve Linux'ta `python3` gerekebilir.

1. Bu deponun sayfasında **Use this template** düğmesiyle kendi deponu aç. **Private (özel) seç.** GitHub varsayılan olarak "Public" önerir; değiştirmeyi unutma.
2. Depoyu bilgisayarına indir ve klasörü asistanınla aç.
3. Şunu yaz: `selam`
4. Asistan `KURULUM.md`'yi görür, sana birkaç soru sorar (adı, projen, düzenli işlerin) ve yapıyı senin işine göre doldurur.

Bundan sonra her sohbet "selam" ile açılır, "görüşürüz" ile kapanır.

### İki yol
- **Sıfırdan:** kurulum soruları yeter; kitaplar iş yapıldıkça dolar.
- **Var olan projeyi taşımak:** kurulumda "taşınacak projem var" de. Asistan eski klasörü yalnızca okur, saydığını ve planını sana gösterir, onayınla KOPYALAR. Eski klasörün olduğu gibi kalır; yeni yapıdan işler sorunsuz çıkınca ne yapacağına sen karar verirsin. **Taşımadan önce eski projenin ayrı bir yedeğini al.**

## İsteğe bağlı eklentiler
Kurulumda asistan tek tek sorar; "hayır" dersen hiçbir şey kurulmaz.
- **Telegram bildirimi:** uzun bir iş bitince ya da asistan boşa çıkınca telefonuna kısa bir yazı gelir. Kendi botunu sen açarsın (@BotFather), anahtarı kendi terminalinde `python Yapi/bildir.py --kur` ile sen girersin; asistan anahtarı görmez. Anahtar `.gizli/` içinde kalır, yedeğe girmez. Otomatik "boşta" yazısı yalnızca Claude Code'da çalışır (oturum kancası).
- **Açılış kancası (Claude Code):** sağlık satırı sohbet açılır açılmaz kendiliğinden gelir; asistanın hatırlamasına bağlı kalmaz.
- **Obsidian:** `Notlar` klasörünü kasa olarak açarsan notlarını bağlantılı harita olarak görürsün.

## Gizlilik ve güvenlik
- Bu klasör konuşmalarının dökümünü (`Arsiv/Sohbetler/`) ve kişisel notlarını tutar. **Kendi depon özel olmalı.**
- `Yapi/yedek.py` şu durumlarda hiçbir şey göndermez ve nedenini yazar: depo herkese açıksa; özel olduğu doğrulanamıyorsa (`gh` yok ya da giriş yapılmamış); değişikliklerde bilinen anahtar biçimlerinden biri görünüyorsa; 50 MB üstü dosya varsa.
- Anahtar taraması yalnızca yaygın biçimleri tanır (GitHub, Google, Telegram, özel anahtar, `sk-` ile başlayanlar). Her gizli bilgiyi yakalayamaz: şifre ve anahtarları notlara yazma.
- Araçlar hiçbir dosyanı silmez. Tek istisna: sohbet dökümü kendi ürettiği eski döküm dosyasını yenisiyle değiştirir.
- Asistanın ne yapabileceğini bu iskelet değil, kullandığın uygulamanın izinleri belirler. `AGENTS.md` asistana "silmeden, taşımadan, dışarı göndermeden önce sor" der; ama bu bir yazıdır, kilit değil. Uygulamanın izin ayarlarını gevşetme.

## Klasörler
```
AGENTS.md          sabit sayfa: kurallar ve harita (CLAUDE.md ve GEMINI.md yalnızca bunu çağırır)
KURULUM.md         ilk sohbette okunur, sonra silinir
Notlar/            Obsidian kasası olarak açılabilir
  Durum.md         şu an neredeyiz
  Temel.md         değişmeyen zemin
  Kitaplar/        her iş bir bölüm, her bölümün kitapları
    Yapi/          hazır gelir: yapı, yardımcılar, araçlar, geri kurma
  Kayitlar/        günlük (günde en çok 12 satır), karar günlüğü, iş kayıtları
  Sablonlar/       yeni kitap ve yeni kayıt kalıpları
Arsiv/Sohbetler/   konuşmaların dökümü (okunmaz, aranır)
Yapi/              araçlar: açılış, kapanış, erken uyarı, derin denetim, ölçüm, yedek, sohbet dökümü, bildirim
```
Senin işine özel bölümler (örneğin "Teklif", "Yazi", "Kod") kurulumda açılır. Büyük dosyalar, kod ve üretim hattı notların dışında, kökte kendi klasöründe durur.

## Komutlar
Asistan kendisi çalıştırır; elle de çalışır.

| Komut | Ne yapar |
|---|---|
| `python Yapi/acilis.py` | Sağlık satırı ve Durum |
| `python Yapi/kapanis.py` | Sohbet dökümü, sağlık, kapanış adımları |
| `python Yapi/erken_uyari.py` | Yalnızca göstergeler |
| `python Yapi/olc.py basla <iş>` · `bitir <iş>` | Bir işin süresini ölçer |
| `python Yapi/olc.py onay <iş> <N>` | İşin kaçıncı denemede onaylandığını kaydeder (Kalite göstergesi) |
| `python Yapi/olc.py tekrar "<konu>"` | Aynı düzeltmeyi ikinci kez söylediğinde kaydeder |
| `python Yapi/kapanis.py --derin` | Haftada bir: kırık dosya atfı, büyük dosya, gizli bilgi izi, depo görünürlüğü |
| `python Yapi/aski.py ekle "<konu>"` | Askı defteri: asistanın fark edip o an çözemediği şeyler kaybolmasın diye |
| `python Yapi/pano.py` | Mesaj sonu panosu: askıdakiler ve yapılacaklar |
| `python Yapi/yedek.py "<mesaj>"` | Kaydeder, gizli bilgi izine bakar, depoya gönderir |
| `python Yapi/bildir.py "<yazı>"` | Telegram'a yazı gönderir (eklenti kuruluysa) |

## Bilmen gerekenler
- Tavanlar (40 satır, 20 satır, 32 KB) başlangıç değeridir; `Yapi/erken_uyari.py`'nin başında durur, kendi işine göre ayarlarsın.
- Sohbet dökümü şimdilik yalnızca Claude Code konuşmalarını alır. Başka uygulamanın kayıt yeri `Yapi/sohbet_dok.py` içindeki listeye eklenir.
- Yedi gösterge hazır gelir: Yük, Harita, Emanet, Hız, Kalite, İletişim, Askı. Kendi işine özel gösterge eklemek için `erken_uyari.py`'ye, özel denetim için `derin.py`'ye bir işlev yazman yeter. En çok sekiz gösterge: fazlasına kimse bakmaz.
- Asistana söylediğin her şey kural olmaz. Düzeltme o işe uygulanır; aynı şey ikinci kez yaşanırsa kitaba girer.

## Denenme durumu
- Claude Code ile, Windows'ta denendi.
- Codex ve Gemini CLI ile denenmedi. İkisi de kök klasördeki yönerge dosyasını okur (`AGENTS.md`, `GEMINI.md`); çalışmazsa asistana "önce AGENTS.md'yi oku" demen yeter.
- macOS ve Linux'ta denenmedi; araçlar yalnızca Python'ın standart kütüphanesini kullanır.
- Bu yapı asistanın kurallara uymasına dayanır. Erken Uyarı ölçer ve söyler; asistanı zorlayamaz.

## Lisans ve sorumluluk
MIT. İstediğin gibi kullan, değiştir, paylaş.
Bu bir çalışma düzenidir, garanti değil: olduğu gibi sunulur. Verilerinin, yedeklerinin ve asistanının yaptıklarının sorumluluğu kullanana aittir.
