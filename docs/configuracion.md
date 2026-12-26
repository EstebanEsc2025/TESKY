# Configuración de la tienda — revisión del 2026-12-24

Base del administrador: `https://admin.shopify.com/store/0cxy-z7gjsm-v5`

## Lo que ya está bien
- Nombre de la tienda: Tesky. Moneda: pesos colombianos. Idioma principal: español. Impuestos incluidos en el precio.
- Zona de envío para Colombia creada, con dos tarifas "Estándar" ($14.951 y $0).

## Lo que falta (del dueño, en el administrador)
| Tema | Estado hoy | Qué hacer | Página |
|---|---|---|---|
| Pagos | Sin medios de pago activos; por eso todo sale "Agotado" | Activar una pasarela colombiana (tarjetas, PSE) y, si se quiere, contraentrega como pago manual | `/settings/payments` |
| Addi | No instalado | Tener cuenta de comercio con Addi y conectar su app o pasarela con las credenciales que Addi entrega | `/settings/payments` |
| Envío | Queda una tarifa de $14.951 | Dejar solo la tarifa de $0, porque el envío ya va dentro del precio | `/settings/shipping` |
| Recogida en tienda | Sin configurar; la ubicación no tiene dirección | Poner la dirección del local en la ubicación y activar "Recogida local" | `/settings/shipping` y `/settings/locations` |
| Zona horaria | Nueva York | Cambiar a Bogotá | `/settings/general` |
| Correo de la tienda | Es el de Nimbret | Poner el correo de Tesky | `/settings/general` |
| Políticas | Siguen las de Nimbret, en inglés (Estados Unidos, China) | Pegar los textos de `docs/politicas.md` | `/settings/legal` |
| WhatsApp | Sin número en el tema | Dar el número para activar los botones | — |
| Correos de carrito abandonado | Sin revisar | Activar el correo automático de pago abandonado | `/settings/checkout` |

## Lo que se necesita del dueño para terminar la página

| Qué | Para qué |
|---|---|
| Número de WhatsApp de ventas | Encender los botones de WhatsApp; hoy "Pide tu estudio" solo llega por formulario al correo |
| Correo de la tienda | Recibir las solicitudes de estudio y los pedidos (hoy llegan al de Nimbret) |
| Dirección exacta y horario del local | Página de la tienda, recogida y pie de página |
| Código del 5 %: nombre, desde cuándo y si es un uso por cliente | Encender la ventana de bienvenida |
| Logos de Cash 24/7, Addi y Alocrédito, y sus nombres exactos | Mostrarlos como ya se muestran PayJoy y Krediya |
| Garantía en meses, equipos nuevos y de exhibición | Mostrarla en cada producto |
| Estado de los iPhone de exhibición (batería, caja, accesorios, detalles) | Describirlos con honestidad |
| Los 4 precios dudosos de la lista | Corregirlos o confirmarlos |
| Tablet Redmi Pad 2 | Publicarla o borrarla |

## Lo que solo se puede hacer en el administrador

- Medios de pago: activos con Bold. El "Agotado" no era por los pagos sino porque el mercado de Colombia no tenía envío configurado (resuelto el 26 de diciembre).
- Dejar el envío en $0 (hoy hay una tarifa de $14.951).
- Poner la dirección en la ubicación y activar la recogida local.
- Cambiar la zona horaria a Bogotá.
- Reemplazar las políticas, que siguen siendo las de Nimbret en inglés, por las de `docs/politicas.md`.
