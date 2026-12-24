#!/usr/bin/env python3
"""Küçük kendi kendini sınama: python3 panel/test_panel.py (ağ ve anahtar kullanmaz)."""
from build_panel import artis, birlestir, topla

assert birlestir({"goruntuleme": 5, "begeni": None}, {"goruntuleme": 9, "begeni": 2}) == {"goruntuleme": 5, "begeni": 2, "elle": True, "elle_olcum": None}
assert birlestir({"goruntuleme": 0}, {"goruntuleme": 9}) == {"goruntuleme": 0}  # API'den gelen sıfır da sayıdır
assert birlestir(None, None) is None

a = {"platformlar": {"youtube": True, "meta": True, "x": False}, "hesaplar": [{"id": "h", "ad": "H", "yerler": ["youtube", "instagram", "x"]}]}
t = "2026-01-01T10:00:00Z"
icerik = [{"id": "1", "hesap": "h", "baslik": "Aynı saatteki", "yerler": {"instagram": {"durum": "planlı", "tarih": t}}},
          {"id": "2", "hesap": "h", "baslik": "Başlığı tutan", "yerler": {"instagram": {"durum": "planlı", "tarih": t}, "youtube": {"durum": "yayında", "kimlik": "v"}}},
          {"id": "3", "hesap": "h", "baslik": "Hazır bekleyen", "yerler": {"youtube": {"durum": "hazır"}}}]
meta = {"hesaplar": {}, "gonderiler": [{"hesap": "h", "tarih": "2026-01-01T10:05:00+0000", "baslik": "başlığı  tutan", "begeni": 7},
                                      {"hesap": "h", "tarih": "2026-01-01T10:05:00+0000", "baslik": "başka", "begeni": 1}]}
hesaplar, s = topla(a, icerik, {"hesaplar": {"h": {"takipci": 12}}, "icerikler": {"v": {"begeni": 3}}}, meta, {})
assert hesaplar[0]["yerler"] == ["youtube", "instagram"]  # kapalı platform görünmez
assert [x["yerler"].get("instagram", {}).get("sayi") for x in s] == [{"begeni": 1}, {"begeni": 7}, None]  # başlık saatten önce gelir
assert s[0]["yerler"]["instagram"]["durum"] == "yayında" and [x["eksik"] for x in s] == [["youtube"], [], []]

gecmis = {"2026-01-01": {"h": {"youtube": 10}}, "2026-01-03": {"h": {"youtube": 99}}}
artis(hesaplar, gecmis, "2026-01-03")
assert hesaplar[0]["sayilar"]["youtube"]["fark"] == 2 and gecmis["2026-01-03"]["h"] == {"youtube": 12}
print("tamam")
