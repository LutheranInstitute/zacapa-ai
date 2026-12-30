#!/usr/bin/env python3
"""Verifica las URLs de zacapa.ai y escribe la tabla HTTP.

  python3 scripts/verify_links.py            # puertas + inscripción (bloqueante)
  python3 scripts/verify_links.py --all      # además las cuentas (informativo)
  python3 scripts/verify_links.py --write    # actualiza doors/*.json (status, http_status, verified_at)

Regla: ninguna puerta queda "live" sin un 200 del mismo día. Una puerta que no
responde 200 pasa a "draft" y la página la muestra como "pronto" sin enlace.
Las cuentas de redes (WhatsApp 429, Buy Me a Coffee 403...) a menudo bloquean
bots, por eso su resultado es informativo y no bloquea. Una cuenta que da 404
se marca "status": "pronto" en osw.json y la página la muestra sin enlace.
"""
import json, re, sys, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "zacapa-ai-linkcheck/0.1 (+https://github.com/LutheranInstitute/zacapa-ai)"
CST = timezone(timedelta(hours=-6), "CST")


def http_status(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # DNS, TLS, timeout
        return f"ERR {type(e).__name__}"


def anchor_ok(anchor):
    pages = ["index.html", "en/index.html", "pt/index.html"]
    return all(f'id="{anchor[1:]}"' in (ROOT / p).read_text(encoding="utf-8") for p in pages if (ROOT / p).exists()) \
        and all((ROOT / p).exists() for p in pages)


def now():
    t = datetime.now(CST)
    return "%04d-%02d-%02dT%02d:%02d:%02d-06:00" % (t.year, t.month, t.day, t.hour, t.minute, t.second)


def main():
    osw = json.loads((ROOT / "osw.json").read_text(encoding="utf-8"))
    rows, fail = [], False
    for i in osw["doors"]:
        p = ROOT / "doors" / f"{i}.json"
        d = json.loads(p.read_text(encoding="utf-8"))
        t = now()
        if d["url"].startswith("#"):
            ok = anchor_ok(d["url"]); code = None
        else:
            code = http_status(d["url"]); ok = code == 200
        rows.append(("puerta", i, d["url"], code if code is not None else ("ancla ok" if ok else "ancla falta"), t))
        if not ok:
            fail = True
        if "--write" in sys.argv:
            d["status"] = "live" if ok else "draft"
            d["http_status"] = code if isinstance(code, int) else None
            d["verified_at"] = t
            p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    e = osw["enrollment"]["url"]; c = http_status(e)
    rows.append(("inscripción", "classroom", e, c, now()))
    if c != 200:
        fail = True
    if "--all" in sys.argv:
        for a in osw["accounts"] + [osw["support"]]:
            kind = "cuenta pronto (info)" if a.get("status") == "pronto" else "cuenta (info)"
            rows.append((kind, a.get("name", a.get("label_es")), a["url"], http_status(a["url"]), now()))
    print("| tipo | id | url | http | verificado (CST) |")
    print("|---|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(str(x) for x in r) + " |")
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
