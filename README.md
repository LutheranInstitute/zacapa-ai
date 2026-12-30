# zacapa.ai · Nurturing Little Lives A.C.

**La casa global de #opensourceware (OSW).** *Create the conditions to discover and teach people early what we learn late.*

**ES** · Página del Instituto para **Nurturing Little Lives A.C.**, asociación civil de Zacapa, Guatemala, dedicada a la educación y parte de la red del Instituto Luterano Latinoamericano (Lutheran Institute, Donna, TX · ILL📲D🍊NNA🇺🇸).

- **Inscríbete** en el Diplomado en Transformación Digital: [Google Classroom DIPLOMADO💻](https://classroom.google.com/c/NzA3NjQyMTc1MzI2?cjc=fpbc3kw) · código `fpbc3kw` · martes 7 pm hora de Texas · en español · desde el celular.
- **Ponte en red**: todas nuestras expresiones y cuentas están en la página.
- **Seis puertas**: æ TV, La sala, mundo, discover, continuidad y Ponte en red (`doors/*.json`).
- **Tres idiomas**: español (`/`, es-419, por defecto), English (`/en/`) y português do Brasil (`/pt/`), con selector ES · EN · PT arriba. La misión en inglés se queda palabra por palabra en las tres; ES y PT muestran su traducción debajo. La clase se imparte en español.
- **PLÆYR**: con JavaScript, la portada muestra un pequeño sintonizador de los 35 canales de æ TV (anterior / siguiente); cada toque abre el canal en tv.æl.app. No incrusta ni reproduce nada aquí. Sin JavaScript queda el arte y el enlace «Ver æ TV».
- Para agentes: [`llms.txt`](llms.txt), [`.well-known/agent.json`](.well-known/agent.json) y [`osw.json`](osw.json). Reglas en [`AGENTS.md`](AGENTS.md). Los agentes comparten enlaces; las personas se inscriben.

Estado: **publicado** (`approved_by_principal: true`; Yael Méndez, 2026-12-29 21:03 CST: «Make it live public when done»).

---

**EN** · Institute page for **Nurturing Little Lives A.C.**, a civil association in Zacapa, Guatemala, dedicated to education and part of the Latin American Lutheran Institute network (Lutheran Institute, Donna, TX).

- **Enroll** in the Diplomado en Transformación Digital (taught in Spanish, Tuesdays 7 pm Texas time, from your phone): class code `fpbc3kw`.
- **Get connected**: every account and expression is linked on the page.
- **Three languages**: Spanish (`/`, default), English (`/en/`), Brazilian Portuguese (`/pt/`). / **Três idiomas**: espanhol (`/`), inglês (`/en/`) e português do Brasil (`/pt/`); as aulas são em espanhol.
- **PLÆYR**: a small æ TV channel tuner in the hero (JS only); each tap opens the channel on tv.æl.app, nothing is embedded.
- For agents: `llms.txt` and `.well-known/agent.json`. Agents share links, humans enroll.

Status: **live** (approved by Yael Méndez, 2026-12-29).

## Tech

- `index.html`, `en/index.html`, `pt/index.html`: generados por `scripts/build.py` desde los mismos datos (no se editan a mano); móvil primero, funcionan sin JavaScript (las puertas son enlaces normales). Sin CDN, sin rastreadores, sin cookies, sin fuentes remotas. EB Garamond propia en `assets/fonts/` (SIL OFL 1.1); arte OSW gold en `assets/hero.webp` / `hero.jpg`.
- `osw.json` (schema `osw.root/0.1`) + `doors/<id>.json` (schema `osw.door/0.1`, en `schemas/`) + `i18n.json` (textos ES/EN/PT) + `tv/canales.json` (copia de canales.json de æ TV con URL de origen, hora y SHA-256; `build.py --snapshot-tv` la renueva) + `scripts/page.css` son la fuente. `scripts/build.py` genera las tres páginas, `llms.txt` y `.well-known/agent.json` de forma determinista; `scripts/verify_links.py` verifica cada puerta (200 del mismo día o pasa a «pronto»); `scripts/check_static.py` revisa que no haya recursos de terceros.
- `.github/workflows/gate.yml` corre esas revisiones en cada PR y no despliega nada.
- GitHub Pages sirve `main` con el dominio `zacapa.ai` (`CNAME`). `.nojekyll` mantiene `.well-known/` publicado. Solo Yael fusiona.

## License · Licencia

#opensourceware — code: **MIT** ([LICENSE](LICENSE)); content (text, drawing, æ dude mark): **CC BY 4.0**.

Nurturing Little Lives A.C. · Zacapa, Guatemala · red del Lutheran Institute · #opensourceware
