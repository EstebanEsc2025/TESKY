# Pendientes de Tesky — al 24 de diciembre de 2026 (tema Tesky v9 en vivo)

## Recordatorios para el dueño (se repiten en cada entrega hasta resolverlos)

| # | Qué falta | Para qué |
|---|---|---|
| 1 | Garantía en meses, equipos nuevos y de exhibición | Mostrarla en cada producto |
| 2 | Estado de los iPhone de exhibición (batería, caja, accesorios, detalles) y qué colores hay de cada uno | Describirlos con honestidad y no ofrecer colores que no hay |
| 3 | Cuenta de Instagram de Tesky | Ponerla en la web y conectar publicación y anuncios |
| 4 | Terminar TikTok Ads cuando estén los 10 videos: cuenta de anuncios, medio de pago, píxel (pasos en `docs/marketing/tiktok-ads.md`) | Pautar |
| 5 | Probar una vez el formulario "Cotiza tu financiación" desde su celular | Confirmar que llega el correo a infotesky@gmail.com (no se pudo probar con un navegador automático) |
| 6 | Revisar los colores por modelo contra lo que hay en el local | Son los colores oficiales de cada modelo, no las existencias de Tesky |
| 7 | Confirmar con una caja en la mano que el iPhone 17 trae cable y no cargador | El video 10 lo dice |
| 8 | Oír los videos 6 a 10 y avisar si alguna voz o frase no convence | La revisión fue por transcripción automática |

## Lo que solo se hace en el administrador de Shopify

- **Activar los medios de pago** (tarjeta de crédito, Nequi, Daviplata). Es la causa más probable de que todo salga "Agotado": la tienda devuelve "agotado" incluso en productos sin control de existencias.
- **Envío:** dejar solo la tarifa de $0 (hoy hay otra de $14.951).
- **Recogida en tienda:** activarla. La dirección del local ya quedó puesta en la ubicación.
- **Políticas:** pegar las seis de `docs/politicas-para-pegar.html` (botón Copiar en cada una) en Configuración → Políticas. La conexión no tiene permiso para guardarlas.
- **Existencias:** decidir si se lleva control. Hoy la tienda vende aunque no haya equipo.

Ya resueltos: zona horaria (Bogotá), correo (infotesky@gmail.com), dominio (teskycell.com), dirección del local.

## Solicitudes de financiación como órdenes

Hoy cada solicitud queda en dos partes: el mensaje de WhatsApp con los datos del cliente y un correo a infotesky@gmail.com.
El tema no puede crear órdenes; en Shopify una orden nace de un pago, o la crea alguien en el administrador o una aplicación. Opciones:

1. **Borrador de pedido a mano:** cuando la financiera aprueba, el asesor crea el pedido en Pedidos → Crear pedido. Un minuto por venta, sin instalar nada.
2. **Automático con una aplicación de automatización** (por ejemplo Shopify Flow): cada formulario crearía un borrador. Hay que revisar qué permite el plan.
3. **Pago manual "Financiado con asesor" en el pago:** crea una orden real "pendiente de pago", pero obliga al cliente a llenar todo el proceso de compra antes de hablar con el asesor.

Recomendación: empezar con la 1 y pasar a la 2 cuando haya volumen.

## Lo que sigue de mi parte

| # | Tarea | Estado |
|---|---|---|
| 1 | Videos 6 a 10 | Hechos (129 créditos). Falta que el dueño los oiga, los pase por su sistema de edición y confirme los precios antes de publicar |
| 2 | Píxel personalizado de TikTok con los eventos de formulario y WhatsApp | Cuando haya identificador del píxel |
| 3 | Políticas actualizadas a la tienda de hoy | Hecho el texto; páginas Garantía y Contacto ya actualizadas en la tienda. Falta que el dueño pegue las seis políticas |
| 4 | Correos automáticos (bienvenida, carrito abandonado) | Textos en `docs/emails.md`; se activan en el administrador |
| 5 | Reseñas y ajustes de buscadores | Aplazado |

## Decisiones abiertas

- Dos páginas viejas de Nimbret siguen publicadas: `/pages/customer-stories` (reseñas de la almohada) y `/pages/contact` (en inglés). Ocultarlas o dejarlas.
- Corrección guardada en el tema y sin publicar: la respuesta "¿Tiene garantía?" de las páginas de producto decía "Todos los equipos son nuevos".
- 21 variantes donde otra tienda vende más barato que Tesky (`docs/catalogo/precios.md`).
- Modelos que no coinciden con lo que se vende en Colombia (ZTE A57 Pro "5G", memorias con RAM ampliada, Camon 50 Pro 5G).
- La ventana del 5 % al tocar "atrás": se puede apagar si Google o TikTok la objetan.
- El código BIENVENIDO5 no tiene fecha de vencimiento.
