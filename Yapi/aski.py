"""Aski defteri: fark edilen ama o an cozulmeyen her sey. Kulak arkasi edilmesin diye.

Analoji: ucagin teknik kayit defteri. Fark edilen yazilir; her kayit bir KARARLA kapanir.
  python Yapi/aski.py ekle "<konu>"                 fark ettigin an (is bolunmez). Kullanici "askiya yaz" derse de.
  python Yapi/aski.py liste                         acik kayitlar
  python Yapi/aski.py kapat <no> cozuldu ["not"]    cozuldu
  python Yapi/aski.py kapat <no> birakildi "neden"  konusuldu, bilerek birakildi (neden zorunlu)
  python Yapi/aski.py tarih <no> <YYYY-AA-GG>       konusuldu, tarihe baglandi (o gune kadar sari yanmaz)
Tavan: karar bekleyen 7 kayit (tarihe baglananlar sayilmaz). Dolunca yenisi yazilmaz; once biri karara baglanir (kullaniciyla).
Devam etmek isi yanlis ya da bosa cikaracaksa deftere yazip gecme: isi durdur, kullaniciya tek soru sor.
"""
import csv
import datetime
import sys

from ortak import ASKI, ASKI_KAPANAN, csv_ekle, csv_oku, simdi, utf8

TAVAN = 7
BEKLEME_GUN = 7


def aciklar():
    """[{no, tarih, konu, hedef, gun}] ; hedef: baglandigi tarih ya da ''."""
    bugun = simdi().date()
    kayitlar = []
    for s in csv_oku(ASKI):
        if len(s) < 3 or not s[0].isdigit():
            continue
        try:
            gun = (bugun - datetime.date.fromisoformat(s[1])).days
        except ValueError:
            gun = 0
        kayitlar.append({"no": int(s[0]), "tarih": s[1], "konu": s[2], "hedef": s[3] if len(s) > 3 else "", "gun": gun})
    return kayitlar


def yaz(kayitlar):
    with open(ASKI, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        for k in kayitlar:
            w.writerow([k["no"], k["tarih"], k["konu"], k["hedef"]])


def bekleyen_uyarilar():
    """Erken Uyari icin: suresi gecen kayitlar ve dolu defter."""
    bugun, uyari = simdi().strftime("%Y-%m-%d"), []
    k = aciklar()
    gecen = [x for x in k if (x["hedef"] and x["hedef"] < bugun) or (not x["hedef"] and x["gun"] > BEKLEME_GUN)]
    if gecen:
        uyari.append(f"{len(gecen)} kayit karar bekliyor (en eskisi {max(x['gun'] for x in gecen)} gun): " + "; ".join(x["konu"][:50] for x in gecen[:3]))
    kararsiz = [x for x in k if not x["hedef"]]
    if len(kararsiz) >= TAVAN:
        uyari.append(f"aski defteri dolu ({len(kararsiz)}/{TAVAN}): yenisi yazilamaz, biri karara baglanmali")
    return uyari


def bul(kayitlar, no):
    for k in kayitlar:
        if str(k["no"]) == no:
            return k
    print(f"ASKI: {no} numarali acik kayit yok")
    sys.exit(1)


if __name__ == "__main__":
    utf8()
    arg = sys.argv[1:]
    k = aciklar()
    bugun = simdi().strftime("%Y-%m-%d")
    if not arg or arg[0] == "liste":
        for x in k:
            print(f"{x['no']}. {x['konu']} · {x['gun']} gun" + (f" · {x['hedef']} tarihine bagli" if x["hedef"] else ""))
        print(f"ASKI: {len(k)} acik kayit; karar bekleyen {len([x for x in k if not x['hedef']])} (tavan {TAVAN})")
    elif arg[0] == "ekle" and len(arg) > 1 and arg[1].strip():
        if len([x for x in k if not x["hedef"]]) >= TAVAN:
            print(f"ASKI: DOLU ({TAVAN}). Yazilmadi. Once kullaniciyla bir kaydi karara bagla, sonra yeniden yaz.")
            sys.exit(1)
        no = max([x["no"] for x in k] + [int(s[0]) for s in csv_oku(ASKI_KAPANAN) if s and s[0].isdigit()] + [0]) + 1
        csv_ekle(ASKI, [no, bugun, " ".join(arg[1:]).strip(), ""])
        print(f"ASKI yazildi: {no}. {' '.join(arg[1:]).strip()}")
    elif arg[0] == "kapat" and len(arg) > 2 and arg[2] in ("cozuldu", "birakildi"):
        x = bul(k, arg[1])
        neden = " ".join(arg[3:]).strip()
        if arg[2] == "birakildi" and not neden:
            print("ASKI: 'birakildi' icin neden zorunlu (kullanicinin karari, tek cumle)")
            sys.exit(1)
        csv_ekle(ASKI_KAPANAN, [x["no"], x["tarih"], x["konu"], bugun, arg[2], neden])
        yaz([y for y in k if y is not x])
        print(f"ASKI kapandi: {x['no']}. {x['konu']} ({arg[2]})")
    elif arg[0] == "tarih" and len(arg) > 2:
        x = bul(k, arg[1])
        try:
            datetime.date.fromisoformat(arg[2])
        except ValueError:
            print("ASKI: tarih YYYY-AA-GG biciminde olmali")
            sys.exit(1)
        x["hedef"] = arg[2]
        yaz(k)
        print(f"ASKI: {x['no']}. kayit {arg[2]} tarihine baglandi")
    else:
        print(__doc__)
        sys.exit(1)
