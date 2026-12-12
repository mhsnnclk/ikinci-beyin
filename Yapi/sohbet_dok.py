"""Sohbet dokumu: konusmalarin kelimesi kelimesine kaydini Arsiv/Sohbetler/ icine duz yazi olarak alir.

Arsiv okunmaz, aranir (ornek: rg -i "donma" Arsiv). Yalnizca kullanicinin ve asistanin yazdiklari alinir; arac ciktilari
ve ic dusunce alinmaz. Gizli bilgi izleri silinir.
Su an taninan kaynak: Claude Code (kullanici klasorundeki .claude/projects). Baska uygulama (Codex, Gemini) ilk
kullanildiginda kayit yeri buraya KAYNAKLAR listesine eklenir; o zamana kadar o sohbetlerin dokumu alinmaz.
  python Yapi/sohbet_dok.py
"""
import glob
import json
import os
import re
import sys

from ortak import ARSIV, KOK, durum_yaz, simdi, utf8

HEDEF = os.path.join(ARSIV, "Sohbetler")
EV = os.path.expanduser("~")
# Bu projenin Claude Code kayitlari
KAYNAKLAR = [os.path.join(EV, ".claude", "projects", re.sub(r"[^A-Za-z0-9]", "-", yol), "*.jsonl")
             for yol in (KOK,)]
GIZLI = [r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b", r"\bgh[pousr]_[A-Za-z0-9]{30,}", r"\bsk-[A-Za-z0-9_-]{30,}",
         r"(client_secret|refresh_token|access_token)\"?\s*[:=]\s*\"?[A-Za-z0-9_./-]{12,}"]


def temizle(metin):
    metin = re.sub(r"<system-reminder>.*?</system-reminder>", "", metin, flags=re.S)
    for d in GIZLI:
        metin = re.sub(d, "<GIZLI>", metin)
    return metin.strip()


def dok(yol):
    satirlar, ilk = [], None
    with open(yol, encoding="utf-8", errors="replace") as f:
        for ham in f:
            try:
                j = json.loads(ham)
            except ValueError:
                continue
            if j.get("type") not in ("user", "assistant") or j.get("isSidechain"):
                continue
            icerik = (j.get("message") or {}).get("content")
            if isinstance(icerik, str):
                metin = icerik
            elif isinstance(icerik, list):
                metin = "\n\n".join(b.get("text", "") for b in icerik if isinstance(b, dict) and b.get("type") == "text")
            else:
                continue
            metin = temizle(metin)
            if not metin:
                continue
            zaman = (j.get("timestamp") or "")[:16].replace("T", " ")
            ilk = ilk or zaman
            kim = "Kullanıcı" if j["type"] == "user" else "Asistan"
            satirlar.append(f"## {kim} · {zaman}\n\n{metin}\n")
    return ilk, satirlar


def calistir():
    os.makedirs(HEDEF, exist_ok=True)
    yazilan = 0
    for desen in KAYNAKLAR:
        for yol in glob.glob(desen):
            kimlik = os.path.basename(yol)[:8]
            eski = glob.glob(os.path.join(HEDEF, f"*-{kimlik}.md"))
            if eski and os.path.getmtime(eski[0]) >= os.path.getmtime(yol):
                continue
            ilk, satirlar = dok(yol)
            if not satirlar:
                continue
            for e in eski:
                os.remove(e)
            hedef = os.path.join(HEDEF, f"{ilk[:10]}-{kimlik}.md")
            with open(hedef, "w", encoding="utf-8", newline="\n") as f:
                f.write(f"# Sohbet {ilk[:10]} ({kimlik})\n\nArşiv kaydı. Okunmaz, aranır.\n\n" + "\n".join(satirlar))
            yazilan += 1
    durum_yaz(son_dokum=simdi().isoformat(timespec="seconds"))
    toplam = len(glob.glob(os.path.join(HEDEF, "*.md")))
    if not any(glob.glob(d) for d in KAYNAKLAR):
        print("DOKUM: bu klasorun konusma kaydi bulunamadi (taninan kaynak: Claude Code). Baska uygulama kullaniyorsan kayit yerini KAYNAKLAR listesine ekle.")
    print(f"DOKUM: {yazilan} sohbet guncellendi; arsivde {toplam} sohbet")


if __name__ == "__main__":
    utf8()
    calistir()
    sys.exit(0)
