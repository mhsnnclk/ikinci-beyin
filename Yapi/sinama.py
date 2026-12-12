"""Sinama: yapi araclarini gecici bir kopyada bastan sona calistirir. Asil dosyalara, asil yedege dokunmaz.

Analoji: yangin tatbikati. Arac degisince bozuk olup olmadigi gercek kapanista degil burada gorulur.
  python Yapi/sinama.py              bu klasorun araclari
  python Yapi/sinama.py <klasor>     ayni yapidaki baska klasor (ornek: paket); iki klasorde ayni kalmasi gerekenler de karsilastirilir
yedek.py, Yapi/*.py degistiyse bunu kendisi calistirir. Cikis 1: bozuk var.
"""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AYNI = ("aski.py", "pano.py", "yedek.py", "sinama.py")  # iki klasorde birebir ayni durur


def salt_okunur_sil(islev, yol, _):
    os.chmod(yol, stat.S_IWRITE)
    islev(yol)


def sina(kaynak):
    bozuk = []
    gecici = tempfile.mkdtemp(prefix="sinama-")
    kok, uzak, ev = (os.path.join(gecici, x) for x in ("kok", "uzak.git", "ev"))
    ortam = dict(os.environ, YAPI_SINAMA="1", PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1", USERPROFILE=ev, HOME=ev,
                 GIT_AUTHOR_NAME="sinama", GIT_AUTHOR_EMAIL="sinama@localhost", GIT_COMMITTER_NAME="sinama",
                 GIT_COMMITTER_EMAIL="sinama@localhost")

    def kos(*komut):
        s = subprocess.run(komut, cwd=kok, env=ortam, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        return s.returncode, s.stdout + s.stderr

    def dene(ad, arac, *arg, kod=0, icinde="", yok=""):
        k, c = kos(sys.executable, os.path.join(kok, "Yapi", arac), *arg)
        neden = ""
        if "Traceback" in c or "CALISMADI" in c or "gosterge calismadi" in c or "ALINAMADI" in c:
            neden = "arac coktu"
        elif k != kod:
            neden = f"cikis {k}, beklenen {kod}"
        elif icinde and icinde not in c:
            neden = f"ciktida yok: {icinde}"
        elif yok and yok in c:
            neden = f"ciktida olmamali: {yok}"
        if neden:
            bozuk.append(f"{ad}: {neden}\n      " + "\n      ".join(c.strip().splitlines()[-4:]))

    try:
        os.makedirs(kok)
        for ad in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", ".gitignore"):
            if os.path.isfile(os.path.join(kaynak, ad)):
                shutil.copy2(os.path.join(kaynak, ad), kok)
        shutil.copytree(os.path.join(kaynak, "Yapi"), os.path.join(kok, "Yapi"), ignore=shutil.ignore_patterns("__pycache__", "gecici"))
        shutil.copytree(os.path.join(kaynak, "Notlar"), os.path.join(kok, "Notlar"), ignore=shutil.ignore_patterns(".obsidian"))
        os.makedirs(os.path.join(kok, "Arsiv"))
        for ad in ("aski.csv", "aski-kapanan.csv", "durum.json"):  # defter bos baslar
            if os.path.isfile(os.path.join(kok, "Yapi", ad)):
                os.remove(os.path.join(kok, "Yapi", ad))
        with open(os.path.join(kok, "Yapi", "depo.onay"), "w") as f:
            f.write("ozel")
        # Sahte sohbet kaydi: dokum gercek konusmalara bakmasin
        kayit = os.path.join(ev, ".claude", "projects", re.sub(r"[^A-Za-z0-9]", "-", kok))
        os.makedirs(kayit)
        with open(os.path.join(kayit, "sinama01.jsonl"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"type": "user", "timestamp": "2026-01-01T10:00:00Z", "message": {"content": "deneme sözü"}}) + "\n")
        for k in (("git", "init", "-q", "-b", "main"), ("git", "init", "-q", "--bare", uzak), ("git", "remote", "add", "origin", uzak)):
            kod, cikti = kos(*k)
            if kod:
                return [f"hazirlik ({' '.join(k[:2])}): {cikti.strip()[-200:]}"]

        dene("ilk yedek", "yedek.py", "sinama", icinde="YEDEK: gitti")
        dene("acilis", "acilis.py", icinde="--- SANA KALAN ---")
        dene("aski ekle", "aski.py", "ekle", "sinama kaydi", icinde="ASKI yazildi: 1.")
        dene("pano", "pano.py", icinde="sinama kaydi")
        dene("pano kisa", "pano.py", "--kisa", icinde="Askıda 1")
        dene("aski tarih", "aski.py", "tarih", "1", "2099-01-01", icinde="baglandi")
        dene("aski nedensiz birakilmaz", "aski.py", "kapat", "1", "birakildi", kod=1, icinde="neden zorunlu")
        dene("aski kapat", "aski.py", "kapat", "1", "cozuldu", icinde="ASKI kapandi: 1.")
        for i in range(7):
            dene("aski doldur", "aski.py", "ekle", f"kayit {i}", icinde=f"ASKI yazildi: {i + 2}.")
        dene("aski tavani", "aski.py", "ekle", "sekizinci", kod=1, icinde="DOLU")
        dene("olcum basla", "olc.py", "basla", "video-00", icinde="OLCUM basladi")
        dene("olcum bitir", "olc.py", "bitir", "video-00", icinde="OLCUM: video-00")
        dene("tekrar", "olc.py", "tekrar", "sinama", icinde="TEKRAR yazildi")
        dene("kapanis", "kapanis.py", icinde="DOKUM: 1 sohbet guncellendi")
        dene("kapanis yedegi", "yedek.py", "kapanis", "--kapanis", icinde="KAPANIS suresi")
        dene("saglik (kirmizi olmamali)", "erken_uyari.py", yok="KIRMIZI 1")
        with open(os.path.join(kok, "Notlar", "sizinti.md"), "w") as f:
            f.write("ghp_" + "a" * 36)
        dene("gizli bilgi durdurulur", "yedek.py", "sizinti", kod=1, icinde="DURDU")
        os.remove(os.path.join(kok, "Notlar", "sizinti.md"))
        with open(os.path.join(kok, "AGENTS.md"), "a", encoding="utf-8") as f:
            f.write("\n- fazla satir" * 60)
        dene("tavan asimi kirmizi yakar", "erken_uyari.py", kod=1, icinde="sabit sayfa")
    except Exception as hata:
        bozuk.append(f"sinama yarida kaldi: {hata!r}")
    finally:
        shutil.rmtree(gecici, onerror=salt_okunur_sil)
    return bozuk


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    kaynak = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else KOK
    bozuk = sina(kaynak)
    if kaynak != KOK:
        for ad in AYNI:
            ikisi = []
            for k in (KOK, kaynak):
                yol = os.path.join(k, "Yapi", ad)
                ikisi.append(open(yol, encoding="utf-8").read() if os.path.isfile(yol) else None)
            if ikisi[0] != ikisi[1]:
                bozuk.append(f"{ad} iki klasorde farkli")
    print(f"SINAMA: {'SAGLAM' if not bozuk else str(len(bozuk)) + ' BOZUK'} ({kaynak})")
    for b in bozuk:
        print("  - " + b)
    sys.exit(1 if bozuk else 0)
