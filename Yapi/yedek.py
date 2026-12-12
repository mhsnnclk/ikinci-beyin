"""Yedek: degisiklikleri kaydeder ve GitHub'daki OZEL depoya gonderir.

  python Yapi/yedek.py "<kisa Turkce mesaj>"            biten her isten sonra
  python Yapi/yedek.py "<mesaj>" --kapanis              kapanisin son adimi (kapanis suresini de yazar)
Gizli bilgi izi gorurse hicbir sey kaydetmez. Push gitmezse "GITMEDI" yazar; o zaman "yedeklendi" denmez.
"""
import datetime
import re
import sys

from ortak import OLCUM, csv_ekle, durum_oku, durum_yaz, git, simdi, utf8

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
kod, cikti = git("push", zaman=180)
if kod != 0:
    kod, cikti = git("push", "-u", "origin", "HEAD", zaman=180)
print("YEDEK: gitti" if kod == 0 else "YEDEK: GITMEDI\n" + cikti[-400:])
sys.exit(0 if kod == 0 else 1)
