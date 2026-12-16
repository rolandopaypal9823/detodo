# Page view → registro, lanzamientos del 04/11 al 15/12

**Fuentes:**
- **Meta Ads**, cuenta NFM USD. Campañas de cada lanzamiento, con atribución 1d view / 7d click.
- **GHL.** Contactos por el campo "clase fecha" de cada clase.
- **Asana.** Los debriefs de Luján existen, uno por lanzamiento, pero son páginas en netlify.app. La red de esta sesión no las deja abrir, así que no están incorporados.

**Qué es "page view":** las *visitas a la página de destino* de Meta (landing page view). Es la página que cargó después del clic en el anuncio. GHL no expone por API las vistas de las páginas del funnel.

---

## Resultado

| Lanzamiento | Inversión | CPM | Visitas a la landing | Registros Meta | % visita → registro (Meta) | Registros GHL | % visita → registro (GHL) | Costo por registro (GHL) |
|---|---|---|---|---|---|---|---|---|
| 04/11 | $4.626 | $3,72 | 28.565 | 3.125 | 10,9% | 6.173 ⚠️ | — | — |
| 16/11 | $4.732 | $4,98 | 20.000 | 2.234 | 11,2% | 2.256 | 11,3% | $2,10 |
| **25/11** | $3.227 | $5,93 | 11.923 | 1.443 | **12,1%** | 1.331 | **11,2%** | $2,42 |
| 02/12 | $4.144 | $6,24 | 16.766 | 3.443 ⚠️ | 20,5% ⚠️ | 1.558 | 9,3% | $2,66 |
| 09/12 | $4.066 | $6,84 | 14.809 | 1.589 | 10,7% | 1.585 | 10,7% | $2,57 |
| 15/12 | $3.468 | $7,54 | 9.619 | 963 | 10,0% | 959 | 10,0% | $3,62 |

**Campañas por lanzamiento:**

| Lanzamiento | Campañas |
|---|---|
| 04/11 | "Lanzamiento CBO Escala Nov26" + "ABO Test Nov26" |
| 16/11 | "Lanzamiento 16-Nov CBO" + "ABO" |
| 25/11 | "[LANZA] Alto Rendimiento Nov25 CBO ESCALA" + "ABO TEST" |
| 02/12 | "Dic2 CBO" |
| 09/12 | "Dic9 CBO" |
| 15/12 | "Dic15 CBO" + "ABO Sé qué hacer" |

El clic que llega a cargar la landing se mantiene estable en todos: entre 93% y 97%.

---

## Lectura

1. **La landing convierte alrededor del 10–12% de las visitas, y es estable.** El 25/11 fue el mejor (12,1% en Meta), pero la diferencia contra el 16/11 (11,2%) es chica. Desde ahí bajó suave: 10,7% el 09/12 y 10,0% el 15/12. La tasa de conversión de la landing no explica sola la caída de calidad.
2. **Lo que más se movió es el costo de llegar a la landing.** El CPM subió todas las semanas: $3,7 → $5,0 → $5,9 → $6,2 → $6,8 → $7,5. Es el doble en seis semanas. El costo por registro pasó de ~$2,1 a $3,6 por eso, más que por la conversión de la página. Hay dos causas probables, que conviene revisar con frecuencia y creativos en Meta:
   - saturación de audiencia: el mismo público y los mismos anuncios toda la temporada;
   - diciembre, cuando la subasta se encarece.
3. **02/12: Meta contó 3.443 registros, pero GHL tiene 1.558.** Meta registró más del doble de eventos Lead que registros reales, con un CPL de $1,20 que no es real. Lo más probable es que el evento Lead se haya duplicado (pixel más API de Conversiones), coincidiendo con la tarea "Corregir la optimización de la campaña en Meta" del 30/11. Ese lanzamiento la campaña optimizó contra una señal inflada. Puede haber traído leads de menor calidad y es una hipótesis concreta para la caída posterior al 25/11. Desde el 09/12 Meta y GHL vuelven a coincidir.
4. **04/11: GHL tiene 6.173 contactos con esa fecha de clase, contra 3.125 registros en Meta.** El campo probablemente arrastra contactos de otra fuente: base cargada, otro formulario o la landing sin popup. No lo uso para la tasa.

---

## Limitaciones

- **"Clase fecha" de GHL se pisa** si la persona se registra a una clase posterior. Las clases viejas quedan algo subcontadas en GHL.
- **Los registros de Meta son los atribuidos a anuncios.** GHL incluye también orgánico; en general coinciden bastante.
- **No hay page views propias de GHL** (stats del funnel) por API. Si querés ese número exacto, sale del panel de GHL → Funnels → Stats de cada página.
- **Faltan los debriefs de Luján** para contrastar. Para incorporarlos hay dos opciones:
  - habilitar los cinco hosts `*.netlify.app` en la red de la sesión;
  - pegar acá su contenido.
