#!/usr/bin/env python3
"""YouTube Data API v3 ile kanal ve video sayılarını çeker, veri/youtube-canli.json yazar. Yalnız okur.
Anahtar: anahtar deposunda 'panel-youtube-key' ya da ortamda PANEL_YOUTUBE_KEY.
shortcut: izleme saati ve Shorts 90 gün Data API'de yok; gerekirse Analytics API + OAuth eklenir."""
import sys
from urllib.parse import urlencode
import ortak


def main():
    a = ortak.sayim_ayari("youtube")
    k = ortak.anahtar("panel-youtube-key", "PANEL_YOUTUBE_KEY")

    def api(yol, **p):
        d = ortak.cagir("https://www.googleapis.com/youtube/v3/%s?%s" % (yol, urlencode({**p, "part": "statistics", "key": k})), k)
        if "error" in d:
            sys.exit("YouTube API hatası: " + d["error"]["message"])
        return d.get("items") or []

    def sayi(s, alan):
        return int(s[alan]) if str(s.get(alan, "")).isdigit() else None

    out = {"olcum": ortak.simdi(), "hesaplar": {}, "icerikler": {}}
    for h in a["hesaplar"]:
        kanal = h.get("youtube")
        if not kanal:
            continue
        it = api("channels", **{"forHandle" if kanal.startswith("@") else "id": kanal})
        if not it:
            print("HATA %s: kanal bulunamadı" % h["id"])
            continue
        s = it[0]["statistics"]
        out["hesaplar"][h["id"]] = {"takipci": sayi(s, "subscriberCount"), "gonderi": sayi(s, "videoCount"), "goruntuleme": sayi(s, "viewCount")}
    ids = [x["yerler"]["youtube"]["kimlik"] for x in ortak.veri("icerik.json", []) if x.get("yerler", {}).get("youtube", {}).get("kimlik")]
    for i in range(0, len(ids), 50):
        for v in api("videos", id=",".join(ids[i:i + 50])):
            s = v["statistics"]
            out["icerikler"][v["id"]] = {"goruntuleme": sayi(s, "viewCount"), "begeni": sayi(s, "likeCount"), "yorum": sayi(s, "commentCount")}
    ortak.yaz("youtube-canli.json", out)
    print("yazıldı: youtube-canli.json | kanal", len(out["hesaplar"]), "| video", len(out["icerikler"]), "/", len(ids))


if __name__ == "__main__":
    main()
