# Clase del martes 22 de diciembre, 19:00 hs (Argentina)

Misma estructura que la landing A del 15/12 (`../clase-15-diciembre/index-popup.html`). El copy sale del núcleo general (`NUCLEO-comunicacion.md`), sin nichar en líderes ni empresarios.

| Archivo | Qué es |
|---|---|
| `NUCLEO-comunicacion.md` | Núcleo de comunicación de la clase: titular, pilares, deseos, dolores y hooks. |
| `index-popup.html` | **Variante A · completa, con video.** Misma estructura de siempre, con la temática enfocada en el perfil de etapa A. `UTM_CLASE: 'clase-dic22-completa'`. |
| `index-popup-b.html` | **Variante B · ultra corta, sin video.** Hero, logos, un bloque con los 3 pilares y el botón. `UTM_CLASE: 'clase-dic22-corta-b'`. |

## Por qué el foco en la etapa A

Fuente: doc "Conversión por etapa GHL · Lanzas 16/11 al 15/12".

| Segmento | Registros | Agenda | Compra | Cash por registro |
|---|---|---|---|---|
| A | 36% | 4,9% | 1,0% | USD 12,1 |
| B | 64% | 4,7% | 1,1% | USD 8,9 |
| A con equipo | — | 5,1% | 1,2% | USD 13,8 (el mejor segmento) |

La etapa A es la persona que "construyó un sostén financiero y una trayectoria que le dan tranquilidad", y a la que le cuesta sostenerlo: presión, cansancio, la mente que no se apaga. El copy le habla a esa persona.

## Las dos variantes

| | A · completa | B · ultra corta |
|---|---|---|
| Etiqueta | Para quienes ya construyeron algo que funciona | Clase en vivo y gratuita |
| H1 | Construiste algo que funciona. Ahora dejá de pagar el *sobreprecio* de sostenerlo. | Te va bien. Entonces, ¿por qué tu mente *no se apaga nunca*? |
| Subtítulo | Aprendé los 3 pilares de neurociencia aplicada para seguir yendo por más sin pagar el costo en presión, cansancio, salud y vínculos. | Nico Fernández Miranda te muestra 3 herramientas de neurociencia para sostener lo que construiste con la mente en paz. |
| Video (tráiler Loom) | Sí | No |
| Secciones | Hero, logos, tráiler, para quién, historia de Nico, 3 pilares, testimonios, CTA final | Hero, logos, 3 pilares en una tarjeta, autoridad en una línea, botón |
| Alto en celular | ~7.600 px | ~1.650 px |

**Sin cambios en las dos:**
- El popup con el quiz. Las preguntas de etapa y de equipo están palabra por palabra.
- Etapa C al lead magnet.
- Pixel, fechas y countdown.

## Bloque listo para pegar en GHL

Lo que va entre «DESDE ACÁ EMPIEZA» y «HASTA ACÁ»:
- `entregas-ghl/landing-22dic-bloque-ghl.html` → variante A;
- `entregas-ghl/landing-22dic-B-bloque-ghl.html` → variante B.

**Ojo con el split test.** En el 09/12 y el 15/12 no entró ningún registro con la edición terminada en `-b`, así que la variante B nunca corrió. Para que este test funcione, en GHL hay que:
1. crear la página B dentro del mismo paso del funnel;
2. activar el split test al 50%;
3. pegar en cada página su bloque.

Para confirmar que anda, a la hora de publicar hay que ver registros con `edicion = clase-dic22-corta-b`.

## Pendiente

- Crear en FunnelChat la campaña del martes 22/12. Con ese link se arman la thank you page (`nfm-clase-paga/thankyou-oto.html` y luego `gen-thankyou-sin-popup.py`) y el calendario (.md / .ics).
- El link de Zoom de esta clase en zoom-nfm.netlify.app.

Probado en Chromium headless, en celular (390 px) y en escritorio: sin errores de JS ni scroll horizontal. Las fechas salen como "Mar 22 dic" y "Martes 22 de diciembre".
