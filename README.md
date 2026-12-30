# zacapa.ai · Nurturing Little Lives A.C.

**La casa global de #opensourceware (OSW).** *Create the conditions to discover and teach people early what we learn late.*

**ES** · Página del Instituto para **Nurturing Little Lives A.C.**, asociación civil de Zacapa, Guatemala, dedicada a la educación y parte de la red del Instituto Luterano Latinoamericano (Lutheran Institute, Donna, TX · ILL📲D🍊NNA🇺🇸).

- **Inscríbete** en el Diplomado en Transformación Digital: [Google Classroom DIPLOMADO💻](https://classroom.google.com/c/NzA3NjQyMTc1MzI2?cjc=fpbc3kw) · código `fpbc3kw` · martes 7 pm hora de Texas · en español · desde el celular.
- **Ponte en red**: todas nuestras expresiones y cuentas están en la página.
- **Seis puertas**: æ TV, La sala, mundo, discover, continuidad y Ponte en red (`doors/*.json`).
- Para agentes: [`llms.txt`](llms.txt), [`.well-known/agent.json`](.well-known/agent.json) y [`osw.json`](osw.json). Reglas en [`AGENTS.md`](AGENTS.md). Los agentes comparten enlaces; las personas se inscriben.

Estado: **provisional** (`approved_by_principal: false`).

---

**EN** · Institute page for **Nurturing Little Lives A.C.**, a civil association in Zacapa, Guatemala, dedicated to education and part of the Latin American Lutheran Institute network (Lutheran Institute, Donna, TX).

- **Enroll** in the Diplomado en Transformación Digital (taught in Spanish, Tuesdays 7 pm Texas time, from your phone): class code `fpbc3kw`.
- **Join the network**: every account and expression is linked on the page.
- For agents: `llms.txt` and `.well-known/agent.json`. Agents share links, humans enroll.

Status: **provisional**.

## Tech

- `index.html`: una sola página, móvil primero, funciona sin JavaScript (las puertas son enlaces normales). Sin CDN, sin rastreadores, sin cookies, sin fuentes remotas. EB Garamond propia en `assets/fonts/` (SIL OFL 1.1); arte OSW gold en `assets/hero.webp` / `hero.jpg`.
- `osw.json` (schema `osw.root/0.1`) + `doors/<id>.json` (schema `osw.door/0.1`, en `schemas/`) son la fuente. `scripts/build.py` genera `llms.txt` y `.well-known/agent.json` de forma determinista; `scripts/verify_links.py` verifica cada puerta (200 del mismo día o pasa a «pronto»); `scripts/check_static.py` revisa que no haya recursos de terceros.
- `.github/workflows/gate.yml` corre esas revisiones en cada PR y no despliega nada.
- GitHub Pages sirve `main` con el dominio `zacapa.ai` (`CNAME`). `.nojekyll` mantiene `.well-known/` publicado. Solo Yael fusiona.

## License · Licencia

#opensourceware — code: **MIT** ([LICENSE](LICENSE)); content (text, drawing, æ dude mark): **CC BY 4.0**.

Nurturing Little Lives A.C. · Zacapa, Guatemala · red del Lutheran Institute · #opensourceware
