"""Yapi araclarinin ortak parcalari. Yalnizca standart kutuphane; her model ve uygulama ayni komutu calistirir."""
import csv
import datetime
import json
import os
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTLAR = os.path.join(KOK, "Notlar")
KITAPLAR = os.path.join(NOTLAR, "Kitaplar")
KAYITLAR = os.path.join(NOTLAR, "Kayitlar")
YAPI = os.path.join(KOK, "Yapi")
ARSIV = os.path.join(KOK, "Arsiv")
OLCUM = os.path.join(YAPI, "olcum.csv")       # tarih, is, dakika
TEKRAR = os.path.join(YAPI, "tekrar.csv")     # tarih, konu
ASKI = os.path.join(YAPI, "aski.csv")         # no, tarih, konu, baglandigi tarih
ASKI_KAPANAN = os.path.join(YAPI, "aski-kapanan.csv")  # no, tarih, konu, kapanis, karar, not
ONAYLAR = os.path.join(YAPI, "onay.csv")      # tarih, is, kacinci denemede onaylandi
DURUM_JSON = os.path.join(YAPI, "durum.json")  # araclarin kendi hafizasi (zaman damgalari)
GIT_ADAYLARI = ["git", r"C:\Program Files\Git\cmd\git.exe"]


def utf8():
    for akis in (sys.stdout, sys.stderr):
        try:
            akis.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def dolu_satir(metin):
    return sum(1 for s in metin.splitlines() if s.strip())


def simdi():
    return datetime.datetime.now()


def durum_oku():
    try:
        return json.loads(oku(DURUM_JSON) or "{}")
    except ValueError:
        return {}


def durum_yaz(**alanlar):
    d = durum_oku()
    d.update(alanlar)
    with open(DURUM_JSON, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def csv_oku(yol):
    if not os.path.isfile(yol):
        return []
    with open(yol, encoding="utf-8", newline="") as f:
        return [s for s in csv.reader(f) if s]


def csv_ekle(yol, satir):
    with open(yol, "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow(satir)


def git(*arg, zaman=60):
    """(cikis kodu, cikti). git bulunamazsa (127, '')."""
    for g in GIT_ADAYLARI:
        try:
            s = subprocess.run([g, "-C", KOK, *arg], capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=zaman)
            return s.returncode, (s.stdout + s.stderr).strip()
        except FileNotFoundError:
            continue
        except subprocess.TimeoutExpired:
            return 124, "zaman asimi"
    return 127, ""


GH_ADAYLARI = ["gh", r"C:\Program Files\GitHub CLI\gh.exe"]
ONAY = os.path.join(YAPI, "depo.onay")  # icinde "ozel" ya da "acik" yazar; kullanici bilerek koyar


def depo_gorunurlugu():
    """Uzak deponun gorunurlugu: 'PRIVATE', 'PUBLIC' ya da None (ogrenilemedi: gh yok, giris yok, GitHub degil)."""
    for g in GH_ADAYLARI:
        try:
            s = subprocess.run([g, "repo", "view", "--json", "visibility", "-q", ".visibility"], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=30, cwd=KOK)
        except FileNotFoundError:
            continue
        except subprocess.TimeoutExpired:
            return None
        deger = (s.stdout or "").strip().upper()
        return deger if s.returncode == 0 and deger in ("PRIVATE", "PUBLIC", "INTERNAL") else None
    return None


def depo_onayi():
    return oku(ONAY).strip().lower()
