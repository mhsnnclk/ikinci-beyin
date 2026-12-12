"""Acilis ("selam"): saglik satiri + Durum. Her model ve uygulamada ayni komut: python Yapi/acilis.py"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import erken_uyari
from ortak import NOTLAR, durum_yaz, oku, simdi, utf8

utf8()
if os.path.isfile(os.path.join(os.path.dirname(NOTLAR), "KURULUM.md")):
    print("KURULUM.md duruyor: yapi henuz kurulmamis. Once KURULUM.md'yi oku ve adimlarini uygula.")
    sys.exit(0)
durum_yaz(son_acilis=simdi().isoformat(timespec="seconds"))
kod = erken_uyari.yazdir()
print("\n--- DURUM ---")
print(oku(os.path.join(NOTLAR, "Durum.md")).strip() or "Durum.md yok ya da bos (KIRMIZI say)")
print("\n--- PANO (kullaniciya aynen goster) ---")
sys.stdout.flush()
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pano.py")])
print("\n--- SANA KALAN ---")
if kod:
    print("KIRMIZI var: once onu duzelt, kullaniciya tek satirla soyle, sonra ise gec.")
print("Oncelik listede: siradaki adimi panodan oner (askida ve yapilacak); yeni is listeyi kapatmanin onune gecmez.")
print("Kullaniciya 3-4 satir: saglik, nerede kaldik, siradaki adim. Kitap ancak is gelince acilir (AGENTS.md, Harita).")
sys.exit(0)
