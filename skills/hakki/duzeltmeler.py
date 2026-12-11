#!/usr/bin/env python3
"""Tüm oturumlarda kullanıcının KENDİ yazdıklarını döker (model yok, ağ yok).
Kullanım: duzeltmeler.py            son taramadan beri (ilk kez: 24 saat), imleci ilerletir
          duzeltmeler.py --saat 48  son 48 saat, imlece dokunmaz
          duzeltmeler.py --test
"""
import datetime as dt
import glob
import json
import os
import re
import sys

EV = os.path.expanduser("~")
IMLEC = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".son-tarama")


def kullanici_metni(d):
    """Satır kullanıcının kendi yazdığı mesajsa metni, değilse None."""
    if d.get("type") != "user" or d.get("isSidechain") or d.get("isMeta"):
        return None
    if (d.get("origin") or {}).get("kind") != "human":
        return None
    m = d.get("message", {}).get("content")
    if isinstance(m, list):
        m = " ".join(b.get("text", "") for b in m if isinstance(b, dict) and b.get("type") == "text")
    m = re.sub(r"<(system-reminder|pasted_content)[^>]*>.*?</\1[^>]*>", " [yapıştırma] ", m or "", flags=re.S)
    m = " ".join(m.split())
    if not m or m.startswith(("<", "[Request interrupted")):
        return None
    return m


def basliklar():
    b = {}
    for f in glob.glob(EV + "/Library/Application Support/Claude/claude-code-sessions/**/local_*.json", recursive=True):
        try:
            d = json.load(open(f))
        except (OSError, ValueError):
            continue
        for sid in [d.get("cliSessionId"), *(d.get("priorCliSessionIds") or [])]:
            if sid:
                b[sid] = d.get("title")
    return b


def tara(basla):
    ad, gorulen, cikti = basliklar(), set(), []
    for f in glob.glob(EV + "/.claude/projects/*/*.jsonl"):
        if os.path.getmtime(f) < basla.timestamp():
            continue
        for satir in open(f, errors="ignore"):
            try:
                d = json.loads(satir)
                t = dt.datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
            except (ValueError, KeyError, AttributeError):
                continue
            m = kullanici_metni(d) if t >= basla else None
            if not m or (d.get("sessionId"), m) in gorulen:
                continue
            gorulen.add((d.get("sessionId"), m))
            oturum = ad.get(d.get("sessionId")) or os.path.basename(d.get("cwd") or "?")
            cikti.append((t, oturum, m[:240]))
    return sorted(cikti)


def test():
    insan = {"type": "user", "origin": {"kind": "human"}, "message": {"content": "bu düğme mavi olmasın"}}
    assert kullanici_metni(insan) == "bu düğme mavi olmasın"
    assert kullanici_metni({**insan, "origin": None, "isMeta": True}) is None  # nöbet / cron istemi
    assert kullanici_metni({**insan, "origin": {"kind": "peer"}, "isMeta": True}) is None  # başka oturum
    assert kullanici_metni({**insan, "origin": None}) is None  # özet ve /komut satırları
    assert kullanici_metni({**insan, "message": {"content": [{"type": "tool_result", "content": "x"}]}}) is None
    print("test tamam")


if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
        sys.exit()
    simdi = dt.datetime.now(dt.timezone.utc)
    if "--saat" in sys.argv:
        basla = simdi - dt.timedelta(hours=float(sys.argv[sys.argv.index("--saat") + 1]))
    else:
        try:
            basla = dt.datetime.fromisoformat(open(IMLEC).read().strip())
        except (OSError, ValueError):
            basla = simdi - dt.timedelta(hours=24)
    satirlar = tara(basla)
    for t, oturum, m in satirlar:
        print(f"{t.astimezone():%d.%m %H:%M} | {oturum} | {m}")
    print(f"-- {len(satirlar)} mesaj, {basla.astimezone():%d.%m %H:%M} sonrası")
    if "--saat" not in sys.argv:
        open(IMLEC, "w").write(simdi.isoformat())
