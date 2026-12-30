#!/usr/bin/env python3
"""Genera llms.txt y .well-known/agent.json desde osw.json + doors/*.json.

Determinista: mismo insumo, mismos bytes (sin fechas de reloj, orden fijo).
  python3 scripts/build.py          # escribe los archivos
  python3 scripts/build.py --check  # falla (exit 1) si están desactualizados o
                                    # si index.html no coincide con las puertas
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    osw = json.loads((ROOT / "osw.json").read_text(encoding="utf-8"))
    doors = [json.loads((ROOT / "doors" / f"{i}.json").read_text(encoding="utf-8")) for i in osw["doors"]]
    return osw, doors


def abs_url(osw, url):
    return osw["site"] + url if url.startswith("#") else url


def door_title(d):
    return d["title_es"] if d["title_es"] == d["title_en"] else f"{d['title_es']} · {d['title_en']}"


def llms(osw, doors):
    st = osw["legal_steward"]
    e = osw["enrollment"]
    L = [f"# {osw['name']}", "",
         f"> {osw['mission_verbatim']}", "",
         f"{osw['tagline_es']}. Responsable legal: {st['name']} ({st['type']}, {st['location']}, {st['focus']}); "
         f"parte de la red del {st['network']}. {osw['motto_es']} / {osw['motto_en']} "
         f"Principio: {osw['principle']}. Estado: {osw['status']} (approved_by_principal: {str(osw['approved_by_principal']).lower()}).",
         "", "## Inscripción / Enroll", "",
         f"- [Diplomado en Transformación Digital · {e['platform']} {e['class_name']}]({e['url']}): código de clase {e['class_code']}; "
         f"martes 7 pm hora de Texas; en español; desde el celular. {e['schedule_note_es']}",
         "", "## Puertas / Doors", ""]
    for d in doors:
        if d["status"] == "live":
            L.append(f"- [{door_title(d)}]({abs_url(osw, d['url'])}): {d['subtitle_es']} / {d['subtitle_en']}")
        else:
            L.append(f"- {door_title(d)}: pronto / soon")
    groups = [("whatsapp", "WhatsApp"), ("web", "Instituto"), ("social", "Redes")]
    for g, title in groups:
        L += ["", f"## {title}", ""]
        for a in osw["accounts"]:
            if a["group"] == g and a.get("status") == "pronto":
                L.append(f"- {a['name']}: pronto / soon (sin enlace: no respondió 200)")
            elif a["group"] == g:
                L.append(f"- [{a['name']}]({a['url']}): {a['description_es']}")
    L += ["", "## Apoyo / Support", "", f"- [{osw['support']['label_es']}]({osw['support']['url']})",
          "", "## Machine-readable", "",
          f"- [osw.json]({osw['machine']['osw_json']})",
          f"- [agent.json]({osw['machine']['agent_json']})",
          f"- [Source]({osw['repo']}) · {osw['licenses']['code']} (code) · {osw['licenses']['content']} (content)", ""]
    return "\n".join(L)


def agent(osw, doors):
    st = osw["legal_steward"]
    e = dict(osw["enrollment"])
    return {
        "schema": "ae.agent/0.1",
        "name": osw["name"],
        "url": osw["site"],
        "status": osw["status"],
        "approved_by_principal": osw["approved_by_principal"],
        "mission_verbatim": osw["mission_verbatim"],
        "organization": {"name": st["name"], "type": st["type"], "location": st["location"],
                         "focus": st["focus"], "network": st["network"]},
        "principle": "agents share links, humans enroll",
        "evidence_principle": osw["principle"],
        "languages": ["es", "en"],
        "primary_action": {k: e[k] for k in ["label_es", "label_en", "platform", "class_name", "class_code",
                                             "course_id", "url", "schedule", "schedule_note_en", "language",
                                             "device", "human_only"]},
        "doors": [{"id": d["id"], "title_es": d["title_es"], "title_en": d["title_en"],
                   "url": abs_url(osw, d["url"]) if d["status"] == "live" else None,
                   "status": d["status"], "verified_at": d["verified_at"]} for d in doors],
        "support": osw["support"],
        "accounts": osw["accounts"],
        "authority": osw["authority"],
        "license": {"code": osw["licenses"]["code"], "content": osw["licenses"]["content"]},
        "source": osw["repo"],
        "index": osw["machine"]["osw_json"],
        "tags": osw["tags"],
    }


def index_problems(osw, doors):
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    hrefs = set(re.findall(r'href="([^"]+)"', html))
    p = []
    for d in doors:
        if d["status"] == "live" and d["url"] not in hrefs:
            p.append(f"puerta live sin enlace en index.html: {d['id']} {d['url']}")
        if d["status"] == "draft" and d["url"] in hrefs:
            p.append(f"puerta draft enlazada en index.html: {d['id']}")
    for a in osw["accounts"] + [osw["support"]]:
        if a.get("status") == "pronto":
            if a["url"] in hrefs:
                p.append(f"cuenta pronto enlazada en index.html: {a['url']}")
        elif a["url"] not in hrefs:
            p.append(f"cuenta sin enlace en index.html: {a['url']}")
    if osw["enrollment"]["url"] not in hrefs:
        p.append("falta el enlace de inscripción en index.html")
    if osw["mission_verbatim"] not in re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)):
        p.append("la misión no aparece palabra por palabra en index.html")
    return p


def main():
    osw, doors = load()
    out = {
        ROOT / "llms.txt": llms(osw, doors),
        ROOT / ".well-known" / "agent.json": json.dumps(agent(osw, doors), ensure_ascii=False, indent=2) + "\n",
    }
    if "--check" in sys.argv:
        bad = [str(f.relative_to(ROOT)) for f, s in out.items() if not f.exists() or f.read_text(encoding="utf-8") != s]
        probs = index_problems(osw, doors)
        for b in bad:
            print(f"desactualizado: {b} (corre scripts/build.py)")
        for x in probs:
            print(x)
        sys.exit(1 if bad or probs else 0)
    for f, s in out.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")
        print("escrito", f.relative_to(ROOT))


if __name__ == "__main__":
    main()
