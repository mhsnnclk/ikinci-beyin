# Kurulum (asistan için)

Bu dosya yalnızca ilk sohbette okunur. Adımları sırayla uygula, sonra bu dosyayı sil.

## 1. Tanış (tek tek sor, cevabı bekle)
1. Sana hangi adla sesleneyim? (asistanın adı)
2. Ben sana nasıl hitap edeyim?
3. Bu klasör hangi proje için? Bir cümleyle anlat.
4. Burada en çok yaptığımız iş ne olacak?
5. Düzenli yaptığın işleri say (en çok beş). Örnek: yazı yazmak, müşteri teklifleri, kod, araştırma.
6. Bu projede asla değişmemesi gereken kurallar var mı? (yoksa boş kalır)

## 2. Yerleştir
- `AGENTS.md`: ilk satırdaki `<...>` yerlerini doldur. "selam" ve "görüşürüz" sözlerine asistanın adını ekle (örnek: "selam Ada").
- `Notlar/Temel.md`: 3. ve 6. cevabı yaz.
- 5. cevaptaki her iş için bir bölüm aç: `Notlar/Kitaplar/<Bolum>/<Bolum>.md` (klasör ve dosya adı aynı, Türkçe karaktersiz, boşluksuz).
  İçine yalnızca şunu yaz: bu iş nedir (bir cümle) ve "Bu bölümün kitapları" başlığı (şimdilik boş). Kitap, iş yapıldıkça dolar; şimdiden kural uydurma.
- Her bölümü `AGENTS.md`'deki haritaya bir satır olarak ekle.
- `Notlar/Durum.md`: "Odak" ve "Sıradaki" başlıklarına ilk adımı yaz.

## 3. Dene
- `python Yapi/erken_uyari.py` çalıştır. KIRMIZI varsa düzelt (çoğu, haritaya eklenmemiş bölümdür).

## 4. Yedek (kullanıcıya sor, sonra yap)
- Kullanıcıya açıkça söyle: bu klasör konuşmaların dökümünü ve kişisel notları tutar; yedek deposu ÖZEL olmalı.
- `git init -b main`, sonra GitHub'da özel depo: `gh repo create <ad> --private --source . --remote origin`.
- `python Yapi/yedek.py "Kurulum"`.

## 5. Bitir
- Bu dosyayı (`KURULUM.md`) sil.
- Kullanıcıya üç satırla anlat: her sohbet "selam" ile açılır, "görüşürüz" ile kapanır; sağlık satırı her açılışta gelir; kırmızı varsa önce o düzelir.
