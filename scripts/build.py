#!/usr/bin/env python3
"""Genera el sitio de zacapa.ai desde los datos.

Fuente:  osw.json + doors/*.json + i18n.json + tv/canales.json + scripts/page.css
Salida:  index.html (es-419, por defecto) · en/index.html (en) · pt/index.html (pt-BR)
         llms.txt · .well-known/agent.json

Determinista: mismo insumo, mismos bytes (sin fechas de reloj, orden fijo).
  python3 scripts/build.py              # escribe los archivos
  python3 scripts/build.py --check      # falla (exit 1) si algo está desactualizado o no coincide
  python3 scripts/build.py --snapshot-tv  # (red) baja canales.json de æ TV y reescribe tv/canales.json

Sin JavaScript todo funciona: el PLÆYR solo aparece con JS; sin JS queda el arte y un
enlace normal a æ TV. Nada se carga de otro origen antes de un toque.
"""
import hashlib, html, json, re, sys, urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TV_SOURCE = "https://tv.xn--l-3fa.app/canales.json"
TV_HOME = "https://tv.xn--l-3fa.app/"
TV_OPEN = "https://tv.xn--l-3fa.app/?ch="
TV_REPO = "https://github.com/LutheranInstitute/ae-tv"
LANG_KEY = {"es-419": "es", "en": "en", "pt-BR": "pt"}
E = lambda s: html.escape(str(s), quote=True)
import urllib.parse
Q = lambda s: E(urllib.parse.quote(str(s), safe=""))


# ---------------------------------------------------------------- datos
def load():
    osw = json.loads((ROOT / "osw.json").read_text(encoding="utf-8"))
    doors = [json.loads((ROOT / "doors" / f"{i}.json").read_text(encoding="utf-8")) for i in osw["doors"]]
    i18n = json.loads((ROOT / "i18n.json").read_text(encoding="utf-8"))
    tv = json.loads((ROOT / "tv" / "canales.json").read_text(encoding="utf-8"))
    return osw, doors, i18n, tv


def snapshot_tv():
    req = urllib.request.Request(TV_SOURCE, headers={"User-Agent": "zacapa-ai-build/0.2 (+https://github.com/LutheranInstitute/zacapa-ai)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    src = json.loads(raw.decode("utf-8"))
    t = datetime.now(timezone(timedelta(hours=-6)))
    chans = []
    for n, c in enumerate(src["canales"], 1):
        media = c.get("embed") or c.get("audio") or ""
        host = re.match(r"https?://([^/]+)", media)
        chans.append({"n": n, "grupo": c.get("grupo", ""), "emoji": c.get("emoji", ""), "nombre": c.get("nombre", ""),
                      "que": c.get("que", ""), "tipo": "audio" if c.get("audio") else "embed",
                      "origen": host.group(1) if host else "tv.xn--l-3fa.app"})
    snap = {"schema": "osw.tv-snapshot/0.1",
            "note": "Copia de canales.json de æ TV para el PLÆYR de la portada. No guarda URLs de medios: el PLÆYR no incrusta nada; cada toque abre el canal en tv.æl.app (?ch=N). Se regenera con scripts/build.py --snapshot-tv.",
            "source": TV_SOURCE, "source_repo": TV_REPO,
            "fetched_at": "%04d-%02d-%02dT%02d:%02d:%02d-06:00" % (t.year, t.month, t.day, t.hour, t.minute, t.second),
            "source_sha256": hashlib.sha256(raw).hexdigest(), "source_bytes": len(raw),
            "open": TV_OPEN + "{n}", "count": len(chans), "canales": chans}
    (ROOT / "tv").mkdir(exist_ok=True)
    (ROOT / "tv" / "canales.json").write_text(json.dumps(snap, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("escrito tv/canales.json:", len(chans), "canales, sha256", snap["source_sha256"])


def abs_url(osw, url):
    return osw["site"] + url if url.startswith("#") else url


def door_title(d):
    return d["title_es"] if d["title_es"] == d["title_en"] else f"{d['title_es']} · {d['title_en']}"


def door_title3(d):
    out = []
    for k in ("title_es", "title_en", "title_pt"):
        if d[k] not in out:
            out.append(d[k])
    return " · ".join(out)


# ---------------------------------------------------------------- páginas
def page(osw, doors, i18n, tv, lang):
    T = i18n["langs"][lang]
    k = LANG_KEY[lang]
    A = "../" if T["path"] else ""
    css = (ROOT / "scripts" / "page.css").read_text(encoding="utf-8").replace("{A}", A)
    e = osw["enrollment"]
    url_self = osw["pages"][lang]
    others = [x for x in i18n["order"] if x != lang]

    def href_lang(x):
        return (A + i18n["langs"][x]["path"]) or "./"

    head = [
        "<!doctype html>", f'<html lang="{lang}">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        f"<title>{E(T['title'])}</title>",
        f'<meta name="description" content="{E(T["description"])}">',
        '<meta name="theme-color" content="#0E0E0C">', '<meta name="color-scheme" content="dark">',
        f'<link rel="canonical" href="{url_self}">']
    for x in i18n["order"]:
        head.append(f'<link rel="alternate" hreflang="{x}" href="{osw["pages"][x]}">')
    head.append(f'<link rel="alternate" hreflang="x-default" href="{osw["pages"]["x-default"]}">')
    head += [
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{url_self}">',
        f'<meta property="og:title" content="{E(T["title"])}">',
        f'<meta property="og:description" content="{E(osw["mission_verbatim"])}">',
        f'<meta property="og:image" content="{osw["site"]}assets/og-zacapa.jpg">',
        '<meta property="og:image:width" content="720">', '<meta property="og:image:height" content="1280">',
        f'<meta property="og:image:alt" content="{E(T["og_alt"])}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:image" content="{osw["site"]}assets/og-zacapa.jpg">',
        f'<meta property="og:locale" content="{T["og_locale"]}">']
    for x in others:
        head.append(f'<meta property="og:locale:alternate" content="{i18n["langs"][x]["og_locale"]}">')
    head += [
        f'<link rel="icon" href="{A}favicon.svg" type="image/svg+xml">',
        f'<link rel="preload" href="{A}assets/fonts/ebg-400.woff2" as="font" type="font/woff2" crossorigin>',
        f'<link rel="alternate" type="text/plain" href="{A}llms.txt" title="llms.txt">',
        f'<link rel="alternate" type="application/json" href="{A}.well-known/agent.json" title="agent.json">',
        f'<link rel="alternate" type="application/json" href="{A}osw.json" title="osw.json">',
        "<style>", css.rstrip("\n"), "</style>",
        '<script type="application/ld+json">',
        json.dumps({"@context": "https://schema.org", "@type": "EducationalOrganization", "name": osw["legal_steward"]["name"],
                    "url": osw["site"], "slogan": osw["mission_verbatim"],
                    "address": {"@type": "PostalAddress", "addressLocality": "Zacapa", "addressCountry": "GT"},
                    "parentOrganization": {"@type": "EducationalOrganization", "name": "Instituto Luterano Latinoamericano",
                                           "url": "https://lutheraninstitute.github.io/"},
                    "knowsLanguage": ["es", "en", "pt"]}, ensure_ascii=False, separators=(",", ":")),
        "</script>", "</head>"]

    nav = [f'    <ul class="langs" aria-label="{E(T["lang_nav"])}">']
    for x in i18n["order"]:
        L = i18n["langs"][x]
        cur = ' aria-current="page"' if x == lang else ""
        nav.append(f'      <li><a href="{href_lang(x)}" hreflang="{x}" lang="{x}" title="{E(L["name"])}"{cur}>{L["short"]}</a></li>')
    nav.append("    </ul>")

    # misión: en inglés, palabra por palabra, en tres renglones si el texto es el de siempre
    m = osw["mission_verbatim"]
    parts = ["Create the conditions to discover", "and teach people early", "what we learn late."]
    if " ".join(parts) == m:
        mission = f"          <span>{E(parts[0])}</span>\n          <span>{E(parts[1])}</span>\n          <em>{E(parts[2])}</em>"
    else:
        mission = f"          <span>{E(m)}</span>"
    tr = ""
    if lang in osw["mission_translations"]:
        tr = (f'        <p class="tr" lang="{lang}"><span class="tr-l">{E(T["translation_label"])}</span>'
              f'{E(osw["mission_translations"][lang])}</p>\n')

    tagline = osw[f"tagline_{k}"]
    tag_rest = tagline[len(T["home_line_pre"]):] if tagline.startswith(T["home_line_pre"]) else tagline

    chans = [[c["n"], c["emoji"], c["nombre"], c["grupo"], c["que"], c["tipo"]] for c in tv["canales"]]
    # Canal 00 · CAMPUS: local, presenta la vocación educativa y lleva a la inscripción (Yael, 2026-12-29)
    chans = [[0, "🌉", T["tv0_name"], "CAMPUS", T["tv0_que"], "campus", "#inscribete", T["enroll_btn"] + " ↓"]] + chans
    chans_json = json.dumps(chans, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    c1 = {"emoji": "🌉", "nombre": T["tv0_name"], "grupo": "CAMPUS", "que": T["tv0_que"]}
    n_tv = len(tv["canales"])

    note = f'          <p class="enroll-note">{E(T["enroll_note"])}</p>\n' if T["enroll_note"] else ""

    body = f'''<body>
<a class="skip" href="#inscribete">{E(T["skip"])}</a>

<header class="top">
  <div class="wrap">
    <a class="home" href="{href_lang(lang)}" aria-label="{E(T["home_label"])}">zacapa.ai</a>
    <span class="dot" aria-hidden="true">·</span>
    <span>Nurturing Little Lives A.C.</span>
    <span class="dot" aria-hidden="true">·</span>
    <span>Zacapa, GT</span>
{chr(10).join(nav)}
  </div>
</header>

<main id="main">
  <div class="wrap">
    <div class="hero">
      <p class="kicker">#opensourceware · OSW</p>
      <figure class="art" id="tv" aria-label="{E(T["tv_label"])}" data-base="{TV_OPEN}" data-ch="{E(T["tv_ch"])}" data-open="{E(T["tv_open"])}">
        <a class="screen" id="tv-screen">
          <picture>
            <source type="image/webp" srcset="{A}assets/hero.webp">
            <img src="{A}assets/hero.jpg" width="640" height="975" alt="{E(T["img_alt"])}" fetchpriority="high" decoding="async">
          </picture>
          <span class="osd" id="tv-osd" aria-live="polite">
            <span class="num" id="tv-num">{E(T["tv_ch"])} 00 / {n_tv} · {E(c1["grupo"])}</span>
            <span class="nm" id="tv-nm">{E(c1["emoji"])} {E(c1["nombre"])}</span>
            <span class="q" id="tv-q">{E(c1["que"])}</span>
          </span>
          <span class="pl" aria-hidden="true">▶</span>
        </a>
        <div class="ctl">
          <button type="button" id="tv-prev" aria-label="{E(T["tv_prev"])}">◀</button>
          <a class="open" id="tv-open" href="#inscribete">{E(T["enroll_btn"])} ↓</a>
          <button type="button" id="tv-next" aria-label="{E(T["tv_next"])}">▶</button>
        </div>
        <p class="tvx">{E(T["tv_ext"])}</p>
        <p class="tvlink"><a href="{TV_HOME}">{E(T["tv_watch"])} →</a></p>
      </figure>

      <div class="copy">
        <h1 class="mission" lang="en">
{mission}
        </h1>
{tr}        <p class="home-line">{E(T["home_line_pre"])}<span class="tag">{E(tag_rest)}</span></p>
        <p class="sub">{E(T["sub"])}</p>
        <p class="steward">{E(T["steward"])}</p>

        <div class="enroll" id="inscribete" aria-labelledby="h-enroll">
          <h2 id="h-enroll" class="kicker" style="margin-bottom:12px" lang="es">Diplomado en Transformación Digital</h2>
{note}          <a class="btn" href="{E(e["url"])}" rel="noopener">
            <b>{E(T["enroll_btn"])}</b>
            <small>Google Classroom</small>
          </a>
          <div class="code">
            <div><span>{E(T["code_label"])}</span><b id="code">{E(e["class_code"])}</b></div>
            <button class="copy-btn" id="copy" type="button" data-done="{E(T["copied"])}" hidden>{E(T["copy"])}</button>
          </div>
          <ul class="facts">
            <li><span class="ic" aria-hidden="true">💻</span><span>{E(e["platform"])} · {E(e["class_name"])}</span></li>
            <li><span class="ic" aria-hidden="true">🗓️</span><span>{E(T["fact_when"])}</span></li>
            <li><span class="ic" aria-hidden="true">🗣️</span><span>{E(T["fact_lang"])}</span></li>
            <li><span class="ic" aria-hidden="true">📱</span><span>{E(T["fact_device"])}</span></li>
          </ul>
          <p class="tz">{E(e["schedule_note_" + k])}</p>
        </div>
      </div>
    </div>
'''
    # puertas
    live = [d for d in doors]
    body += f'''
    <section class="block" id="puertas" aria-labelledby="h-doors">
      <h2 class="h2" id="h-doors">{E(T["doors_h"])}</h2>
      <p class="lede">{E(T["doors_lede"])}</p>
      <ol class="doors">
'''
    for d in sorted(live, key=lambda d: d.get("order", 99)):
        n = "%02d" % d.get("order", 0)
        inner = (f'\n          <span class="n" aria-hidden="true">{n}</span>'
                 f'\n          <span class="t">{E(d["title_" + k])}</span>'
                 f'\n          <span class="s">{E(d["subtitle_" + k])}</span>'
                 f'\n          <span class="host">{E(d.get("display", d["url"]))}</span>')
        if d["status"] == "live":
            ext = d["url"].startswith("https://")
            go = "→" if ext else "↓"
            rel = ' rel="noopener"' if ext else ""
            body += f'        <li class="door"><a href="{E(d["url"])}"{rel}>{inner}\n          <span class="go" aria-hidden="true">{go}</span></a></li>\n'
        else:
            body += f'        <li class="door"><span class="soon">{inner}\n          <span class="go">{E(T["soon"])}</span></span></li>\n'
    body += "      </ol>\n    </section>\n"

    red = next((d for d in doors if d["id"] == "red"), None)
    net_h = red["title_" + k] if red else "Red"
    tg = T["taught"]
    body += f'''
    <section class="block" id="aprendido" aria-labelledby="h-taught">
      <h2 class="h2" id="h-taught">{E(tg["h"])}</h2>
      <p class="lede">{E(tg["lede"])}</p>
      <ol class="taught">
'''
    for t, dd in tg["items"]:
        body += f'        <li><b>{E(t)}</b><span>{E(dd)}</span></li>\n'
    body += "      </ol>\n    </section>\n"
    body += f'''
    <section class="block" id="red" aria-labelledby="h-net">
      <h2 class="h2" id="h-net">{E(net_h)}</h2>
      <p class="lede">{E(T["net_lede"])}</p>
'''
    for g in ("whatsapp", "web", "social"):
        body += f'\n      <p class="grp">{E(T["grp_" + g])}</p>\n      <ul class="links">\n'
        for a in osw["accounts"]:
            if a["group"] != g:
                continue
            ic = f'<span class="ic" aria-hidden="true">{E(a.get("icon", "•"))}</span>'
            if a.get("status") == "pronto":
                body += f'        <li><span class="soon">{ic}<span class="t"><b>{E(a["name"])}</b><span class="d">{E(T["soon"])}</span></span></span></li>\n'
            else:
                desc = a.get("description_" + k, a["description_es"])
                body += f'        <li><a href="{E(a["url"])}" rel="noopener">{ic}<span class="t"><b>{E(a["name"])}</b><span class="d">{E(desc)}</span></span></a></li>\n'
        body += "      </ul>\n"
    sup = osw["support"]
    sup_label = sup["label_" + k].replace("☕", "").strip()
    body += f'''
      <ul class="links support">
        <li><a href="{E(sup["url"])}" rel="noopener"><span class="ic" aria-hidden="true">☕</span><span class="t"><b>{E(sup_label)}</b><span class="d">{E(T["support_desc"])}</span></span></a></li>
      </ul>
    </section>

    <section class="principle" aria-label="{E(T["principle_label"])}">
      <p lang="en">Evidence <span class="eq">≠</span> Authority</p>
      <p style="font-size:.8em;margin-top:6px">{E(osw["principle_" + k])}</p>
    </section>
  </div>
</main>

<footer>
  <div class="wrap">
    <p class="prompt"><span class="g">&gt;_</span> {E(osw["motto_" + k])}</p>
    <p class="ac" id="agent-connect"><a class="pill" href="{A}HANDOFF.md"><span class="lk" aria-hidden="true">⛓</span><b lang="en">Agent Connect</b></a><span class="sub">{E(T["ac_sub"])}</span><span class="acb" role="group" aria-label="{E(T["ac_btn_label"])}"><a href="https://chatgpt.com/?q={Q(T["ac_prompt"])}" rel="noopener" target="_blank">{E(T["ac_chatgpt"])}</a><a href="https://claude.ai/new?q={Q(T["ac_prompt"])}" rel="noopener" target="_blank">{E(T["ac_claude"])}</a><a href="https://wa.me/?text={Q(T["ac_share"])}" rel="noopener" target="_blank">{E(T["ac_whatsapp"])}</a></span></p>
    <ul class="machine" aria-label="{E(T["machine_label"])}">
      <li><a href="{A}llms.txt">llms.txt</a></li>
      <li><a href="{A}.well-known/agent.json">agent.json</a></li>
      <li><a href="{A}osw.json">osw.json</a></li>
      <li><a href="{E(osw["repo"])}" rel="noopener">{E(T["source"])}</a></li>
    </ul>
    <div class="fine">
      <p>{E(T["fine_license"])}</p>
      <p>{E(T["fine_art_pre"])}<a href="{A}assets/fonts/OFL.txt">SIL Open Font License 1.1</a>{E(T["fine_art_post"])}</p>
      <p>{E(T["fine_org"])}</p>
    </div>
  </div>
</footer>

<script type="application/json" id="canales">{chans_json}</script>
<script>
(function(){{
  var b=document.getElementById("copy"),c=document.getElementById("code");
  if(b&&c&&navigator.clipboard){{
    var t0=b.textContent;b.hidden=false;
    b.addEventListener("click",function(){{
      navigator.clipboard.writeText(c.textContent.trim()).then(function(){{
        b.textContent=b.getAttribute("data-done");setTimeout(function(){{b.textContent=t0}},2000);
      }});
    }});
  }}
  var f=document.getElementById("tv"),d=document.getElementById("canales"),C;
  if(!f||!d)return;
  try{{C=JSON.parse(d.textContent)}}catch(e){{return}}
  if(!C.length)return;
  var $=function(i){{return document.getElementById(i)}},s=$("tv-screen"),o=$("tv-open"),osd=$("tv-osd"),i=0;
  var base=f.getAttribute("data-base"),lab=f.getAttribute("data-ch"),op=f.getAttribute("data-open");
  function pad(n){{return n<10?"0"+n:""+n}}
  function show(k,fx){{
    i=(k+C.length)%C.length;var x=C[i],u=x[6]||base+x[0];
    $("tv-num").textContent=lab+" "+pad(x[0])+" / "+(C.length-1)+" · "+x[3];
    o.textContent=x[7]||op+" ↗";
    $("tv-nm").textContent=x[1]+" "+x[2];
    $("tv-q").textContent=x[4];
    s.href=u;o.href=u;s.setAttribute("aria-label",op+": "+lab+" "+x[0]+", "+x[2]);
    if(fx){{osd.classList.remove("flip");void osd.offsetWidth;osd.classList.add("flip")}}
  }}
  $("tv-prev").addEventListener("click",function(){{show(i-1,1)}});
  $("tv-next").addEventListener("click",function(){{show(i+1,1)}});
  f.addEventListener("keydown",function(e){{
    if(e.key==="ArrowLeft"){{show(i-1,1);e.preventDefault()}}
    else if(e.key==="ArrowRight"){{show(i+1,1);e.preventDefault()}}
  }});
  show(0,0);f.classList.add("on");
}})();
</script>
</body>
</html>
'''
    return "\n".join(head) + "\n" + body


# ---------------------------------------------------------------- llms.txt / agent.json
def llms(osw, doors, tv):
    st = osw["legal_steward"]
    e = osw["enrollment"]
    mt = osw["mission_translations"]
    appr = (f"aprobado por {osw['approved_by']} el {osw['approved_at']}: «{osw['approval_quote']}»"
            if osw["approved_by_principal"] else "pendiente del sí de Yael")
    L = [f"# {osw['name']}", "",
         f"> {osw['mission_verbatim']}", "",
         f"Traducción (es-419): {mt['es-419']}",
         f"Tradução (pt-BR): {mt['pt-BR']}", "",
         f"{osw['tagline_es']} · {osw['tagline_en']} · {osw['tagline_pt']}. Responsable legal: {st['name']} ({st['type']}, {st['location']}, {st['focus']}); "
         f"parte de la red del {st['network']}. {osw['motto_es']} / {osw['motto_en']} / {osw['motto_pt']} "
         f"Principio: {osw['principle']}. Estado: {osw['status']} (approved_by_principal: {str(osw['approved_by_principal']).lower()}; {appr}).",
         "", "## Idiomas / Languages / Idiomas", ""]
    names = {"es-419": "Español (por defecto)", "en": "English", "pt-BR": "Português (Brasil)"}
    for x in osw["languages"]:
        L.append(f"- [{names[x]}]({osw['pages'][x]}) · {x}")
    L += ["", "## Inscripción / Enroll / Inscrição", "",
          f"- [Diplomado en Transformación Digital · {e['platform']} {e['class_name']}]({e['url']}): código de clase {e['class_code']}; "
          f"martes 7 pm hora de Texas; en español; desde el celular. {e['schedule_note_es']}",
          f"  - EN: {e['schedule_note_en']} The class is taught in Spanish.",
          f"  - PT: {e['schedule_note_pt']} As aulas são em espanhol.",
          "", "## Puertas / Doors / Portas", ""]
    for d in doors:
        if d["status"] == "live":
            L.append(f"- [{door_title3(d)}]({abs_url(osw, d['url'])}): {d['subtitle_es']} / {d['subtitle_en']} / {d['subtitle_pt']}")
        else:
            L.append(f"- {door_title3(d)}: pronto / soon / em breve")
    L += ["", "## æ TV · PLÆYR", "",
          f"- [æ TV]({TV_HOME}): {tv['count']} canales. El PLÆYR de la portada (solo con JavaScript) muestra el canal y lo abre en tv.æl.app con ?ch=N; no incrusta ni reproduce nada en zacapa.ai. "
          f"Copia: [tv/canales.json]({osw['site']}tv/canales.json) de {tv['source']} ({tv['fetched_at']}, sha256 {tv['source_sha256']})."]
    groups = [("whatsapp", "WhatsApp"), ("web", "Instituto"), ("social", "Redes")]
    for g, title in groups:
        L += ["", f"## {title}", ""]
        for a in osw["accounts"]:
            if a["group"] == g and a.get("status") == "pronto":
                L.append(f"- {a['name']}: pronto / soon / em breve (sin enlace: no respondió 200)")
            elif a["group"] == g:
                L.append(f"- [{a['name']}]({a['url']}): {a['description_es']}")
    L += ["", "## Apoyo / Support / Apoio", "", f"- [{osw['support']['label_es']}]({osw['support']['url']})",
          "", "## Machine-readable", "",
          "- [Agent Connect · HANDOFF.md](https://zacapa.ai/HANDOFF.md): para el agente que llega con una persona nueva · handoff.json",
          "- [Currículo · CURRICULUM.md](https://zacapa.ai/CURRICULUM.md): software bifurcable, seis verbos del Diplomado",
          f"- [osw.json]({osw['machine']['osw_json']})",
          f"- [agent.json]({osw['machine']['agent_json']})",
          f"- [Source]({osw['repo']}) · {osw['licenses']['code']} (code) · {osw['licenses']['content']} (content)", ""]
    return "\n".join(L)


def agent(osw, doors, tv):
    st = osw["legal_steward"]
    e = dict(osw["enrollment"])
    out = {
        "schema": "ae.agent/0.1",
        "name": osw["name"],
        "url": osw["site"],
        "status": osw["status"],
        "approved_by_principal": osw["approved_by_principal"],
    }
    for kk in ("approved_by", "approved_at", "approval_quote"):
        if kk in osw:
            out[kk] = osw[kk]
    out.update({
        "mission_verbatim": osw["mission_verbatim"],
        "mission_translations": {x: osw["mission_translations"][x] for x in ("es-419", "pt-BR")},
        "organization": {"name": st["name"], "type": st["type"], "location": st["location"],
                         "focus": st["focus"], "network": st["network"]},
        "principle": "agents share links, humans enroll",
        "evidence_principle": osw["principle"],
        "languages": osw["languages"],
        "pages": osw["pages"],
        "primary_action": {k: e[k] for k in ["label_es", "label_en", "label_pt", "platform", "class_name", "class_code",
                                             "course_id", "url", "schedule", "schedule_note_en", "schedule_note_pt",
                                             "language", "device", "human_only"]},
        "doors": [{"id": d["id"], "title_es": d["title_es"], "title_en": d["title_en"], "title_pt": d["title_pt"],
                   "url": abs_url(osw, d["url"]) if d["status"] == "live" else None,
                   "status": d["status"], "verified_at": d["verified_at"]} for d in doors],
        "player": {"name": "PLÆYR · æ TV", "channels": tv["count"], "opens": TV_OPEN + "{n}",
                   "embeds_media": False, "requires_js": True, "no_js_fallback": TV_HOME,
                   "snapshot": osw["site"] + "tv/canales.json", "source": tv["source"],
                   "fetched_at": tv["fetched_at"], "source_sha256": tv["source_sha256"]},
        "support": osw["support"],
        "accounts": osw["accounts"],
        "authority": osw["authority"],
        "license": {"code": osw["licenses"]["code"], "content": osw["licenses"]["content"]},
        "source": osw["repo"],
        "index": osw["machine"]["osw_json"],
        "tags": osw["tags"],
    })
    return out


# ---------------------------------------------------------------- revisiones
def page_problems(osw, doors, i18n, tv, lang, html_text):
    rel = i18n["langs"][lang]["path"] + "index.html"
    hrefs = set(re.findall(r'href="([^"]+)"', html_text))
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", html_text, flags=re.S))))
    p = []
    for d in doors:
        if d["status"] == "live" and d["url"] not in hrefs:
            p.append(f"{rel}: puerta live sin enlace: {d['id']} {d['url']}")
        if d["status"] == "draft" and d["url"] in hrefs:
            p.append(f"{rel}: puerta draft enlazada: {d['id']}")
    for a in osw["accounts"] + [osw["support"]]:
        if a.get("status") == "pronto":
            if a["url"] in hrefs:
                p.append(f"{rel}: cuenta pronto enlazada: {a['url']}")
        elif a["url"] not in hrefs:
            p.append(f"{rel}: cuenta sin enlace: {a['url']}")
    if osw["enrollment"]["url"] not in hrefs:
        p.append(f"{rel}: falta el enlace de inscripción")
    if TV_HOME not in hrefs:
        p.append(f"{rel}: falta el enlace sin JS a æ TV")
    flat = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html_text))
    if osw["mission_verbatim"] not in flat:
        p.append(f"{rel}: la misión no aparece palabra por palabra")
    if lang in osw["mission_translations"] and osw["mission_translations"][lang] not in text:
        p.append(f"{rel}: falta la traducción de la misión")
    if f'<html lang="{lang}">' not in html_text:
        p.append(f"{rel}: <html lang> incorrecto")
    for x in i18n["order"] + ["x-default"]:
        if f'hreflang="{x}" href="{osw["pages"][x]}"' not in html_text:
            p.append(f"{rel}: falta hreflang {x}")
    if html_text.count('aria-current="page">') != 1:
        p.append(f"{rel}: el selector de idioma debe marcar un solo idioma activo")
    if 'id="red"' not in html_text:
        p.append(f"{rel}: falta el ancla #red")
    m = re.search(r'<script type="application/json" id="canales">(.*?)</script>', html_text, re.S)
    if not m or len(json.loads(m.group(1).replace("<\\/", "</"))) != tv["count"] + 1:  # + canal 00 CAMPUS
        p.append(f"{rel}: los canales del PLÆYR no coinciden con tv/canales.json")
    if re.search(r"<(iframe|audio|video|embed|object)\b", html_text):
        p.append(f"{rel}: el PLÆYR no debe incrustar medios")
    return p


def main():
    if "--snapshot-tv" in sys.argv:
        snapshot_tv()
        return
    osw, doors, i18n, tv = load()
    out = {}
    for lang in i18n["order"]:
        out[ROOT / (i18n["langs"][lang]["path"] + "index.html")] = page(osw, doors, i18n, tv, lang)
    out[ROOT / "llms.txt"] = llms(osw, doors, tv)
    out[ROOT / ".well-known" / "agent.json"] = json.dumps(agent(osw, doors, tv), ensure_ascii=False, indent=2) + "\n"
    if "--check" in sys.argv:
        bad = [str(f.relative_to(ROOT)) for f, s in out.items() if not f.exists() or f.read_text(encoding="utf-8") != s]
        probs = []
        if osw["languages"] != i18n["order"]:
            probs.append("osw.json languages no coincide con i18n.json order")
        for lang in i18n["order"]:
            f = ROOT / (i18n["langs"][lang]["path"] + "index.html")
            probs += page_problems(osw, doors, i18n, tv, lang, f.read_text(encoding="utf-8") if f.exists() else "")
        for b in bad:
            print(f"desactualizado: {b} (corre scripts/build.py)")
        for x in probs:
            print(x)
        if not bad and not probs:
            print("ok: 3 páginas, llms.txt y agent.json al día; misión palabra por palabra")
        sys.exit(1 if bad or probs else 0)
    for f, s in out.items():
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")
        print("escrito", f.relative_to(ROOT))


if __name__ == "__main__":
    main()
