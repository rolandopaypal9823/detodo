# Clase de presentación de Hackea tu Vida · lunes 14/12, 19 h (Argentina)

| Archivo | Qué es |
|---|---|
| `index-a.html` | La landing actual (`/hackea-tu-vida-registro`), tal cual se publicó. |
| `index-b.html` | Versión B: la misma estructura que la landing del webinar, con el tema y la marca del libro. |

## Qué cambia en la B

Misma secuencia que la landing del webinar:

1. Barra fija arriba con la cuenta regresiva.
2. Hero en tarjeta azul: Nico y Pieri, el título con la promesa, el nombre de la clase, la fecha con la hora local y el botón.
3. Cinta de prensa.
4. Para quién es y para quién no.
5. Quiénes dan la clase.
6. La escalera: qué vas a ver en la clase.
7. El libro: tapa, cifras y la frase de las pestañas.
8. Cierre con el botón y la fecha.
9. Botón fijo abajo en celular.
10. Popup con el formulario de GHL.

**Marca del libro:** azul y crema de la tapa, el verde como botón (con texto azul), Montserrat y Bebas Neue.

**Título:** "Por qué vivís a mil y tu mente sigue andando a las 3 de la mañana." En la A el título era "Sumate a la clase del lunes 14."

**Arreglos de la auditoría:**
- tiene `og:image`;
- idioma `es-AR`;
- el logo muestra el texto si la imagen no carga;
- "Conocé a Pieri" abre en otra pestaña;
- se sacaron las repeticiones de "a mil" y "3 de la mañana".

**Lo que no cambia:** el número de ejercicios y las bios quedan igual que en la A.

## Formulario y medición

- **Formulario:** el mismo de GHL, "Registro Landing Hackea tu Vida" (`cyOhkQqCvXblBUyvKcxJ`).
  - El src se arma al abrir el popup y le pasa al form los UTM de la página y `variante=b`.
  - Así, en GHL se puede separar a los registrados de la A y de la B.
- **Pixel:** el mismo (1203017011123382), solo PageView.
  - El registro lo manda GHL como CompleteRegistration.
  - Este formulario no tiene que mandar Lead.
- **Webhook de visitas (n8n):** el mismo de la A, ahora con `variante: "b"`.

## Cómo cargarla en GHL

1. En el paso de `/hackea-tu-vida-registro`, crear una variante con "Create Split Test" y repartir 50/50.
2. Pegar en un elemento de Custom Code todo lo que está entre «DESDE ACÁ EMPIEZA» y «HASTA ACÁ» de `index-b.html`.
3. En la configuración de la página, cargar título, descripción e imagen para compartir (los mismos del `<head>`), el favicon y el idioma.

## Pendientes

- **og:image:** hoy usa la foto de Nico y Pieri en webp. Lo ideal es un JPG de 1200x630 con la tapa y los autores.
- **Política de privacidad:** falta el link en el pie. Está marcado en el código.

Probado en Chromium headless, en celular (390 px) y escritorio (1366 px): sin errores ni scroll horizontal, el popup abre y el form recibe los UTM. Desde el entorno de prueba no cargan el logo ni el form, porque los servidores de GHL están bloqueados ahí; hay que verlos en la página publicada.
