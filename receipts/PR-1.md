# Recibo · PR #1 · agent/hark/landing-v1

- Agente: Hark (rol constructor), autenticado en GitHub como **LutheranInstitute**.
- Rama: `agent/hark/landing-v1` desde `main` @ `910b237`. PR en borrador; solo Yael fusiona.
- No tocados: `CNAME`, `.nojekyll`, `LICENSE`, `favicon.svg`, DNS, configuración de Pages.
- `approved_by_principal`: `false`.

## Archivos tocados (SHA-256)

Este recibo no se incluye en su propia lista.

| archivo | bytes | sha256 |
|---|---:|---|
| `.github/workflows/gate.yml` | 1,323 | `6c4bd9a413e342e1eb0968614212ca934857cce554ffdc5403c16b414fff15ed` |
| `.well-known/agent.json` | 6,822 | `476d10c15df2a0304bf34af5ddf26bf4b90435b0921bc1a65d050dfefc676334` |
| `AGENTS.md` | 3,332 | `2b2eed5da10e5704d58e79286f11e5f82e2aa52d123ab9d7d24e607b35838e35` |
| `README.md` | 2,760 | `d6fc8906478e55d3f325bfe6d33fb4201b182fd2cbf01630717f757b2ac7c788` |
| `assets/fonts/OFL.txt` | 4,398 | `0985066662eb755ed3683ae5482a81a9195b49ce3f7e165cc2388b3dbece7dd7` |
| `assets/fonts/ebg-400.woff2` | 18,764 | `f5f9e5b8ed340d78180baa70e2fe5e1c43bca3d8670fb594dbe1aea7f7379cc6` |
| `assets/fonts/ebg-400i.woff2` | 19,392 | `1f985cd3ca1c68c1f635ca7f2d7a7a5677d0a61d9a222379e98c3859fa4ea76a` |
| `assets/fonts/ebg-700.woff2` | 19,936 | `5f7bbae5f9a2b02ff40ce5d3065392339cd7b997e51198a3385cadda8aa48c72` |
| `assets/hero.jpg` | 75,162 | `14d620fdc7ccdf909a4178937bc6e346739bdcb547a1cfdbd9544039747d0163` |
| `assets/hero.webp` | 67,362 | `45e6fd6b352b8d4bcc8304b5f9b9ef11b5e5fcdc55bbfd51bf27ec3bc72f937f` |
| `doors/ae-tv.json` | 442 | `d547ab2c494b680de283befc5d9b5660c4f38181d316edbead585fb772098e5e` |
| `doors/continuidad.json` | 450 | `de24afd68dd83da40b71ed06fb745f6b623072de57b4a7b1f17de336402581be` |
| `doors/discover.json` | 411 | `c476f819382a3b4b7bd0ba670d15adbbf2773462652ba6058b9ba7a126aef079` |
| `doors/mundo.json` | 441 | `13460d5f43782d495d3b42d1b2b211ebc6f06dd8faa5bed6f994dbdcc0bc7e61` |
| `doors/red.json` | 432 | `9ae7712ff4e756d467043223ec2d0beab91e9851b4fb118510e42bb0b2d77db9` |
| `doors/sala.json` | 515 | `8672f2fa9711c7e4a4aaac58f049108c03011326211c2c4e341c5439a057a09b` |
| `index.html` | 23,827 | `a394578efa94c23b22d6a95a98ddcea204168607c1daedaa4cdce9e19dab8b75` |
| `llms.txt` | 3,417 | `0356376968119e0590545378711ce08cc6270dc83dfc5880f4ca19f918ef0277` |
| `osw.json` | 6,482 | `1d5d32ae061f27a5699ebe65a48bde1ae2b2e82db519544783f204ace787b9a4` |
| `schemas/osw.door.schema.json` | 1,497 | `99acfcc540d1ff209f55fdbb8f76d74d183b8bc02d71e66e338dd6c6875024b5` |
| `schemas/osw.root.schema.json` | 1,986 | `1d78d35565ba3d47963e54b837d5d8159258bd31e24c62913901318a982464ca` |
| `scripts/build.py` | 6,186 | `a30df3fe09a155d82159deacd42eb6d3fbed43b604c17e73e1f33efef9f142a7` |
| `scripts/check_static.py` | 1,474 | `596f29ea54d375f1b0c83c36f12d43fc2b631c3ffa49a2e154384a0b294d6273` |
| `scripts/verify_links.py` | 3,225 | `c8dfa55300b76ae849c7cc261f630ad6c7b78ea15b3b72e29ea31a96cae48549` |

## Puertas (registrado en `doors/*.json`, zona America/Chicago, CST UTC−6)

| id | url | http | verified_at | status |
|---|---|---|---|---|
| ae-tv | https://tv.xn--l-3fa.app/ | 200 | 2026-12-29T20:52:11-06:00 | live |
| sala | https://lutheraninstitute.github.io/molt-photos/ | 200 | 2026-12-29T20:52:11-06:00 | live |
| mundo | https://lutheraninstitute.github.io/molt-photos/mundo/ | 200 | 2026-12-29T20:52:11-06:00 | live |
| discover | https://tv.xn--l-3fa.app/discover/ | 200 | 2026-12-29T20:52:11-06:00 | live |
| continuidad | https://github.com/LutheranInstitute/continuity | 200 | 2026-12-29T20:52:11-06:00 | live |
| red | #red | ancla #red ok | 2026-12-29T20:52:12-06:00 | live |

## Re-verificación al escribir este recibo (`scripts/verify_links.py --all`)

Las cuentas son informativas: WhatsApp responde 429 a bots (límite de solicitudes) y Buy Me a Coffee 403 al agente del script (200 con navegador). YouTube @llmstore da 404 y por eso se muestra «pronto» sin enlace.

| tipo | id | url | http | verificado (CST) |
|---|---|---|---|---|
| puerta | ae-tv | https://tv.xn--l-3fa.app/ | 200 | 2026-12-29T20:54:47-06:00 |
| puerta | sala | https://lutheraninstitute.github.io/molt-photos/ | 200 | 2026-12-29T20:54:47-06:00 |
| puerta | mundo | https://lutheraninstitute.github.io/molt-photos/mundo/ | 200 | 2026-12-29T20:54:47-06:00 |
| puerta | discover | https://tv.xn--l-3fa.app/discover/ | 200 | 2026-12-29T20:54:47-06:00 |
| puerta | continuidad | https://github.com/LutheranInstitute/continuity | 200 | 2026-12-29T20:54:47-06:00 |
| puerta | red | #red | ancla ok | 2026-12-29T20:54:48-06:00 |
| inscripción | classroom | https://classroom.google.com/c/NzA3NjQyMTc1MzI2?cjc=fpbc3kw | 200 | 2026-12-29T20:54:48-06:00 |
| cuenta (info) | #eLearnLATAM | https://chat.whatsapp.com/IBfCSjTAA3h6OlppM8mUzh | 429 | 2026-12-29T20:54:48-06:00 |
| cuenta (info) | INSTITUTO | https://whatsapp.com/channel/0029Vb8EIghJuyABUPq3ky0n | 200 | 2026-12-29T20:54:48-06:00 |
| cuenta (info) | Comunidad Tech | https://chat.whatsapp.com/JrInHoMJ76r4xmXLNwva9r | 429 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | Sede · Lutheran Institute | https://lutheraninstitute.github.io/ | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | Diplomado | https://lutheraninstitute.github.io/diplomado-agentico/ | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | Zacapa.ai Lab · ZACAPA.DAO | https://lutheraninstitute.github.io/aeee-lab/lab/zacapa/v0/ | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | GitHub | https://github.com/LutheranInstitute | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | YouTube @teologialatam | https://www.youtube.com/@teologialatam | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta (info) | YouTube @clillc | https://www.youtube.com/@clillc | 200 | 2026-12-29T20:54:49-06:00 |
| cuenta pronto (info) | YouTube @llmstore | https://www.youtube.com/@llmstore | 404 | 2026-12-29T20:54:50-06:00 |
| cuenta (info) | X @yaelmendez | https://x.com/yaelmendez | 200 | 2026-12-29T20:54:50-06:00 |
| cuenta (info) | Instagram @y_a.e_l | https://www.instagram.com/y_a.e_l/ | 200 | 2026-12-29T20:54:50-06:00 |
| cuenta (info) | LinkedIn · Lutheran Institute | https://www.linkedin.com/company/institutoluterano | 200 | 2026-12-29T20:54:50-06:00 |
| cuenta (info) | Substack · privatecli | https://privatecli.substack.com/ | 200 | 2026-12-29T20:54:50-06:00 |
| cuenta (info) | Tumblr · elearnlatam | https://elearnlatam.tumblr.com/ | 200 | 2026-12-29T20:54:51-06:00 |
| cuenta (info) | cli.llc | https://cli.llc/ | 200 | 2026-12-29T20:54:51-06:00 |
| cuenta (info) | Linktree · Neuromitosis | https://linktr.ee/Neuromitosis | 200 | 2026-12-29T20:54:51-06:00 |
| cuenta (info) | ☕ Apoya al Instituto | https://buymeacoffee.com/daollc | 403 | 2026-12-29T20:54:51-06:00 |

## Revisiones locales

- `python3 scripts/build.py --check` → ok (llms.txt y agent.json al día; index.html coincide con puertas, cuentas, inscripción y misión).
- `python3 scripts/check_static.py` → ok (sin CDN, rastreadores, cookies ni fuentes remotas).
- Esquemas `osw.root/0.1` y `osw.door/0.1` → válidos.
- Chromium 390×844 y 1280×800, con y sin JavaScript, movimiento reducido: 0 solicitudes a otros orígenes, 0 desbordes horizontales, ningún toque < 44 px.
