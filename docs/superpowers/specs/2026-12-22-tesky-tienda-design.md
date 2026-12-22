# Tesky — tienda online de celulares a crédito: documento de diseño

Fecha: 2026-12-22 · Estado: pendiente de aprobación del dueño

## 1. Intención y porqué

Convertir la tienda Shopify existente (hoy "Nimbret", un intento de dropshipping) en **Tesky**: la tienda online del negocio familiar de celulares y tecnología que lleva 12 años en Facatativá. Las ventas en el local están difíciles; la tienda online debe llevar el negocio a toda Colombia **sin exigir capital por adelantado**, porque el inventario y los proveedores ya existen y el crédito lo pone una financiera.

Quien compra: personas de ingresos medios y bajos, sobre todo fuera de Bogotá, que entran desde el celular (muchas veces desde un anuncio o un enlace de WhatsApp), que no pueden pagar de contado y cuya duda principal es "¿me aprueban?" y "¿esta tienda es real?".

## 2. Metas, no-metas y anti-metas

**Metas**
- Que en un celular, en menos de 5 segundos, se entienda: celulares nuevos, a cuotas, envío gratis, tienda real con 12 años.
- Que la cuota mensual sea la protagonista, no el precio de contado.
- Que el cliente tenga siempre un camino a un humano (WhatsApp).
- Que el dueño pueda cambiar productos, precios, banners y textos desde el editor de Shopify sin tocar código.
- Costo mensual de apps cercano a cero al lanzar.

**No-metas (por ahora)**
- Plan retoma / compra de usados, marketplace con otros vendedores, app móvil, blog con muchas guías, programa de puntos.
- Crédito propio de Tesky (el riesgo lo asumen las financieras).
- Venta fuera de Colombia.

**Anti-metas (sería un fracaso aunque funcione)**
- Parecer una tienda de dropshipping genérica o una plantilla sin alma.
- Prometer cuotas, aprobaciones, tasas o tiempos de entrega que no se cumplen. Nada de urgencia falsa (contadores inventados, "25 personas viendo esto").
- Una página pesada o lenta en datos móviles.
- Reseñas inventadas.

## 3. Lo que existe hoy (hallazgos)

- Tienda Shopify plan Basic, nombre "Nimbret", dominio nimbret.com, moneda **USD**, zona horaria Nueva York, país Colombia.
- 1 producto (almohada de cuello), 1 colección, 1 pedido, 3 clientes. 4 temas (el publicado es "Nimbret v3").
- Políticas y páginas en inglés, escritas para dropshipping.
- Repositorio vacío. Logos de Tesky guardados en `brand/`.
- Financiación actual del local: **PayJoy y Krediya** (crédito con el equipo como garantía; se activa con el equipo en la mano). El dueño puede tramitar además **Sistecrédito, Addi y Sumas**.

## 4. Lo aprendido de la competencia

Analizadas: Clevercel, Ulefone Colombia, Refurbi, Artezcom (código real, vista móvil, 22-dic-2026).

**Se toma**
- Refurbi: cuota mensual junto al precio en tarjeta y ficha; página "¿Cómo quieres pagar?"; varios financiadores con el mensaje "si uno no te aprueba, otro sí"; promesa numerada en la ficha.
- Artezcom: combo equipo + accesorios; reseñas con estrellas y conteo de reseñas de Google; WhatsApp flotante; sello "factura electrónica"; "avísame cuando llegue".
- Clevercel: botón de compra fijo en móvil; fila de íconos de confianza bajo la portada; tabla comparativa; pie legal con NIT y consulta de IMEI.

**Vacíos que Tesky ocupa**
1. Envío gratis real en todos los celulares (los demás cobran o ponen mínimo).
2. Contraentrega fuera de Bogotá.
3. Celulares **nuevos** de gama media y baja a crédito (Xiaomi, Samsung A, Motorola, Tecno, Honor…); la competencia está en reacondicionados o Apple premium.
4. "Conoce tu cupo antes de comprar": pre-solicitud de crédito sin llegar al pago.
5. Confianza local: 12 años, local físico, fotos reales, gente real.
6. Experiencia móvil completa: navegación inferior + compra fija + WhatsApp.

## 5. Enfoques considerados

| Enfoque | Qué es | A favor | En contra |
|---|---|---|---|
| **A. Tema nuevo sobre base oficial de Shopify (elegido)** | Partir de un tema gratuito moderno de Shopify (familia Horizon; Dawn como respaldo) en una copia nueva, y construir encima el sistema visual de Tesky y secciones propias | Carrito, pago, variantes y accesibilidad ya probados; todo editable desde el editor; sin costo; rápido | Hay que disciplinarse para que no "se note" la base |
| B. Tema escrito 100 % desde cero | Cada archivo propio | Control total, mínimo peso | Semanas extra rehaciendo carrito, filtros, búsqueda; más errores; mismo resultado visible |
| C. Tema premium de pago (Concept, Ella, Canopy) | Comprar el tema que usa la competencia | Muchas funciones listas | USD 300–400; pesado (Refurbi ~1 MB de HTML); se vería igual a ellos |
| D. Tienda "headless" a medida | Frontend propio conectado a Shopify | Libertad absoluta | Costo de hosting y mantenimiento; el dueño no podría editar; desproporcionado |

**Elegido: A.** El dueño dejó el "cómo" en manos del constructor; A da el efecto "desde cero" que pidió (nada del tema Nimbret se reutiliza) sin gastar capital y manteniendo lo crítico estable. *(Decisión del constructor.)*

## 6. Sistema visual

**Marca**
- Navy `#0B1026` (fondo principal de marca), lima `#C6FF3D` (acento), blanco `#FFFFFF`.
- Derivados *(decisión del constructor)*: navy elevado `#151B3A` para tarjetas sobre navy; gris tinta `#5B6178` para texto secundario; gris niebla `#F3F4F8` para fondos claros; borde `#E3E5EE`; rojo de error `#E5484D`; verde éxito = lima oscurecida `#5E8F00` para texto sobre blanco.
- Regla de contraste: la lima **nunca** lleva texto blanco ni va como texto sobre blanco. Lima = fondo de botones y sellos con texto navy, o detalle sobre navy.
- El corte diagonal de la "k" del logo es el motivo gráfico: bordes en diagonal en banners, sellos de cuota con esquina cortada, separadores, flecha de los botones.

**Tipografía** *(decisión del constructor)*
- Títulos y precios: **Archivo** en sus anchos expandidos y pesos 700–900, la más cercana de uso libre a las letras del logo (grotesca ancha y pesada). Alojada dentro del tema (un solo archivo variable, subconjunto latino).
- Texto: **Inter** o la fuente del sistema para peso mínimo. Cifras tabulares en precios y cuotas.
- Escala móvil: título de portada 34–40 px, títulos de sección 24 px, texto 16 px, mínimo absoluto 13 px.

**Carácter**
- Portada y bloques de marca en navy con lima; zonas de compra (listados, ficha, carrito) en blanco/niebla para que las fotos de producto respiren y se lea fácil al sol.
- Tarjetas con radio 16 px (eco del ícono de app), sombras casi nulas, mucho aire.
- Movimiento sobrio: entradas suaves al hacer scroll, cifra de cuota que "cuenta" al cambiar el plazo, micro-rebote al agregar al carrito. Todo se apaga con "reducir movimiento".
- Fotografía: producto sobre fondo limpio; el local y las personas, reales (fotos que aporta el dueño). Nada de fotos de stock de gente sonriendo.

## 7. Estructura del sitio

**Encabezado (móvil):** barra de anuncio rotativa (envío gratis · paga a cuotas · 12 años en Faca) → logo, buscador, carrito. Menú en panel lateral.

**Navegación inferior fija (móvil):** Inicio · Categorías · Crédito · Carrito · WhatsApp. Se oculta en el checkout. En la ficha de producto la reemplaza la barra de compra.

**Categorías:** Celulares (por marca y por rango de cuota) · Accesorios (forros, vidrios, cargadores, cables) · Audio · Relojes y bandas · Tecnología · Ofertas.

### 7.1 Inicio (orden en móvil)
1. **Portada**: fondo navy, titular tipo "Tu celular nuevo, a cuotas y con envío gratis", equipo destacado con sello "desde $X/mes", dos botones: "Ver celulares" y "Conoce tu cupo".
2. **Fila de confianza** (4 íconos, desliza): Envío gratis a toda Colombia · Paga a cuotas · Garantía · 12 años en Facatativá.
3. **Compra por cuota**: fichas "hasta $80 mil/mes", "$80–150 mil", "más de $150 mil". *(Idea propia: nadie de la competencia deja comprar por presupuesto mensual.)*
4. **Marcas** (carrusel de logos).
5. **Más vendidos** (tarjetas con cuota).
6. **¿Cómo quieres pagar?**: tarjetas por método (Addi, Sistecrédito, Sumas, PayJoy/Krediya en tienda o con asesor, contraentrega, PSE/tarjeta) con una línea cada una y enlace a la página de crédito.
7. **Combo listo**: equipo + forro + vidrio + cargador con ahorro visible.
8. **Somos reales**: foto del local, "12 años en Facatativá", mapa, horario, botón "Cómo llegar", botón de WhatsApp.
9. **Reseñas** (reales, cuando existan; al lanzar, este bloque se oculta o muestra reseñas de Google del local si las hay).
10. **Comparador** de 3–4 equipos populares.
11. **Preguntas frecuentes** (acordeón): crédito, envíos, garantía, contraentrega.
12. **Club Tesky**: captura de correo/WhatsApp a cambio de un beneficio definido por el dueño.
13. **Pie**: razón social, NIT, dirección, enlaces legales, enlace a la SIC, consulta de IMEI, medios de pago.

### 7.2 Listado de categoría
- Dos columnas en móvil. Tarjeta: foto, marca, nombre, memoria, **"desde $X/mes"** destacado, precio de contado debajo, sello "Envío gratis".
- Filtros en panel inferior: marca, rango de precio, rango de cuota, memoria, RAM, 5G. Fichas de filtro rápido arriba.
- Orden: más vendidos, menor cuota, novedades.

### 7.3 Ficha de producto
1. Galería deslizable con puntos; zoom al tocar.
2. Marca, nombre, estrellas (si hay reseñas).
3. **Bloque de precio**: cuota "desde $X/mes" grande + precio de contado + "Envío gratis incluido".
4. **Calculadora de cuotas**: se elige financiera y plazo, muestra cuota estimada, cuota inicial si aplica y la leyenda legal ("valor aproximado, sujeto a aprobación y a la tasa de la entidad").
5. Variantes: color (muestras) y memoria (fichas).
6. Entrega: "Llega entre el [fecha] y el [fecha] a [ciudad]" *(estimado por tabla de ciudades que define el dueño)* · "Recoge hoy en Faca".
7. **Promesa Tesky** numerada: nuevo y sellado · IMEI registrado y homologado · garantía · factura · envío asegurado.
8. **Llévalo completo**: forro, vidrio y cargador con casilla para sumar al carrito en un toque.
9. Acordeones: características, qué trae la caja, envío, garantía y retracto.
10. Reseñas con foto.
11. Relacionados y vistos recientemente.
- **Barra fija inferior**: cuota + botón lima "Comprar" + ícono de WhatsApp con mensaje prellenado con el nombre del equipo.
- Sin existencias: "Avísame cuando llegue".

### 7.4 Carrito (panel lateral)
- Barra de progreso de envío gratis (para pedidos solo de accesorios).
- "Protege tu equipo": accesorios compatibles sugeridos según lo que hay en el carrito.
- Resumen con envío = Gratis, medios de pago, botón de pago y botón "Finalizar por WhatsApp".

### 7.5 Página "Crédito / ¿Cómo pagar?"
- Explica cada opción en 3 pasos, requisitos (cédula, cuota inicial, etc.) y para quién conviene.
- Mensaje central: "Si una no te aprueba, otra sí puede".
- **Formulario "Conoce tu cupo"**: nombre, cédula, celular, ciudad, equipo de interés, cuota inicial disponible, autorización de tratamiento de datos. Llega al equipo de Tesky, que responde por WhatsApp.

### 7.6 Otras páginas
- **Nuestra tienda**: historia, fotos, mapa, horarios, WhatsApp, cómo llegar.
- **Rastrea tu pedido**, **Contacto**, **Preguntas frecuentes**.
- **Página 404 y búsqueda vacía** con accesos útiles.

## 8. Reglas de negocio

**Crédito**
- En línea (aprobación automática al pagar): las financieras que el dueño logre activar entre Addi, Sistecrédito y Sumas. La tienda se diseña para funcionar con una, dos o las tres, y con ninguna (ver §12).
- PayJoy y Krediya: se ofrecen como "con asesor": el cliente deja sus datos o escribe por WhatsApp y el equipo define si se puede activar a distancia o solo en el local. **No se promete en la web que PayJoy/Krediya funcionan con envío hasta confirmarlo con cada entidad.**
- La cuota mostrada es siempre un estimado con su leyenda. Los plazos y tasas de la calculadora son datos editables por financiera, no cifras fijas en el código.
- **De dónde sale "desde $X/mes"** *(decisión del constructor)*: de un **plan de referencia** único configurable en los ajustes del tema (financiera, plazo, tasa y cuota inicial). Con ese plan se calcula y se guarda en cada producto un valor "cuota desde", que es el que usan tarjetas, filtros y orden. Mientras el dueño no haya confirmado un plan de referencia real con una financiera, **no se muestra ninguna cifra de cuota**: las tarjetas dicen "Paga a cuotas", y el filtro y la sección "Compra por cuota" quedan ocultos. Nunca se publica una cuota inventada.
- **Formulario "Conoce tu cupo"** *(decisión del constructor)*: usa el formulario nativo de Shopify; llega al correo de la tienda y queda guardado como cliente con etiqueta "solicitud-credito". El equipo responde por WhatsApp. El texto promete respuesta "en horario de atención", sin minutos concretos, hasta que el dueño defina un tiempo. La cédula no se envía a terceros ni a herramientas de publicidad.

**Envío gratis**
- Celulares y equipos: el costo del envío se suma al precio y se muestra "Envío gratis".
- Accesorios solos *(decisión del constructor: un forro de $20.000 no puede absorber un envío de $12.000)*: envío gratis desde un monto mínimo que define el dueño, o gratis si van con un equipo. Esto además empuja la venta de accesorios junto al celular.

**Otros pagos:** pasarela local (tarjetas, PSE, Nequi), contraentrega donde la transportadora lo permita, recogida en el local.

**Catálogo:** solo productos que el local tiene o consigue con su proveedor en el plazo prometido. Cada celular lleva datos estructurados: marca, memoria, RAM, pantalla, batería, cámara, 5G, colores, qué trae la caja.

## 9. Políticas (todas nuevas, en español, ley colombiana)

Borradores redactados por el constructor para revisión del dueño; **no sustituyen la revisión de un abogado o contador**.
- **Garantía**: garantía legal (Ley 1480 de 2011), plazo según fabricante/proveedor, cómo se tramita, qué no cubre.
- **Retracto**: 5 días hábiles en ventas a distancia y con financiación (art. 47, Ley 1480), condiciones del producto.
- **Reversión del pago** (art. 51).
- **Cambios y devoluciones**, **Envíos** (tiempos por zona, transportadoras, qué pasa si no hay nadie).
- **Privacidad y tratamiento de datos** (Ley 1581 de 2012), con autorización expresa en formularios.
- **Términos y condiciones**, incluidas las condiciones de la financiación con terceros.
- Datos del comercio, enlace a la SIC.

## 10. Venta adicional y demanda

- Combos (app gratuita Shopify Bundles) y accesorios sugeridos en ficha y carrito (hecho en el tema, sin app).
- Reseñas con foto (app Judge.me, plan gratis), pedidas por correo después de la entrega.
- **Correos** (Shopify Email y automatizaciones de Shopify, gratis hasta el cupo mensual incluido; Klaviyo queda para después):
  1. Bienvenida (3 correos: quiénes somos, cómo funciona el crédito, más vendidos).
  2. Carrito y pago abandonado (1 h, 24 h, 72 h; el segundo recuerda las cuotas).
  3. Post-compra (confirmación con cara humana, guía de primeros pasos, accesorios, pedido de reseña).
  4. Vistos sin comprar.
  5. Recompra a los 10–12 meses ("renueva tu equipo").
  6. Boletín de lanzamientos y ofertas.
- Plantillas de correo con el sistema visual de Tesky.
- Medición: Google Analytics 4, píxel de Meta y de TikTok con eventos de compra; catálogo conectado a Meta/Google.
- SEO base: títulos y descripciones por producto y categoría, datos estructurados de producto y de negocio local, mapa del sitio, redirecciones de las URL viejas de Nimbret.

## 11. Calidad

- Diseñado primero a 360–390 px; luego tablet y escritorio.
- Objetivo de rendimiento en móvil: contenido principal visible en menos de 2,5 s en 4G; imágenes adaptables y carga diferida; sin librerías pesadas.
- Accesibilidad AA: contraste, botones de mínimo 44 px, foco visible, textos alternativos, navegable con teclado.
- Todo en español de Colombia, pesos sin decimales ("$1.299.900").
- Se construye en un tema **sin publicar**; el dueño lo revisa con enlace de vista previa y solo se publica con su aprobación.

## 12. Fases

1. **Cimientos**: tema nuevo, sistema visual, encabezado, pie, navegación inferior.
2. **Vender**: inicio, listado, ficha, carrito, con productos de muestra realistas.
3. **Confianza y crédito**: página de crédito y formulario de cupo, nuestra tienda, preguntas frecuentes, políticas.
4. **Crecer**: combos, reseñas, correos, medición, SEO.
5. **Lanzamiento**: catálogo real, pagos y financieras activas, pedido de prueba, publicación.

Las fases 1–4 se pueden construir sin esperar a las financieras: donde falte una entidad, el bloque muestra "Solicita tu crédito con un asesor" (WhatsApp/formulario).

## 13. Lo que solo el dueño puede hacer o decidir

**Bloquea desde la fase 2** (productos, precios y cuotas necesitan pesos):
1. Cambiar la moneda de la tienda a COP y la zona horaria a Bogotá (puede requerir soporte de Shopify por el pedido existente). Si Shopify no lo permite, el plan cambia a abrir una tienda nueva y mover el dominio y el plan allí.

Bloquean el **lanzamiento**, no la construcción:
2. Dominio de Tesky (comprarlo y conectarlo).
3. Datos legales: razón social, NIT, dirección exacta del local, teléfono/WhatsApp, horarios.
4. Tramitar Addi, Sistecrédito y/o Sumas, y la pasarela de pagos; confirmar con PayJoy y Krediya si permiten venta a distancia.
5. Lista de productos con precios, existencias y fotos; costo real de envío para sumarlo al precio.
6. Transportadora(s), ciudades con contraentrega y tiempos de entrega.
7. Garantía que da cada proveedor/marca.
8. Fotos reales del local y del equipo.
9. Qué hacer con el producto, pedido y clientes de Nimbret (propuesta: archivar el producto; no borrar nada).
10. Beneficio del Club Tesky y monto mínimo de envío gratis para accesorios.
11. Tamaño del catálogo y quién mantiene las existencias al día (los locales venden las mismas unidades). Hasta definirlo, la tienda confirma disponibilidad antes de despachar.
12. Facturación: si el negocio ya emite factura electrónica DIAN y con qué sistema, y si es responsable de IVA. Hasta confirmarlo, la web no muestra el sello de "factura electrónica".
13. Precio en línea frente a precio en el local. Propuesta del constructor: quien recoge en Faca recibe un descuento igual al costo del envío, para que el vecino no pague más que en el mostrador.

## 14. Queda a criterio del constructor

Nombres de secciones y archivos del tema, tema base exacto dentro de la familia elegida, íconos, textos de interfaz, animaciones concretas, estructura de metacampos, productos de muestra, redacción inicial de todos los textos (el dueño corrige).
