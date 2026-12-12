# Yardimcilar

Bölüm: [[Yapi]]. Yardımcı (alt ajan) ve farklı model kullanırken açılır. Uygulaman yardımcı çalıştıramıyorsa bu kitap kullanılmaz.

## Model iş bölümü
Tablo başlangıç önerisidir; kullandığın uygulamanın modellerine göre kullanıcıyla birlikte doldurulur.
| İş | Kim |
|---|---|
| Kullanıcıyla konuşma, karar, son seçim, son bakış | Ana oturum; devredilmez |
| Kod, zor doğrulama | Güçlü model, orta efor |
| Keşif, tarama, veri toplama | Hızlı model, düşük efor, tek tur |
| Liste, sayım, biçim düzeltme | En hızlı model |

- Yardımcı yalnızca büyük işte çalışır. Küçük işi ana oturum tek başına yapar.
- Derin araştırmada her rapor ayrı bir yardımcıyla doğrulanır; sonuç tek kitapta toplanır.

## Hız
- Her talimatta süre sınırı yazar; bağımsız işler aynı anda başlar.
- Hatanın bütün işi yeniden yaptıracağı yerde (kod, son bakış) hız için kaliteden inilmez.
- Aynı şey iki kez keşfedilmez. Yön belirsizse önce küçük bir örnek gösterilir, sonra tamamı yapılır.

## Yardımcıyı yönlendirme
- Her yardımcı yazılı ve eksiksiz talimatla çalışır: amaç, ölçütler, tam komutlar, yazabileceği yerler, rapor biçimi, "bulamadım" demenin serbest olduğu.
- İş dar ve somut verilir (tek konu, tek soru). Yargı isteyen ölçüt örnekle ve sayıyla tarif edilir. Çok aday istenir, seçimi ana oturum yapar.
- Yardımcı bu kitapları görmez: talimat gereken kuralı kendisi söyler ya da kitabı okutur.
- Yardımcının getirdiği her şey kullanılmadan önce doğrulanır: rapor kanıt değil, adaydır.
- İş zayıf çıkarsa önce talimat düzeltilir; yine olmazsa iş bir üst modele verilir.
- Model ve efor her çağrıda açıkça verilir; kullanıcıya dağılım tek satırla söylenir.

## Panel ve haber
- "Bitti" ya da "sıra sende" demeden önce çalışan yardımcı kalmadığına bakılır; işi bitmiş olan kapatılır.
- Kullanıcıyı bekleyen mesajın ilk satırı: "Boştayım, sıra sende." Süren iş varsa kimin ne yaptığı ve tahmini süresi söylenir.
- Bildirim eklentisi kuruluysa "boşta" yazısı çalışan yardımcı varken gitmez (`bildir.py`; [[Yapi]], "Bildirim").
