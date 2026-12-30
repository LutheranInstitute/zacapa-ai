# Recibo · PR #1 · agent/hark/landing-v1

- Agente: Hark (rol constructor), autenticado en GitHub como **LutheranInstitute**.
- Rama: `agent/hark/landing-v1` desde `main` @ `910b237`. Fusiona solo con el sí de Yael.
- No tocados: `CNAME`, `.nojekyll`, `LICENSE`, `favicon.svg`, DNS, configuración de Pages.
- `approved_by_principal`: `true` · aprobado por Yael Méndez, 2026-12-29T21:03-06:00: «Make it live public when done».

## Qué cambió en esta vuelta

- Sitio trilingüe generado por `scripts/build.py` desde los mismos datos: `/` (es-419, por defecto), `/en/` (en), `/pt/` (pt-BR). Selector ES · EN · PT arriba (enlaces reales, `aria-current`, ≥ 44 px), `<html lang>` correcto, `hreflang` para los tres + `x-default` → `/`.
- Misión en inglés palabra por palabra en las tres páginas; ES y PT muestran su traducción debajo, rotulada «Traducción» / «Tradução».
- PLÆYR: sintonizador pequeño de los 35 canales de æ TV en la portada (solo con JS). No incrusta ni reproduce nada; cada toque abre `https://tv.xn--l-3fa.app/?ch=N`. Sin JS: arte OSW gold + enlace «Ver æ TV / Watch æ TV / Assistir æ TV».
- Copia `tv/canales.json`: origen https://tv.xn--l-3fa.app/canales.json, bajada 2026-12-29T21:06:23-06:00, sha256 del original `c929c529265cf20d9c05ba01a273c8811d8e0042579fdbf2f05617602259d052` (10980 bytes). Sin URLs de medios.
- Horarios verificados con `zoneinfo`: martes 19:00 America/Chicago = 19:00 Guatemala y 22:00 Brasília con CST (2027-01-12); 18:00 Guatemala y 21:00 Brasília con CDT (2027-07-13).
- Fuentes: los subconjuntos EB Garamond ya traían ã õ ç ê â ô á é í ó ú à (sin cambios).

## Archivos del PR (SHA-256, estado final de la rama)

Este recibo no se incluye en su propia lista.

| archivo | bytes | sha256 |
|---|---:|---|
| `.github/workflows/gate.yml` | 1,323 | `6c4bd9a413e342e1eb0968614212ca934857cce554ffdc5403c16b414fff15ed` |
| `.well-known/agent.json` | 10,510 | `281976e4bfad2edc4801bc5cb7371074b3f68a136f13e1a87bc9e56eba35d725` |
| `AGENTS.md` | 3,766 | `d1350ec51fca2e9ab11ace77e9f23606d504429b62d8dd537388cad16f226a85` |
| `README.md` | 4,025 | `ae2441c20fc9d1274abedfec20584435bb23de902486c60e02acae3943dce239` |
| `assets/fonts/OFL.txt` | 4,398 | `0985066662eb755ed3683ae5482a81a9195b49ce3f7e165cc2388b3dbece7dd7` |
| `assets/fonts/ebg-400.woff2` | 18,764 | `f5f9e5b8ed340d78180baa70e2fe5e1c43bca3d8670fb594dbe1aea7f7379cc6` |
| `assets/fonts/ebg-400i.woff2` | 19,392 | `1f985cd3ca1c68c1f635ca7f2d7a7a5677d0a61d9a222379e98c3859fa4ea76a` |
| `assets/fonts/ebg-700.woff2` | 19,936 | `5f7bbae5f9a2b02ff40ce5d3065392339cd7b997e51198a3385cadda8aa48c72` |
| `assets/hero.jpg` | 75,162 | `14d620fdc7ccdf909a4178937bc6e346739bdcb547a1cfdbd9544039747d0163` |
| `assets/hero.webp` | 67,362 | `45e6fd6b352b8d4bcc8304b5f9b9ef11b5e5fcdc55bbfd51bf27ec3bc72f937f` |
| `doors/ae-tv.json` | 509 | `ebe8c743e69e2967d80b5108aaf1b12ea6c98c4d2c3b20ca96b274942d848a09` |
| `doors/continuidad.json` | 523 | `0cd4b1a84f559710c64125578e6dd72a3a92d8c396c055f3f278b969eac1c874` |
| `doors/discover.json` | 474 | `c0e74190ce43cac02b0b171f2ac2a30b52c1274eeccfaa100939938455772766` |
| `doors/mundo.json` | 510 | `b51869ef240bfa93f79253bf0709178b0fd7c13e3633607914e244cc024b1781` |
| `doors/red.json` | 506 | `2c084ec7fd64b78771fbf6d9d7d5bab3aa9a0ec2547b81f3222563e12aeb5d05` |
| `doors/sala.json` | 578 | `dd3925eee36760b602c895b577156570ca3c767861a9143cc25f2681960c4209` |
| `en/index.html` | 32,307 | `512944bde414fda3ef5c7f64ebcd1a617726e4d21c62b2b5911cee1fb4b2663b` |
| `i18n.json` | 8,768 | `1c6ec0564e06bf80eeec5dc7b8c1ba73dfd5643f5a143e25993309f599165460` |
| `index.html` | 32,376 | `0c2004efe735c6f6b9ba5a26c3cd918d7efa70feb24f7334f6fc2cf2dfcf0c88` |
| `llms.txt` | 5,061 | `766697d74628aaf58ee888dd711f698c85cc7d8669634f7b8824a8ca1913e3de` |
| `osw.json` | 9,914 | `0a50bda7fa633c1803a38ca16eb128d336382b34f013f20da226429f063f8456` |
| `pt/index.html` | 32,612 | `abe867286419e52b0d144a3e0783e097b68f7b924fc601fe1b64c15bc8f34465` |
| `schemas/osw.door.schema.json` | 2,313 | `aaa03970fba36c6ba6462e19b40a8e55b743f3ccacac353c1d378d0413301167` |
| `schemas/osw.root.schema.json` | 4,372 | `bd3261169a512778927cf21a50ccc1e9fd45444882ec89351663bf77a32e7075` |
| `scripts/build.py` | 26,242 | `0259cc0112a7ba833c48948d678bdc1e80d7fbf1de46e03cd8222f67ca32eb62` |
| `scripts/check_static.py` | 1,970 | `394073f4f2d267e1df1e8b48ad756af58f85cdd024ccf409cc522738b90f5b7c` |
| `scripts/page.css` | 12,164 | `a061be0796c7f83e76561ca9f99e967829e88a5e50df2ae18e23de47714492b6` |
| `scripts/verify_links.py` | 3,356 | `b27f5a2f4fb5ea762b5e75d86c82fe41c366ba4f9e2513fee9a4dac40ade6b78` |
| `tv/canales.json` | 9,536 | `b97a5d2c69af35f1b087ebfc7d8b7a147a546c42abcdb13faa8d0b70a3a87201` |

## Puertas (registrado en `doors/*.json`, America/Chicago, CST UTC−6)

| id | url | http | verified_at | status |
|---|---|---|---|---|
| ae-tv | https://tv.xn--l-3fa.app/ | 200 | 2026-12-29T21:06:44-06:00 | live |
| sala | https://lutheraninstitute.github.io/molt-photos/ | 200 | 2026-12-29T21:06:44-06:00 | live |
| mundo | https://lutheraninstitute.github.io/molt-photos/mundo/ | 200 | 2026-12-29T21:06:45-06:00 | live |
| discover | https://tv.xn--l-3fa.app/discover/ | 200 | 2026-12-29T21:06:45-06:00 | live |
| continuidad | https://github.com/LutheranInstitute/continuity | 200 | 2026-12-29T21:06:45-06:00 | live |
| red | #red | ancla #red ok (3 páginas) | 2026-12-29T21:06:46-06:00 | live |

## Verificación HTTP (`scripts/verify_links.py --all`)

Las cuentas son informativas: WhatsApp responde 429 a bots y Buy Me a Coffee 403 al agente del script. YouTube @llmstore da 404 y se muestra «pronto / soon / em breve» sin enlace.

| tipo | id | url | http | verificado (CST) |
|---|---|---|---|---|
| puerta | ae-tv | https://tv.xn--l-3fa.app/ | 200 | 2026-12-29T21:08:12-06:00 |
| puerta | sala | https://lutheraninstitute.github.io/molt-photos/ | 200 | 2026-12-29T21:08:12-06:00 |
| puerta | mundo | https://lutheraninstitute.github.io/molt-photos/mundo/ | 200 | 2026-12-29T21:08:12-06:00 |
| puerta | discover | https://tv.xn--l-3fa.app/discover/ | 200 | 2026-12-29T21:08:12-06:00 |
| puerta | continuidad | https://github.com/LutheranInstitute/continuity | 200 | 2026-12-29T21:08:12-06:00 |
| puerta | red | #red | ancla ok | 2026-12-29T21:08:12-06:00 |
| inscripción | classroom | https://classroom.google.com/c/NzA3NjQyMTc1MzI2?cjc=fpbc3kw | 200 | 2026-12-29T21:08:13-06:00 |
| cuenta (info) | #eLearnLATAM | https://chat.whatsapp.com/IBfCSjTAA3h6OlppM8mUzh | 429 | 2026-12-29T21:08:13-06:00 |
| cuenta (info) | INSTITUTO | https://whatsapp.com/channel/0029Vb8EIghJuyABUPq3ky0n | 200 | 2026-12-29T21:08:13-06:00 |
| cuenta (info) | Comunidad Tech | https://chat.whatsapp.com/JrInHoMJ76r4xmXLNwva9r | 429 | 2026-12-29T21:08:13-06:00 |
| cuenta (info) | Sede · Lutheran Institute | https://lutheraninstitute.github.io/ | 200 | 2026-12-29T21:08:13-06:00 |
| cuenta (info) | Diplomado | https://lutheraninstitute.github.io/diplomado-agentico/ | 200 | 2026-12-29T21:08:14-06:00 |
| cuenta (info) | Zacapa.ai Lab · ZACAPA.DAO | https://lutheraninstitute.github.io/aeee-lab/lab/zacapa/v0/ | 200 | 2026-12-29T21:08:14-06:00 |
| cuenta (info) | GitHub | https://github.com/LutheranInstitute | 200 | 2026-12-29T21:08:14-06:00 |
| cuenta (info) | YouTube @teologialatam | https://www.youtube.com/@teologialatam | 200 | 2026-12-29T21:08:14-06:00 |
| cuenta (info) | YouTube @clillc | https://www.youtube.com/@clillc | 200 | 2026-12-29T21:08:14-06:00 |
| cuenta pronto (info) | YouTube @llmstore | https://www.youtube.com/@llmstore | 404 | 2026-12-29T21:08:14-06:00 |
| cuenta (info) | X @yaelmendez | https://x.com/yaelmendez | 200 | 2026-12-29T21:08:15-06:00 |
| cuenta (info) | Instagram @y_a.e_l | https://www.instagram.com/y_a.e_l/ | 200 | 2026-12-29T21:08:15-06:00 |
| cuenta (info) | LinkedIn · Lutheran Institute | https://www.linkedin.com/company/institutoluterano | 200 | 2026-12-29T21:08:15-06:00 |
| cuenta (info) | Substack · privatecli | https://privatecli.substack.com/ | 200 | 2026-12-29T21:08:15-06:00 |
| cuenta (info) | Tumblr · elearnlatam | https://elearnlatam.tumblr.com/ | 200 | 2026-12-29T21:08:16-06:00 |
| cuenta (info) | cli.llc | https://cli.llc/ | 200 | 2026-12-29T21:08:16-06:00 |
| cuenta (info) | Linktree · Neuromitosis | https://linktr.ee/Neuromitosis | 200 | 2026-12-29T21:08:17-06:00 |
| cuenta (info) | ☕ Apoya al Instituto | https://buymeacoffee.com/daollc | 403 | 2026-12-29T21:08:17-06:00 |

## Revisiones locales

- `python3 scripts/build.py --check` → ok (3 páginas, llms.txt y agent.json al día; misión palabra por palabra; traducciones; hreflang; canales del PLÆYR = copia).
- `python3 scripts/check_static.py` → ok (3 páginas: sin CDN, rastreadores, cookies, fuentes remotas ni iframes).
- Esquemas `osw.root/0.1` y `osw.door/0.1` → válidos.
- Chromium 390×844 y 1280×800, con y sin JavaScript, movimiento reducido, en `/`, `/en/` y `/pt/`: 0 solicitudes a otros orígenes, 0 desbordes horizontales, ningún toque < 44 px; PLÆYR anterior/siguiente actualiza canal y enlace `?ch=N`; selector de idioma navega entre las tres.

Aprobación: Yael Méndez, 2026-12-29 21:03 CST — «Make it live public when done». Fusión con commit de merge normal hacia `main`; `CNAME` y DNS sin tocar.
