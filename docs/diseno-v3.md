# Tesky v3 — plan de diseño

Fecha: 2026-12-22 · Tema de trabajo: "Tesky v3" (`gid://shopify/OnlineStoreTheme/169443033317`), copia sin publicar.
Vista previa: `https://nimbret.com/?preview_theme_id=169443033317`

## De dónde sale

- Pedido del dueño: barra de anuncios lima; tarjetas de producto bien hechas (referencia: Clevercel y Material 3); página de producto rehecha; menos adornos.
- Video de referencia: espaciado consistente, quitar el morado, simplificar tipografía, lo importante arriba, sin información repetida, un solo degradado, agrupar, logos reconocibles.
- Laws of UX y principios de UI de Figma (jerarquía, proximidad, consistencia, contraste, divulgación progresiva).
- Material 3, tarjetas: una tarjeta trata un solo tema; jerarquía clara entre imagen y texto; no forzar contenido dentro de tarjetas cuando basta con espacio o divisores; el texto sobre imagen necesita una forma que lo contenga.

## Idea central

**Una sola decisión por pantalla.** En la página de producto esa decisión es cómo pagar: de contado con descuento o a cuotas. Es como vende de verdad el negocio, y todo lo demás se ordena alrededor.

## Fichas del sistema

| Papel | Valor | Uso |
|---|---|---|
| Tinta | `#0B1026` | Texto, superficies oscuras, sellos |
| Lima | `#C6FF3D` | Barra de anuncios y la acción principal de contado |
| Azul Tesky | `#1E3BFF` → `#3FA9FF` | Único degradado; solo para crédito y franjas de marca |
| Papel / Niebla | `#FFFFFF` / `#F3F4F8` | Fondos |
| Borde / Gris tinta | `#E3E5EE` / `#5B6178` | Contornos y texto secundario |

- Tipografía: Archivo 800 en títulos y precios; Instrument Sans en texto. Sin mayúsculas sostenidas.
- Espaciado: 8, 16, 24, 32.
- Radios por jerarquía: tarjeta 20, foto 14, botón 12, sello redondo.
- Sin flechas en botones, sin numeración decorativa, sin frases unidas con punto medio.

## Tarjeta de producto (una sola en toda la tienda)

```
┌────────────────┐
│ −10%    Agotado│  sellos con fondo propio sobre la foto
│      foto      │
│ Motorola       │  marca
│ Moto G35 5G    │  nombre, máximo 2 líneas
│ $699.900 $779… │  precio de contado y anterior
│ Paga a cuotas  │  en azul
│ [ Ver equipo ] │  botón de ancho completo; lima en Hot picks
└────────────────┘
```
Contorno de 1 px, toda la tarjeta es un enlace. Se usa en Hot picks, carruseles, relacionados y listado.

## Página de producto

```
foto
Marca
Nombre
[Nuevo y sellado] [5G]
[ De contado | A cuotas ]
  De contado → precio grande, anterior, −%, "Ahorras $X", envío e impuestos incluidos
  A cuotas   → cómo funciona, entidades, nota
Color / Memoria (botones de 48 px)
[ Comprar ahora ]  o  [ Pide tu cupo ]
cantidad + agregar al carrito (secundario)
Entrega (dos filas con divisor)
Llévalo completo · Lo esencial · Promesa · Descripción
```
- El interruptor cambia el panel, el botón principal y la barra fija.
- "Pide tu cupo" abre el formulario con el equipo ya escrito y funciona aunque el equipo esté agotado.
- La barra fija aparece solo cuando el botón principal sale de la pantalla, para no mostrar dos botones iguales.

## Qué se quitó

- Violeta y naranja; números 01/02 de Hot picks; título inclinado; tarjeta de crédito aparte; "envío gratis" y "paga a cuotas" repetidos; fila "Paga a cuotas o contraentrega"; sello de garantía duplicado.

## Pendiente

- Logos de PayJoy, Krediya y de las marcas: hoy van como texto. Se necesitan los archivos.
- Prueba real de "Comprar ahora" y cambio de variante: la tienda no permite comprar hasta activar pagos y envío.

## Imagen y movimiento (añadido)

- **Portada:** imagen y video de 5 segundos en bucle y sin sonido, generados con Higgsfield: un celular genérico sobre navy con un haz de luz lima en diagonal, que repite el corte de la "k" del logo. Es el único elemento en movimiento de la tienda. Con "reducir movimiento" activado se muestra la imagen fija. El video pesa 379 KB.
- **Titular:** "Estrena celular. Págalo a tu ritmo." en blanco, sin palabras resaltadas; el color lo pone la luz.
- **Categorías:** cuatro fichas con foto (Celulares, Accesorios, Audio, Relojes) en la misma dirección de arte; el nombre va en una etiqueta blanca para que siempre se lea.
- **Logos de PayJoy y Krediya:** en el panel "A cuotas" de la página de producto y en "¿Cómo quieres pagar?".
- **Lo que no se generó a propósito:** fotos del local (deben ser reales) y fotos de productos concretos (serían engañosas).
- Archivos fuente en `brand/visual/` y `brand/aliados/`.
