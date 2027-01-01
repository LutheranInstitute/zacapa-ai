# PR 2 · Aplicación didáctica opcional (ES/EN/PT)
Intención: respetar la decisión del principal de añadir una práctica de agua, alimentación y energía sin publicar datos del sitio ni activar servicios.
Base: 130ec72a9c7f87cf82273625a46edc00fd4d5452. Rama agent/dot/aula-resiliente. Draft; no merge authorized.
Previsión: solo CURRICULUM.md y este recibo. DNS, puertas, HTML, llms.txt, registro, licencias y configuración de Pages intactos.
- CURRICULUM.md · SHA-256: `a65c9b452e471c391c46fc9c0442c8c225b7219ea1b07c3f23af94cb17b59f69`
- receipts/PR-2.md · este recibo (su propio SHA no se autorreferencia; se verifica por Git blob).
Prueba: 500 W × 12 h / 1000 = 6 kWh; el registro inicial es intencionalmente erróneo y no contiene medición real ni autoridad.
Resultados locales: verify_links.py --write (en copia temporal) PASS; build.py PASS; build.py --check PASS; check_static.py PASS. Las fechas/registros regenerados se descartaron de la copia candidata, y build.py --check y check_static.py volvieron a pasar; no se modifican puertas ni recursos generados.
Tabla HTTP observada en la copia de trabajo (sin nuevos enlaces):

| tipo | id | url | http | verificado (CST) |
|---|---|---|---|---|
| puerta | ae-tv | https://tv.xn--l-3fa.app/ | 200 | 2027-01-01T03:39:38-06:00 |
| puerta | sala | https://lutheraninstitute.github.io/molt-photos/ | 200 | 2027-01-01T03:39:40-06:00 |
| puerta | mundo | https://lutheraninstitute.github.io/molt-photos/mundo/ | 200 | 2027-01-01T03:39:41-06:00 |
| puerta | discover | https://tv.xn--l-3fa.app/discover/ | 200 | 2027-01-01T03:39:43-06:00 |
| puerta | continuidad | https://github.com/LutheranInstitute/continuity | 200 | 2027-01-01T03:39:45-06:00 |
| puerta | red | #red | ancla ok | 2027-01-01T03:39:47-06:00 |
| inscripción | classroom | https://classroom.google.com/c/NzA3NjQyMTc1MzI2?cjc=fpbc3kw | 200 | 2027-01-01T03:39:52-06:00 |

Estado: propuesta didáctica gratuita. No afiliación automática, compra, autorización, aprobación sanitaria, infraestructura operativa ni publicación del campus.
Stop: revisar con el principal; CI pendiente tras abrir PR. Evidence ≠ Authority.
