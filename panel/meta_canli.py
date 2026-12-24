#!/usr/bin/env python3
"""Meta Graph API ile Instagram ve Facebook sayfa sayılarını çeker, veri/meta-canli.json yazar. Yalnız okur.
Erişim anahtarı: anahtar deposunda 'panel-meta-key' ya da ortamda PANEL_META_KEY.
shortcut: Facebook'ta yalnız sayfa sayıları, gönderi sayıları elle.json'dan; hesap başına son 50 Instagram gönderisi."""
import sys
from urllib.parse import quote
import ortak

V = "v21.0"  # Meta sürümleri zamanla kapanır; hata verirse güncel sürümü yaz


def main():
    a = ortak.sayim_ayari("meta")
    k = ortak.anahtar("panel-meta-key", "PANEL_META_KEY")

    def api(yol, sorgu):
        return ortak.cagir("https://graph.facebook.com/%s/%s?%s&access_token=%s" % (V, quote(yol), sorgu, k), k)

    eski = ortak.veri("meta-canli.json", {"hesaplar": {}, "gonderiler": []})
    out = {"olcum": ortak.simdi(), "hesaplar": {}, "gonderiler": []}
    hedef = [h for h in a["hesaplar"] if h.get("facebook_sayfa")]
    hatali = 0
    for h in hedef:
        d = api(str(h["facebook_sayfa"]), "fields=fan_count,followers_count,instagram_business_account{id,followers_count,media_count}")
        ig = d.get("instagram_business_account") or {}
        m = api(ig["id"] + "/media", "fields=id,caption,permalink,timestamp,like_count,comments_count&limit=50") if ig.get("id") else {}
        hata = d.get("error") or m.get("error")
        if hata:  # bu hesabın önceki sayıları kalsın
            hatali += 1
            print("HATA %s: %s" % (h["id"], hata["message"]))
            if h["id"] in eski["hesaplar"]:
                out["hesaplar"][h["id"]] = eski["hesaplar"][h["id"]]
            out["gonderiler"] += [g for g in eski["gonderiler"] if g["hesap"] == h["id"]]
            continue
        takipci = d.get("followers_count")
        kayit = out["hesaplar"][h["id"]] = {"facebook": {"takipci": d.get("fan_count") if takipci is None else takipci}}
        if not ig.get("id"):
            print("%s: sayfaya bağlı Instagram hesabı görünmüyor" % h["id"])
            continue
        kayit["instagram"] = {"takipci": ig.get("followers_count"), "gonderi": ig.get("media_count")}
        for g in m.get("data", []):
            ins = {x["name"]: x["values"][0]["value"] for x in api(g["id"] + "/insights", "metric=views,reach,shares,saved").get("data", []) if x.get("values")}
            out["gonderiler"].append({"hesap": h["id"], "tarih": g.get("timestamp"), "link": g.get("permalink"), "baslik": (g.get("caption") or "").split("\n")[0][:90],
                                      "goruntuleme": ins.get("views"), "erisim": ins.get("reach"), "begeni": g.get("like_count"), "yorum": g.get("comments_count"),
                                      "paylasim": ins.get("shares"), "kaydetme": ins.get("saved")})
    if hedef and hatali == len(hedef):
        sys.exit("Meta: hiçbir hesap okunamadı, eski sayılar duruyor.")
    ortak.yaz("meta-canli.json", out)
    print("yazıldı: meta-canli.json | hesap", len(out["hesaplar"]), "| gönderi", len(out["gonderiler"]))


if __name__ == "__main__":
    main()
