"""Pano: aski defteri ve yapilacak isler. Asistan ciktiyi AYNEN mesajinin sonuna ekler; kendisi yazmaz, suslemez.

  python Yapi/pano.py --kisa    tek satir: her mesajin sonuna
  python Yapi/pano.py           tam pano: is bitiminde ("sira sende" mesajlari), acilista, kapanista, kullanici "pano" deyince
Yapilacak isler ikinci bir listede tutulmaz: Notlar/Durum.md'nin "Siradaki" ve "Kullaniciyi bekleyen" maddelerinden okunur.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aski
from ortak import NOTLAR, durum_oku, durum_yaz, oku, utf8


def yapilacaklar():
    isler, icinde = [], False
    for satir in oku(os.path.join(NOTLAR, "Durum.md")).splitlines():
        if satir.startswith("## "):
            icinde = satir[3:].strip().lower().startswith(("sıradaki", "siradaki", "kullanıcıyı bekleyen", "kullaniciyi bekleyen"))
            continue
        if icinde and satir.lstrip().startswith("- "):
            m = satir.lstrip()[2:].strip()
            m = re.sub(r"\[\[([^\]|]+\|)?([^\]]+)\]\]", r"\2", m).replace("**", "").replace("`", "")
            if m.lower().rstrip(".") in ("yok", "henüz belirlenmedi"):
                continue
            kisa = re.split(r"(?<=[^0-9])[.;](\s|$)", m, maxsplit=1)[0]
            if len(kisa) > 75:
                kisa = kisa[:75].rsplit(" ", 1)[0].rstrip(" ,:(") + "..."
            isler.append(kisa)
    return isler


def kisa_satir(aciklar, isler, yeni):
    return f"> Askıda {len(aciklar)}" + (f" ({len(yeni)} yeni)" if yeni else "") + f" · Yapılacak {len(isler)}"


if __name__ == "__main__":
    utf8()
    aciklar, isler = aski.aciklar(), yapilacaklar()
    gorulen = set(durum_oku().get("pano_gorulen", []))
    yeni = [x["no"] for x in aciklar if x["no"] not in gorulen]
    if "--kisa" in sys.argv:
        print(kisa_satir(aciklar, isler, yeni))
        sys.exit(0)
    print(f"> **Askıda ({len(aciklar)})**")
    for i, x in enumerate(aciklar, 1):
        ek = f" · {x['hedef']} tarihine bağlı" if x["hedef"] else f" · {x['gun']} gün"
        print(f"> {i}. {x['konu']}{ek}" + (" · yeni" if x["no"] in yeni else "") + f" (no {x['no']})")
    if not aciklar:
        print("> Yok.")
    print(">")
    print(f"> **Yapılacak ({len(isler)})**")
    for i, m in enumerate(isler, 1):
        print(f"> {i}. {m}")
    if not isler:
        print("> Yok.")
    durum_yaz(pano_gorulen=[x["no"] for x in aciklar])
    sys.exit(0)
