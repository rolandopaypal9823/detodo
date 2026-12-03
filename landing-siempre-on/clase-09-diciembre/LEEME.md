# Clase del miércoles 9 de diciembre, 19:00 hs (Argentina)

Misma landing que la del 2/12 (`../clase-02-diciembre/`), con la fecha nueva. Copy, quiz, etapa C al lead magnet y pixel, sin cambios.

| Archivo | Qué es |
|---|---|
| `index-popup.html` | Landing con el quiz y el form en popup. `CONFIG.FECHA: '2026-12-09'`, `UTM_CLASE: 'clase-dic09-sistema'`. |
| `calendario-clase-09-dic.md` / `.ics` | Link de Google Calendar y archivo para iPhone/Outlook. |

**Thank you:** `nfm-clase-paga/thankyou-registro-sin-popup.html`, sin asientos premium, con la clase del miércoles 9 y el grupo https://go.wha.link/clase-09-12-de-neurociencia. Sale de `nfm-clase-paga/thankyou-oto.html` con `python3 nfm-clase-paga/gen-thankyou-sin-popup.py`.

**Pendiente:** la oferta de USD 1 / USD 5 con el ebook de detox digital (en lugar de Hackea tu cerebro). Cuando esté, va en `thankyou-oto.html`.

En GHL va lo que está entre «DESDE ACÁ EMPIEZA» y «HASTA ACÁ», en las dos páginas. Además:
- la redirección del "Form AGOSTO NUEVO" a la thank you;
- el link de Zoom de esta clase en zoom-nfm.netlify.app.

Probado en Chromium headless, en celular y escritorio, sin errores ni scroll horizontal.

**QR de agenda:** `qr/qr-calendly-sesion-claridad-clase0912.*` (sesión de claridad, `utm_source=clase0912`).

## Variante B para el A/B test (`index-popup-b.html`)

Misma landing, mismo quiz y mismo pixel. Cambia solo el texto, escrito con las palabras de los compradores Platinum de noviembre (informe de cierres):

| Bloque | A (actual) | B |
|---|---|---|
| Arriba del título | Para profesionales y empresarios que sienten que todo pasa por ellos | Para profesionales y dueños que construyeron algo y no lo están disfrutando |
| Título | Dejá de sobrecargarte con todo y armá un sistema de neurociencia que lo sostenga. | Sabés lo que tenés que hacer. Armá el sistema que te hace sostenerlo. |
| Es para vos si | empresa que funciona, gente a cargo, que no pase todo por vos | estudio/empresa/clientes que dependen de vos, lo que empezás se cae al mes, 20 pestañas abiertas en la mente |
| Qué vas a ver | Armá tu sistema de productividad en vivo | el sistema que sostiene lo que ya sabés, más una bajada |
| Cierre | dejar de ser el cuello de botella | dejar de sostener todo atado con alambre y disfrutar lo que construiste |

**Medición:** `UTM_CLASE: 'clase-dic09-sistema-b'`, así que en GHL los registros de B llegan con `edicion=clase-dic09-sistema-b` (los de A, con `clase-dic09-sistema`). Repartir el tráfico 50/50 (dos páginas del funnel con split test de GHL, o dos URLs con el mismo anuncio). Comparar por variante: % de A con equipo, agendas, show y Platinum cada 1.000 registros. Un registro barato no gana si no trae agendas.
