"""Telegram bildirimi (istege bagli eklenti). Yalnizca yazi gonderir; kendi botunla, kendi sohbetine.

  python Yapi/bildir.py --kur          bir kez, KULLANICI kendi terminalinde calistirir (anahtari o yapistirir)
  python Yapi/bildir.py "<yazi>"       yazi gonderir (ornek: "Is bitti: haftalik rapor")
  python Yapi/bildir.py --bosta        "<asistan> bosta" yazisi; arka planda is suruyorsa gondermez (oturum kancasi icin)
  python Yapi/bildir.py --durum        kurulu mu, soyler (anahtari gostermez)
  python Yapi/bildir.py --yardimci basla|bitir|temizle|say    calisan yardimcilarin isaretleri (oturum kancalari icin)

Anahtar .gizli/telegram.json icinde durur; .gizli/ yedege girmez (.gitignore). Asistan anahtari sormaz, yazmaz, okumaz.
Kurulu degilse ya da gonderemezse "GONDERILEMEDI" yazar ve cikis kodu 0'dir: bildirim calismayi asla durdurmaz.
"""
import getpass
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

from ortak import KOK, YAPI, oku, utf8

GIZLI = os.path.join(KOK, ".gizli")
AYAR = os.path.join(GIZLI, "telegram.json")
CALISAN = os.path.join(YAPI, "gecici", "calisan")  # her calisan yardimci icin bir isaret dosyasi
ISARET_OMRU = 3 * 3600  # bundan eski isaret kalinti sayilir, engellemez


def ayar_oku():
    try:
        d = json.loads(oku(AYAR) or "{}")
    except ValueError:
        d = {}
    anahtar = d.get("anahtar") or os.environ.get("TELEGRAM_BOT_TOKEN")
    sohbet = d.get("sohbet") or os.environ.get("TELEGRAM_CHAT_ID")
    return anahtar, sohbet


def cagir(anahtar, yontem, veri=None):
    istek = urllib.request.Request(f"https://api.telegram.org/bot{anahtar}/{yontem}",
                                   data=json.dumps(veri).encode("utf-8") if veri is not None else None,
                                   headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(istek, timeout=15) as cevap:
        return json.loads(cevap.read().decode("utf-8"))


def gonder(metin):
    anahtar, sohbet = ayar_oku()
    if not anahtar or not sohbet:
        print("BILDIRIM: kurulu degil, yazi GONDERILEMEDI (kullanici: python Yapi/bildir.py --kur)")
        return False
    try:
        cagir(anahtar, "sendMessage", {"chat_id": sohbet, "text": metin[:3500]})
        print("BILDIRIM: yazi gonderildi")
        return True
    except Exception as hata:  # ag yok, anahtar gecersiz vb.; anahtar ciktiya yazilmaz
        print(f"BILDIRIM: yazi GONDERILEMEDI ({type(hata).__name__})")
        return False


def asistan_adi():
    m = re.search(r"^Sen ([^,:<]+?)(?:'|’|,|:)", oku(os.path.join(KOK, "AGENTS.md")), re.M)
    return m.group(1).strip() if m else "Asistan"


def stdin_json():
    try:
        if not sys.stdin.isatty():
            girdi = sys.stdin.read()
            return json.loads(girdi) if girdi.strip() else {}
    except Exception:
        pass
    return {}


def calisan_yardimcilar():
    if not os.path.isdir(CALISAN):
        return []
    sinir = time.time() - ISARET_OMRU
    return [a for a in os.listdir(CALISAN) if a.endswith(".isaret") and os.path.getmtime(os.path.join(CALISAN, a)) > sinir]


def yardimci(olay):
    os.makedirs(CALISAN, exist_ok=True)
    if olay == "say":
        print(f"ISARET: {len(calisan_yardimcilar())} calisan yardimci")
        return
    if olay == "temizle":
        for a in os.listdir(CALISAN):
            if a.endswith(".isaret"):
                os.remove(os.path.join(CALISAN, a))
        print("ISARET: temizlendi")
        return
    kimlik = re.sub(r"[^A-Za-z0-9_-]", "", str(stdin_json().get("agent_id") or ""))
    if not kimlik:
        return
    dosya = os.path.join(CALISAN, kimlik + ".isaret")
    if olay == "basla":
        with open(dosya, "w", encoding="utf-8") as f:
            f.write(str(int(time.time())))
    elif os.path.isfile(dosya):
        os.remove(dosya)


def bosta():
    # Oturum kancasi (ornek: Claude Code "Stop") calisma bilgisini stdin'den JSON olarak verir.
    suren = [i for i in (stdin_json().get("background_tasks") or []) if isinstance(i, dict) and i.get("status") == "running"]
    if suren:
        print(f"BILDIRIM: {len(suren)} arka plan isi suruyor, 'bosta' gonderilmedi")
        return
    if calisan_yardimcilar():
        print(f"BILDIRIM: {len(calisan_yardimcilar())} yardimci calisiyor, 'bosta' gonderilmedi")
        return
    if not all(ayar_oku()):
        return  # kurulu degilse sessiz
    gonder(f"{asistan_adi()} boşta")


def kur():
    if not sys.stdin.isatty():
        print("KURULUM: bu komutu KULLANICI kendi terminalinde calistirir (anahtar ekrana yazilmadan sorulur):\n"
              "  python Yapi/bildir.py --kur")
        return
    print("Once Telegram'da:\n 1. @BotFather'a yaz: /newbot (bir ad ve 'bot' ile biten bir kullanici adi sec).\n"
          " 2. Verdigi anahtari kopyala.\n 3. Kendi botunun sohbetini ac ve ona 'selam' yaz.\n")
    anahtar = getpass.getpass("Bot anahtarini yapistir (ekranda gorunmez): ").strip()
    if not re.fullmatch(r"\d{6,12}:[A-Za-z0-9_-]{30,}", anahtar):
        print("Bu bir bot anahtarina benzemiyor. Hicbir sey kaydedilmedi.")
        return
    try:
        guncel = cagir(anahtar, "getUpdates").get("result", [])
    except Exception as hata:
        print(f"Bota ulasilamadi ({type(hata).__name__}). Anahtari kontrol et. Hicbir sey kaydedilmedi.")
        return
    ozel = [g["message"]["chat"] for g in guncel if g.get("message", {}).get("chat", {}).get("type") == "private"]
    if not ozel:
        print("Sohbet bulunamadi. Telegram'da botuna 'selam' yaz, sonra bu komutu yeniden calistir. Hicbir sey kaydedilmedi.")
        return
    os.makedirs(GIZLI, exist_ok=True)
    with open(AYAR, "w", encoding="utf-8") as f:
        json.dump({"anahtar": anahtar, "sohbet": str(ozel[-1]["id"])}, f)
    try:
        os.chmod(AYAR, 0o600)
    except OSError:
        pass
    print("Kaydedildi: .gizli/telegram.json (yedege girmez).")
    gonder(f"{asistan_adi()}: Telegram bildirimi kuruldu.")


if __name__ == "__main__":
    utf8()
    arg = sys.argv[1:]
    if not arg:
        print(__doc__)
    elif arg[0] == "--kur":
        kur()
    elif arg[0] == "--bosta":
        bosta()
    elif arg[0] == "--yardimci" and len(arg) > 1 and arg[1] in ("basla", "bitir", "temizle", "say"):
        yardimci(arg[1])
    elif arg[0] == "--durum":
        print("BILDIRIM: kurulu" if all(ayar_oku()) else "BILDIRIM: kurulu degil")
    else:
        gonder(" ".join(arg))
    sys.exit(0)
