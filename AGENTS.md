# Instrucciones del proyecto

Este repositorio contiene el sitio web personal de una directora y actriz de teatro. El sitio debe presentar su trayectoria, proyectos, funciones y contacto con claridad, accesibilidad y respeto por la información aprobada por la artista.

## Tecnologías y estructura

- Usa HTML semántico para la estructura y el contenido.
- Mantén los estilos en archivos CSS separados del HTML.
- Usa Flexbox para organizar los diseños y constrúyelos con enfoque responsive, empezando por pantallas pequeñas.
- No uses frameworks, bibliotecas externas ni JavaScript ejecutable.
- Evita añadir dependencias o herramientas de compilación que no sean necesarias.
- Usa nombres descriptivos y mantén la estructura sencilla.

## Diseño responsive

- Asegúrate de que el sitio funcione en móviles, tabletas y escritorio.
- Evita el desbordamiento horizontal y conserva la legibilidad al ampliar el texto.
- No dependas de imágenes para comunicar información esencial.

## Accesibilidad

- Define el idioma del documento con `lang="es"` y mantén una jerarquía correcta de encabezados.
- Usa regiones semánticas como `header`, `nav`, `main` y `footer` cuando correspondan.
- Asegura que los enlaces sean utilizables con teclado y tengan un indicador de foco visible.
- Añade texto alternativo descriptivo a imágenes informativas y `alt=""` a las decorativas.
- Mantén contraste suficiente y no comuniques información solo mediante color.
- Usa textos de enlace descriptivos y asocia etiquetas con los campos de formulario.
- Si incorporas movimiento con CSS, respeta la preferencia `prefers-reduced-motion`.

## SEO y GEO

- Incluye un título y una descripción únicos y precisos en cada página.
- Usa un solo `h1` descriptivo por página y organiza el resto con encabezados jerárquicos.
- Escribe contenido original, claro y verificable sobre su trayectoria, obras y actividad profesional.
- Explicita nombres, fechas, lugares y roles cuando sean relevantes; no inventes datos.
- Añade metadatos Open Graph solo con información confirmada.
- Usa URLs descriptivas y enlaces internos claros.
- Evita palabras clave irrelevantes, texto oculto y afirmaciones no verificadas.

## Schema.org

- Añade datos estructurados que correspondan al contenido visible; usa `Person` cuando sea adecuado para presentar a la artista.
- Usa propiedades apropiadas, como `jobTitle`, y agrega `sameAs` solo para perfiles oficiales confirmados.
- Mantén los datos estructurados sincronizados con la página y usa JSON-LD con tipo `application/ld+json` cuando sea conveniente.
- No añadas datos estructurados para información que no aparezca o no esté confirmada en el sitio.

## Contenido y medios

- Conserva la voz y los datos biográficos aprobados por la artista.
- No inventes créditos, premios, fechas, citas ni información de contacto.
- Usa imágenes y textos con permiso de publicación e incluye créditos cuando corresponda.
- No publiques datos personales sensibles.

## Revisión antes de entregar

- Comprueba que los enlaces y las rutas de imágenes apunten a recursos existentes.
- Revisa el HTML, el diseño en móvil y los aspectos básicos de accesibilidad.
- Mantén los cambios centrados en los requisitos del sitio.