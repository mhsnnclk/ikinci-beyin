"""Yedek: degisiklikleri kaydeder ve GitHub'daki OZEL depoya gonderir.

  python Yapi/yedek.py "<kisa Turkce mesaj>"            biten her isten sonra
  python Yapi/yedek.py "<mesaj>" --kapanis              kapanisin son adimi (kapanis suresini de yazar)
Gizli bilgi izi ya da 50 MB ustu dosya gorurse hicbir sey kaydetmez. Uzak depo herkese aciksa ya da ozel oldugu
dogrulanamiyorsa GONDERMEZ (notlar ve konusma dokumleri kisiseldir). Push gitmezse "GITMEDI" yazar; o zaman "yedeklendi" denmez.
"""
import datetime
import os
import re
import subprocess
import sys

from ortak import KOK, OLCUM, csv_ekle, depo_gorunurlugu, depo_onayi, durum_oku, durum_yaz, git, simdi, utf8

BUYUK_MB = 50  # GitHub 100 MB ustunu reddeder; buyuk dosya yedegi sisirir

GIZLI = [(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b", "Telegram bot anahtari"), (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "GitHub anahtari"),
         (r"\"client_secret\"\s*:\s*\"[^\"]{8,}", "Google istemci sirri"), (r"\"refresh_token\"\s*:\s*\"[^\"]{8,}", "Google yenileme anahtari"),
         (r"BEGIN [A-Z ]*PRIVATE KEY", "ozel anahtar"), (r"\bsk-[A-Za-z0-9_-]{30,}", "API anahtari")]

utf8()
arg = [a for a in sys.argv[1:] if not a.startswith("--")]
kapanis = "--kapanis" in sys.argv
if not arg:
    print(__doc__)
    sys.exit(1)
if git("rev-parse", "--is-inside-work-tree")[0] != 0:
    print("YEDEK: GITMEDI (git deposu yok)")
    sys.exit(1)
git("add", "-A")
_, fark = git("diff", "--cached", "-U0", zaman=120)
eklenen = "\n".join(s for s in fark.splitlines() if s.startswith("+"))
for desen, ad in GIZLI:
    if re.search(desen, eklenen):
        git("reset")
        print(f"YEDEK: DURDU. Degisikliklerde gizli bilgi izi var ({ad}). Once onu dosyadan cikar.")
        sys.exit(1)
_, bekleyen = git("diff", "--cached", "--name-only")
buyuk = [f"{y} ({os.path.getsize(os.path.join(KOK, y)) / 1048576:.0f} MB)" for y in bekleyen.splitlines()
         if os.path.isfile(os.path.join(KOK, y)) and os.path.getsize(os.path.join(KOK, y)) > BUYUK_MB * 1048576]
if buyuk:
    git("reset")
    print(f"YEDEK: DURDU. {BUYUK_MB} MB'den buyuk dosya yedege girmek uzere: " + "; ".join(buyuk[:5]) +
          "\nBuyuk dosyayi .gitignore'a ekle (ikinci kopyasini baska yerde tut) ya da kullaniciya sor.")
    sys.exit(1)
if not os.environ.get("YAPI_SINAMA") and any(re.fullmatch(r"Yapi/[^/]+\.py", y) for y in bekleyen.splitlines()):
    s = subprocess.run([sys.executable, os.path.join(KOK, "Yapi", "sinama.py")], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print((s.stdout or s.stderr).strip() + ("\nYapi araci BOZUK: yedek yine alinir, ama once araci onar." if s.returncode else ""))
if bekleyen:
    kod, cikti = git("commit", "-m", arg[0])
    if kod != 0:
        print("YEDEK: GITMEDI (kayit olusmadi)\n" + cikti[-400:])
        sys.exit(1)
if kapanis:
    bas = durum_oku().get("kapanis_baslangic")
    if bas:
        dk = (simdi() - datetime.datetime.fromisoformat(bas)).total_seconds() / 60
        csv_ekle(OLCUM, [simdi().strftime("%Y-%m-%d"), "kapanis", f"{dk:.1f}"])
        durum_yaz(kapanis_baslangic=None, son_kapanis=simdi().isoformat(timespec="seconds"))
        git("add", "-A")
        git("commit", "-m", "Kapanis olcumu")
        print(f"KAPANIS suresi: {dk:.0f} dk")
if not git("remote")[1]:
    print("YEDEK: yerelde kaydedildi, GitHub'a GITMEDI (uzak depo bagli degil)")
    sys.exit(1)
gorunur, onay = depo_gorunurlugu(), depo_onayi()
if gorunur == "PUBLIC" and onay != "acik":
    print("YEDEK: yerelde kaydedildi, GONDERILMEDI. Uzak depo HERKESE ACIK: notlarin ve konusma dokumlerin herkese gorunur olur.\n"
          "Depoyu ozel yap (GitHub: Settings > Danger Zone > Change visibility > Private), sonra yeniden dene.\n"
          "Bilerek acik kullaniyorsan: Yapi/depo.onay dosyasina 'acik' yaz (once Arsiv/ klasorunu .gitignore'a ekle).")
    sys.exit(1)
if gorunur is None and onay not in ("ozel", "acik"):
    print("YEDEK: yerelde kaydedildi, GONDERILMEDI. Uzak deponun OZEL oldugu dogrulanamadi (GitHub CLI 'gh' yok ya da giris yapilmamis).\n"
          "Ya 'gh auth login' ile giris yap, ya da depo sayfasinda 'Private' yazdigini gozunle gorup Yapi/depo.onay dosyasina 'ozel' yaz.")
    sys.exit(1)
kod, cikti = git("push", zaman=180)
if kod != 0:
    kod, cikti = git("push", "-u", "origin", "HEAD", zaman=180)
print("YEDEK: gitti" if kod == 0 else "YEDEK: GITMEDI\n" + cikti[-400:])
sys.exit(0 if kod == 0 else 1)
