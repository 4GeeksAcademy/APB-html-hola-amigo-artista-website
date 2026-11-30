# Plan técnico: landing page de Antía Silva

## Objetivo

Construir una landing page de una sola página para presentar a Antía Silva como directora y actriz de teatro, mostrar su trayectoria y próximas presentaciones, y facilitar el contacto. La página reflejará su colaboración con otros artistas sin atribuirle servicios o recursos que no estén confirmados.

## Decisión técnica

Los datos editables vivirán en un archivo JSON y serán la fuente de contenido para la página. Como el sitio no debe ejecutar JavaScript y un HTML estático no puede consumir JSON directamente, un renderizador pequeño en Python estándar leerá el JSON y generará el HTML servido por el proyecto. No se añadirán frameworks ni dependencias de interfaz. El HTML seguirá siendo semántico y los estilos permanecerán en un archivo CSS separado.

## Archivos previstos

- `data/artist.json`: fuente editable de datos de la artista, biografía, creaciones, participaciones, eventos, contacto y perfiles oficiales.
- `index.html`: plantilla HTML semántica con las secciones y metadatos de la página.
- `app.py`: renderizador de servidor que leerá `data/artist.json`, insertará el contenido en la plantilla y emitirá HTML. Usará la biblioteca estándar y escapará correctamente los valores interpolados.
- `styles.css`: estilos responsive mobile-first con Flexbox, estados de foco y preferencias de movimiento reducido.
- `assets/`: fotografías y otros medios autorizados, con nombres descriptivos.

Se aprovechará el mecanismo de previsualización ya existente en `server.py`, que ejecuta `app.py` si está presente. No se modificará el servidor salvo que una comprobación durante la implementación revele un bloqueo concreto.

## Datos de muestra

El JSON incluirá un mock con la estructura que la web necesita para desarrollarse antes de disponer de todos los datos definitivos. Los valores ficticios o pendientes deberán quedar identificados explícitamente como muestra o por confirmar, y nunca se presentarán como hechos de Antía ni se publicarán como información real.

La estructura incluirá, como mínimo:

- Identidad profesional: nombre y roles confirmados.
- Biografía y descripción del enfoque colaborativo.
- Creaciones y obras en las que ha participado, con campos para rol, fecha y lugar.
- Entre 2 y 3 eventos de muestra, con título, fecha, lugar, rol y enlace opcional.
- Imagen y texto alternativo.
- Correo y enlaces a perfiles oficiales.

El renderizador usará el mismo JSON para el contenido visible y los metadatos/datos estructurados que dependan de esos datos. Solo se incluirán en JSON-LD `Person` y metadatos públicos valores confirmados y visibles; los valores de muestra o pendientes se excluirán.

## Pasos principales

1. Confirmar con Antía la biografía, fotografía y permisos, créditos, roles, eventos, correo y perfiles oficiales. Distinguir los datos confirmados de los pendientes.
2. Crear `data/artist.json` con el esquema acordado y datos de muestra claramente identificados para los campos aún sin confirmar.
3. Crear `index.html` con `lang="es"`, estructura semántica, un solo `h1`, navegación interna y las secciones `Hero`, `About`, `Experience` y `Events`.
4. Implementar `app.py` para leer el JSON, renderizar los campos y las tarjetas de eventos, y emitir el HTML. Mantener el marcado estructural en la plantilla, escapar texto interpolado y serializar de forma segura el JSON-LD.
5. Crear `styles.css` con Flexbox y enfoque mobile-first. En escritorio, cada sección principal tendrá al menos la altura del viewport; en pantallas pequeñas podrá crecer para evitar recortes y desbordamiento.
6. Añadir solo medios autorizados bajo `assets/`, con texto alternativo descriptivo si la imagen aporta información o vacío si es decorativa.
7. Verificar la página servida localmente, la visualización responsive, navegación por teclado, enlaces y recursos, y la coherencia del HTML, metadatos y JSON-LD.

## Criterios de aceptación

- La landing contiene header, navegación, Hero, Sobre mí, Trayectoria, Eventos y footer con contacto.
- Los IDs son exactamente `Hero`, `About`, `Experience` y `Events`, y la navegación lleva a las secciones correspondientes.
- `data/artist.json` es la fuente editable de los datos; al cambiar un dato confirmado en el JSON, la página renderizada refleja el cambio sin editar la plantilla ni el CSS.
- El mock distingue claramente los datos de ejemplo y estos no se muestran como hechos confirmados ni se incluyen en metadatos públicos o JSON-LD.
- Eventos presenta entre 2 y 3 tarjetas; los datos reales publicados están confirmados y los enlaces existentes funcionan.
- En escritorio, las secciones ocupan como mínimo el alto del viewport; en móvil, el contenido puede crecer sin quedar cortado ni producir desbordamiento horizontal.
- Se puede navegar con teclado, el foco es visible, la jerarquía de encabezados es correcta, el contraste es suficiente y las imágenes tienen textos alternativos adecuados.
- La página incluye título y descripción únicos, y Schema.org `Person` en JSON-LD válido, sincronizado con información visible y confirmada.
- Se usan HTML semántico y CSS separado con Flexbox; no hay JavaScript ejecutable, frameworks ni dependencias de interfaz añadidas.
- La página se puede previsualizar con el servidor existente y los enlaces y recursos multimedia apuntan a elementos existentes y autorizados.

## Fuera de alcance

- Implementar ahora la landing, el archivo JSON, el renderizador, los estilos o los recursos.
- Añadir JavaScript, frameworks, formularios, páginas adicionales o dependencias nuevas.
- Publicar información biográfica, profesional o de contacto no confirmada por Antía.
