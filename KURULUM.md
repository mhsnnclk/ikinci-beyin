# Kurulum (asistan için)

Bu dosya yalnızca ilk sohbette okunur. Adımları sırayla uygula, en sonda bu dosyayı sil.
Kurulum boyunca geçerli: kullanıcının hiçbir dosyasını silme, taşıma, üzerine yazma. Yalnızca bu klasörün içine yaz.

## 1. Tanış (tek tek sor, cevabı bekle)
1. Sana hangi adla sesleneyim? (asistanın adı)
2. Ben sana nasıl hitap edeyim?
3. Bu klasör hangi proje için? Bir cümleyle anlat.
4. Burada en çok yaptığımız iş ne olacak?
5. Düzenli yaptığın işleri say (en çok beş). Örnek: yazı yazmak, müşteri teklifleri, kod, araştırma.
6. Bu projede asla değişmemesi gereken kurallar var mı? (yoksa boş kalır)
7. Sıfırdan mı başlıyoruz, yoksa taşınacak bir projen (notlar, kurallar, dosyalar) var mı?

## 2. Yerleştir
- `AGENTS.md`: ilk satırdaki `<...>` yerlerini doldur. "selam" ve "görüşürüz" sözlerine asistanın adını ekle (örnek: "selam Ada").
- `Notlar/Temel.md`: 3. ve 6. cevabı yaz.
- 5. cevaptaki her iş için bir bölüm aç: `Notlar/Kitaplar/<Bolum>/<Bolum>.md` (klasör ve dosya adı aynı, Türkçe karaktersiz, boşluksuz).
  İçine yalnızca şunu yaz: bu iş nedir (bir cümle) ve "Bu bölümün kitapları" başlığı (şimdilik boş). Kitap, iş yapıldıkça dolar; şimdiden kural uydurma.
- Her bölümü `AGENTS.md`'deki haritaya bir satır olarak ekle.
- `Notlar/Durum.md`: "Odak" ve "Sıradaki" başlıklarına ilk adımı yaz.

## 3. Taşıma (yalnızca 7. cevap "taşınacak proje var" ise)
Analoji: yeni eve taşınmak. Eski ev boşaltılmaz; eşyalar kopyalanır, yeni evde her şey çalışınca eski ev kapatılır.
1. Eski projenin yerini sor. Oradaki dosyaları yalnızca OKU. Eski klasörde hiçbir şeyi değiştirme, silme, taşıma.
2. Önce say ve kullanıcıya göster: kaç not, kaç kural dosyası, toplam boyut, en büyük beş dosya. Sonra planını tek tabloyla söyle ve onay al.
3. Her dosya için tek karar ver (hepsi KOPYA ile):
   - Her sohbette gerekli, kısa kural → `AGENTS.md` (40 satır tavanını aşma; sığmayan kitaba gider).
   - Bir işin nasıl yapıldığı → o işin bölümünde kitap.
   - Olmuş bitmiş şeyler (eski günlükler, tutanaklar, eski kararlar) → `Notlar/Kayitlar/Eski/`. Olduğu gibi kopyala; özetleme, kısaltma.
   - Büyük dosyalar, kod, medya → notların dışında, kökte kendi klasöründe. 50 MB üstü dosyalar `.gitignore`'a.
   - Şifre, anahtar, kişisel belge → taşıma; kullanıcıya söyle, o karar versin.
4. Kuralları taşırken aynı şeyi söyleyen satırları birleştir; anlamından emin olmadığın satırı değiştirmeden kitaba koy ve kullanıcıya sor.
5. Taşıma bitince kullanıcıya söyle: neyi nereye koydun, neyi taşımadın ve neden. Eski klasör kullanıcı "kaldır" diyene kadar durur; kaldırmayı sen önerme, ilk işler yeni yapıdan sorunsuz çıkınca kullanıcı karar verir.

## 4. Dene
- `python Yapi/erken_uyari.py` çalıştır (komut bulunamazsa `python3`). KIRMIZI varsa düzelt (çoğu, haritaya eklenmemiş bölümdür).

## 5. Yedek (kullanıcıya anlat, onayını al, sonra yap)
- Açıkça söyle: bu klasör konuşmaların dökümünü ve kişisel notları tutar; yedek deposu ÖZEL (Private) olmalı.
- Depo henüz yoksa: `git init -b main`, sonra `gh repo create <ad> --private --source . --remote origin`.
- Depo şablondan açıldıysa görünürlüğünü kontrol et: `gh repo view --json visibility`. "PUBLIC" ise kullanıcıya söyle; özel yapılmadan yedek gönderilmez.
- `python Yapi/yedek.py "Kurulum"`. Araç, depo herkese açıksa ya da özel olduğunu doğrulayamazsa göndermez ve ne yapılacağını yazar.
- `Yapi/depo.onay` dosyasını yalnızca kullanıcı yazar; sen yazma.

## 6. Bitir
- Bu dosyayı (`KURULUM.md`) sil.
- Kullanıcıya üç satırla anlat: her sohbet "selam" ile açılır, "görüşürüz" ile kapanır; sağlık satırı her açılışta gelir; kırmızı varsa önce o düzelir.
