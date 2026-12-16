# Clase del martes 22 de diciembre, 19:00 hs (Argentina)

Misma estructura que la landing A del 15/12 (`../clase-15-diciembre/index-popup.html`). El copy sale del núcleo general (`NUCLEO-comunicacion.md`), sin nichar en líderes ni empresarios.

| Archivo | Qué es |
|---|---|
| `NUCLEO-comunicacion.md` | Núcleo de comunicación de la clase: titular, pilares, deseos, dolores y hooks. |
| `index-popup.html` | Landing con el quiz y el form en popup. `CONFIG.FECHA: '2026-12-22'`, `UTM_CLASE: 'clase-dic22-sobreprecio'`. |

## Qué cambió respecto del 15/12

- **Hero.**
  - Etiqueta: "Clase en vivo y gratuita".
  - H1: "Dejá de pagar el sobreprecio de ser “productivo” y construí un sistema basado en neurociencia."
  - Subtítulo: "Aprendé los 3 pilares para ir por tus objetivos más ambiciosos sin seguir pagando el costo en estrés, ansiedad, salud y vínculos."
- **Para quién.** Versión general: objetivos ambiciosos pagados con estrés, saber qué hacer y no sostenerlo, la mente en el trabajo estando en casa.
- **Escalera.** Ahora son "Los 3 pilares", con una bajada que incluye "Spoiler: disciplina te sobra". Cada tarjeta lleva su nombre: Pilar 1 · Mente, Pilar 2 · Cuerpo, Pilar 3 · Método.
- **Testimonios.** El título y el cierre hablan de dejar de pagar el sobreprecio.
- **CTA final.** "Los 3 pilares para ir por más sin pagar el sobreprecio", más el "La clase vale sola" de la slide.
- **Sin cambios:**
  - quiz y popup, incluida la pregunta de etapa A/B/C y la de equipo, sin tocar una palabra;
  - etapa C al lead magnet;
  - pixel;
  - historia de Nico;
  - logos;
  - tráiler.

## Bloque listo para pegar en GHL

`entregas-ghl/landing-22dic-bloque-ghl.html`, lo que va entre «DESDE ACÁ EMPIEZA» y «HASTA ACÁ».

## Pendiente

- Crear en FunnelChat la campaña del martes 22/12. Con ese link se arman la thank you page (`nfm-clase-paga/thankyou-oto.html` y luego `gen-thankyou-sin-popup.py`) y el calendario (.md / .ics).
- El link de Zoom de esta clase en zoom-nfm.netlify.app.
- Si se sigue el split A/B, falta la variante B.

Probado en Chromium headless, en celular (390 px) y en escritorio: sin errores de JS ni scroll horizontal. Las fechas salen como "Mar 22 dic" y "Martes 22 de diciembre".
