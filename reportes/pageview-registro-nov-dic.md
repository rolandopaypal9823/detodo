# Page view → registro, lanzamientos del 04/11 al 15/12

**Fuentes:**
- **Meta Ads**, cuenta NFM USD: campañas de cada lanzamiento.
- **Debriefs de Luján / ÉTER Ads** en Asana: 04/11, 16/11, 25/11, 02/12 y 09/12.
- **GHL:** contactos por "clase fecha".

**Qué es "page view":** las *visitas a la página de destino* que mide Meta, es decir, las veces que la landing cargó después del clic. GHL no expone por API las vistas del funnel.

---

## Ojo: "registro" no significa lo mismo en todos los lanzamientos

- **Hasta el 04/11** se contaba todo el que completaba el quiz: A, B y C. Los C quedaban en el funnel y compraban Comunidad.
- **Desde el 16/11**, con la temática "sistema", cambió el conteo:
  - Los C se derivan al funnel del libro y quedan fuera de la base del webinar.
  - El evento Lead de Meta pasó a disparar solo con calificados A/B.
  - Los debriefs del 02/12 y del 09/12 cuentan solo A/B como "registros".

Por eso abajo van dos tasas por separado.

---

## Resultado

| Lanzamiento | Inversión | CPM | Visitas a la landing | Registros totales (A+B+C) | % visita → registro total | Calificados A/B | % visita → calificado | Costo por calificado |
|---|---|---|---|---|---|---|---|---|
| 04/11 | $4.622 | $3,72 | 28.874 | 6.233 | **21,6%** | 2.125 | 7,4% | $2,18 |
| 16/11 (temática nueva) | $4.732 | $4,98 | 20.000 | s/d* | — | 2.294 | **11,5%** | $2,06 |
| 25/11 | $3.227 | $5,93 | 11.923 | 2.190 | **18,4%** | 1.354 | **11,4%** | $2,38 |
| 02/12 | $4.144 | $6,24 | 16.766 | s/d* | — | 1.570 | 9,4% | $2,64 |
| 09/12 | $4.065 | $6,84 | 14.809 | s/d* | — | 1.588 | 10,7% | $2,56 |
| 15/12 | $3.468 | $7,54 | 9.619 | s/d* | — | 959 | 10,0% | $3,62 |

\* Para el 16/11, el 02/12, el 09/12 y el 15/12, los debriefs no traen el total con C. Lo está sacando de Airtable el análisis de calidad que corre en paralelo.

- **Calificados:**
  - 04/11 a 09/12: los que reporta el debrief de cada lanzamiento.
  - 15/12: registros en GHL, que en los lanzamientos anteriores coincidieron con los leads de Meta.
- **% clic → registro total en el 25/11:** 17,4%, según el debrief.

---

## Lectura

1. **La landing convierte entre 18% y 22% de las visitas en un quiz completo, y entre 10% y 11,5% en un calificado.** La tasa visita → calificado:
   - es estable desde el 16/11;
   - tuvo su mejor nivel el 16/11 y el 25/11 (11,4–11,5%);
   - bajó a 9,4–10,7% en diciembre.

   El 04/11 da 7,4% porque el anuncio todavía no filtraba hacia A/B y la calificación era 34%. El 25/11 tuvo la calificación más alta: 62% de los registros fueron A/B.
2. **El costo de llegar a la landing se duplicó.** El CPM pasó de $3,7 a $7,5 en seis semanas. El costo por calificado subió de ~$2,1 a $3,6 sobre todo por eso, no por la conversión de la página.
3. **El 02/12, el pixel de Lead disparó doble.** Meta contó 3.443 leads cuando hubo 1.570 registros reales (×2,19), con un CPL "falso" de $1,20. La campaña CBO optimizó una semana contra una señal inflada. Desde el 09/12, Meta y la landing vuelven a coincidir (1.588 contra 1.591).
4. **La fuga principal está después del registro, no en la landing.** Según los debriefs:
   - Calificado → agenda: 8,8% (04/11), 7,5% (16/11), 5,7% (25/11) y 4,9% (02/12).
   - Registro → grupo de WhatsApp: entre 74% y 81%, contra un objetivo de 85%. El 09/12 quedaron afuera 387 registros.
5. **Concentración en un solo creativo.** "El sí fácil" se llevó entre el 77% y el 91% del gasto desde el 25/11. Los dos ángulos que más venden según los debriefs ("Probaste la agenda" y "Sé qué hacer") quedaron casi sin presupuesto.

---

## Limitaciones

- No hay page views propias de GHL. Si se quieren, están en GHL → Funnels → Stats de cada página.
- "Clase fecha" de GHL se pisa cuando alguien se registra a una clase posterior. Las clases viejas quedan algo subcontadas en GHL; para el 04/11 da 6.173 contactos.
- Los cortes comerciales de cada debrief tienen días de maduración distintos. Este reporte mira la captación, no las ventas.
