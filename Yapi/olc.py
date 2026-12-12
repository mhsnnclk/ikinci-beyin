"""Olcum defteri. Erken Uyari'nin Hiz ve Iletisim gostergeleri buradan okur.

  python Yapi/olc.py basla video-22      is basladi
  python Yapi/olc.py bitir video-22      is bitti; dakikasi olcum.csv'ye yazilir
  python Yapi/olc.py onay video-22 3     kullanici isi 3. denemede onayladi (Kalite gostergesi)
  python Yapi/olc.py tekrar "<konu>"     kullanici ayni duzeltmeyi ikinci kez soyledi
  python Yapi/olc.py goster              son olcumler
"""
import datetime
import sys

from ortak import OLCUM, ONAYLAR, TEKRAR, csv_ekle, csv_oku, durum_oku, durum_yaz, simdi, utf8

utf8()
if len(sys.argv) < 2 or sys.argv[1] not in ("basla", "bitir", "onay", "tekrar", "goster"):
    print(__doc__)
    sys.exit(1)
komut, ad = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "")
bugun = simdi().strftime("%Y-%m-%d")
if komut == "goster":
    for s in csv_oku(OLCUM)[-15:]:
        print("  ".join(s))
    sys.exit(0)
if not ad:
    print("ad gerekli")
    sys.exit(1)
if komut == "onay":
    kac = sys.argv[3] if len(sys.argv) > 3 else ""
    if not kac.isdigit() or int(kac) < 1:
        print("kacinci denemede onaylandigini yaz: python Yapi/olc.py onay <is> <sayi>")
        sys.exit(1)
    csv_ekle(ONAYLAR, [bugun, ad, kac])
    print(f"ONAY yazildi: {ad}, {kac}. denemede")
elif komut == "tekrar":
    csv_ekle(TEKRAR, [bugun, ad])
    print(f"TEKRAR yazildi: {ad}  (simdi ilgili kitabi ya da araci duzelt)")
elif komut == "basla":
    suren = durum_oku().get("suren", {})
    suren[ad] = simdi().isoformat(timespec="seconds")
    durum_yaz(suren=suren)
    print(f"OLCUM basladi: {ad}")
else:
    suren = durum_oku().get("suren", {})
    if ad not in suren:
        print(f"OLCUM: '{ad}' baslatilmamis; yazilmadi")
        sys.exit(1)
    dk = (simdi() - datetime.datetime.fromisoformat(suren.pop(ad))).total_seconds() / 60
    durum_yaz(suren=suren)
    csv_ekle(OLCUM, [bugun, ad, f"{dk:.1f}"])
    print(f"OLCUM: {ad} {dk:.0f} dk")
