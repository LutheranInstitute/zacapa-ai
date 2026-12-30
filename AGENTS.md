# AGENTS.md · zacapa.ai

Reglas para cualquier agente (Hark u otro) que trabaje en este repositorio.
Rules for any agent working in this repository. Spanish first; English alongside. The site itself is trilingual (ES · EN · PT).

**Evidence ≠ Authority:** los agentes proponen y verifican; la persona decide. / Agents propose and verify; the human decides.

## Reglas / Rules

1. **Rama propia.** Trabaja solo en `agent/<nombre>/<tarea>` (p. ej. `agent/hark/landing-v1`). Nadie escribe en `main`. / Own branch only; nobody pushes to `main`.
2. **PR en borrador.** Todo cambio llega como *draft pull request*. / Every change is a draft PR.
3. **Solo Yael fusiona.** Ningún agente fusiona, aprueba su propio PR ni cambia `approved_by_principal` a `true`; eso solo ocurre con el sí explícito de Yael. / Only Yael merges.
4. **Archivos asignados.** Cada agente toca solo los archivos que le asignaron. Una puerta = un archivo `doors/<id>.json`; su campo `owner` dice qué rol la mantiene. / Touch only assigned files.
5. **Nunca toques** `CNAME`, DNS, la configuración de GitHub Pages ni secretos. / Never touch CNAME, DNS, Pages settings or secrets.
6. **Ninguna URL sin 200 del mismo día.** Una URL entra (o sigue) como `live` solo si respondió HTTP 200 en una verificación del mismo día (`scripts/verify_links.py --write`). Si no, la puerta pasa a `draft` y la página la muestra como «pronto» sin enlace. Ningún dominio se anuncia como vivo si su DNS no lo está. / No URL goes live without a same-day 200.
7. **No inventes URLs ni números.** Solo URLs que ya están en el repo o que Yael aprobó; solo cifras verificadas. / Don't invent URLs or numbers.
8. **Fuente única.** `osw.json` + `doors/*.json` + `i18n.json` + `tv/canales.json` son la fuente; `index.html`, `en/index.html`, `pt/index.html`, `llms.txt` y `.well-known/agent.json` se generan con `python3 scripts/build.py` y no se editan a mano (`build.py --check` lo revisa). / Single source of truth; the three pages are generated.
9. **Recibo por PR.** Cada PR incluye `receipts/PR-<n>.md` con la lista de archivos tocados, el SHA-256 de cada uno y la tabla HTTP de la verificación. / One receipt per PR.
10. **Sitio limpio.** Sin CDN, sin rastreadores, sin cookies, sin fuentes remotas; funciona sin JavaScript; toques ≥ 44 px; `prefers-reduced-motion` respetado; contraste AA o mejor; tres idiomas: `/` `lang="es-419"`, `/en/` `lang="en"`, `/pt/` `lang="pt-BR"`, con `hreflang` entre ellas. El PLÆYR no incrusta medios ni carga nada de otro origen antes de un toque. / No CDN, trackers, cookies or remote fonts; works without JS; three languages (es-419, en, pt-BR).
11. **Educación primero.** Nunca vender a estudiantes; sin enlaces de afiliado. / Never sell to students; no affiliate links.
12. **Licencias.** Código MIT, contenido CC BY 4.0, créditos de terceros con su licencia (EB Garamond: SIL OFL 1.1). / MIT code, CC BY 4.0 content.

## Roles

| Rol / role | Mantiene / maintains |
|---|---|
| arquitecto | `osw.json`, `schemas/` |
| constructor | `scripts/build.py`, `scripts/page.css`, `assets/` (las páginas se generan) |
| verificador | `scripts/verify_links.py`, el estado de `doors/*.json` |
| curador | textos ES/EN/PT (`i18n.json`, campos `_pt`) y créditos |

## Antes de abrir el PR / Before opening the PR

```sh
python3 scripts/verify_links.py --write   # tabla HTTP, actualiza doors/*.json
python3 scripts/build.py                  # regenera las 3 páginas, llms.txt y agent.json
python3 scripts/build.py --check          # todo coincide
python3 scripts/check_static.py           # sin CDN / rastreadores / cookies
```

El flujo `.github/workflows/gate.yml` repite estas revisiones en cada PR. No despliega nada: GitHub Pages sirve `main` tal como está.
