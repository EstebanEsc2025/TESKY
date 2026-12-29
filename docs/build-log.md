# Bitácora de construcción — plan: docs/superpowers/plans/2026-12-22-tesky-tienda.md

Ruling: la bitácora vive en este archivo y no en el espacio de trabajo de scripts — el trabajo ocurre en los servidores de Shopify, no en git — si falla, se pierde el formato automático de registro, no el contenido.
Ruling: la verificación por tarea es validación JSON + captura móvil revisada (lo que define el plan), no pruebas unitarias — un tema Liquid no tiene corredor de pruebas en el entorno de Shopify — costo: errores de lógica solo se ven en captura.
Pre-flight: tk-cuota (Tarea 5) la consumen Tareas 6 y 7; tk-whatsapp-link (Tarea 2) la consumen 4, 6, 7; ajustes tk_* (Tarea 1) los consumen todas. Sin conflictos.

## Estado al 2026-12-22

Tema de trabajo: "Tesky" `gid://shopify/OnlineStoreTheme/169439920357` (copia de Helio / Horizon 4.5.0), sin publicar.
Vista previa: `https://nimbret.com/?preview_theme_id=169439920357`

Task 1: complete — paleta, tipografías (Archivo + Instrument Sans), radios, logo, favicon, ajustes "Tesky", `assets/tk-base.css`.
Task 2: complete — barra de anuncios, encabezado, pie, navegación inferior, enlace de WhatsApp. Menús `tesky-principal` y `tesky-pie`.
Task 3: complete salvo reglas automáticas — 10 metacampos `tesky.*`, 7 colecciones, 14 productos de muestra (etiqueta `muestra`).
Task 4: complete salvo comparador y combo — inicio con portada, confianza, presupuesto (oculto), más vendidos, marcas, cómo pagar, accesorios, local, preguntas, club.
Task 5: complete — listado a 2 columnas en móvil con cuota y envío gratis en la tarjeta.
Task 6: complete — ficha de producto con cuota, calculadora (apagada), entrega, llévalo completo, promesa, ficha técnica, barra fija de compra. Pruebas de la fórmula: 5/5.
Task 7: complete, sin verificar en vivo — extras del carrito (envío gratis, accesorios, WhatsApp). No se pudo probar agregar al carrito: la tienda reporta todos los productos como no disponibles (ver abajo).
Task 8: complete — páginas crédito (con "Conoce tu cupo"), nuestra tienda, preguntas frecuentes, rastrea tu pedido. Falta `contacto` y `garantia`.
Task 9: pendiente — requiere el sí del dueño para sobrescribir las 6 políticas en inglés.
Task 10: pendiente — correos, reseñas, combos, SEO, medición.
Task 11: pendiente — pasada final y revisión independiente.

Ruling: los archivos del tema se escriben en `theme/` y se suben con `themeFilesUpsert` por URL del repositorio — la herramienta de edición de Shopify limita la velocidad — costo: el repositorio debe ser público para que Shopify lea los archivos.
Ruling: 10 archivos del primer lote existen solo en el tema de Shopify y no en `theme/` (tk-base.css, tk-announce, tk-bottom-nav, tk-hero, tk-trust-strip, tk-products, tk-cuota, tk-icon, tk-product-card, tk-whatsapp-link, más cambios a settings_*, stylesheets.liquid, _product-card.liquid y cart-summary.liquid) — se escribieron antes del cambio de método — costo: para editarlos hay que traerlos primero del tema; los ajustes posteriores van en `assets/tk-extra.css`.
Ruling: los textos visibles propios van como ajustes de sección con valor por defecto en español, no en archivos de idioma — el idioma principal de la tienda sigue en inglés — costo: los textos nativos del tema (Filter, Sold out, Unavailable) salen en inglés hasta que el dueño cambie el idioma.
Ruling: encabezado blanco con logo navy en vez de encabezado navy — el tema usa un solo logo fuera del modo transparente — costo: menos presencia de marca arriba; la portada navy lo compensa.
Ruling: menús nuevos en vez de editar `main-menu` y `footer` — esos menús los usa la tienda Nimbret en vivo — costo: ninguno.
Ruling: "Llévalo completo" agrega cada accesorio con su propio botón, no con casillas enviadas junto al celular — no se puede interceptar el formulario del tema sin acoplarse a su código — costo: un toque más por accesorio.
Ruling: productos relacionados con el carrusel de Tesky sobre "Más vendidos", no con recomendaciones de Shopify — la sección nativa exigía una tarjeta estática completa — costo: no son personalizados por producto.
Ruling: imágenes de muestra ilustradas y rotuladas "IMAGEN DE MUESTRA", precios ilustrativos — no hay lista de productos ni fotos del dueño — costo: hay que reemplazarlas antes de lanzar.
Ruling: colecciones creadas vacías/manuales, sin reglas automáticas por tipo o marca — la API nueva de colecciones exige otra estructura — costo: el dueño debe agregar productos a mano hasta que se configuren las reglas.
Ruling: productos de muestra publicados en la tienda en línea — la vista previa los necesita — costo: también son visibles en nimbret.com/collections/all con el tema actual.

Hallazgo: la tienda devuelve `available: false` para todos los productos, incluida la almohada de Nimbret con 20 unidades; `checkoutApiSupported` es falso, no hay billeteras ni marcas de tarjeta, y Colombia no está entre los países de envío. Causa probable: no hay medio de pago activo y/o no hay zona de envío para Colombia. Mientras tanto los botones dicen "Agotado"/"Unavailable".

## 2026-12-22 (segunda tanda)

- El dueño publicó el tema Tesky: ahora es el tema en vivo. Las escrituras por GraphQL quedan bloqueadas; se edita con la herramienta de temas y cada cambio espera `theme_publish` con el sí del dueño.
- Almohada de Nimbret archivada (autorizado por el dueño).
- Task 9: bloqueada — la conexión no tiene permiso `write_legal_policies`. Textos en `docs/politicas.md` para pegar en Configuración → Políticas.
- Nuevo: sección `tk-hot-picks` en el inicio (colección "Más vendidos") y sello de ahorro `tk-save` en tarjeta, ficha y Hot picks. Guardado, pendiente de publicar. Verificado solo con un boceto local del CSS: la captura de Shopify no carga el CSS de secciones nuevas sin publicar.
- Precios de comparación de muestra en 5 celulares para mostrar el ahorro de contado.

Ruling: el ahorro "de contado" usa el precio de comparación de Shopify (precio anterior tachado) — es el campo nativo y se actualiza con las variantes — costo: el precio tachado debe ser un precio real de venta; si no lo es, la publicidad sería engañosa ante la SIC.
Ruling: Hot picks toma la colección "Más vendidos" y "Los más vendidos" pasa a "Todos los celulares" — evitar dos carruseles iguales — costo: ninguno.

## 2026-12-22 (tercera tanda)

- Hot picks y ahorro de contado publicados y verificados en la tienda.
- Páginas `garantia` y `contacto` creadas. Textos de correos en `docs/emails.md`. Lista de lanzamiento en `docs/lanzamiento.md`.
- Final review: revisor independiente sobre `theme/`. Sin críticos. 5 importantes corregidos y guardados (pendientes de publicar): "Avísame" cuando está agotado; texto de envío distinto para accesorios; ahorro calculado sobre una sola variante; textos de crédito sin prometer envío ni "solo con tu cédula"; franja lima del encabezado de página más angosta en móvil. Verificación: comprobaciones de texto en los archivos; sin prueba visual porque no se han publicado.
- Menores corregidos de paso: condición de fichas, título vacío en preguntas, variante en el mensaje de WhatsApp del carrito, botones de 44 px, texto de Hot picks, tamaño de subtítulos en páginas de texto.

Final: minor (deferred): las tres fichas de presupuesto enlazan a la misma colección sin filtrar (sección oculta hoy).
Final: minor (deferred): `strip_html` + `escape` muestra entidades literales en descripciones de colección.
Final: minor (deferred): `tk-extra.css` carga desde el pie; los bloques de producto pueden pintar un instante sin esos estilos.
Final: Ruling: la validación de "Conoce tu cupo" usa los avisos nativos del navegador con texto en español, no mensajes en línea — bloquea el envío igual — costo: el aviso se ve distinto en cada navegador.
Final: Ruling: sin verificar en vivo el cambio de variante en calculadora y barra de compra, ni la reacción del carrito al agregar accesorios — la tienda no permite agregar al carrito hasta que haya pagos y envío — costo: puede haber un desfase al cambiar de variante.
- Correcciones de la revisión publicadas y verificadas en la tienda en vivo (textos de anuncios, confianza, pasos de crédito, envío de accesorios, ahorro por variante, franja de 64 px, subtítulos de 22 px, sin títulos vacíos ni errores de Liquid). "Avísame" no se pudo ver: no hay número de WhatsApp configurado.

## 2026-12-22 (cuarta tanda): Tesky v2

- Estudio de lawsofux.com y de los principios de UI de Figma; decisiones en `docs/diseno-v2.md`.
- Copia de trabajo "Tesky v2" `gid://shopify/OnlineStoreTheme/169441886437` para previsualizar con datos reales y subir archivos por URL.
- Nuevos bloques: `tk-pdp-badges`, `tk-credit-card`, `tk-buy-now`; `tk-price-box` reescrito; `templates/product.json` reordenado; sistema de acentos añadido al final de `assets/tk-extra.css`; formulario de cupo prellena el equipo desde `?equipo=`.
- Imágenes de muestra regeneradas sin franja lima (afecta también al tema en vivo).
Ruling: copia del tema en vez de editar el tema en vivo — permite ver el resultado real antes de publicar y subir por URL — costo: el identificador del tema cambia al publicar v2; el tema "Tesky" anterior queda como respaldo.
- "Tesky v2" publicado como tema en vivo con el sí del dueño y verificado en nimbret.com (inicio, producto, listado y crédito responden sin errores; sellos, tarjeta de crédito, "Comprar ahora" y el nuevo sistema de color presentes). El tema "Tesky" anterior queda sin publicar como respaldo. Tema de trabajo a partir de ahora: `gid://shopify/OnlineStoreTheme/169441886437`.

## 2026-12-22 (quinta tanda): Tesky v3

- El dueño rechazó Hot picks y la página de producto de v2. Plan nuevo en `docs/diseno-v3.md`.
- Copia de trabajo "Tesky v3" `gid://shopify/OnlineStoreTheme/169443033317`.
- Nuevo: `snippets/tk-product-card` (tarjeta única), `blocks/tk-buybox` (interruptor De contado / A cuotas), `blocks/tk-buy-actions`, `sections/tk-sticky-buy` y `sections/tk-hot-picks` reescritos, `tk-card-cuota` con botón, sistema v3 al final de `assets/tk-extra.css`. Eliminados `tk-buy-now` y `tk-credit-card`; `tk-price-box` queda sin uso.
- Verificado en la vista previa real: interruptor cambia panel, botón y barra fija; "Pide tu cupo" abre `/pages/credito?equipo=…#cupo` con el campo prellenado; sin desbordes ni errores de Liquid.
Ruling: se quitan el violeta y el naranja añadidos en v2 y queda un solo degradado azul — el dueño pidió aplicar las correcciones del video — costo: menos variedad de color; el lima vuelve a pesar más.
Ruling: Material 3 se leyó renderizando la página en el navegador; no se pudieron leer las medidas exactas de la pestaña de especificaciones — costo: radios y espaciados son decisión propia, no los de Material.
- v3, imagen y movimiento: portada reescrita (`sections/tk-hero.liquid`, ahora en el repositorio) con imagen y video de Higgsfield; nueva sección `tk-cats`; logos de PayJoy y Krediya en `tk-buybox` y `tk-pay-methods`. Video subido a Archivos de Shopify por carga preparada. Verificado en la vista previa en móvil y escritorio.
Ruling: Higgsfield se usó solo para la portada (1 imagen y 1 video) y 4 imágenes de categoría — un solo momento de movimiento rinde más que varios — costo: el resto de la tienda sigue sin fotos reales hasta que el dueño las aporte.
- "Tesky v3" publicado como tema en vivo con el sí del dueño y verificado en nimbret.com: portada con video, 4 categorías, interruptor de pago, botón principal, tarjeta única en inicio, producto y listado, y logos de PayJoy y Krediya en producto, inicio y crédito. Sin errores de Liquid en las cinco páginas revisadas. Temas "Tesky" y "Tesky v2" quedan sin publicar como respaldo. Tema de trabajo: `gid://shopify/OnlineStoreTheme/169443033317`.

## 2026-12-22 (sexta tanda): Tesky v4

- Copia de trabajo "Tesky v4" `gid://shopify/OnlineStoreTheme/169443459301`.
- Titular de portada restaurado a "Tu celular nuevo, a cuotas y con envío gratis" con "a cuotas" resaltado en lima (pedido expreso del dueño).
- Video de portada: mejorado con Higgsfield a 1440 × 1920 y servido a 1080 × 1440 (932 KB) como archivo del tema (`assets/tk-hero.mp4`). Antes el navegador tomaba la versión de 480p de Shopify. Imagen de respaldo regenerada a 1200 px.
- Verificado en la vista previa: `videoWidth` 1080, `videoHeight` 1440, titular correcto en móvil y escritorio.
Ruling: el video en alta va como archivo del tema y no como video de Archivos — Shopify limita sus versiones a 1080 px de alto — costo: para cambiarlo hay que reemplazar el archivo en el editor de código o dejar vacío el campo y usar el selector de video normal.
- "Tesky v4" publicado como tema en vivo con el sí del dueño y verificado en nimbret.com: titular con "a cuotas" resaltado, video reproduciéndose a 1080 × 1440, sin errores en inicio, producto, listado y crédito. Temas "Tesky", "Tesky v2" y "Tesky v3" quedan como respaldo. Tema de trabajo: `gid://shopify/OnlineStoreTheme/169443459301`.

## 2026-12-22 (séptima tanda): Tesky v5

- Copia de trabajo "Tesky v5" `gid://shopify/OnlineStoreTheme/169443885285`.
- Fila de confianza (`sections/tk-trust-strip.liquid`, ahora en el repositorio): en celular es una cinta que se desplaza sola en bucle, 5 segundos por promesa, y se pausa al tocarla. En pantallas de 990 px o más queda fija; con "reducir movimiento" pasa a cuadrícula de 2 columnas.
- Verificado en la vista previa: la cinta avanzó 116 px en 3 segundos, 4 promesas más su copia para el bucle, sin desborde horizontal; en escritorio sin animación; con movimiento reducido en cuadrícula.
Ruling: se añade un segundo elemento en movimiento (antes solo el video) — lo pidió el dueño porque la fila no se descubría — costo: algo más de movimiento en la portada; es lento y se pausa al tocar.
- "Tesky v5" publicado como tema en vivo con el sí del dueño y verificado en nimbret.com: la cinta de confianza avanza sola en celular, también en "Nuestra tienda"; portada y video sin cambios; sin errores ni desborde. Tema de trabajo: `gid://shopify/OnlineStoreTheme/169443885285`. Los temas anteriores quedan como respaldo.

## 2026-12-23 · Textos de formas de pago

- Pedido del dueño: Tesky vende "a cuotas, financiado o de contado". Se cambiaron los textos del tema que enumeran las formas de pago: barra de anuncios, franja de confianza, texto de Hot picks, pestaña de crédito de la página de producto ("A cuotas o financiado"), línea de crédito de las tarjetas, fila de formas de pago de la entrega, pregunta frecuente de inicio, producto y página de preguntas, título de la página de crédito y descripción del pie.
- Hecho sobre el tema en vivo (Tesky v5) con `theme_bash` y guardado con `theme_commit`: queda como versión guardada, sin publicar hasta que el dueño diga que sí.
- No se tocó: el titular del inicio ("a cuotas y con envío gratis", pedido expreso del dueño) ni el ahorro que se calcula con los precios reales ("Ahorras $X pagando de contado", "−13 %").
- `config/settings_data.json` (solo en Shopify): `tk_installments_text` pasa a "A cuotas o financiado".
- Revisado en captura de celular: inicio y página de producto, sin desbordes; la pestaña cabe en una línea.
- Observado: la tienda ya se llama Tesky y está en pesos (COP). Los productos siguen saliendo "Agotado".
- Publicado con el sí del dueño ("Publicar Tesky v5"). Comprobado en la tienda en vivo, en pantalla de celular: inicio, producto, crédito y preguntas frecuentes muestran los textos nuevos, sin "con descuento" ni "Paga a cuotas", sin errores de Liquid y sin desborde horizontal.

## 2026-12-24 · Catálogo real, solo celulares y tema v6

- **Lista de la asesora** → `data/catalogo.json`: 95 productos, 134 variantes. Dudas de precio y de memoria en `data/ajustes.json` y al final de `docs/catalogo/precios.md`.
- **Investigación** (6 grupos por marca, `data/investigacion/`): características de sitios oficiales, 95 imágenes oficiales y precios de otras tiendas leídos el 24 de diciembre de 2026. Las imágenes se centran en lienzo blanco de 1200 px con `scripts/catalogo/imagenes.py`; no se altera el equipo.
- **Reglas de precio** (`scripts/catalogo/construir.py`), provisionales hasta que el dueño las confirme:
  - Precio web = precio de la tienda + envío (flete base $15.000 + seguro del 1 %, redondeado hacia arriba a $5.000).
  - Precio en otras tiendas = el menor precio que hoy paga un comprador en tienda oficial o gran superficie. Se descartan vendedores externos de marketplace, productos agotados, combos y diferencias mayores al 40 %. Solo se muestra si supera al precio web en 3 % o más.
  - Resultado: 42 de 133 variantes muestran ahorro (37 productos). En 21 variantes otra tienda vende más barato que Tesky; no se muestra ahorro y quedan listadas para revisar.
- **Carga en Shopify**: la carga masiva está bloqueada por el conector, así que se hizo con `productSet` en 12 tandas de 8 (`scripts/catalogo/lotes.py`). Verificación automática contra el catálogo público (`scripts/catalogo/verificar.py`): 93 publicados, 93 correctos en título, marca, tipo, etiquetas, variantes, precio, precio de referencia e imagen.
- **No publicados**: la tablet Redmi Pad 2 (creada, sin publicar, porque la tienda es solo de celulares) y el Xiaomi 17 (precio ilegible en la lista).
- **Borrado** a pedido del dueño: los 14 productos de muestra y las colecciones accesorios, audio, relojes y tecnología. Menú principal: iPhone, Celulares, iPhone de exhibición, Ofertas, Crédito, Nuestra tienda.
- **Colecciones nuevas**: iPhone (nuevos) e iPhone de exhibición. "Más vendidos" pasó a llamarse "Recomendaciones de la semana": 2 de Apple, 2 de Samsung y 1 de Xiaomi, Motorola, Honor y ZTE, los de mayor ahorro verificado de cada marca, con Apple primero.
- **Tema "Tesky v6"** (copia sin publicar, id 169502900453):
  - Inicio: iPhone, recomendaciones de la semana, marcas (iPhone primero), presupuesto, iPhone de exhibición, todos los celulares, formas de pago, tienda, preguntas, correo. Sin accesorios.
  - Producto: tres pestañas (de contado, a cuotas, financiado), nota con la fuente del precio de referencia, sello "De exhibición" y aviso de que no es nuevo ni sellado, sin "Llévalo completo".
  - Formas de pago según el dueño: tarjeta de crédito, Nequi, Daviplata, Addi, Alocrédito, PayJoy, Krediya. Se quitaron Sistecrédito, Sumas, PSE y contraentrega de los textos.
  - Formulario de cupo con selector de forma de pago, precargado desde la página de producto.
  - Ventana de bienvenida con descuento (`sections/tk-popup.liquid`), apagada hasta crear el código. Probada: abre a los segundos configurados, cierra, no reabre y no sale en la página de crédito.
  - Interruptor en el botón principal para mandar "A cuotas" al pago cuando Addi o Alocrédito estén activos en el checkout.
- **Comprobado en la copia v6 (celular)**: orden de secciones, tarjetas de cada fila, tres pestañas y sus botones, formulario precargado, páginas de iPhone, exhibición, marca, presupuesto y ofertas, sin errores de Liquid ni desbordes.
- **No comprobado**: compra real (no hay pagos activos; todo sigue saliendo "Agotado"), y la ventana de bienvenida con un código real.
- **Costo**: no se gastaron créditos de Higgsfield en este ciclo.
- **Publicado Tesky v6** con el sí del dueño ("Publicar Tesky v6"). Comprobado en vivo, en celular: orden del inicio (iPhone primero, recomendaciones con Apple al frente), sin accesorios ni "Hot picks", medios de pago nuevos, 12 enlaces de menú y pie sin errores, tres pestañas en producto, páginas de iPhone, exhibición, crédito y preguntas sin errores de Liquid ni desbordes. Catálogo: 93 publicados, 93 correctos. La ventana del 5 % sigue apagada.

## 2026-12-24 · Android en el inicio, dos formas de pago y Cash 24/7 (tema v7)

- Regla del envío incluido confirmada por el dueño: $15.000 + 1 %.
- Colección automática **Android** (marca distinta de Apple y tipo Celular), publicada. Menú principal: iPhone, Android, iPhone de exhibición, Ofertas, Crédito, Nuestra tienda.
- Corrección del dueño: solo hay **de contado** y **financiado**; la financiera aliada es la que da las cuotas según el estudio. Se quitó la pestaña "A cuotas" y todos los textos que la trataban como forma aparte (barra de anuncios, franja de confianza, tarjetas, preguntas frecuentes, página de crédito, formulario, pie).
- Financieras: Android → Addi, Alocrédito, PayJoy, Krediya. iPhone (todo producto de marca Apple, nuevos y de exhibición) → solo Cash 24/7.
- Inicio: fila "Android" debajo de "Recomendaciones de la semana".
- Queda "a cuotas" únicamente en el titular del inicio, que el dueño pidió conservar.
- Copia **Tesky v7** (id 169504932069). Comprobado en celular: orden del inicio, dos pestañas, Cash 24/7 en iPhone 17 y en un iPhone de exhibición, cuatro financieras en un Samsung, botón "Pide tu estudio" que lleva al formulario con el equipo y la forma de pago, página de crédito, colección Android sin iPhone, sin errores de Liquid ni desbordes.
- Tropiezo: Shopify rechazó en silencio el bloque de pago por una etiqueta de ajuste demasiado larga (81 caracteres). Con etiquetas cortas entró. Conviene mantenerlas por debajo de unos 50.

## 2026-12-24 · WhatsApp, cotización por WhatsApp y tema v8

- WhatsApp Business de la tienda: 310 860 1042 (ajuste global `tk_whatsapp_number` = 573108601042). Con eso se encienden todos los botones de WhatsApp que ya existían.
- Botón flotante de WhatsApp en todas las páginas (`sections/tk-wa-float.liquid`); en producto el mensaje nombra el equipo. En celular queda por encima de la barra inferior.
- Financiado: el botón de la página de producto ("Cotiza tu financiación") abre WhatsApp con el equipo y la memoria elegidos. La página de crédito abre WhatsApp y deja el formulario como alternativa.
- Addi y Alocrédito: "Con asesor" (son financiación, no pago directo).
- **Incidente:** al publicar Tesky v7 la tienda quedó mostrando otra vez tres pestañas (con la de "Financiado" descolgada). Causa: en v7 se mezclaron dos vías de edición; la herramienta `theme_bash` guardó una copia del tema antes de que entrara el archivo corregido, y al publicar repuso esa copia vieja. Duró desde la publicación de v7 hasta la de v8. Corrección: se volvió a subir el archivo y se sincronizó la copia de trabajo (`rebase`) antes de publicar.
- **Regla desde ahora:** si en un tema se usa `theme_bash`, después de cualquier subida por URL hay que ejecutar `rebase` y comprobar el archivo dentro de `theme_bash` antes de publicar.
- **Publicado Tesky v8** (id 169505685733) con autorización previa del dueño. Comprobado en vivo en celular: fila Android, dos pestañas, Cash 24/7 en iPhone nuevo y de exhibición, cuatro financieras en Android, botón flotante, enlaces de cotización con equipo y memoria, etiquetas "Con asesor", sin errores de Liquid ni desbordes. Catálogo: 93 publicados, 93 correctos.

## 2026-12-24 · Colores, formulario de financiación, WhatsApp, logos y ventana del 5 % (tema v9)

Pedido del dueño en 18 puntos. Hecho:

- **Catálogo:** colores oficiales por modelo (6 investigaciones por marca: 95 productos, 328 colores, 301 fotos oficiales por color; `data/colores.json`, `data/imagenes/c/`). Cada producto tiene ahora las opciones Color y Memoria (478 variantes) y la foto cambia con el color. No se usaron fotos con marca de agua. Colores que no se pudieron confirmar en Colombia quedaron fuera (`data/ajustes.json`, "colores_fuera").
- **Precios corregidos por el dueño:** iPhone 18 Pro Max y iPhone 15 Pro de exhibición estaban al revés; iPhone 14 de exhibición 128 GB en $1.660.000; Xiaomi 17 en $3.190.000 (producto creado y publicado). Tablet Redmi Pad 2 publicada.
- **Tropiezos de la carga:** un lote devolvió "Bad Gateway" y no se aplicó (se reenvió en lotes más pequeños). En 4 productos Shopify copió a variantes nuevas el precio de referencia de la variante anterior; ahora `lotes.py` envía siempre `compareAtPrice`, también cuando es nulo. `construir.py` ya no mezcla los archivos de colores con la investigación de características. Verificación final: 95 publicados, 95 correctos.
- **WhatsApp:** glifo oficial (`snippets/tk-wa-icon.liquid`); mensaje del botón flotante "Hola muy buenos días, equipo Tesky, tengo una duda con:" más el nombre del equipo en producto; se quitó WhatsApp de la barra inferior (ahora "Tienda") y de la barra fija de compra. Se corrigió además que el botón de financiación abría WhatsApp dos veces (pestaña nueva y la misma pestaña).
- **Enlace "roto":** reproducido. WhatsApp se niega a cargar dentro de un marco aislado (la vista previa del editor de Shopify u otra vista incrustada): ERR_BLOCKED_BY_RESPONSE. En la tienda abierta normalmente funciona; comprobado en teskycell.com.
- **Financiado:** el botón abre un formulario en la misma página (nombre, cédula, celular, correo, ciudad, cuota inicial opcional, autorización de datos). Al enviarlo se abre WhatsApp con el equipo, color, memoria y los datos, y el formulario de contacto de Shopify manda el correo a la tienda. La parte del correo no se pudo probar: la verificación contra robots de Shopify (hCaptcha) bloquea navegadores automáticos.
- **Órdenes:** un tema no puede crear órdenes. Opciones documentadas en `docs/pendientes.md`.
- **Logos:** fichas uniformes de Cash 24/7, Addi, Alo Credit, PayJoy y Krediya en producto, inicio y crédito. "Alocrédito" pasó a llamarse "Alo Credit", como dice su logo.
- **Ventana del 5 %:** código BIENVENIDO5 creado (5 %, todos los productos, un uso por cliente, desde hoy, sin vencimiento; nombre e inicio confirmados por el dueño). Se abre a los 90 segundos de visita contando entre páginas; ya no se abre al bajar ni al mover el cursor. En la página de entrada, al tocar "atrás" pide confirmar ("Sí, me pierdo la oferta"). Siempre tiene equis. Riesgo avisado: Google y las plataformas de anuncios pueden penalizar páginas que dificultan salir; hay interruptor para apagarlo.
- **Contacto:** correo, dirección (Cra. 2 # 6-10, leída del enlace de Maps del dueño), horario (lunes a domingo, 9 a. m. a 7 p. m.) y TikTok en el pie; dirección puesta también en la ubicación de Shopify.
- **TikTok:** imagen vertical `brand/tiktok/tesky-tiktok-vertical.png`; guía `docs/marketing/tiktok-ads.md`; la tienda emite los eventos `tesky_financiacion` y `tesky_whatsapp`.
- **Publicado Tesky v9** (id 169524330725) con autorización del dueño. Después se corrigió y publicó el enlace "Tienda" de la barra inferior, que apuntaba a una página inexistente. Comprobado en vivo: inicio, cuatro productos, formulario, logos, barra inferior, páginas principales, sin errores de Liquid ni desbordes.
- **Regla de despliegue aplicada:** después de cada subida por URL se ejecutó `rebase` en `theme_bash` y se revisó el archivo antes de publicar. Las etiquetas de ajuste tipo `url` no admiten valor por defecto: Shopify rechaza el archivo en silencio.
- Las pruebas automáticas seguidas hicieron que la tienda respondiera 429 unos minutos; conviene espaciarlas.

## 2026-12-24 · Videos 6 a 10 y políticas

- Videos 6 a 10 hechos (detalle en `docs/marketing/formatos.md`, sección 13). 129 créditos; saldo 1.213.
- Políticas reescritas en `docs/politicas.md`: solo celulares y tabletas, equipos nuevos y de exhibición con su garantía legal (un año y tres meses si no se indica otra, artículo 8 de la Ley 1480), de contado o financiado con las cinco financieras, precio de otras tiendas como referencia con fecha, color sujeto a confirmación, código de bienvenida, datos que pide el formulario de financiación y su paso por WhatsApp, datos de contacto reales. Se quitaron accesorios y contraentrega.
- `shopPolicyUpdate` sigue denegado (falta el permiso `write_legal_policies`). Se dejó `docs/politicas-para-pegar.html` con un botón Copiar por política.
- Páginas Garantía y Contacto actualizadas en la tienda (`pageUpdate`) y comprobadas en vivo.
- Corregida y publicada, con el sí del dueño, la respuesta "¿Tiene garantía?" del producto, que decía "Todos los equipos son nuevos". Comprobado en vivo en un iPhone de exhibición y en un Samsung.
- Observado: siguen publicadas dos páginas de Nimbret (`customer-stories` y `contact`). No se tocaron.
- El dueño pegó las seis políticas (comprobado por la API: texto nuevo, en español). Con su sí se ocultaron las páginas `customer-stories` y `contact` de Nimbret; siguen en el administrador, sin publicar.
- Textos que seguían en inglés, traducidos en el tema en vivo y publicados con el sí del dueño (comprobado en vivo: sin inglés ni errores en error 404, carrito, categorías, contacto, inicio y producto): página de error 404 ("No encontramos esta página", botón "Ver celulares"), carrito ("Carrito", "También te puede interesar", "Ver todos"), lista de categorías, botón "Enviar" de contacto y página de contraseña. Estos archivos solo existen en Shopify, no en `theme/` del repositorio. La plantilla de la almohada de Nimbret (`product.cervical-traction-pillow.json`) sigue en inglés y sin uso.
- Observado y sin tocar: la colección "Home page" (`frontpage`, de Nimbret, 1 producto) sigue publicada y aparece en `/collections` con su nombre en inglés.
- El dueño pidió ocultar la colección "Home page". `publishableUnpublish` está bloqueado por la política de seguridad de la conexión; no se buscó otra vía. Queda para hacerlo en el administrador. El tema no usa esa colección.

## 2026-12-24 · Garantía de 12 y 6 meses, y hojas de personaje de Amy y Kevin

- El dueño quitó la colección "Home page" del canal en línea y definió la garantía: 12 meses los equipos nuevos y 6 los de exhibición.
- Garantía en la tienda: página Garantía actualizada y en vivo; sello "Garantía 12 meses" o "Garantía 6 meses" bajo el título del producto, línea en "La promesa Tesky" y respuestas de preguntas frecuentes, guardados en el tema en vivo y pendientes de publicar. La garantía sale de ajustes del tema según la etiqueta `exhibicion`, no de un dato por producto. La política de reembolso quedó reescrita en `docs/politicas.md` y en la página para pegar; el dueño debe volver a pegar solo esa.
- Hojas de personaje de Amy y Kevin: ver `docs/marketing/formatos.md`, sección 14, y `brand/personajes/`.

## 2026-12-26 · La tienda ya vende: causa real del "Agotado", envío, recogida, WhatsApp y tema v10

- El dueño activó Bold como pasarela. Los productos seguían "Agotado".
- **Causa real del "Agotado":** la tienda usa envío por mercados (`MARKET_DRIVEN_SHIPPING_ACTIVE`) y el mercado COL no tenía envío (`delivery.shipping: null`). Los perfiles de envío clásicos no cuentan en ese modo. Se arregló con `marketUpdate`: envío activo, opción de tarifa fija "Envío gratis" en $0 y la ubicación "Tesky Facatativá" como origen. Sin la ubicación de origen la opción no surtía efecto. La explicación anterior (faltan medios de pago) estaba equivocada.
- Comprobado en vivo: 0 de 44 tarjetas con "Agotado", botón "Comprar ahora", y pantalla de pago con dirección de Colombia: "Envío gratis · A toda Colombia · GRATIS", pago con Bold, total correcto. No se hizo un pago real.
- Perfil de envío clásico: se dejó también en $0 (no afecta mientras el envío sea por mercados).
- Recogida en tienda activada en la ubicación (24 horas, con instrucciones).
- WhatsApp: no se reprodujo el fallo en un navegador normal (computador, Android, iPhone). Se cambió igual el comportamiento para hacerlo más resistente: en celular los enlaces abren en la misma pestaña; en computador abren WhatsApp Web sin la página intermedia; el formulario de financiación ya no intenta abrir WhatsApp solo (los navegadores bloquean ventanas que no nacen de un toque, y las pruebas automáticas no lo mostraban porque no bloquean ventanas): al enviar muestra "Falta un paso", con botón "Abrir WhatsApp", "Copiar mensaje" y el número.
- Exhibición: sello "Batería 85 %" y línea "Condición de batería: 85 %", dato del dueño. Los colores dependen del proveedor (nota ya existente).
- Garantía de 12 y 6 meses publicada (v9) y **Tesky v10** publicado (id 169615360229) con la autorización del dueño en su mensaje. Catálogo: 95 de 95 correctos.
- TikTok Ads: en Shopify no está instalado el canal de TikTok. Guía completa en `docs/marketing/tiktok-ads.md`.

## 2026-12-29 · Video 11: Día de Reyes

- Anuncio de temporada de 27,6 segundos con Amy y Kevin. Detalle en `docs/marketing/formatos.md`, sección 15.
