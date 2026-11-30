# Especificación: landing page de Antía Silva

## Objetivo

Crear una landing page de una sola página para presentar a Antía Silva como directora y actriz de teatro, comunicar su trayectoria y facilitar que el público consulte próximas presentaciones y contacte con ella.

La página también debe transmitir su enfoque colaborativo: participa en sus propias obras y crea o dirige obras junto a otros artistas, ayudándoles a desarrollar el proyecto cuando necesitan trabajar el vestuario, encontrar un espacio de ensayo o revisar el guion. Los servicios y el alcance concreto de esa ayuda deben confirmarse con Antía antes de publicarse.

## Alcance

- Una única página con navegación interna entre secciones.
- Presentación de la artista, biografía, trayectoria, próximas presentaciones y contacto.
- Maquetación responsive y accesible.
- Datos de contenido en un archivo JSON editable que la web utiliza como fuente de datos.
- Metadatos de SEO/GEO y datos estructurados Schema.org `Person` mediante JSON-LD.

No se incluyen páginas adicionales, formularios, dependencias, frameworks ni JavaScript ejecutable.

## Estructura y contenido

1. **Header y navegación**
   - Navegación con enlaces a «Sobre mí», «Trayectoria» y «Próximas presentaciones».
   - Los enlaces llevan a las secciones correspondientes mediante los IDs definidos en esta especificación.

2. **Hero (`id="Hero"`)**
   - Mensaje de bienvenida y presentación breve de Antía Silva.
   - Explica de forma clara que es directora y actriz de teatro.
   - Incluye una llamada a la acción hacia la trayectoria, los eventos o el contacto.

3. **Sobre mí (`id="About"`)**
   - Biografía aprobada por Antía y una fotografía autorizada.
   - La imagen incluye texto alternativo descriptivo si aporta información; si es decorativa, usa texto alternativo vacío.

4. **Trayectoria (`id="Experience"`)**
   - Presenta por separado, o con una distinción clara, sus creaciones y las obras en las que ha participado.
   - Incluye los roles, créditos, fechas y lugares disponibles y confirmados.

5. **Próximas presentaciones (`id="Events"`)**
   - Muestra entre 2 y 3 tarjetas de eventos.
   - Cada tarjeta incluye los datos disponibles: nombre de la obra o evento, fecha, lugar, rol de Antía y enlace para información o entradas, si existe.
   - Los datos que aún no se conocen pueden ser ficticios, deben estar en el JSON editable y se identifican visualmente como contenido de muestra.

6. **Footer y contacto**
   - Incluye el correo profesional confirmado y enlaces de contacto o perfiles oficiales confirmados.
   - No muestra datos personales sensibles.

## Requisitos funcionales

- La navegación permite saltar a «Sobre mí», «Trayectoria» y «Próximas presentaciones» desde el header.
- Las cuatro secciones principales tienen exactamente estos IDs: `Hero`, `About`, `Experience` y `Events`.
- La web utiliza como fuente de contenido un archivo JSON editable; los cambios en sus datos se reflejan en la página sin duplicar manualmente el contenido en el HTML.
- La página presenta la actividad de Antía como actriz y directora, y comunica su colaboración con otros artistas sin atribuirle servicios o recursos que no hayan sido confirmados.
- Se muestran entre 2 y 3 presentaciones próximas. Los datos confirmados se presentan como reales; los valores ficticios para datos desconocidos proceden del JSON y se señalan claramente como muestra.
- El correo de contacto abre el cliente de correo mediante un enlace apropiado.

## Requisitos visuales y responsive

- Cada sección principal ocupa como mínimo el alto del viewport en pantallas de escritorio, manteniendo el contenido legible y equilibrado.
- En pantallas pequeñas, las secciones pueden superar el alto del viewport para evitar recortes o contenido inaccesible.
- El diseño se adapta a móviles, tabletas y escritorio sin desbordamiento horizontal.
- El contenido sigue siendo comprensible sin imágenes y al ampliar el texto.

## Accesibilidad

- El documento declara español como idioma principal y usa HTML semántico, incluidos `header`, `nav`, `main`, `section` y `footer` cuando correspondan.
- Hay un único `h1` descriptivo y los encabezados posteriores siguen un orden jerárquico.
- La navegación y los enlaces son utilizables con teclado; el foco es visible.
- El contraste entre texto y fondo es suficiente y la información no depende únicamente del color.
- Las imágenes informativas tienen texto alternativo útil; las decorativas, `alt=""`.
- Los enlaces tienen textos descriptivos y los controles, si se incorporan, tienen etiquetas accesibles.
- Si se añade movimiento mediante CSS, se respeta `prefers-reduced-motion`.

## SEO, GEO y datos estructurados

- La página tiene un título y una descripción únicos, precisos y en español.
- El contenido identifica explícitamente a Antía Silva, su profesión, sus obras, roles, fechas y lugares cuando esa información esté confirmada.
- Los textos son originales, claros y útiles tanto para buscadores como para sistemas de respuesta; no se añaden palabras clave irrelevantes ni texto oculto.
- Open Graph y otros metadatos de redes sociales solo se incluyen con información e imágenes autorizadas.
- Se incorpora JSON-LD con `@type: Person`, limitado a información visible y aprobada. Se pueden usar propiedades como `name`, `jobTitle`, `description` y `sameAs`; esta última solo para perfiles oficiales confirmados.
- El JSON-LD y los metadatos deben coincidir con información visible y confirmada. Los valores ficticios del JSON sirven como contenido de muestra, no se presentan como hechos y se excluyen de datos estructurados y metadatos públicos.

## Fuente de datos

- Los datos de la página se mantienen en un archivo JSON editable, por ejemplo `data/artist.json`.
- Para los campos sin información real disponible se usan valores ficticios de muestra en ese archivo; la web debe leerlos y mostrarlos identificados como demostrativos.
- Los datos confirmados y los ficticios deben poder distinguirse para sustituir después los valores de muestra sin modificar la estructura de la página.

## Restricciones técnicas

- HTML semántico y CSS en archivos separados.
- Flexbox para la organización de los diseños y enfoque responsive desde pantallas pequeñas.
- Sin frameworks, bibliotecas externas ni JavaScript ejecutable.
- No se añaden herramientas de compilación o dependencias innecesarias.

## Criterios de aceptación

- [ ] La landing contiene header, navegación, Hero, Sobre mí, Trayectoria, Eventos y footer con contacto.
- [ ] Los IDs `Hero`, `About`, `Experience` y `Events` están presentes y la navegación del header lleva a las secciones correspondientes.
- [ ] La página consume el JSON editable como fuente de contenido; al cambiar un valor en el archivo, el contenido correspondiente de la web también cambia.
- [ ] En escritorio, cada sección principal ocupa al menos el alto del viewport; en móvil, el contenido puede crecer y no queda cortado ni provoca desbordamiento horizontal.
- [ ] La biografía incluye una foto autorizada y texto alternativo adecuado; la trayectoria diferencia creaciones de participaciones con roles y créditos confirmados.
- [ ] Eventos muestra entre 2 y 3 tarjetas; los datos ficticios para campos desconocidos se cargan desde el JSON y se identifican visualmente como contenido de muestra.
- [ ] El footer contiene el correo profesional confirmado y los enlaces oficiales de contacto disponibles.
- [ ] Se puede navegar por la página con teclado, el foco es visible, los encabezados tienen jerarquía correcta y el contraste es suficiente.
- [ ] La página tiene título y descripción únicos, y el marcado JSON-LD `Person` es válido y coincide solo con información visible y confirmada; excluye los datos ficticios de muestra.
- [ ] El HTML usa etiquetas semánticas, los estilos están separados, el diseño usa Flexbox y no se incorporan frameworks ni JavaScript ejecutable.
- [ ] Los enlaces y recursos multimedia apuntan a elementos existentes y autorizados; no hay información biográfica o profesional inventada.
