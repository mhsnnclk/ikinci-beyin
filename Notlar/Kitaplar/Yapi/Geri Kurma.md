# Geri Kurma

Bölüm: [[Yapi]]. Bilgisayar bozulur, değişir ya da sıfırlanırsa projeyi yedekten geri kurma adımları. Yeni araç ya da ayar eklendiği an güncellenir.
Depo adresi: Henüz belirlenmedi (kurulumda yazılır; özel depo).

## Yedekte ne var, ne yok
- **Var:** `AGENTS.md`, `Notlar/` (kitaplar, kayıtlar), `Arsiv/Sohbetler/` (konuşma dökümleri), `Yapi/` araçları.
- **Yok (bilerek):** `.gizli/` (anahtarlar; yeniden girilir), `Yapi/durum.json` ve `Yapi/gecici/` (bu bilgisayara özel).
- **Yok (büyük dosyalar; ikinci kopyası kullanıcıda):** Henüz yok. Yedeğe girmeyen her klasör buraya yazılır.

## Adımlar (yeni bilgisayarda)
1. Python, git ve (önerilen) GitHub CLI'yi kur. `gh auth login` ile giriş yap.
2. Depoyu indir: `gh repo clone <kullanıcı>/<depo>`.
3. Yedekte olmayan büyük dosyaları kendi kopyandan aynı klasörlere geri al (yukarıdaki liste).
4. Eklenti kuruluysa Telegram bildirimini yeniden bağla: kendi terminalinde `python Yapi/bildir.py --kur`.
5. Projeye özel programları kur: [[Araclar]], "Programlar ve kütüphaneler".
6. Klasörü asistanınla aç ve "selam" yaz. Sağlık satırı gelirse kurulum tamamdır.
7. Notları harita olarak görmek için Obsidian'da `Notlar` klasörünü kasa olarak aç.

## Yedek nasıl güncel kalıyor
Asistan biten her işten sonra ve her kapanışta `python Yapi/yedek.py "<mesaj>"` çalıştırır. Son yedeğin zamanı: `git log -1`.
