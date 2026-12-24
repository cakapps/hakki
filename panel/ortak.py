"""Panel betiklerinin ortak parçası: ayar, veri klasörü, anahtar okuma, curl çağrısı."""
import datetime, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AYAR = os.path.join(HERE, "ayar.json")
ORNEK = not os.path.exists(AYAR)  # ayar.json yoksa panel uydurma örnek veriyle açılır
VERI = os.path.join(HERE, "ornek-veri" if ORNEK else "veri")


def oku(yol, yoksa):
    if not os.path.exists(yol):
        return yoksa
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except ValueError as e:
        sys.exit("%s okunamadı, JSON hatalı: %s" % (os.path.basename(yol), e))


def veri(ad, yoksa):
    return oku(os.path.join(VERI, ad), yoksa)


def yaz(ad, icerik):
    os.makedirs(VERI, exist_ok=True)
    yol = os.path.join(VERI, ad)
    with open(yol + ".yeni", "w", encoding="utf-8") as f:
        json.dump(icerik, f, ensure_ascii=False, indent=1)
    os.replace(yol + ".yeni", yol)  # yarım kalan yazma eski sayıları bozmasın


def ayar():
    return oku(os.path.join(HERE, "ayar.ornek.json") if ORNEK else AYAR, {})


def simdi():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sayim_ayari(platform):
    """Sayım yapılamayacaksa nedenini yazıp çıkar; ağ çağrısından önce çalışır."""
    if ORNEK:
        sys.exit("panel/ayar.json yok: örnek veri gösteriliyor, sayım yapılmadı. Kurulum: panel/KURULUM.md")
    a = ayar()
    if not a.get("platformlar", {}).get(platform):
        print("%s ayar.json'da kapalı, sayım yapılmadı." % platform)
        sys.exit(0)
    return a


def anahtar(servis, degisken):
    """Önce ortam değişkeni, sonra işletim sisteminin anahtar deposu. Değer hiçbir yere yazdırılmaz."""
    k = os.environ.get(degisken, "").strip()
    if not k:
        for komut in (["security", "find-generic-password", "-s", servis, "-w"], ["secret-tool", "lookup", "service", servis]):
            if shutil.which(komut[0]):
                k = subprocess.run(komut, capture_output=True, text=True).stdout.strip()
                break
    if not k:
        sys.exit("Anahtar yok: anahtar deposunda '%s' ya da ortamda %s bulunamadı. Sayım yapılmadı. Kurulum: panel/KURULUM.md" % (servis, degisken))
    if not re.fullmatch(r"[\w.|-]+", k):
        sys.exit("'%s' anahtarında beklenmeyen karakter var; yeniden kaydet." % servis)
    return k


def cagir(url, k):
    """curl -K -: adres (ve içindeki anahtar) işlem listesinde görünmez. Hata olursa {"error": {"message": ...}} döner."""
    try:
        r = subprocess.run(["curl", "-K", "-"], input='url = "%s"\ngloboff\nsilent\nshow-error\nmax-time = 30\n' % url, capture_output=True, text=True)
        d = json.loads(r.stdout) if r.stdout.strip() else {"error": {"message": r.stderr.strip() or "boş yanıt"}}
    except FileNotFoundError:
        d = {"error": {"message": "curl bulunamadı"}}
    except ValueError:
        d = {"error": {"message": "yanıt çözülemedi"}}
    if "error" in d:
        d["error"] = {"message": str(d["error"].get("message", "")).replace(k, "***")[:200]}
    return d
