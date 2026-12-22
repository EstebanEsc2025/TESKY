# Tesky v2 — rediseño de la página de producto y sistema de acentos

Fecha: 2026-12-22 · Tema de trabajo: "Tesky v2" (`gid://shopify/OnlineStoreTheme/169441886437`), copia sin publicar del tema en vivo.
Vista previa: `https://nimbret.com/?preview_theme_id=169441886437`

## Qué pidió el dueño

- Página de producto mejor que la de Clevercel: precio, colores y opciones a la mano.
- Menos "verdosa": acentos complementarios y degradados.
- Basarse en Laws of UX y en los principios de UI de Figma.

## Color

| Papel | Valor | Dónde |
|---|---|---|
| Base | Navy `#0B1026` | Texto, pie, botones secundarios |
| Acción principal | Lima `#C6FF3D` | Solo "Comprar ahora", "Ver celulares", "Lo quiero" y el resaltado del titular |
| Acento complementario | Violeta `#6B4EFF` → azul `#2F7BFF` | Crédito, íconos, franjas, pasos, club |
| Oferta | Naranja `#FFB347` → coral `#FF7A59`, texto navy | Ahorro de contado, sello de oferta, título de Hot picks |
| Fondo de marca | Degradado radial violeta profundo → navy | Portada, Hot picks, "Cómo pagar", encabezados |

El lima queda como un solo punto de atención por pantalla (efecto Von Restorff). Todos los textos sobre degradado se revisaron para contraste: navy sobre naranja y blanco sobre violeta.

## Página de producto: orden y por qué

1. Sellos (oferta con porcentaje, "Nuevo y sellado", red) — atención selectiva: lo que decide en un vistazo.
2. Marca y nombre.
3. Precio grande con el anterior tachado al lado, ahorro de contado, nota de impuestos y envío incluido — jerarquía y proximidad: todo lo del precio junto.
4. Tarjeta "Llévalo a cuotas" con borde degradado y botón "Pide tu cupo" que lleva el equipo ya escrito al formulario — región común; reduce pasos (goal-gradient).
5. Color y memoria en botones grandes de 48 px, seleccionado en navy — ley de Fitts y de Jakob (mismo patrón que la competencia).
6. "Comprar ahora" (lima, 54 px) y debajo cantidad + agregar al carrito en contorno — una acción principal, la otra secundaria (ley de Hick).
7. Entrega en tres tarjetas, promesa, ficha técnica en parejas (chunking), descripción.
8. Barra fija inferior con precio y compra — Fitts: al alcance del pulgar.

## Qué mejora frente a Clevercel

- Envío incluido visible junto al precio (ellos: "envío calculado al finalizar").
- Ahorro de contado en pesos y en porcentaje.
- Crédito con varias entidades en una sola tarjeta, con el equipo prellenado.
- Barra de compra fija y WhatsApp a un toque.

## Sin verificar

- "Comprar ahora" y el cambio de variante no se han probado en vivo: la tienda no permite comprar hasta activar pagos y envío.
