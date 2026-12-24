# Plan de trabajo — catálogo real, pagos, correo y videos

Fecha: 2026-12-24. Pedido del dueño: borrar las muestras, cargar los celulares reales con imágenes, características
y precios, mostrar el ahorro frente al mercado, incluir el envío en el precio, captar correos con 5 % y hacer los
5 videos que faltan. Regla nueva: la tienda vende **solo celulares** (sin accesorios, audio ni relojes).

## Ciclo 1 · Datos (hecho)
- [x] Pasar la lista de la asesora a `data/catalogo.json` (95 productos, 134 variantes) y anotar las dudas de precio.
- [x] Investigar cada modelo: características, imagen oficial y precio en otras tiendas (`data/investigacion/*.json`).
- [x] Guiones para normalizar imágenes y armar el catálogo (`scripts/catalogo/`).

## Ciclo 2 · Tienda
- [x] Quitar accesorios: productos de muestra, categorías y menú.
- [x] Cargar los productos reales en Shopify, publicarlos y borrar los 8 celulares de muestra (93 publicados; la tablet quedó creada sin publicar).
- [x] Categoría "iPhone" y "Recomendaciones de la semana" variadas por marca, con Apple primero.
- [x] Categoría "iPhone de exhibición".

## Ciclo 3 · Tema (copia "Tesky v6", sin publicar)
- [x] Inicio solo de celulares: iPhone primero, recomendaciones de la semana, 8 marcas, compra por presupuesto, iPhone de exhibición.
- [x] Página de producto con tres formas de pago: de contado, a cuotas (Addi, Alocrédito) y financiado (PayJoy, Krediya). Medios de pago: tarjeta de crédito, Nequi, Daviplata.
- [x] Sello y aviso para equipos de exhibición; nota del precio de referencia.
- [x] Ventana de bienvenida con descuento (apagada hasta tener el código).
- [ ] Publicar con el sí del dueño.

## Ciclo 4 · Correo y retención
- [ ] Crear el código del 5 % (faltan: nombre del código, desde cuándo y quién puede usarlo).
- [ ] Activar la ventana, correos de carrito abandonado y bienvenida.

## Ciclo 5 · Videos 6 a 10
- [ ] Con modelos, imágenes y precios reales; cada uno con CTA y prompt de edición.

## Ciclo 6 · Configuración
- [ ] Pagos, Addi, envío a Colombia, recogida en el punto físico, idioma, WhatsApp, políticas.

## Reglas de precio (provisionales, un parámetro cada una)
- Precio web = precio de la tienda + envío (flete base $15.000 + seguro del 1 % del valor, redondeado hacia arriba a $5.000).
- Precio en otras tiendas = el menor precio que hoy paga un comprador en una tienda grande o la oficial; con su fuente y fecha. Si no hay fuente, no se muestra ahorro.
