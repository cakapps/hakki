#!/usr/bin/env python3
"""Paneli yerelde açar: http://127.0.0.1:<port>/ (yalnız bu bilgisayar). "Şimdi yenile" düğmesi sayım betiklerini çalıştırıp paneli yeniden üretir.
Çalıştır: python3 panel/sunucu.py   (tarayıcı açılmasın: --acma)"""
import json, os, subprocess, sys, threading, time, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import ortak

PORT = int(ortak.ayar().get("port", 8770))
HOSTS = {"127.0.0.1:%d" % PORT, "localhost:%d" % PORT}
BEKLE = 60  # saniye: art arda basılan yenile düğmesi kotayı harcamasın
LOCK, SON = threading.Lock(), {"t": 0, "mesaj": []}


def calistir(betik):
    """(başarılı mı, gösterilecek satırlar). Betikler anahtarı çıktıya yazmaz."""
    try:
        r = subprocess.run([sys.executable, os.path.join(ortak.HERE, betik)], capture_output=True, text=True, timeout=300, env={**os.environ, "PYTHONIOENCODING": "utf-8"}, encoding="utf-8")
    except subprocess.TimeoutExpired:
        return False, [betik + ": zaman aşımı"]
    if r.returncode:
        sys.stderr.write(r.stderr)
        return False, [l for l in r.stdout.splitlines() if l.startswith("HATA")] + (r.stderr.strip().splitlines()[-1:] or [betik + ": hata"])
    return True, [l for l in r.stdout.splitlines() if l.startswith("HATA")]


def yenile():
    with LOCK:
        if time.time() - SON["t"] > BEKLE:
            mesaj = []
            for b in ("youtube_canli.py", "meta_canli.py", "build_panel.py"):
                mesaj += [m for m in calistir(b)[1] if m not in mesaj]
            SON.update(t=time.time(), mesaj=mesaj)
        return SON["mesaj"]


class H(BaseHTTPRequestHandler):
    def gonder(self, kod, govde, tur="text/plain"):
        self.send_response(kod)
        for a, d in (("Content-Type", tur + "; charset=utf-8"), ("Content-Length", str(len(govde))), ("Cache-Control", "no-store"), ("X-Content-Type-Options", "nosniff"), ("Referrer-Policy", "no-referrer"),
                     ("Content-Security-Policy", "default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")):
            self.send_header(a, d)
        self.end_headers()
        self.wfile.write(govde)

    def yasak(self):
        return self.headers.get("Host", "") not in HOSTS

    def do_GET(self):
        if self.yasak():
            return self.gonder(403, b"Yasak")
        if self.path != "/":
            return self.gonder(404, b"Yok")
        with open(os.path.join(ortak.HERE, "panel.html"), "rb") as f:
            self.gonder(200, f.read(), "text/html")

    def do_POST(self):
        # X-Panel başlığı: başka bir site bu bilgisayara gizlice yenileme isteği yollayamasın
        if self.yasak() or self.headers.get("X-Panel") != "1":
            return self.gonder(403, b"Yasak")
        if self.path != "/api/yenile":
            return self.gonder(404, b"Yok")
        self.gonder(200, json.dumps(yenile(), ensure_ascii=False).encode(), "application/json")


if __name__ == "__main__":
    tamam, satir = calistir("build_panel.py")
    if not tamam:
        sys.exit("\n".join(satir))
    adres = "http://127.0.0.1:%d/" % PORT
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", PORT), H)
    except OSError as e:
        sys.exit("%s açılamadı (%s). Panel zaten açık olabilir; değilse ayar.json'da port'u değiştir." % (adres, e.strerror))
    print("Panel:", adres, "(durdurmak için Ctrl+C)", flush=True)
    if "--acma" not in sys.argv:
        webbrowser.open(adres)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
