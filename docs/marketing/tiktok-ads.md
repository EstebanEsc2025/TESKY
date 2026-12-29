# TikTok Ads — guía de configuración para Tesky

Actualizada el 26 de diciembre de 2026. La cuenta de anuncios ya existe (la creó el dueño). Desde esta sesión no se puede entrar a TikTok Ads Manager: no hay conexión con esa herramienta. Esta guía deja todo listo para copiar y pegar.

Estado de la tienda: ya se puede comprar (pago con Bold, envío gratis a toda Colombia) y cotizar financiación por WhatsApp. En Shopify **no está instalado el canal de TikTok**, así que todavía no hay píxel.

## 1. Conectar la tienda con TikTok (una vez, unos 10 minutos)

1. En Shopify: Configuración → Aplicaciones y canales de venta → buscar **TikTok** e instalarlo.
2. Dentro de la aplicación, iniciar sesión con la cuenta de TikTok for Business y elegir la cuenta de anuncios.
3. En "Compartir datos", elegir el nivel **Máximo** y crear el píxel. Anotar el identificador del píxel.
4. Vincular el perfil `@teskycell` y autorizar el uso de sus publicaciones en anuncios (Spark Ads).

Con eso TikTok recibe solo estos eventos: ver producto, agregar al carrito, iniciar pago y compra.

## 2. Medir lo que más importa: formularios y clics a WhatsApp

Casi toda la venta financiada se cierra por WhatsApp. La tienda ya emite dos eventos propios:

- `tesky_financiacion`: alguien envió el formulario "Cotiza tu financiación".
- `tesky_whatsapp`: alguien tocó un enlace de WhatsApp.

Para que TikTok los reciba hace falta un píxel personalizado en Shopify (Configuración → Eventos de clientes → Agregar píxel personalizado, nombre "TikTok Tesky"):

1. Pegar primero el **código base del píxel** que TikTok muestra en Administrador de eventos → Configurar manualmente (trae el identificador incluido). Quitarle la línea `ttq.page();` para no contar dos veces las visitas.
2. Debajo, pegar estas líneas:

```js
analytics.subscribe('tesky_financiacion', (event) => {
  ttq.track('SubmitForm', { content_name: (event.customData && event.customData.equipo) || 'Financiación' });
});
analytics.subscribe('tesky_whatsapp', () => {
  ttq.track('Contact');
});
```

3. Guardar y pulsar **Conectar**.

Comprobación: en el Administrador de eventos de TikTok, pestaña "Probar eventos", abrir teskycell.com, tocar el botón de WhatsApp y enviar un formulario de prueba. Deben aparecer "Contact" y "SubmitForm".

## 3. Primera campaña: probar los 10 videos

| Ajuste | Valor |
|---|---|
| Objetivo | **Tráfico** mientras el píxel junta datos. Pasar a **Clientes potenciales / Conversiones** con el evento "SubmitForm" cuando haya unas 50 conversiones por semana |
| Nombre de la campaña | Tesky · Prueba de videos · enero 2027 |
| Presupuesto | A nivel de grupo de anuncios. Empezar con el mínimo diario que TikTok muestre al crearlo |
| Ubicación | Solo TikTok |
| Lugar | Colombia |
| Edad | 18 a 44 |
| Idioma | Español |
| Intereses | Ninguno (segmentación amplia): el video hace el filtro |
| Dispositivos | Todos |
| Optimización | Clics (con objetivo Tráfico) |
| Identidad | Perfil `@teskycell` (Spark Ads), para que los "me gusta" se queden en el perfil |

Dos grupos de anuncios, para comparar ángulos:

- **Grupo A · Comprar bien** (consejos y producto): videos 1, 2, 3, 6, 8, 9 y 10.
- **Grupo B · Año nuevo** (historia, humor y precio): videos 4, 5 y 7.

## 4. Los 10 anuncios: texto y enlace

El texto del anuncio en TikTok admite hasta 100 caracteres. El botón recomendado es **"Más información"**; en el video 7, **"Comprar ahora"**.
Todos los enlaces llevan etiquetas para saber de qué video vino cada visita.

| # | Video | Texto del anuncio | Enlace |
|---|---|---|---|
| 1 | Ojo antes de sacar un celular a crédito | 3 preguntas antes de financiar tu celular. Te las respondemos sin enredos. | `https://teskycell.com/pages/credito?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-01` |
| 2 | La pregunta que casi nadie hace | La pregunta que más plata cuesta al comprar celular. En Tesky te la respondemos antes. | `https://teskycell.com/pages/credito?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-02` |
| 3 | ¿Te negaron el crédito? | ¿Te negaron el crédito del celular? Hay más de una financiera. Cotiza con nosotros. | `https://teskycell.com/pages/credito?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-03` |
| 4 | Se le apagó el 31 | Si tu celular lleva meses avisando, no esperes al 31. Estrénalo con envío gratis. | `https://teskycell.com/collections/celulares?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-04` |
| 5 | Tu celular ya no da más | Si te viste ahí, ya es hora de cambiarlo. Celulares de contado o financiados. | `https://teskycell.com/collections/celulares?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-05` |
| 6 | 2 iPhone según tu bolsillo | ¿iPhone 13 o iPhone 17? Depende de tu bolsillo. Nuevos, con envío gratis. | `https://teskycell.com/collections/iphone?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-06` |
| 7 | iPhone 17, precio | iPhone 17 de 256 GB, nuevo y sellado. De contado o financiado, con envío gratis. | `https://teskycell.com/products/iphone-17?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-07` |
| 8 | Compara antes de comprar | Antes de comprar iPhone, compara. Te mostramos el precio en otras tiendas y el nuestro. | `https://teskycell.com/products/iphone-17?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-08` |
| 9 | Cotiza en un minuto | Cotiza tu celular financiado en 1 minuto, sin salir de la casa. No te compromete. | `https://teskycell.com/collections/celulares?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-09` |
| 10 | ¿Vale la pena el iPhone 17? | ¿Vale la pena el iPhone 17 en 2027? Lo bueno y lo que debes saber, sin rodeos. | `https://teskycell.com/products/iphone-17?utm_source=tiktok&utm_medium=paid&utm_campaign=prueba-videos&utm_content=video-10` |

### Anuncio de temporada: Día de Reyes

| # | Video | Texto del anuncio | Enlace |
|---|---|---|---|
| 11 | ¿Quién pidió mirra? | Este Día de Reyes nadie quiere mirra. Regala un celular nuevo, con envío gratis a toda Colombia. | `https://teskycell.com/collections/celulares?utm_source=tiktok&utm_medium=paid&utm_campaign=reyes-2027&utm_content=video-11` |

Va en una campaña aparte, "Tesky · Reyes 2027", con fecha de fin: el Día de Reyes es el miércoles 6 de enero y el festivo es el lunes 11. Conviene empezar cuanto antes y apagarla el 11 en la noche. Botón: "Comprar ahora". No prometer entrega antes del 6.

Antes de subir cada video: pasarlo por el sistema de edición con su prompt, confirmar los precios en la página y marcar "contenido generado con IA".

## 5. Cómo leer los resultados

- No juzgar un video con menos de 1.000 reproducciones pagadas.
- Mirar primero: costo por clic al enlace, y después costo por "Contact" y por "SubmitForm". Las reproducciones solas no dicen nada.
- A los 3 o 4 días: apagar los videos que cuestan el doble que el promedio y dejar correr los demás.
- Con el ganador, hacer las variaciones previstas (3 ganchos, versión corta, 2 cierres).

## 6. Cuidados con las políticas de anuncios

- Los anuncios hablan de **celulares**, no de créditos. Frases como "crédito para reportados" o "aprobación garantizada" pueden hacer que rechacen el anuncio.
- No prometer aprobación, cupo ni valor de cuota: la financiera decide.
- El video 4 dice "a cuotas, financiado o de contado"; no afecta la aprobación del anuncio.
- Si rechazan un anuncio por la página de destino, apagar la ventana que aparece al tocar "atrás" (tema → pie de página → Tesky · Bienvenida → "Mostrarla al tocar atrás").

## 7. Lo que falta

| Qué | Quién |
|---|---|
| Instalar el canal de TikTok en Shopify y crear el píxel | Dueño (necesita su inicio de sesión) |
| Crear el píxel personalizado con el código de la sección 2 | Dueño, o yo si me pasa el código base |
| Editar los 10 videos y subirlos | Dueño |
| Presupuesto diario de la prueba | Dueño |
| Cuenta de Instagram, para repetirlo en Meta | Dueño |
