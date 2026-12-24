#!/usr/bin/env python3
"""ayar.json + veri/ -> panel.html (tek dosya, internetsiz açılır). ayar.json yoksa ornek-veri/ kullanılır.
Sayı önceliği: API sayımı, yoksa elle.json."""
import datetime, json, os
import ortak

YERLER = {"youtube": "youtube", "instagram": "meta", "facebook": "meta", "x": "x"}  # yer -> ayardaki aç/kapa adı


def an(t):
    try:
        d = datetime.datetime.fromisoformat((t or "").replace("Z", "+00:00").replace("+0000", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return None


def birlestir(api, elle):
    """API sayısı varsa o, yoksa elle girilen; ikisi de yoksa None. 'elle': en az bir sayı elle girilmiş."""
    api, elle = api or {}, elle or {}
    out = {a: v for a, v in api.items() if v is not None}
    ek = {a: v for a, v in elle.items() if a != "olcum" and v is not None and a not in out}
    if ek:
        out.update(ek, elle=True, elle_olcum=elle.get("olcum"))
    return out or None


def ig_esle(icerik, gonderiler):
    """Instagram gönderisini kayda bağlar: önce bağlantı, sonra başlık, sonra saat (±20 dk). Her gönderi bir kez kullanılır."""
    bos, sonuc = list(gonderiler), {}
    sade = lambda s: " ".join((s or "").casefold().split())

    def yakin(i, g):
        a, b = an(i["yerler"]["instagram"].get("tarih")), an(g.get("tarih"))
        return bool(a and b) and abs((a - b).total_seconds()) <= 1200
    kurallar = (lambda i, g: bool(g.get("link")) and i["yerler"]["instagram"].get("link") == g["link"],
                lambda i, g: len(sade(i["baslik"])) >= 8 and sade(i["baslik"]) == sade(g.get("baslik")),
                yakin)
    for kural in kurallar:
        for i in icerik:
            if i["id"] in sonuc or "instagram" not in i["yerler"]:
                continue
            g = next((g for g in bos if g["hesap"] == i["hesap"] and kural(i, g)), None)
            if g:
                bos.remove(g)
                sonuc[i["id"]] = g
    return sonuc


def artis(hesaplar, gecmis, bugun):
    """Hesap sayılarını bugünün kaydına yazar, önceki son güne göre farkı ekler."""
    onceki = max((g for g in gecmis if g < bugun), default=None)
    gecmis[bugun] = {h["id"]: {y: s["takipci"] for y, s in h["sayilar"].items() if s and s.get("takipci") is not None} for h in hesaplar}
    for h in hesaplar if onceki else []:
        for y, t in gecmis[bugun][h["id"]].items():
            e = gecmis[onceki].get(h["id"], {}).get(y)
            if e is not None:
                h["sayilar"][y].update(fark=t - e, fark_gun=onceki)


def topla(a, icerik, yt, meta, elle):
    acik = [y for y, p in YERLER.items() if a.get("platformlar", {}).get(p)]
    hesaplar = []
    for h in a["hesaplar"]:
        yerler = [y for y in acik if y in h["yerler"]]
        m = meta.get("hesaplar", {}).get(h["id"], {})
        api = {"youtube": yt.get("hesaplar", {}).get(h["id"]), "instagram": m.get("instagram"), "facebook": m.get("facebook")}
        el = elle.get("hesaplar", {}).get(h["id"], {})
        hesaplar.append({"id": h["id"], "ad": h["ad"], "yerler": yerler, "sayilar": {y: birlestir(api.get(y), el.get(y)) for y in yerler}})
    yer = {h["id"]: h["yerler"] for h in hesaplar}
    eslesen = ig_esle(icerik, meta.get("gonderiler", []))
    satirlar = []
    for i in icerik:
        if i["hesap"] not in yer:
            print("uyarı: %s, ayarda olmayan hesap: %s" % (i["id"], i["hesap"]))
            continue
        el, hucre = elle.get("icerikler", {}).get(i["id"], {}), {}
        for y in yer[i["hesap"]]:
            k = i["yerler"].get(y)
            if not k:
                continue
            g = eslesen.get(i["id"]) if y == "instagram" else None
            api = yt.get("icerikler", {}).get(k.get("kimlik")) if y == "youtube" else g and {x: v for x, v in g.items() if x not in ("hesap", "tarih", "link", "baslik")}
            hucre[y] = {"durum": "yayında" if g else k.get("durum", "hazır"), "tarih": k.get("tarih"), "link": k.get("link") or (g or {}).get("link"), "sayi": birlestir(api, el.get(y))}
        dagitildi = any(c["durum"] != "hazır" for c in hucre.values())
        satirlar.append({"id": i["id"], "hesap": i["hesap"], "baslik": i["baslik"], "tur": i.get("tur", ""), "yerler": hucre,
                         "eksik": [y for y in yer[i["hesap"]] if y not in hucre or hucre[y]["durum"] == "hazır"] if dagitildi else []})
    return hesaplar, satirlar


def main():
    a = ortak.ayar()
    bos = {"hesaplar": {}}
    yt, meta, elle = (ortak.veri(f, bos) for f in ("youtube-canli.json", "meta-canli.json", "elle.json"))
    hesaplar, satirlar = topla(a, ortak.veri("icerik.json", []), yt, meta, elle)
    gecmis = ortak.veri("sayim-gecmisi.json", {})
    artis(hesaplar, gecmis, datetime.date.today().isoformat())
    if not ortak.ORNEK:
        ortak.yaz("sayim-gecmisi.json", gecmis)
    veri = {"ornek": ortak.ORNEK, "dilim": a.get("saat_dilimi", "UTC"), "olcum": {"YouTube": yt.get("olcum"), "Meta": meta.get("olcum")}, "hesaplar": hesaplar, "satirlar": satirlar}
    with open(os.path.join(ortak.HERE, "panel_src.html"), encoding="utf-8") as f:
        src = f.read()
    assert src.count("/*VERI*/") == 1
    with open(os.path.join(ortak.HERE, "panel.html"), "w", encoding="utf-8") as f:
        f.write(src.replace("/*VERI*/", "const VERI=" + json.dumps(veri, ensure_ascii=False).replace("<", "\\u003c") + ";"))
    print("tamam: panel.html |", "örnek veri" if ortak.ORNEK else "gerçek veri", "| hesap", len(hesaplar), "| içerik", len(satirlar))


if __name__ == "__main__":
    main()
