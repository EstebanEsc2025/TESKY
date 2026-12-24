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

## Datos que se necesitan del punto físico
- Dirección exacta y horario del local.
- Número de WhatsApp de ventas y correo de contacto.
- Garantía de los equipos nuevos (meses) y de los iPhone de exhibición.
- Estado de los iPhone de exhibición: batería, accesorios, caja, detalles estéticos.
- Colores disponibles por modelo, si se quiere ofrecer la elección.
