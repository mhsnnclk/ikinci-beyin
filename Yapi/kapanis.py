"""Kapanis ("gorusuruz"). Hedef: 5 dakika. Mekanik isleri kendisi yapar, asistana kalani yazar.

  python Yapi/kapanis.py            gunluk kapanis
  python Yapi/kapanis.py --derin    haftada bir: Yapi/derin.py de calisir
"""
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erken_uyari
import sohbet_dok
from ortak import YAPI, durum_oku, durum_yaz, simdi, utf8

utf8()
if not durum_oku().get("kapanis_baslangic"):
    durum_yaz(kapanis_baslangic=simdi().isoformat(timespec="seconds"))

print("--- 1. SOHBET DOKUMU ---")
try:
    sohbet_dok.calistir()
except Exception as hata:
    print(f"DOKUM: ALINAMADI ({hata!r}); kullaniciya soyle")

print("\n--- 2. GECICI DOSYA TEMIZLIGI ---")
gecici, silinen = os.path.join(YAPI, "gecici"), 0
if os.path.isdir(gecici):  # yalnizca bu klasorun ici; klasor kalir
    for ad in os.listdir(gecici):
        p = os.path.join(gecici, ad)
        try:
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
            silinen += 1
        except OSError:
            pass
print(f"TEMIZLIK: Yapi/gecici icinden {silinen} oge silindi")

if "--derin" in sys.argv:
    print("\n--- DERIN DENETIM ---")
    try:
        s = subprocess.run([sys.executable, os.path.join(YAPI, "derin.py")], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=900)
        print((s.stdout or "").strip() or "(cikti yok)")
        durum_yaz(son_derin=simdi().isoformat(timespec="seconds"))
    except Exception as hata:
        print(f"DERIN DENETIM: CALISMADI ({hata!r})")

print("\n--- 3. SAGLIK ---")
erken_uyari.yazdir()

bugun = simdi().strftime("%Y-%m-%d")
print("\n--- PANO (kapanis mesajina aynen ekle) ---")
sys.stdout.flush()
subprocess.run([sys.executable, os.path.join(YAPI, "pano.py")])
print(f"""
--- SANA KALAN (sirayla) ---
0. Bugun fark edip soylemedigin ne var? Her biri icin: python Yapi/aski.py ekle "<konu>". Yoksa "yok" de; bu adim atlanmaz.
1. Notlar/Durum.md: biten isi sil, siradakini yaz (en cok {erken_uyari.DURUM_SATIR} satir).
2. Notlar/Kayitlar/Gunluk/{bugun}.md: en cok {erken_uyari.GUNLUK_SATIR} satir; yalnizca biten is ve acik kalan. Hikaye yazma (arsivde).
3. KIRMIZI varsa simdi duzelt. Derin denetimde DUZELT varsa duzelt, SOR varsa kullaniciya tek listeyle sor.
   Yedekte olmayan bir dosyayi sildiysen ne ve kac MB oldugunu soyle.
4. python Yapi/yedek.py "<kisa mesaj>" --kapanis     (GITMEDI ya da GONDERILMEDI yazarsa kullaniciya acikca soyle)
5. Kullaniciya en cok 5 satir: ne bitti, saglik, yedek gitti mi, onu bekleyen ne. Sonra vedalas.""")
sys.exit(0)
