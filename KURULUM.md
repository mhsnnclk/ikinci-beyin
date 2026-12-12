# Kurulum (asistan için)

Bu dosya yalnızca ilk sohbette okunur. Adımları sırayla uygula.
Kurulum boyunca geçerli: kullanıcının hiçbir dosyasını silme, taşıma, üzerine yazma. Yalnızca bu klasörün içine yaz.
(İki istisna, izni burada verilmiştir: 3. adımda kullanıcının gösterdiği eski klasörü yalnızca okursun; 7. adımda bu dosyanın kendisini silersin.)

## 1. Tanış (tek tek sor, cevabı bekle)
1. Bana (asistana) hangi adı vermek istersin?
2. Ben sana nasıl hitap edeyim?
3. Bu projenin adı ne ve ne iş yapıyor? (ad ve bir cümle)
4. Burada en çok yaptığımız iş ne olacak?
5. Düzenli yaptığın işleri say (en çok beş). Örnek: yazı yazmak, müşteri teklifleri, kod, araştırma.
6. Bu projede asla değişmemesi gereken kurallar var mı? (yoksa boş kalır)
7. Sıfırdan mı başlıyoruz, yoksa taşınacak bir projen (notlar, kurallar, dosyalar) var mı?
Konuşma dili: kullanıcının sana yazdığı dil.

## 2. Yerleştir
- `AGENTS.md`: `<...>` içeren ilk cümleyi cevaplara göre kendi cümlenle yeniden yaz (ekleri düzelt; örnek: "Sen Ada'sın: Deniz'in ajansı Örnek Tasarım'ın ikinci beyni ve Deniz'in akıl hocası."). "selam" ve "görüşürüz" sözlerine asistanın adını ekle.
- `Notlar/Temel.md`: 3. ve 6. cevabı yaz.
- 5. cevaptaki her iş için bir bölüm aç: `Notlar/Kitaplar/<Bolum>/<Bolum>.md` (klasör ve dosya adı aynı, Türkçe karaktersiz, boşluksuz).
  İçine şunu yaz: bu iş nedir (bir cümle) ve "Bu bölümün kitapları" başlığı (altında her kitap bir satır: `[[Kitap adı]]`: ne zaman açılır). Kitap dosyasının adı Türkçe karaktersiz yazılır; boşluk olabilir. Sıfırdan başlıyorsan başlığın altı boş kalır: kitap iş yapıldıkça dolar, şimdiden kural uydurma. Taşıma varsa kitaplar 3. adımda taşınan içerikle açılır ve bu başlığın altına `[[Kitap adı]]` olarak bağlanır.
- Her bölümü `AGENTS.md`'deki haritaya bir satır olarak ekle. Tavanları `python Yapi/erken_uyari.py` ölçer (boş satır sayılmaz); elle sayma.
- Yeni kitap `Notlar/Sablonlar/Kitap Sablonu.md`, yeni iş kaydı `Notlar/Sablonlar/Kayit Sablonu.md` kalıbından açılır (kayıtlar `Notlar/Kayitlar/Isler/` içine).
- `Notlar/Durum.md`: "Odak" ve "Sıradaki" başlıklarına ilk adımı yaz.

## 3. Taşıma (yalnızca 7. cevap "taşınacak proje var" ise)
Analoji: yeni eve taşınmak. Eski ev boşaltılmaz; eşyalar kopyalanır, yeni evde her şey çalışınca eski ev kapatılır.
1. Önce kullanıcıya söyle: "Başlamadan eski projenin ayrı bir yedeğini almanı öneririm." Sonra eski projenin yerini sor. Oradaki dosyaları yalnızca OKU. Eski klasörde hiçbir şeyi değiştirme, silme, taşıma.
2. Say ve kullanıcıya göster: kaç not, kaç kural dosyası, toplam boyut, en büyük beş dosya. Aynı mesajda planını tek tabloyla söyle. Onay gelmeden kopyalamaya başlama.
3. Her dosya için tek karar ver (hepsi KOPYA ile):
   - Her sohbette gerekli, kısa kural → `AGENTS.md` (zaten yazılı olanı yineleme; 40 satır tavanını aşma, sığmayan kitaba gider).
   - Bir işin nasıl yapıldığı → o işin bölümünde kitap.
   - Hiçbir bölüme ait olmayan kural → `Notlar/Kitaplar/Yapi/Genel.md` (`Yapi.md`'ye bağla). Kapsamı belirsizse değiştirmeden yaz ve kullanıcıya sor.
   - Olmuş bitmiş şeyler (eski günlükler, tutanaklar, eski kararlar) → `Notlar/Kayitlar/Eski/`. Olduğu gibi kopyala; özetleme, kısaltma, düzeltme.
   - Büyük dosyalar, kod, medya → notların dışında, kökte kendi klasöründe. 50 MB üstü dosyalar `.gitignore`'a.
   - Şifre, anahtar, kişisel belge → taşıma; kullanıcıya söyle, o karar versin.
4. Kuralları taşırken aynı şeyi söyleyen satırları birleştir; anlamından emin olmadığın satırı değiştirmeden kitaba koy ve kullanıcıya sor. Eski dosyada eksik ya da tuhaf bir şey görürsen (kayıp şablon, tutarsız tarih) düzeltme; kullanıcıya bildir.
5. Taşıma bitince kullanıcıya söyle: neyi nereye koydun, neyi taşımadın ve neden. Eski klasör kullanıcı "kaldır" diyene kadar durur; kaldırmayı sen önerme.

## 4. Dene
- `python Yapi/erken_uyari.py` çalıştır (komut bulunamazsa `python3`). KIRMIZI varsa düzelt (çoğu, bölüm kitabına bağlanmamış kitaptır).

## 5. İsteğe bağlı eklentiler (tek tek sor; "hayır" denirse hiçbir şey kurma)
### Telegram bildirimi
Sor: "İş bitince ve ben boşa çıkınca telefonuna Telegram'dan kısa bir yazı göndermemi ister misin? Kendi botun olur, yalnızca sana yazar."
Evet derse:
1. Kullanıcıya söyle (bunları o yapar; anahtarı sana yazmasın, sen de isteme):
   - Telegram'da @BotFather'a `/newbot` yaz, verdiği anahtarı kopyala, kendi botunun sohbetine "selam" yaz.
   - Bu klasörde KENDİ terminalinde çalıştır: `python Yapi/bildir.py --kur` (anahtarı oraya yapıştırır; ekranda görünmez).
2. Kullanıcı "tamam" deyince dene: `python Yapi/bildir.py --durum`, sonra `python Yapi/bildir.py "Deneme"`. "GONDERILEMEDI" yazarsa aynen aktar.
3. `Notlar/Kitaplar/Yapi/Yapi.md`'deki "Bildirim" bölümünde "Durum: kurulu değil" satırını "Durum: kurulu" yap.
4. Kullanıcı Claude Code kullanıyorsa sor: "Her cevabımın sonunda, çalışan iş kalmadıysa 'boşta' yazısı da gelsin mi?" Evet derse `Yapi/eklenti/claude-bosta-kancasi.json` içeriğini (üç kanca: boşta yazısı ve çalışan yardımcıların işaretleri) `.claude/settings.json` dosyasına ekle (dosya yoksa oluştur, varsa içindekileri koruyarak birleştir). macOS ve Linux'ta komuttaki `python` yerine `python3` gerekebilir. Başka uygulamada bu otomatik yazı yoktur; bunu söyle.
Asla: anahtarı sorma, bir dosyaya ya da nota yazma, `.gizli/` içini okuma.

### Açılış kancası (yalnızca Claude Code)
Sor: "Sağlık satırı ve Durum, sen 'selam' yazmadan, sohbet açılır açılmaz kendiliğinden gelsin mi? Böylece ben unutsam da gösterge çalışır." Evet derse `Yapi/eklenti/claude-acilis-kancasi.json` içeriğini `.claude/settings.json` dosyasına ekle (varsa içindekileri koruyarak birleştir; macOS ve Linux'ta `python3` gerekebilir). Başka uygulamada bu kanca yoktur; orada açılış "selam" ile çalışır.

### Obsidian (notları harita olarak görmek)
Sor: "Notları Obsidian'da bağlantılı harita olarak görmek ister misin?" Evet derse söyle: Obsidian'da kasa olarak bu klasörün içindeki `Notlar` klasörünü aç (kökü değil; büyük dosyalar haritayı yavaşlatır). Sen bir şey kurma.

## 6. Yedek (kullanıcıya anlat, sonra yap)
- Açıkça söyle: bu klasör konuşmaların dökümünü ve kişisel notları tutar; yedek deposu ÖZEL (Private) olmalı.
- Depo henüz yoksa kullanıcıya sor; isterse: `git init -b main`, sonra `gh repo create <ad> --private --source . --remote origin`.
- `python Yapi/yedek.py "Kurulum"`. Araç, depo herkese açıksa ya da özel olduğunu doğrulayamazsa GÖNDERMEZ ve ne yapılacağını yazar. Bu durumda yazdığını kullanıcıya aynen aktar; yedek yerelde kalır, iş durmaz.
- `Yapi/depo.onay` dosyasını yalnızca kullanıcı yazar; sen yazma, onun yerine karar verme.
- `Notlar/Kitaplar/Yapi/Geri Kurma.md`: depo adresini ve yedeğe girmeyen klasörleri (taşımada `.gitignore`'a eklediklerin) yaz.
- Uygulaman yardımcı (alt ajan) çalıştırabiliyorsa `Notlar/Kitaplar/Yapi/Yardimcilar.md`'deki tabloyu kullandığın modellerin adlarıyla doldur.
- Onaylanan her iş için: `python Yapi/olc.py onay <tür>-<kısa ad ya da no> <kaçıncı deneme>` (örnek: `teklif-zeynep 3`).
- Kullanıcıya üç satırla anlat: her sohbet "selam" ile açılır, "görüşürüz" ile kapanır; sağlık satırı her açılışta gelir; kırmızı varsa önce o düzelir.

## 7. Bitir (en son; bundan sonra bu dosya yok)
- `AGENTS.md`'deki "Kökte `KURULUM.md` duruyorsa..." satırını sil.
- Bu dosyayı (`KURULUM.md`) sil, sonra bir kez daha: `python Yapi/yedek.py "Kurulum bitti"`.
