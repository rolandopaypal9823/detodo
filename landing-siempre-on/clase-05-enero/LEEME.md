# Clase del martes 5 de enero de 2027, 19:00 hs (Argentina) · primera clase del año

**V1: solo fechas y links (lo de siempre).** Sale de las landings A y B del 22/12 con `build-desde-22dic.py`.

| Archivo | Qué es |
|---|---|
| `index-popup.html` | Variante A. `UTM_CLASE: 'clase-ene05-a'`. |
| `index-popup-b.html` | Variante B. `UTM_CLASE: 'clase-ene05-b'`. |
| `index-popup-v2-critica.html` | **V2**: la A después de 10 rondas de crítica. `UTM_CLASE: 'clase-ene05-a2'`. Detalle en `CRITICAS-V2.md`. |

**Qué cambió respecto del 22/12:**
- Fecha: `FECHA: '2027-01-05'`. Los textos de fecha que trae el HTML de base dicen martes 5 de enero.
- UTMs: `clase-ene05-a` y `clase-ene05-b`.
- Clave del aviso de entrada: `nfm_aviso_05ene`, para que vuelva a aparecer a quien lo vio el 22/12.
- "Última clase del año" pasa a "primera clase del año" en el título de la pestaña, la etiqueta, la cuenta regresiva, el botón fijo, el aviso y el quiz. El 5/1 ya no es la última.
- Cierre y "Para quién": "no pagues el precio de este año" pasa a "de 2026", y "Este año lo sostuviste" pasa a "En 2026 lo sostuviste", porque el 5/1 "este año" ya es 2027.
- **Título de la B:** "Diseñá tu sistema de neurociencia antes de empezar 2027" pasa a "en la primera semana de 2027", porque 2027 ya empezó.
- Nada más: el resto del copy, el quiz (etapa y equipo palabra por palabra) y los forms quedan igual.

**Grupos de WhatsApp:**
- **A y B (high ticket):** https://go.wha.link/clase-05-01-ht. Es el botón de la thank you y el link del calendario.
- **C (low ticket):** https://go.wha.link/clase-05-01-lt. La thank you lo muestra cuando la persona viene de la etapa C: la landing guarda `nfm_etapa=C` en el navegador, o se le puede pasar `?etapa=C` en la URL.

**Thank you:** `nfm-clase-paga/thankyou-registro-sin-popup.html`, regenerada desde `thankyou-oto.html`. Bloque para GHL: `entregas-ghl/thx-05ene-bloque-ghl.html`.

**Bloques para GHL:**
- `entregas-ghl/landing-05ene-bloque-ghl.html` (A);
- `entregas-ghl/landing-05ene-B-bloque-ghl.html` (B);
- `entregas-ghl/landing-05ene-V2-bloque-ghl.html` (V2).

**Ojo en GHL:**
- **Redirección del form de la etapa C:** el form "FORM etapa c" (`w6wTjXjcIScDip8GuVBr`) tiene que redirigir a la misma thank you. Si no, la C no ve el link de low ticket. Para no depender del navegador, se puede poner la URL de la thank you con `?etapa=C` al final.
- **Split test:** dejar el split test A/B al 50/50.

**Thank you separadas (las que van en GHL):**

| Página | Grupo de WhatsApp | Bloque para GHL | Qué form redirige acá |
|---|---|---|---|
| `thankyou-ab.html` | https://go.wha.link/clase-05-01-ht | `entregas-ghl/thx-05ene-AB-bloque-ghl.html` | Form principal (`kLh5onxCgHdGDA10c8NU`), etapas A y B |
| `thankyou-c.html` | https://go.wha.link/clase-05-01-lt | `entregas-ghl/thx-05ene-C-bloque-ghl.html` | "FORM etapa c" (`w6wTjXjcIScDip8GuVBr`) |

Cada una lleva un solo grupo fijo, sin depender de la etapa que guarde el navegador. Se generan con `build-thx-ab-c.py`.

**En GHL:**
1. Crear dos páginas de thank you y pegar en cada una su bloque.
2. En el form principal, poner como redirección la thank you de A/B.
3. En "FORM etapa c", poner como redirección la thank you de C.

La thank you única (`thx-05ene-bloque-ghl.html`), que cambia de grupo según la etapa, queda como respaldo.

**Calendario:** `calendario-clase-05-ene.md` (link de Google Calendar) y `calendario-clase-05-ene.ics`.

**Pendiente:** cargar el link de Zoom de esta clase en zoom-nfm.netlify.app (A y B) y en zoom-nfm-lt.netlify.app (C).
