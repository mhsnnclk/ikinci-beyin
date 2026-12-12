"""Kapanis ("gorusuruz"). Hedef: 5 dakika. Mekanik isleri kendisi yapar, asistana kalani yazar.

  python Yapi/kapanis.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erken_uyari
import sohbet_dok
from ortak import durum_oku, durum_yaz, simdi, utf8

utf8()
if not durum_oku().get("kapanis_baslangic"):
    durum_yaz(kapanis_baslangic=simdi().isoformat(timespec="seconds"))

print("--- 1. SOHBET DOKUMU ---")
try:
    sohbet_dok.calistir()
except Exception as hata:
    print(f"DOKUM: ALINAMADI ({hata!r}); kullaniciya soyle")

print("\n--- 2. SAGLIK ---")
erken_uyari.yazdir()

bugun = simdi().strftime("%Y-%m-%d")
print(f"""
--- SANA KALAN (sirayla) ---
1. Notlar/Durum.md: biten isi sil, siradakini yaz (en cok {erken_uyari.DURUM_SATIR} satir).
2. Notlar/Kayitlar/Gunluk/{bugun}.md: en cok {erken_uyari.GUNLUK_SATIR} satir; yalnizca biten is ve acik kalan. Hikaye yazma (arsivde).
3. KIRMIZI varsa simdi duzelt.
4. python Yapi/yedek.py "<kisa mesaj>" --kapanis     (GITMEDI yazarsa kullaniciya acikca soyle)
5. Kullaniciya en cok 5 satir: ne bitti, saglik, yedek gitti mi, onu bekleyen ne. Sonra vedalas.""")
sys.exit(0)
