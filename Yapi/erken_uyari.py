"""Erken Uyari Sistemi: yapinin gostergeleri. Sormadan olcer; sorun kucukken yakalar.

Kullanim: python Yapi/erken_uyari.py     (cikis 1: KIRMIZI var)
KIRMIZI: bugun duzeltilebilen yapisal sorun; is bekler.  SARI: egilim; is durmaz, kullaniciya soylenir.
Gostergeler (en cok sekiz; yenisi girerse biri cikar): Yuk, Harita, Emanet, Hiz, Kalite, Iletisim, Aski.
Kendi isine ozel gosterge eklemek icin asagiya bir islev yaz ve GOSTERGELER listesine koy.
Tavanlar tek yerde, asagida. Kullaniciyla birlikte degisir (Notlar/Kitaplar/Yapi/Yapi.md).
"""
import datetime
import glob
import os
import re
import sys

from ortak import (ARSIV, KAYITLAR, KITAPLAR, KOK, NOTLAR, OLCUM, ONAYLAR, TEKRAR, csv_oku, depo_gorunurlugu, depo_onayi, dolu_satir,
                   durum_oku, git, oku, simdi, utf8)

SABIT_SATIR = 40          # AGENTS.md, dolu satir
DURUM_SATIR = 20          # Notlar/Durum.md, dolu satir
HARITA_SATIR = 15         # ana haritadaki is sayisi
BOLUM_KITAP = 15          # bir bolumdeki kitap sayisi
KITAP_KIRMIZI_KB = 32
KITAP_SARI_KB = 24
GUNLUK_SATIR = 12         # bir gunun gunlugu, dolu satir
DERIN_GUN = 7             # derin denetim bu kadar gunde bir
DENEME_SARI = 3.0         # son alti isin ortalama onay denemesi bunu gecerse
HIZ_ARTIS = 1.25          # son uc olcum onceki ucun bu kati olursa
KAPANIS_DK = 10


def yuk():
    k, s = [], []
    n = dolu_satir(oku(os.path.join(KOK, "AGENTS.md")))
    if n == 0:
        k.append("AGENTS.md yok ya da bos")
    elif n > SABIT_SATIR:
        k.append(f"sabit sayfa {n} satir (tavan {SABIT_SATIR}): bir satir cikar ya da kitaba tasi")
    for ad in ("CLAUDE.md", "GEMINI.md"):
        if oku(os.path.join(KOK, ad)).strip() != "@AGENTS.md":
            k.append(f"{ad} yalnizca '@AGENTS.md' icermeli (kural tek sayfada durur)")
    n = dolu_satir(oku(os.path.join(NOTLAR, "Durum.md")))
    if n > DURUM_SATIR:
        k.append(f"Durum {n} satir (tavan {DURUM_SATIR}): biten isi sil")
    for b in sorted(os.listdir(KITAPLAR)) if os.path.isdir(KITAPLAR) else []:
        kitaplar = glob.glob(os.path.join(KITAPLAR, b, "*.md"))
        if len(kitaplar) > BOLUM_KITAP:
            k.append(f"{b} bolumunde {len(kitaplar)} kitap (tavan {BOLUM_KITAP}): bolumu ikiye ayir")
        for p in kitaplar:
            kb = os.path.getsize(p) / 1024
            ad = os.path.basename(p)[:-3]
            if kb > KITAP_KIRMIZI_KB:
                k.append(f"kitap '{ad}' {kb:.0f} KB (tavan {KITAP_KIRMIZI_KB}): bol ya da kisalt")
            elif kb > KITAP_SARI_KB:
                s.append(f"kitap '{ad}' {kb:.0f} KB (sari esik {KITAP_SARI_KB}): kisaltilacaklar listesinde")
    for p in sorted(glob.glob(os.path.join(KAYITLAR, "Gunluk", "????-??-??.md"))):
        gun = os.path.basename(p)[:-3]
        if dolu_satir(oku(p)) > GUNLUK_SATIR:
            k.append(f"gunluk {gun} {dolu_satir(oku(p))} satir (tavan {GUNLUK_SATIR}): hikayeyi sil, sonucu birak")
    return k, s


def harita():
    k = []
    sabit = oku(os.path.join(KOK, "AGENTS.md"))
    bolum = re.search(r"## Harita.*?(?=\n## |\Z)", sabit, re.S)
    satirlar = [x for x in (bolum.group(0).splitlines() if bolum else []) if x.startswith("|") and "---" not in x][1:]
    if not satirlar:
        k.append("sabit sayfada harita tablosu yok")
    if len(satirlar) > HARITA_SATIR:
        k.append(f"ana harita {len(satirlar)} satir (tavan {HARITA_SATIR}): isleri bolum altina topla")
    for satir in satirlar:
        for yol in re.findall(r"`([^`]+)`", satir):
            if "<" in yol:
                yol = os.path.dirname(yol)
            if not os.path.exists(os.path.join(KOK, yol)):
                k.append(f"haritadaki yol yok: {yol}")
    tum_notlar = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(NOTLAR, "**", "*.md"), recursive=True)}
    for b in sorted(os.listdir(KITAPLAR)) if os.path.isdir(KITAPLAR) else []:
        klasor = os.path.join(KITAPLAR, b)
        if not os.path.isdir(klasor):
            continue
        bolum_kitabi = os.path.join(klasor, b + ".md")
        if not os.path.isfile(bolum_kitabi):
            k.append(f"{b} bolumunun kitabi yok ({b}.md)")
            continue
        baglar = {m.split("|")[0] for m in re.findall(r"\[\[([^\]]+)\]\]", oku(bolum_kitabi))}
        for p in glob.glob(os.path.join(klasor, "*.md")):
            ad = os.path.basename(p)[:-3]
            if ad != b and ad not in baglar:
                k.append(f"haritasiz kitap: {b}/{ad} (bolum kitabina ekle ya da kaldir)")
        for p in glob.glob(os.path.join(klasor, "*.md")) + [os.path.join(NOTLAR, "Durum.md")]:
            for hedef in {m.split("|")[0].split("#")[0] for m in re.findall(r"\[\[([^\]]+)\]\]", oku(p))}:
                if hedef and hedef not in tum_notlar:
                    k.append(f"kirik baglanti: {os.path.basename(p)[:-3]} -> [[{hedef}]]")
    return k, []


def emanet():
    k, s = [], []
    kod, _ = git("rev-parse", "--is-inside-work-tree")
    if kod != 0:
        return k, ["yedek deposu yok: git init, sonra GitHub'da OZEL depo ac ve bagla (KURULUM.md, 4. adim)"]
    _, uzak = git("remote")
    if not uzak:
        s.append("uzak yedek (GitHub, OZEL depo) bagli degil")
    else:
        kod, ileri = git("rev-list", "--count", "@{u}..HEAD")
        if kod != 0:
            k.append("yedek hic gonderilmemis (git push)")
        elif ileri.strip() not in ("", "0"):
            if depo_gorunurlugu() is None and depo_onayi() not in ("ozel", "acik"):
                k.append(f"{ileri.strip()} kayit gonderilemiyor: deponun OZEL oldugu dogrulanamadi. KULLANICININ isi: "
                         "'gh auth login' ya da depo sayfasinda Private yazdigini gorup Yapi/depo.onay dosyasina 'ozel' yazmak")
            else:
                k.append(f"{ileri.strip()} kayit GitHub'a gitmemis: python Yapi/yedek.py \"...\"")
    _, kirli = git("status", "--porcelain")
    if kirli:
        s.append(f"yedeklenmemis {len(kirli.splitlines())} degisiklik (is bitince yedek.py)")
    _, gizli = git("ls-files", ".gizli", ".env")
    if gizli:
        k.append("gizli dosya yedege girmis: " + gizli.splitlines()[0])
    if uzak and depo_gorunurlugu() == "PUBLIC" and depo_onayi() != "acik":
        k.append("uzak depo HERKESE ACIK: notlar ve konusma dokumleri gorunur; depoyu ozel yap")
    d = durum_oku()
    for alan, ad, gun in (("son_derin", "derin denetim", DERIN_GUN), ("son_dokum", "sohbet dokumu", 3)):
        t = d.get(alan)
        if not t:
            s.append(f"{ad} hic yapilmamis")
        elif (simdi() - datetime.datetime.fromisoformat(t)).days >= gun:
            s.append(f"{ad} {(simdi() - datetime.datetime.fromisoformat(t)).days} gundur yapilmadi")
    return k, s


def hiz():
    s = []
    olcum = [(x[1], float(x[2])) for x in csv_oku(OLCUM) if len(x) >= 3 and x[2].replace(".", "", 1).isdigit()]
    for tur in sorted({ad.split("-")[0] for ad, _ in olcum}):
        d = [dk for ad, dk in olcum if ad.split("-")[0] == tur]
        if tur == "kapanis" and d and d[-1] > KAPANIS_DK:
            s.append(f"son kapanis {d[-1]:.0f} dk (esik {KAPANIS_DK})")
        if len(d) >= 6:
            son, once = sum(d[-3:]) / 3, sum(d[-6:-3]) / 3
            if once > 0 and son > once * HIZ_ARTIS:
                s.append(f"{tur} yavasliyor: son uc ortalama {son:.0f} dk, onceki uc {once:.0f} dk")
    return [], s


def kalite():
    son = [int(x[2]) for x in csv_oku(ONAYLAR) if len(x) >= 3 and x[2].isdigit()][-6:]
    if len(son) >= 3:
        ort = sum(son) / len(son)
        if ort > DENEME_SARI:
            return [], [f"son {len(son)} is ortalama {ort:.1f}. denemede onaylandi (hedef ilk denemede; esik {DENEME_SARI:.0f})"]
    return [], []


def iletisim():
    sinir = (simdi() - datetime.timedelta(days=7)).strftime("%Y-%m-%d")
    yeni = [x[1] for x in csv_oku(TEKRAR) if len(x) >= 2 and x[0] >= sinir]
    if yeni:
        return [], [f"son 7 gunde {len(yeni)} duzeltme ikinci kez soylendi: " + "; ".join(yeni[-3:])]
    return [], []


def aski_gostergesi():
    import aski
    return [], aski.bekleyen_uyarilar()


GOSTERGELER = (("Yuk", yuk), ("Harita", harita), ("Emanet", emanet), ("Hiz", hiz), ("Kalite", kalite), ("Iletisim", iletisim), ("Aski", aski_gostergesi))


def olc():
    """[(gosterge, 'KIRMIZI'|'SARI', mesaj)]"""
    bulgu = []
    for ad, islev in GOSTERGELER:
        try:
            k, s = islev()
        except Exception as hata:  # gosterge bozulursa bu da kirmizidir
            k, s = [f"gosterge calismadi: {hata!r}"], []
        bulgu += [(ad, "KIRMIZI", m) for m in k] + [(ad, "SARI", m) for m in s]
    return bulgu


def yazdir():
    bulgu = olc()
    kirmizi = [b for b in bulgu if b[1] == "KIRMIZI"]
    sari = [b for b in bulgu if b[1] == "SARI"]
    if not bulgu:
        print(f"SAGLIK: hepsi YESIL ({len(GOSTERGELER)} gosterge)")
    else:
        print(f"SAGLIK: KIRMIZI {len(kirmizi)} · SARI {len(sari)}" + ("  -> ONCE ONARIM, SONRA IS" if kirmizi else ""))
        for ad, renk, m in kirmizi + sari:
            print(f"  {renk:7} {ad}: {m}")
    return 1 if kirmizi else 0


if __name__ == "__main__":
    utf8()
    sys.exit(yazdir())
