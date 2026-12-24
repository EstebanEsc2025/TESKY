# TikTok Ads — preparación (sin publicar anuncios)

Estado al 24 de diciembre de 2026: cuenta orgánica `@teskycell` (unos 1.200 seguidores, 121 videos, enlace a teskycell.com en el perfil). Todavía no hay cuenta de anuncios conectada a esta sesión. No se publica nada hasta tener los 10 videos.

## 1. Lo que ya quedó listo en la tienda

- La tienda emite dos eventos propios que un píxel puede leer:
  - `tesky_financiacion`: alguien envió el formulario "Cotiza tu financiación" (trae el equipo).
  - `tesky_whatsapp`: alguien tocó un enlace de WhatsApp.
- Son los eventos que importan: casi toda la venta financiada se cierra por WhatsApp, no en el pago de la web. Si la campaña se optimiza solo a "compra", TikTok casi no recibirá señales.

## 2. Pasos que hace el dueño (necesitan su inicio de sesión)

1. Crear la cuenta en TikTok for Business / Business Center con el correo de la tienda y vincular `@teskycell`.
2. Crear la cuenta de anuncios: país Colombia, moneda COP, zona horaria Bogotá. La moneda y la zona horaria no se pueden cambiar después.
3. Agregar el medio de pago.
4. En Shopify, instalar el canal de ventas **TikTok**, conectar la cuenta y crear el píxel con el nivel máximo de datos compartidos.
5. Autorizar que los anuncios usen las publicaciones del perfil (Spark Ads). Así los "me gusta" y seguidores de cada anuncio se quedan en `@teskycell`.
6. Pasarme el identificador del píxel. Con eso dejo listo el píxel personalizado que convierte `tesky_financiacion` en "SubmitForm" y `tesky_whatsapp` en "Contact".

## 3. Estructura propuesta para cuando estén los videos

| Campaña | Objetivo | Público | Anuncios |
|---|---|---|---|
| Prueba de videos | Tráfico o clientes potenciales (evento SubmitForm cuando tenga datos) | Colombia, 18 a 45 años, amplio, sin intereses | Los 10 videos, 3 a 5 por grupo |
| Recontacto | Clientes potenciales | Quien vio el 50 % de un video o visitó la web en 14 días | Los 2 o 3 videos con mejor resultado |

- Presupuesto de prueba: definirlo con el dueño. Regla práctica: no juzgar un video con menos de 1.000 reproducciones pagadas.
- Página de destino: la del producto del video, no el inicio.
- Qué mirar: costo por clic en WhatsApp y costo por formulario enviado, no las reproducciones.

## 4. Cuidados con las políticas de anuncios

- Los anuncios hablan de **celulares**, no de créditos. TikTok restringe la publicidad de servicios financieros; un comercio que vende un producto financiado suele pasar, pero frases como "crédito para reportados" o "aprobación garantizada" pueden hacer que rechacen el anuncio.
- No prometer aprobación, cupo ni valor de cuota. La financiera decide.
- Los videos con presentadores generados deben llevar la etiqueta de contenido hecho con IA.
- La ventana que aparece al tocar "atrás" puede contar como página que dificulta salir. Si un anuncio es rechazado por la página de destino, se apaga con un interruptor en el tema.

## 5. Pendiente para terminar

- Cuenta de anuncios y píxel (dueño).
- Píxel personalizado con los dos eventos (yo, cuando haya identificador).
- Los videos 6 a 10.
- Cuenta de Instagram, para repetir lo mismo en Meta.
