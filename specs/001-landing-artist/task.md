# Tareas: landing page de Antía Silva

Marca cada tarea como `- [X]` cuando esté terminada. Todas empiezan pendientes; no se ha implementado ninguna.

## 1. Datos editables

- [X] Definir la estructura de `data/artist.json` para identidad, biografía, foto, trayectoria, eventos, correo y perfiles.
- [X] Añadir al JSON valores ficticios para los datos desconocidos y un indicador explícito para distinguirlos de los datos confirmados.
- [X] Añadir entre 2 y 3 eventos de muestra con título, fecha, lugar, rol y enlace opcional.
- [X] Revisar que los valores de muestra no puedan interpretarse como datos reales de Antía.

## 2. Renderizado de datos

- [X] Crear `app.py` usando la biblioteca estándar de Python para leer `data/artist.json`.
- [X] Renderizar desde los datos la biografía, trayectoria, eventos, contacto y metadatos, sin duplicar esos valores en el HTML.
- [X] Escapar los datos interpolados en el HTML y serializar de forma segura los datos JSON-LD.
- [X] Mostrar una indicación visible junto a los datos ficticios para identificarlos como contenido de muestra.
- [X] Excluir los datos de muestra de metadatos SEO/Open Graph y de Schema.org.
- [X] Comprobar que editar un valor del JSON cambia el contenido renderizado.

## 3. Estructura HTML

- [X] Crear `index.html` como plantilla con `lang="es"` y HTML semántico.
- [X] Añadir header y enlaces de navegación a «Sobre mí», «Trayectoria» y «Próximas presentaciones».
- [X] Crear las secciones con los IDs exactos `Hero`, `About`, `Experience` y `Events`.
- [X] Añadir un único `h1` descriptivo y mantener una jerarquía correcta de encabezados.
- [X] Añadir la llamada a la acción del Hero y el footer con enlace de correo y perfiles disponibles.
- [X] Añadir metadatos de título y descripción en español, utilizando solo información confirmada.
- [X] Añadir JSON-LD `Person` con información confirmada, visible y sincronizada con la página.

## 4. Estilos responsive

- [X] Crear `styles.css` separado del HTML, con reglas mobile-first.
- [X] Maquetar header, contenido, trayectoria, tarjetas de eventos y footer con Flexbox.
- [X] Dar a cada sección principal al menos el alto del viewport en escritorio sin fijar una altura que recorte contenido.
- [X] Adaptar secciones y tarjetas a móvil y tableta sin desbordamiento horizontal.
- [X] Definir contraste suficiente y estilos de foco visibles para navegación por teclado.
- [X] Añadir reglas `prefers-reduced-motion` si se incorpora movimiento.

## 5. Recursos y accesibilidad

- [ ] Añadir únicamente fotografías o recursos autorizados en `assets/`.
- [X] Incluir texto alternativo descriptivo en imágenes informativas y `alt=""` en imágenes decorativas.
- [ ] Comprobar que la página se pueda recorrer con teclado y que los enlaces tengan textos descriptivos.
- [ ] Revisar lectura con un lector de pantalla, landmarks y orden de encabezados.
- [X] Confirmar que el contenido sigue siendo legible al ampliar el texto y sin depender de las imágenes.

## 6. Verificación

- [X] Validar que `data/artist.json` sea JSON válido y que incluya de 2 a 3 eventos.
- [X] Previsualizar la página con `python3 server.py` y confirmar que `app.py` se ejecuta correctamente desde el servidor existente.
- [X] Probar los enlaces de navegación, correo, perfiles y eventos; confirmar que los recursos enlazados existen.
- [ ] Revisar el diseño en escritorio, tableta y móvil, sin contenido cortado ni desplazamiento horizontal.
- [X] Comprobar que los valores ficticios se identifican visualmente y no aparecen en metadatos ni JSON-LD.
- [X] Revisar que el JSON-LD sea válido y no contenga información no confirmada.
- [X] Confirmar que no se añadieron frameworks, dependencias, bibliotecas externas ni JavaScript ejecutable.
