# Clase del martes 15 de diciembre, 19:00 hs (Argentina)

Mismas landings que la del 9/12 (`../clase-09-diciembre/`), con la fecha nueva. Copy, quiz, etapa C al lead magnet y pixel, sin cambios.

| Archivo | Qué es |
|---|---|
| `index-popup.html` | Landing A, con el quiz y el form en popup. `CONFIG.FECHA: '2026-12-15'`, `UTM_CLASE: 'clase-dic15-sistema'`. |
| `index-popup-b.html` | Landing B del A/B test (copy del perfil Platinum). `UTM_CLASE: 'clase-dic15-sistema-b'`. |
| `calendario-clase-15-dic.md` / `.ics` | Link de Google Calendar y archivo para iPhone/Outlook. |

Ojo: esta clase es un **martes**, no un miércoles como las anteriores. Las fechas de la página se arman solas desde `CONFIG.FECHA`.

**Thank you:** `nfm-clase-paga/thankyou-registro-sin-popup.html`, sin asientos premium, con la clase del martes 15 y el grupo https://go.wha.link/clase-15-12-de-neurociencia. Sale de `nfm-clase-paga/thankyou-oto.html` con `python3 nfm-clase-paga/gen-thankyou-sin-popup.py`.

**Bloques listos para pegar en GHL** (lo que va entre «DESDE ACÁ EMPIEZA» y «HASTA ACÁ»), en `entregas-ghl/`:
- `landing-15dic-bloque-ghl.html` → `/webinar`;
- `landing-15dic-B-bloque-ghl.html` → la variante B del split test;
- `thx-15dic-bloque-ghl.html` → `/gracias-webinar`.

**QR de agenda:** `qr/qr-calendly-sesion-claridad-clase1512.*` (sesión de claridad, `utm_source=clase1512`).

**Pendiente:**
- Crear en FunnelChat la campaña de la clase del 15/12 con el slug `clase-15-12-de-neurociencia`. Al 8/12 todavía no existe; la última es la del 9/12. Si el slug queda distinto, hay que cambiar el link en la thank you y en el calendario.
- El link de Zoom de esta clase en zoom-nfm.netlify.app.

Probado en Chromium headless, en celular y escritorio: sin errores ni scroll horizontal, y las fechas salen como "Mar 15 dic" y "Martes 15 de diciembre".
