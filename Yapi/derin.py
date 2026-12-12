"""Derin denetim: haftada bir, kapanis.py --derin ile. Yalnizca rapor verir; hicbir seyi silmez, degistirmez.

Her bulgu uc siniftan biridir:
  TAMAM  : sorun yok
  DUZELT : asistan sormadan duzeltir (not, yol atfi; her sey yedegin gecmisinden geri gelir)
  SOR    : kullanicinin karari gerekir (yedekte olmayan dosya, gorunurluk, gizli bilgi)
Baktiklari: kitaplarda diskte olmayan dosyaya atif; yedege girmis ya da girmek uzere buyuk dosya; yedekteki dosyalarda
gizli bilgi izi; deponun gorunurlugu; uzun suredir dokunulmayan kitap; kayit ve arsivin boyutu (yalnizca bilgi).
Projene ozel kontrol (kod denetimi, uretim hatti) eklemek icin asagiya bir islev yaz ve KONTROLLER listesine koy.
"""
import glob
import os
import re
import sys
import time

from ortak import ARSIV, KAYITLAR, KITAPLAR, KOK, depo_gorunurlugu, depo_onayi, git, oku, utf8

BUYUK_MB = 50
ESKI_GUN = 60
GIZLI = [r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b", r"\bgh[pousr]_[A-Za-z0-9]{30,}", r"\bsk-[A-Za-z0-9_-]{30,}",
         r"BEGIN [A-Z ]*PRIVATE KEY", r"\"(client_secret|refresh_token)\"\s*:\s*\"[^\"]{8,}"]


def yol_atiflari():
    kirik = []
    for p in glob.glob(os.path.join(KITAPLAR, "**", "*.md"), recursive=True) + [os.path.join(KOK, "AGENTS.md")]:
        for yol in re.findall(r"`([^`\n]+)`", oku(p)):
            if not re.fullmatch(r"[\w .\-/\\]+\.\w{1,5}", yol) or "<" in yol or yol.startswith(("python", "git ", "gh ")):
                continue
            if "/" not in yol and "\\" not in yol:
                continue  # ciplak dosya adi: nerede oldugu belli degil, sayilmaz
            if not os.path.exists(os.path.join(KOK, yol)):
                kirik.append(f"{os.path.basename(p)[:-3]} -> {yol}")
    return ("DUZELT", f"Kitaplarda diskte olmayan {len(kirik)} dosya atfi: " + "; ".join(kirik[:6])) if kirik else ("TAMAM", "Dosya atiflari yerinde")


def buyuk_dosyalar():
    kod, cikti = git("ls-files", "-co", "--exclude-standard")
    if kod != 0:
        return "SOR", "Yedek deposu yok (git kurulmamis)"
    buyuk = [f"{y} ({os.path.getsize(os.path.join(KOK, y)) / 1048576:.0f} MB)" for y in cikti.splitlines()
             if os.path.isfile(os.path.join(KOK, y)) and os.path.getsize(os.path.join(KOK, y)) > BUYUK_MB * 1048576]
    return ("SOR", f"{BUYUK_MB} MB ustu, yedege giren ya da girecek {len(buyuk)} dosya: " + "; ".join(buyuk[:5])) if buyuk else ("TAMAM", "Yedekte buyuk dosya yok")


def gizli_izi():
    kod, cikti = git("ls-files")
    if kod != 0:
        return "TAMAM", "Gizli bilgi taramasi atlandi (depo yok)"
    bulunan = []
    for y in cikti.splitlines():
        p = os.path.join(KOK, y)
        if y.startswith("Yapi/") or not os.path.isfile(p) or os.path.getsize(p) > 2 * 1048576:
            continue
        m = oku(p)
        if any(re.search(d, m) for d in GIZLI):
            bulunan.append(y)
    return ("SOR", f"Yedekteki {len(bulunan)} dosyada gizli bilgi izi: " + "; ".join(bulunan[:5])) if bulunan else ("TAMAM", "Yedekte gizli bilgi izi yok")


def gorunurluk():
    if not git("remote")[1]:
        return "SOR", "Uzak yedek bagli degil"
    g = depo_gorunurlugu()
    if g == "PUBLIC" and depo_onayi() != "acik":
        return "SOR", "Uzak depo HERKESE ACIK"
    if g is None:
        return ("TAMAM", "Depo gorunurlugu kullanicinin onayiyla: " + depo_onayi()) if depo_onayi() else ("SOR", "Deponun ozel oldugu dogrulanamadi")
    return "TAMAM", f"Depo gorunurlugu: {g}"


def eski_kitaplar():
    sinir = time.time() - ESKI_GUN * 86400
    eski = [os.path.basename(p)[:-3] for p in glob.glob(os.path.join(KITAPLAR, "**", "*.md"), recursive=True) if os.path.getmtime(p) < sinir]
    return "TAMAM", (f"{ESKI_GUN} gundur dokunulmayan {len(eski)} kitap (bilgi; hala dogru mu?): " + ", ".join(eski[:8])) if eski else "Kitaplarin hepsi guncel"


def boyutlar():
    def mb(kok):
        return sum(os.path.getsize(os.path.join(d, a)) for d, _, f in os.walk(kok) for a in f) / 1048576
    return "TAMAM", f"Kayitlar {mb(KAYITLAR):.1f} MB, arsiv {mb(ARSIV):.1f} MB (bilgi; okunmaz, aranir)"


KONTROLLER = (yol_atiflari, buyuk_dosyalar, gizli_izi, gorunurluk, eski_kitaplar, boyutlar)

if __name__ == "__main__":
    utf8()
    sayim = {"TAMAM": 0, "DUZELT": 0, "SOR": 0}
    for kontrol in KONTROLLER:
        try:
            sinif, mesaj = kontrol()
        except Exception as hata:  # calismayan kontrol temiz sayilmaz
            sinif, mesaj = "DUZELT", f"{kontrol.__name__} calismadi: {hata!r}"
        sayim[sinif] += 1
        print(f"[{sinif}] {mesaj}")
    print(f"OZET: {sayim['TAMAM']} tamam, {sayim['DUZELT']} duzelt, {sayim['SOR']} sor")
    sys.exit(0)
