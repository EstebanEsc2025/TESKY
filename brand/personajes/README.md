# Amy y Kevin — personajes de Tesky

Son los dos presentadores de los videos de Tesky. Son personajes de marca hechos con IA, no personas reales ni clientes.
Hechos el 24 de diciembre de 2026 con el flujo "character sheet" de Higgsfield, a partir de las caras que ya salían en los videos 1 a 10.

| | Amy | Kevin |
|---|---|---|
| Quién es | La presentadora. Cercana y directa | El presentador. Relajado y franco |
| Rasgos fijos | Unos 28 años, piel trigueña clara, ojos café oscuro, pelo castaño oscuro ondulado a los hombros con raya al medio y detrás de una oreja, aretes pequeños de aro dorado | Unos 29 años, piel trigueña, ojos café oscuro, cejas gruesas, pelo negro rizado corto con degradado bajo, barba corta |
| Ropa base | Camiseta azul oscuro, jean azul oscuro, tenis blancos | Camiseta blanca, sobrecamisa verde oliva abierta, jean negro, tenis blancos, manilla negra en la muñeca izquierda |
| Hoja de personaje | `amy-hoja.jpg` · trabajo `617e7698-bef9-4fd4-af78-1d980b8e403e` | `kevin-hoja.jpg` · trabajo `9b11c1a4-bd42-45ee-aac1-c9c8454a3de7` |
| Retrato de cerca | `../ugc/presentadora.jpg` · trabajo `903e9706-1716-4f3e-a422-3d37ac3e613c` | `../ugc/presentador.jpg` · trabajo `e0e856a5-2a39-405f-9b71-41d10c9fc56f` |
| Voz | `../ugc/voz-presentadora.mp3` · `2078a309-8b26-4ba7-b1cc-ad24f73481c3` | `../ugc/voz-presentador.mp3` · `69172f0a-4824-4eb6-aabf-f5f82dd95660` |

Los identificadores son los que se pasan a Higgsfield como referencia. `fichas.json` guarda la ficha de cada uno y el texto exacto con que se hizo su hoja.

## Cómo usarlos para que sigan siendo los mismos

1. **Dos imágenes por personaje, siempre:** el retrato de cerca (manda en la cara) y la hoja (manda en el pelo por todos los lados y en el cuerpo). Con la hoja sola, en planos abiertos la cara se parece pero no es la misma: está la prueba en `prueba-1-solo-hojas-parecido-flojo.mp4`.
2. **La voz:** el audio de referencia de cada uno, con la frase "fija solo la voz; no repite las palabras del audio".
3. **Cambiar la ropa:** se escribe en el texto del video ("en este video lleva…") y se aclara que de las imágenes solo sale la identidad. No hace falta otra hoja para un cambio sencillo. Para un vestuario que se va a repetir (por ejemplo, una camiseta de Tesky) conviene hacer una hoja de ese "look", que parte de esta misma.
4. **Cambiar el fondo:** se describe en el texto. Las hojas tienen fondo gris neutro para que no se cuele en el video.
5. **Los dos en el mismo video:** cuatro imágenes (retrato y hoja de Amy, retrato y hoja de Kevin) y los dos audios. En el texto se dice quién está a cada lado, quién habla primero y que el otro tiene la boca cerrada mientras tanto. Funciona: `prueba-amy-y-kevin-juntos.mp4`.
6. **Encuadre:** entre más cerca, más fiel la cara. Plano medio corto o selfie; evitar planos generales con las caras pequeñas.
7. **Lo que no se cambia:** cara, pelo, barba de Kevin y aretes de Amy. Si un video necesita otro peinado, se hace primero una hoja nueva de ese look.

## Archivos

- `amy-hoja.jpg`, `kevin-hoja.jpg`: hojas definitivas (frente sin cabeza, espalda y retrato). La cara aparece una sola vez, como pide el flujo.
- `amy-hoja-toma1.jpg`, `kevin-hoja-toma1.jpg`: primera toma, con la cara también en la vista de frente. Sirven como referencia de cuerpo entero.
- `prueba-amy-y-kevin-juntos.mp4`: prueba de 7 segundos, los dos en una terraza con otra ropa. No es un anuncio.
