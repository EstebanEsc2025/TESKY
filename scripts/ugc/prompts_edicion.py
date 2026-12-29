#!/usr/bin/env python3
"""Genera el prompt de edición de cada video de Tesky.

Uso: python3 scripts/ugc/prompts_edicion.py
Escribe un archivo por video en docs/marketing/edicion/.
Para un video nuevo, agregar una entrada a VIDEOS con sus tiempos reales.
"""
import os

SALIDA = "docs/marketing/edicion"

NO_TOCAR = """LO QUE NO SE TOCA
- No cortes, reordenes, aceleres ni ralentices el video ni la voz. Los cortes ya vienen hechos.
- No cambies ni agregues palabras al guion. Los subtítulos dicen exactamente lo que se oye.
- No agregues precios, cuotas, porcentajes, plazos, sellos de "aprobado" o "garantizado", estrellas, reseñas ni testimonios. Nada de eso está confirmado.
- No tapes la boca ni los ojos de la persona.
- No uses logos de otras marcas ni de entidades de crédito.
- No presentes a la persona como clienta o cliente real: es presentadora de la marca."""

ESTILO = """ESTILO TESKY
- Colores: azul noche #0B1026, lima #C6FF3D y blanco #FFFFFF. El lima es el único acento.
- Tipografía: Archivo ExtraBold para titulares y subtítulos; Instrument Sans para texto pequeño. Texto en minúsculas con mayúscula inicial, nunca todo en mayúsculas.
- Palabra clave de cada frase en lima y en cursiva, igual que en el piloto ya editado.
- Tarjetas: fondo blanco o azul noche, esquinas redondeadas, sombra suave, un ícono simple. Entran con un rebote corto y salen sin adorno.
- Logo: usa el archivo adjunto tesky-wordmark-blanco.png. No lo redibujes."""

REGLAS = """REGLAS DE EDICIÓN
- El gancho escrito aparece en el primer cuadro (segundo 0,0), en el tercio superior, con máximo 8 palabras.
- Subtítulos palabra por palabra, de 2 a 4 palabras en pantalla, sincronizados con la voz. Una palabra clave por frase en lima.
- Algo cambia en pantalla cada 1 a 2 segundos: una tarjeta, una palabra resaltada o un acercamiento suave del 105 al 110 % en las palabras clave.
- Las listas y comparaciones se muestran con tarjetas, no solo con subtítulos.
- Zona segura para TikTok y Reels: nada en el 12 % superior, el 22 % inferior ni el 12 % derecho. Subtítulos centrados entre el 60 y el 70 % de la altura.
- Sonido: la voz siempre al frente. Música instrumental sin letra unos 20 dB por debajo de la voz. Un efecto corto y discreto al entrar cada tarjeta.
- Máximo un emoji en todo el video. Sin filtros de color ni transiciones llamativas.
- El video termina siempre con el CTA final descrito abajo."""

CTA = """CTA FINAL (obligatorio)
- Empieza cuando la persona dice la frase de cierre y se queda hasta el último cuadro, mínimo 2 segundos.
- Muestra el logo de Tesky y, debajo, un botón en lima con el texto «Pide tu cupo» y la línea «en la web de Tesky».
- Una flecha pequeña apunta hacia abajo, hacia el botón o el enlace de la plataforma. Acompaña el gesto de la persona.
- Es la única acción que se pide en todo el video. No pongas dirección web, teléfono ni WhatsApp: todavía no están definidos."""

CTA_NUEVO = """CTA FINAL (obligatorio)
- Empieza cuando la persona dice la frase de cierre (o en el tiempo indicado si el video no tiene voz) y se queda hasta el último cuadro, mínimo 2 segundos.
- Muestra el logo de Tesky y, debajo, un botón en lima con el texto «{boton}» y la línea «teskycell.com».
- Una flecha pequeña apunta hacia abajo, hacia el botón o el enlace de la plataforma. Acompaña el gesto de la persona.
- Es la única acción que se pide en todo el video. No pongas teléfono ni número de WhatsApp."""

EXPORTAR = """EXPORTAR
- 1080 × 1920, vertical, H.264 con audio AAC, igual que el piloto editado.
- Duración igual a la del original. Solo puedes congelar el último cuadro hasta 1,2 segundos más para que el cierre se lea.
- Si puedes entregar variantes, exporta también una versión con cada gancho alterno. Solo cambia el texto del gancho; todo lo demás queda igual."""

VIDEOS = [
 dict(n=1, slug="ojo-antes-de-sacar-a-credito", archivo="video-01-ojo-antes-de-sacar-a-credito.mp4", dur="18,9",
  tipo="Consejo de asesora", quien="la presentadora de Tesky",
  idea="Tres preguntas que hay que hacer antes de sacar un celular a crédito: cuota inicial, cuota mensual y total a pagar.",
  musica="Ritmo medio, tono de confianza. Sube un poco en el cierre.",
  guion=[("0,2 – 2,0","Ojo antes de sacar un celular a crédito.","Primer plano, gesto de «ojo» con el dedo"),
         ("2,3 – 3,2","Pregunta tres cosas:","Sentada, muestra el celular"),
         ("4,0 – 5,3","la cuota inicial,","Selfie, se acomoda el pelo"),
         ("6,0 – 7,0","cuánto pagas al mes","Dedo sobre la pantalla del celular"),
         ("7,6 – 8,7","y cuánto pagas en total.","Selfie, palma abierta"),
         ("9,0 – 10,8","(silencio)","De pie, deja el celular"),
         ("11,1 – 14,0","En Tesky te lo decimos antes de firmar.","Selfie, sonríe"),
         ("15,2 – 17,1","Pide tu cupo en nuestra página.","Selfie, señala hacia abajo"),
         ("17,1 – 18,9","(silencio)","Selfie, sonríe")],
  pantalla=[("0,0 – 2,0","Gancho: «¡Ojo! antes de sacar un celular a crédito». Resalta «¡Ojo!»."),
            ("2,3 – 3,2","Tarjeta «3 cosas» con tres renglones vacíos numerados."),
            ("4,0 – 5,3","Tarjeta «1 · Cuota inicial» con un signo de pregunta en lugar de cifra."),
            ("6,0 – 7,0","Tarjeta «2 · Cuota al mes» con un signo de pregunta en lugar de cifra."),
            ("7,6 – 8,7","Tarjeta «3 · Total a pagar» con un signo de pregunta en lugar de cifra."),
            ("9,0 – 10,8","La tarjeta «3 cosas» vuelve con los tres renglones marcados con visto bueno."),
            ("11,1 – 14,0","Solo subtítulos. Resalta «antes de firmar»."),
            ("15,0 – 18,9","CTA final.")],
  ganchos=["3 preguntas antes de sacar celular a crédito","No firmes un crédito sin preguntar esto"],
  extra=[],
  post="Antes de sacar un celular a crédito pregunta tres cosas: cuota inicial, cuota al mes y total a pagar. En Tesky te lo decimos antes de firmar.",
  tags="#celularesacuotas #credito #celulares #consejos #colombia #tesky"),

 dict(n=2, slug="la-pregunta-que-casi-nadie-hace", archivo="video-02-la-pregunta-que-casi-nadie-hace.mp4", dur="19,1",
  tipo="Consejo de asesora", quien="la presentadora de Tesky",
  idea="Antes de comprar un celular hay que preguntar cuánto se paga en total. El video abre una pregunta y solo la responde a la mitad.",
  musica="Ritmo medio, tono de confianza. Sube un poco en el cierre.",
  guion=[("0,0 – 2,8","Hay una pregunta que casi nadie hace antes de comprar celular,","Primer plano, dedo arriba; luego sentada con el celular"),
         ("2,8 – 4,1","y… (pausa)","Mano desliza el celular sobre la madera"),
         ("4,1 – 6,1","es la que más plata cuesta.","Selfie; luego de pie con gesto de plata"),
         ("6,4 – 7,5","No es el precio.","Selfie, el dedo dice no"),
         ("7,7 – 8,7","No es la cuota.","Sentada, la mano descarta"),
         ("8,8 – 10,2","Es cuánto terminas pagando","Primer plano, se acerca"),
         ("10,3 – 10,9","en total.","Selfie, asiente"),
         ("10,9 – 12,5","(silencio)","De pie, toma el celular"),
         ("12,8 – 15,0","En Tesky te lo decimos antes de firmar.","Selfie, sonríe"),
         ("15,4 – 17,3","Pide tu cupo en nuestra página.","Selfie, señala hacia abajo"),
         ("17,3 – 19,1","(silencio)","Selfie, sonríe")],
  pantalla=[("0,0 – 2,8","Gancho: «La pregunta que casi nadie hace». Resalta «casi nadie»."),
            ("4,1 – 6,1","Titular corto: «La que más plata cuesta». Resalta «plata». Acercamiento suave."),
            ("6,4 – 7,5","Tarjeta «Precio» que se tacha."),
            ("7,7 – 8,7","Tarjeta «Cuota» que se tacha."),
            ("8,8 – 10,9","Tarjeta «Total a pagar» con visto bueno en lima. Es el momento más importante: acercamiento y efecto de sonido."),
            ("10,9 – 12,5","Tarjeta fija durante el silencio: «Pregunta siempre: ¿cuánto pago en total?»"),
            ("12,8 – 15,0","Solo subtítulos. Resalta «antes de firmar»."),
            ("15,2 – 19,1","CTA final.")],
  ganchos=["Lo que más plata te cuesta al comprar celular","Antes de comprar celular, pregunta esto"],
  extra=[],
  post="Antes de sacar un celular a crédito, pregunta cuánto vas a pagar en total. En Tesky te lo decimos antes de firmar.",
  tags="#celulares #celularesacuotas #credito #consejos #colombia #tesky"),

 dict(n=3, slug="te-negaron-el-credito", archivo="video-03-te-negaron-el-credito.mp4", dur="18,2",
  tipo="Condición de crédito", quien="el presentador de Tesky",
  idea="Que una entidad niegue el crédito no cierra la puerta, porque cada entidad evalúa distinto. La decisión siempre es de la entidad.",
  musica="Tono tranquilo y cercano, sin dramatismo.",
  guion=[("0,0 – 2,0","¿Te negaron el crédito para el celular?","Primer plano, pregunta con la mano; luego sentado en el escritorio"),
         ("2,7 – 3,5","Eso no cierra la puerta.","Selfie, niega con la cabeza"),
         ("3,9 – 6,2","Cada entidad mira cosas distintas,","Mano desliza el celular; luego selfie con gesto de balanza"),
         ("6,5 – 9,5","y en Tesky trabajamos con más de una.","De pie junto al escritorio; luego selfie con dos dedos"),
         ("9,8 – 10,8","Si una no te aprueba,","Selfie, un dedo arriba"),
         ("11,4 – 12,0","otra puede.","Sentado, la mano pasa de un lado al otro"),
         ("12,6 – 14,6","La decisión es de cada entidad.","Primer plano; luego de pie con las palmas abiertas"),
         ("14,8 – 15,8","(silencio)","Mano toma el celular del escritorio"),
         ("16,0 – 17,6","Pide tu cupo en la página.","Selfie, sonríe")],
  pantalla=[("0,0 – 2,0","Gancho: «¿Te negaron el crédito?». Resalta «negaron»."),
            ("2,7 – 3,5","Titular corto: «No es el final». Acercamiento suave."),
            ("3,9 – 6,2","Tres fichas genéricas que entran una por una: «Entidad 1», «Entidad 2», «Entidad 3», cada una con un ícono distinto. Sin nombres ni logos reales."),
            ("9,8 – 12,0","La ficha «Entidad 1» recibe una equis. La ficha «Entidad 2» recibe un signo de pregunta que cambia a visto bueno en «otra puede». No escribas «aprobado»."),
            ("12,6 – 14,6","Texto sobrio y bien legible: «La decisión es de cada entidad». Sin efecto llamativo: es la frase que da confianza."),
            ("15,8 – 18,2","CTA final.")],
  ganchos=["Que te nieguen un crédito no es el final","Si te dijeron que no, mira esto"],
  extra=["No escribas «aprobación segura», «sin importar reportes», «100 %» ni nada que suene a promesa de aprobación."],
  post="¿Te negaron el crédito para el celular? Cada entidad evalúa distinto y la decisión es de cada una. Pide tu cupo en nuestra página y te contamos qué opciones hay.",
  tags="#celularesacuotas #credito #celulares #consejos #colombia #tesky"),

 dict(n=4, slug="se-le-apago-el-31", archivo="video-04-se-le-apago-el-31.mp4", dur="33,2",
  tipo="Historia con bucles (dramatización)", quien="la presentadora de Tesky, que cuenta la historia de otra persona",
  idea="A alguien se le apagó el celular justo antes del feliz año. Lo peor no fue eso, sino creer que no podía pagar uno nuevo. Cada frase deja una pregunta abierta hasta el giro del segundo 23.",
  musica="Empieza con algo de suspenso y poco volumen. En el segundo 23,3, cuando llega la solución, cambia a un tono más ligero y optimista.",
  guion=[("0,4 – 4,1","A Laura se le apagó el celular el treinta y uno a las once y cincuenta y ocho.","Primer plano con la mano en el pecho; sentada mostrando el celular; selfie"),
         ("5,3 – 6,1","No fue la batería.","Dedo presiona el celular y la pantalla sigue negra"),
         ("6,6 – 8,2","Llevaba meses avisando:","Selfie, el dedo dice no"),
         ("8,7 – 9,2","lento,","De pie junto a la ventana, se encoge de hombros"),
         ("10,0 – 10,9","sin espacio,","Selfie, cuenta con los dedos"),
         ("11,4 – 12,1","caliente.","Selfie, tercer dedo"),
         ("12,5 – 14,8","Lo peor no fue perderse el feliz año.","Selfie; luego sentada, deja el celular en el sofá"),
         ("15,2 – 16,2","Fue lo que pensó después:","Primer plano, se acerca"),
         ("16,4 – 17,6","(silencio)","De pie, se lleva la mano a la frente"),
         ("17,8 – 19,0","«no tengo para uno nuevo».","Selfie, preocupada"),
         ("19,3 – 20,0","(silencio)","Mano voltea el celular boca abajo"),
         ("20,3 – 23,1","Y ahí estaba… equivocada.","Selfie, dedo arriba y sonrisa"),
         ("23,4 – 24,9","No hay que pagarlo todo de una.","Selfie, la mano dice no"),
         ("25,3 – 26,6","En Tesky lo estrenas a cuotas,","Selfie; luego de pie junto a la ventana"),
         ("26,7 – 28,1","financiado o de contado,","De pie, cuenta las opciones con los dedos"),
         ("28,2 – 29,1","y te llega a la casa.","De pie"),
         ("30,0 – 31,5","Pide tu cupo en nuestra página.","Selfie, señala hacia abajo"),
         ("31,5 – 33,2","(silencio)","Selfie, sonríe")],
  pantalla=[("0,0 – 4,1","Gancho: «Se le apagó el celular el 31 a las 11:58 p. m.». Resalta «11:58». Efecto de sonido de apagado en el segundo 0,9."),
            ("0,0 – 4,0","Etiqueta pequeña y discreta en una esquina: «Dramatización»."),
            ("5,3 – 6,1","Tarjeta con ícono de batería tachado: «No fue la batería»."),
            ("8,7 – 12,1","Lista que se arma al ritmo de la voz, una ficha por palabra: «Lento» (8,7), «Sin espacio» (10,0), «Caliente» (11,4)."),
            ("12,5 – 14,8","Titular: «Lo peor no fue eso». Mantiene la pregunta abierta."),
            ("17,8 – 19,0","Burbuja de pensamiento: «No tengo para uno nuevo»."),
            ("22,3 – 23,1","Palabra grande en lima: «Equivocada». Efecto de sonido y acercamiento. Es el giro del video."),
            ("23,4 – 24,9","Titular: «No hay que pagarlo todo de una»."),
            ("25,3 – 28,1","Tres tarjetas que entran con la voz: «A cuotas» (26,3), «Financiado» (26,7) y «De contado» (27,4). Sin cifras."),
            ("28,2 – 29,1","Texto corto: «Te llega a la casa»."),
            ("29,7 – 33,2","CTA final.")],
  ganchos=["Su celular murió 2 minutos antes del feliz año","11:58 p. m. del 31 y el celular se apagó"],
  extra=["Los únicos números permitidos en pantalla son «31» y «11:58», porque están en el guion.","La historia va en tercera persona: no pongas textos como «me pasó» ni «mi experiencia».","No escribas «descuento» en ninguna tarjeta."],
  post="Si tu celular lleva meses avisando, no esperes al 31. En Tesky lo estrenas a cuotas, financiado o de contado. Dramatización.",
  tags="#añonuevo #estrenarcelular #celulares #celularesacuotas #colombia #tesky"),

 dict(n=5, slug="tu-celular-ya-no-da-mas", archivo="video-05-tu-celular-ya-no-da-mas.mp4", dur="21,8",
  tipo="Sketch de humor (dramatización)", quien="el presentador de Tesky, que actúa un personaje",
  idea="Tres excusas de alguien que no quiere aceptar que su celular ya no da más. El humor está en que lo dice muy serio. Al final sale del personaje y da la solución.",
  musica="Juguetona y ligera, a poco volumen. Se corta medio segundo en cada mirada seria para que el silencio haga el chiste.",
  guion=[("0,0 – 1,5","Yo lo cargo tres veces al día,","Selfie, se encoge de hombros"),
         ("1,3 – 2,5","(pausa)","Celular conectado al cargador sobre el escritorio"),
         ("3,0 – 3,5","es por si acaso.","Sentado, la mano resta importancia"),
         ("3,8 – 5,3","(silencio)","Primer plano, cara de inocente"),
         ("5,3 – 7,3","No, no está lento, es que yo soy paciente.","De pie mirando el celular; luego selfie con la mano en el pecho"),
         ("7,5 – 8,5","(silencio)","Dedo toca la pantalla y sigue negra"),
         ("8,5 – 9,3","(silencio)","Selfie, mirada seria"),
         ("9,3 – 10,3","¿Fotos? No.","Selfie, sorprendido"),
         ("10,5 – 11,8","(silencio)","De pie, intenta tomarle una foto a la planta"),
         ("11,9 – 13,5","Yo guardo los recuerdos en la mente.","Primer plano, se toca la sien; luego mira la planta orgulloso"),
         ("14,0 – 14,9","(silencio)","Mano deja el celular boca abajo"),
         ("15,1 – 17,6","Si te viste ahí, en Tesky lo cambias a cuotas.","Selfie, sonríe; luego sentado en el escritorio"),
         ("18,1 – 20,6","Entra a nuestra página y pide tu cupo.","Selfie, señala hacia abajo"),
         ("20,6 – 21,8","(silencio)","Selfie, sonríe")],
  pantalla=[("0,0 – 14,9","Gancho fijo arriba durante todo el sketch: «Cómo decir que tu celular ya no da más, sin decirlo»."),
            ("0,0 – 4,0","Etiqueta pequeña y discreta en una esquina: «Dramatización»."),
            ("0,0 – 5,3","Ficha pequeña: «Excusa 1». Resalta «tres veces» en el subtítulo."),
            ("5,3 – 9,3","Ficha pequeña: «Excusa 2». Resalta «paciente»."),
            ("7,5 – 8,5","Sin texto nuevo. Solo un efecto de sonido de espera, muy corto. El silencio es el chiste."),
            ("9,3 – 14,9","Ficha pequeña: «Excusa 3». Resalta «en la mente»."),
            ("15,1 – 16,2","El gancho fijo sale. Titular: «¿Te viste ahí?»."),
            ("16,2 – 17,9","Titular: «Cámbialo a cuotas»."),
            ("17,9 – 21,8","CTA final.")],
  ganchos=["Excusas de quien necesita celular nuevo","Tu celular ya no da más y lo sabes"],
  extra=["No pongas risas grabadas ni efectos exagerados. El tono es serio y por eso da risa.","No cubras los silencios con texto: déjalos respirar."],
  post="¿Cuál de las tres excusas es la tuya? Si te viste ahí, en Tesky lo cambias a cuotas. Dramatización.",
  tags="#humor #celulares #estrenarcelular #celularesacuotas #colombia #tesky"),
 dict(n=6, slug="dos-iphone-segun-tu-bolsillo", archivo="video-06-dos-iphone-segun-tu-bolsillo.mp4", dur="34,6",
  tipo="Recomendación por presupuesto", quien="la presentadora de Tesky",
  idea="Dos iPhone nuevos según el bolsillo: el iPhone 13 para gastar lo menos posible y el iPhone 17 para quien puede estirarse. Los dos se llevan de contado o financiados.",
  musica="Ritmo medio y limpio, tono de asesoría. Un golpe suave cuando entra cada opción (8,3 y 14,8).",
  adjuntos=["brand/ugc/apoyo/foto-iphone-13.jpg", "brand/ugc/apoyo/foto-iphone-17.jpg"],
  precios="Los únicos precios permitidos son estos dos, tal cual: iPhone 13 de 128 GB, $2.090.000; iPhone 17 de 256 GB, $3.705.000. Son precios de contado con envío incluido, revisados el 24 de diciembre de 2026. No pongas valor de cuota, plazo ni porcentaje.",
  cta_boton="Cotiza el tuyo",
  guion=[("0,0 – 1,6","¿Quieres iPhone y no sabes cuál?","Primer plano en selfie"),
         ("2,0 – 3,1","Te doy dos opciones","Sentada, muestra dos dedos"),
         ("4,4 – 5,7","según tu bolsillo.","Selfie, gesto de plata con los dedos"),
         ("6,2 – 9,2","Si quieres gastar lo menos posible: el iPhone trece.","Selfie con el dedo en «uno»; desde 8,3 de pie, señala la pared vacía a su lado"),
         ("10,2 – 12,6","Nuevo, sellado y con 5G.","Selfie, asiente"),
         ("13,0 – 16,1","Si puedes estirarte un poco más: el iPhone diecisiete.","Selfie con dos dedos; desde 14,8 de pie, sube la mano"),
         ("17,2 – 18,7","Pantalla más fluida,","Selfie, barre el aire con la mano"),
         ("19,3 – 22,7","cámara de cuarenta y ocho megapíxeles y el doble de memoria.","De pie, señala la pared vacía; luego selfie"),
         ("22,9 – 23,8","¿Cuál te conviene?","Selfie, ladea la cabeza"),
         ("25,1 – 26,7","Depende de cuánto quieras pagar.","Sentada, las manos pesan como una balanza"),
         ("27,2 – 31,5","Los dos los llevas de contado o financiados, y el envío es gratis.","Selfie con dos dedos; luego de pie"),
         ("31,6 – 34,3","Entra a nuestra página y cotiza el tuyo.","Selfie, señala hacia abajo y sonríe")],
  pantalla=[("0,0 – 5,7","Gancho: «¿Qué iPhone comprar? 2 opciones según tu bolsillo». Resalta «2 opciones»."),
            ("8,3 – 12,6","Tarjeta de producto con la foto adjunta del iPhone 13, sobre la pared vacía que ella señala: «Opción 1 · iPhone 13 · 128 GB» y el precio «$2.090.000» grande. En 10,2 entran dos fichas: «Nuevo y sellado» y «5G»."),
            ("14,8 – 17,0","Tarjeta de producto a pantalla completa con la foto adjunta del iPhone 17: «Opción 2 · iPhone 17 · 256 GB» y el precio «$3.705.000» grande. Debe cubrir toda la imagen en este tramo: en esa toma el brazo de la presentadora sale raro."),
            ("17,2 – 22,7","La tarjeta del iPhone 17 se encoge a un lado y entran tres fichas con la voz: «Pantalla más fluida» (17,2), «Cámara de 48 MP» (19,3) y «El doble de memoria: 256 GB» (21,5)."),
            ("25,1 – 26,7","Las dos tarjetas lado a lado, cada una con su precio. Sin ganador marcado."),
            ("27,2 – 31,5","Dos fichas que entran con la voz: «De contado» (28,5) y «Financiado» (29,2). Luego «Envío gratis» (30,3)."),
            ("31,6 – 34,6","CTA final.")],
  ganchos=["iPhone 13 o iPhone 17: ¿cuál te conviene?","2 iPhone nuevos para 2 bolsillos"],
  extra=["Antes de publicar, confirma en teskycell.com que los dos precios siguen iguales. Si cambiaron, cambia solo el número.","Usa las fotos adjuntas tal cual: no redibujes ni generes los celulares."],
  post="¿iPhone 13 o iPhone 17? Depende de tu bolsillo. Los dos nuevos, de contado o financiados y con envío gratis. Cotiza el tuyo en teskycell.com",
  tags="#iphone #iphone17 #iphone13 #celulares #celularesfinanciados #colombia #tesky"),

 dict(n=7, slug="iphone-17-precio", archivo="video-07-iphone-17-precio.mp4", dur="8,0", sin_voz=True,
  tipo="Gancho de precio (sin voz, en bucle)", quien="nadie: es un clip de producto con las fotos oficiales del iPhone 17 en sus cinco colores",
  idea="El iPhone 17 cambia de color cada 1,6 segundos. Todo el mensaje va escrito: modelo, precio de contado y envío gratis. Pensado para anuncio pagado y para repetirse en bucle.",
  musica="Pista con golpe marcado cada 1,6 segundos (o cada 0,8), para que cada cambio de color caiga en el golpe. Volumen normal: aquí no hay voz.",
  precios="El único precio permitido es «$3.705.000», de contado con envío incluido, para el iPhone 17 de 256 GB, revisado el 24 de diciembre de 2026. No pongas valor de cuota, plazo ni porcentaje.",
  cta_boton="Cotízalo",
  guion=[("0,0 – 1,6","(sin voz)","iPhone 17 color Lavanda"),
         ("1,6 – 3,2","(sin voz)","iPhone 17 color Salvia"),
         ("3,2 – 4,8","(sin voz)","iPhone 17 color Azul neblina"),
         ("4,8 – 6,4","(sin voz)","iPhone 17 color Blanco"),
         ("6,4 – 8,0","(sin voz)","iPhone 17 color Negro")],
  pantalla=[("0,0 – 8,0","Arriba, dentro de la zona segura: «iPhone 17» grande y debajo «256 GB · nuevo y sellado». Fijo todo el clip."),
            ("0,0 – 8,0","Debajo de la tarjeta del celular, el nombre del color cambia con cada foto: «Lavanda» (0,0), «Salvia» (1,6), «Azul neblina» (3,2), «Blanco» (4,8), «Negro» (6,4)."),
            ("0,4 – 8,0","Precio muy grande, en blanco, con «de contado» pequeño al lado: «$3.705.000». Entra con un rebote en 0,4 y se queda."),
            ("1,6 – 8,0","Ficha en lima: «Envío gratis a toda Colombia»."),
            ("4,8 – 8,0","CTA final corto: botón «Cotízalo» y «teskycell.com». También «O llévalo financiado» en pequeño.")],
  ganchos=["iPhone 17 nuevo: $3.705.000","¿En qué color lo quieres?"],
  extra=["No hay subtítulos porque no hay voz.","El primer y el último cuadro deben verse iguales para que el bucle no se note.","Antes de publicar, confirma en teskycell.com que el precio sigue igual."],
  post="iPhone 17 de 256 GB, nuevo y sellado: $3.705.000 de contado, con envío gratis. También financiado. teskycell.com",
  tags="#iphone17 #iphone #apple #celulares #colombia #tesky"),

 dict(n=8, slug="compara-antes-de-comprar", archivo="video-08-compara-antes-de-comprar.mp4", dur="21,1",
  tipo="Compara antes de comprar (reemplaza a «Bajó de precio»: no hay una promoción real que anunciar)", quien="el presentador de Tesky",
  idea="Comparar precios da pereza, así que la página de Tesky ya lo hace: muestra cuánto vale el celular en otras tiendas, cuánto en Tesky y en qué fecha se revisó.",
  musica="Ligera y con algo de humor en la primera mitad; más firme desde el segundo 11.",
  adjuntos=["brand/ugc/apoyo/video-08-comparador-precios.png (captura real de la página, 1080 × 1920)"],
  precios="No escribas ningún precio a mano. Los únicos precios que pueden verse son los que ya trae la captura adjunta, que es una foto real de la página con su fecha de consulta.",
  cta_boton="Compara aquí",
  guion=[("0,0 – 2,0","Antes de comprar un iPhone, haz esto:","Primer plano en selfie, dedo arriba"),
         ("2,2 – 2,9","compara.","Sentado, las manos comparan dos cosas"),
         ("3,0 – 6,6","Yo sé, da pereza abrir cinco páginas.","Sentado; desde 4,5 selfie, muestra cinco dedos con cara de cansancio"),
         ("6,8 – 10,7","Por eso en la nuestra ya lo hicimos por ti.","Sentado, la mano dice «no hace falta»; luego selfie, se toca el pecho"),
         ("11,0 – 17,1","Te mostramos cuánto vale en otras tiendas y cuánto vale en Tesky, con la fecha en que lo revisamos.","Selfie; sentado, pone una mano a cada lado; selfie, se toca la muñeca"),
         ("17,6 – 20,7","Entra a nuestra página y compara.","Selfie, señala hacia abajo y sonríe")],
  pantalla=[("0,0 – 2,9","Gancho: «Antes de comprar un iPhone, haz esto». En 2,2 entra la palabra «Compara» grande y en lima."),
            ("4,5 – 6,6","Cinco pestañas de navegador vacías que se apilan una tras otra, sin logos ni nombres de tiendas."),
            ("8,9 – 10,7","Texto: «Ya lo hicimos por ti»."),
            ("11,0 – 17,1","La captura adjunta entra como tarjeta grande (70 % del ancho) con un acercamiento lento del 100 al 106 %. Resalta por turnos, con un subrayado en lima: el precio tachado de otras tiendas (12,0), el precio de Tesky (14,0) y la línea con la fecha de consulta (15,5)."),
            ("17,6 – 21,1","CTA final.")],
  ganchos=["Comparar precios de iPhone da pereza. Ya lo hicimos","¿Cuánto vale ese iPhone en otras tiendas?"],
  extra=["La comparación solo existe en los celulares donde se encontró el precio de otra tienda: no escribas «en todos los celulares».","No nombres ni muestres logos de otras tiendas fuera de lo que ya trae la captura.","Si el precio de la página cambió, pide una captura nueva en vez de editar los números."],
  post="Antes de comprar celular, compara. En teskycell.com te mostramos el precio en otras tiendas al lado del nuestro, con la fecha en que lo revisamos.",
  tags="#iphone #celulares #comparaprecios #comprarcelular #colombia #tesky"),

 dict(n=9, slug="cotiza-en-un-minuto", archivo="video-09-cotiza-en-un-minuto.mp4", dur="21,2",
  tipo="Cómo se compra", quien="la presentadora de Tesky",
  idea="Cotizar un celular financiado toma un minuto: eliges celular y color, tocas Financiado, llenas tus datos, se abre WhatsApp y un asesor te atiende. La financiera hace el estudio y dice las cuotas.",
  musica="Animada y ordenada, con un toque corto en cada paso.",
  adjuntos=["brand/ugc/apoyo/video-09-recorrido-pagina.mp4 (11,5 segundos; grabación real de la página en un celular, sin sonido)"],
  cta_boton="Cotiza el tuyo",
  guion=[("0,0 – 2,8","¿Sabes cuánto te demoras cotizando tu celular financiado?","Primer plano en selfie"),
         ("3,4 – 4,0","Un minuto.","Selfie, dedo en «uno»"),
         ("4,4 – 5,3","Entras a la página,","Sentada, revisa un celular"),
         ("6,0 – 10,5","eliges el celular y el color, y tocas Financiado.","Selfie, cuenta con los dedos; luego sentada, toca la pantalla"),
         ("10,9 – 13,9","Llenas tus datos, se abre WhatsApp y un asesor te atiende.","Sentada, escribe en el celular; luego selfie"),
         ("14,2 – 16,8","La financiera hace el estudio y te dice las cuotas.","Selfie, explica con la palma arriba"),
         ("17,4 – 19,2","Cotizar no te compromete a nada.","De pie, palmas al frente"),
         ("19,6 – 20,8","Entra y cotiza el tuyo.","Selfie, sonríe")],
  pantalla=[("0,0 – 2,8","Gancho: «Cotiza tu celular financiado en 1 minuto»."),
            ("3,4 – 4,3","«1 minuto» grande y en lima, con un cronómetro simple."),
            ("4,4 – 10,5","La grabación adjunta, dentro de un marco de celular a un lado (45 % del ancho), del segundo 0 al 6: página del producto, toque en «Financiado» y elección de color. Al otro lado, fichas numeradas: «1 Elige el celular y el color» (6,0) y «2 Toca Financiado» (9,0)."),
            ("10,9 – 16,8","Sigue la grabación del segundo 6 al 11,5: botón «Cotiza tu financiación» y formulario. Fichas: «3 Llena tus datos» (10,9), «4 Se abre WhatsApp» (12,0), «5 La financiera te dice las cuotas» (15,7)."),
            ("17,4 – 19,2","Texto grande: «Cotizar no te compromete a nada»."),
            ("19,4 – 21,2","CTA final.")],
  ganchos=["Así se cotiza un celular financiado desde la casa","5 pasos para cotizar tu celular sin salir"],
  extra=["En el segundo 19,4 hay un corte seco entre dos tomas: es intencional, no lo suavices.","No pongas valor de cuota, plazo ni frases como «aprobado» o «sin estudio». La financiera decide.","El logo de la financiera que se alcanza a ver dentro de la grabación hace parte de la página real: no lo agrandes ni lo resaltes."],
  post="Cotizar tu celular financiado toma un minuto: eliges el celular y el color, llenas tus datos y un asesor te atiende por WhatsApp. No te compromete a nada. teskycell.com",
  tags="#celularesfinanciados #celulares #comprarcelular #colombia #tesky"),

 dict(n=10, slug="vale-la-pena-el-iphone-17", archivo="video-10-vale-la-pena-el-iphone-17.mp4", dur="43,1",
  tipo="¿Vale la pena?", quien="el presentador de Tesky",
  idea="Reseña corta y honesta del iPhone 17: lo bueno (pantalla, chip, cámara, memoria, resistencia), lo que hay que saber (no trae cargador) y para quién es.",
  musica="Tranquila, de reseña de tecnología. Baja un poco en «lo que debes saber» (25,3) y vuelve a subir en el cierre.",
  adjuntos=["brand/ugc/apoyo/foto-iphone-17.jpg", "brand/ugc/video-07-iphone-17-precio.mp4 (opcional, como toma de apoyo con los cinco colores)"],
  precios="El único precio permitido es «$3.705.000», de contado con envío incluido, para el iPhone 17 de 256 GB, revisado el 24 de diciembre de 2026. No pongas valor de cuota, plazo ni porcentaje.",
  cta_boton="Cotízalo",
  guion=[("0,0 – 3,7","¿Vale la pena el iPhone diecisiete en dos mil veintisiete?","Primer plano en selfie; luego sentado en el escritorio"),
         ("4,7 – 9,4","Te lo digo sin rodeos: lo bueno y lo que debes saber.","Selfie, la mano corta el aire; luego pulgar arriba"),
         ("9,7 – 13,8","Lo bueno: pantalla de seis punto tres pulgadas a ciento veinte hercios,","Selfie con pulgar arriba; sentado, dibuja un rectángulo con las manos"),
         ("15,0 – 16,6","chip A diecinueve","Selfie, dos dedos"),
         ("16,7 – 20,4","y cámara principal de cuarenta y ocho megapíxeles.","Sentado, tres dedos y gesto de lente; luego selfie"),
         ("20,9 – 25,0","Trae doscientos cincuenta y seis gigas y resiste agua y polvo.","Sentado, abre los brazos; luego selfie, dedos como gotas"),
         ("25,3 – 26,3","Lo que debes saber:","Primer plano, dedo arriba"),
         ("27,3 – 31,0","en la caja viene el cable, no el cargador.","Sentado, abre una caja blanca y niega con la cabeza; luego selfie"),
         ("31,2 – 35,5","¿Para quién es? Para quien quiere un iPhone actual sin pagar lo que vale un Pro.","Selfie; sentado, señala a la cámara; selfie, baja la mano"),
         ("35,8 – 40,2","De contado o financiado, y con envío gratis.","Sentado, las manos pesan como una balanza"),
         ("40,3 – 42,8","Entra a nuestra página y cotízalo.","Selfie, señala hacia abajo y sonríe")],
  pantalla=[("0,0 – 3,7","Gancho: «¿Vale la pena el iPhone 17 en 2027?»."),
            ("7,5 – 9,4","Dos etiquetas: «Lo bueno» (7,5) y «Lo que debes saber» (8,3)."),
            ("9,7 – 20,4","Etiqueta fija «Lo bueno» y la foto adjunta del iPhone 17 en una tarjeta a un lado. Fichas que entran con la voz: «Pantalla de 6,3\" a 120 Hz» (10,1), «Chip A19» (15,0), «Cámara principal de 48 MP» (16,7)."),
            ("20,9 – 25,0","Dos fichas más: «256 GB» (20,9) y «Resiste agua y polvo (IP68)» (23,3)."),
            ("25,3 – 31,0","Cambia la etiqueta a «Lo que debes saber», en blanco sobre azul noche. Tarjeta: «En la caja: cable sí, cargador no»."),
            ("32,5 – 35,5","Texto: «Un iPhone actual, sin precio de Pro»."),
            ("35,8 – 40,2","Tarjeta de precio con la foto: «iPhone 17 · 256 GB · $3.705.000 de contado». Debajo, dos fichas: «Financiado» y «Envío gratis»."),
            ("40,3 – 43,1","CTA final.")],
  ganchos=["iPhone 17: lo bueno y lo que nadie te dice","Antes de comprar el iPhone 17, mira esto"],
  extra=["Las características salen de la ficha oficial de Apple Colombia. No agregues otras ni adjetivos como «el mejor» o «la mejor cámara».","Antes de publicar, confirma en teskycell.com que el precio sigue igual.","Usa la foto adjunta tal cual: no redibujes ni generes el celular."],
  post="¿Vale la pena el iPhone 17 en 2027? Lo bueno y lo que debes saber, sin rodeos. De contado o financiado, con envío gratis. teskycell.com",
  tags="#iphone17 #iphone #apple #reseña #celulares #colombia #tesky"),

 dict(n=11, slug="reyes-magos", archivo="video-11-reyes-magos.mp4", dur="27,6",
  tipo="Humor de temporada: Día de Reyes (dramatización)", quien="Amy y Kevin, los presentadores de Tesky, juntos en una sala. Kevin lleva una corona de papel",
  idea="Kevin no entiende quién pidió mirra. Amy le cuenta qué trae la lista de Reyes este año: un celular nuevo. No hay que ser rey para regalarlo, porque se lleva de contado o financiado y el envío es gratis, así que ni camello hace falta.",
  musica="Instrumental alegre de temporada, ligera, con campanitas suaves. Que no suene a villancico conocido. Baja casi a silencio en las pausas de 3,7 a 5,0 y de 17,7 a 19,0: esos silencios son el chiste.",
  adjuntos=["brand/ugc/apoyo/foto-zte-blade-a35e.jpg", "brand/ugc/apoyo/foto-samsung-a37-5g.jpg", "brand/ugc/apoyo/foto-iphone-17.jpg"],
  precios="El único precio permitido es «desde $380.000 de contado», tal cual. Es el ZTE Blade A35e de 64 GB, con envío incluido, confirmado en la página el 29 de diciembre de 2026. No pongas valor de cuota, plazo ni porcentaje.",
  cta_boton="Elige tu regalo",
  guion=[("0,2 – 2,1","Kevin: Oro, incienso y mirra.","Los dos en el sofá; Kevin cuenta con los dedos"),
         ("2,8 – 3,7","Kevin: ¿Quién pidió mirra?","Kevin voltea a mirar a Amy, confundido"),
         ("3,7 – 5,0","(silencio)","Amy lo mira muy seria"),
         ("5,0 – 6,1","Amy: Nadie, Kevin.","Amy hace una mueca"),
         ("6,4 – 9,0","Amy: Este año la lista de Reyes trae otra cosa.","Amy mira a la cámara y se acerca"),
         ("9,4 – 10,4","Amy: Un celular nuevo.","Selfie de Amy, como contando un secreto"),
         ("10,9 – 12,8","Amy: Y no hay que ser rey para regalarlo:","Amy sentada, deja a un lado la corona"),
         ("13,2 – 16,4","Amy: en Tesky lo llevas de contado o financiado.","Selfie; muestra un dedo y luego dos"),
         ("17,0 – 17,7","Kevin: ¿Y el camello?","Los dos en el sofá; Kevin pregunta muy serio"),
         ("17,7 – 19,0","(silencio)","Amy cierra los ojos y se ríe"),
         ("19,0 – 22,0","Amy: No hace falta: el envío es gratis a toda Colombia.","Amy mira a la cámara; Kevin asiente"),
         ("22,5 – 26,9","Kevin: Entra a nuestra página y elige tu regalo de Reyes.","Kevin solo, señala hacia abajo y sonríe")],
  pantalla=[("0,0 – 3,7","Gancho arriba, sobre la pared vacía: «¿Quién pidió mirra?». Resalta «mirra»."),
            ("0,2 – 3,0","Tres fichas con ícono que caen con la voz en la parte baja, de izquierda a derecha: «Oro» (0,2), «Incienso» (0,8) y «Mirra» (1,7). Deben tapar la mano de Kevin entre 1,6 y 2,6: ahí muestra cuatro dedos en vez de tres."),
            ("3,2 – 5,0","La ficha «Mirra» se queda sola, con un signo de interrogación grande."),
            ("5,0 – 6,1","La ficha «Mirra» se tacha y cae. Efecto de sonido seco."),
            ("6,4 – 9,0","Titular: «La lista de Reyes de este año». Una caja de regalo cerrada tiembla un poco. No reveles todavía qué es."),
            ("9,4 – 10,8","La caja se abre y salen las tres fotos adjuntas, lado a lado, en tarjetas blancas. Texto grande en lima: «Un celular nuevo»."),
            ("10,9 – 12,8","Texto: «No hay que ser rey». Debajo, la foto del ZTE Blade A35e con el precio: «desde $380.000 de contado»."),
            ("13,2 – 16,8","Dos tarjetas que entran con la voz: «De contado» (14,6) y «Financiado» (15,6)."),
            ("17,0 – 19,0","Solo el subtítulo y un camello pequeño dibujado en un solo color, que cruza la pantalla despacio."),
            ("19,1 – 19,8","El camello se devuelve por donde vino."),
            ("20,2 – 22,3","Ficha grande: «Envío gratis a toda Colombia»."),
            ("22,5 – 27,6","CTA final.")],
  ganchos=["Los Reyes ya no traen mirra","Oro, incienso y… ¿un celular?","El regalo de Reyes que sí van a usar"],
  extra=["Hay dos personas hablando: pon los subtítulos de Kevin en blanco y los de Amy en blanco con un subrayado lima, sin escribir sus nombres.","No prometas que el pedido llega antes del 6 de enero ni pongas fecha de entrega.","No agregues imágenes religiosas ni caricaturas de los Reyes Magos: basta con las coronas y las figuras que ya se ven.","Usa las fotos adjuntas tal cual: no redibujes ni generes los celulares.","Antes de publicar, confirma en teskycell.com que el precio sigue igual."],
  post="¿Quién pidió mirra? Este Día de Reyes regala un celular nuevo: de contado o financiado, con envío gratis a toda Colombia. teskycell.com",
  tags="#diadereyes #reyesmagos #regalodereyes #celulares #colombia #tesky"),
]



def prompt(v):
    p = []
    nuevo = v["n"] >= 6
    pago = "se pagan de contado o financiados (una financiera aliada hace el estudio y da las cuotas)" if nuevo else "se pagan a cuotas, financiados o de contado"
    p.append(f"Edita este video vertical de Tesky para TikTok, Reels y Shorts. Tesky es una tienda de celulares de Colombia: {pago}.")
    voz = "sin voz, sin texto y sin música" if v.get("sin_voz") else "con voz en español, sin texto ni música"
    p.append(f"ARCHIVO\n{v['archivo']} · {v['dur']} segundos · vertical · {voz}.")
    if v.get("adjuntos"):
        p.append("MATERIAL DE APOYO (adjunto)\n" + "\n".join("- " + a for a in v["adjuntos"]) + "\nEs material real de la tienda. Úsalo donde lo indica la sección de texto en pantalla.")
    p.append(f"QUÉ ES\n- Tipo de anuncio: {v['tipo']}.\n- Quién habla: {v['quien']}.\n- Idea: {v['idea']}\n- Objetivo: que la persona vea el video completo y entre a la web a {'cotizar su celular' if nuevo else 'pedir su cupo'}.")
    nt = NO_TOCAR + "".join("\n- " + e for e in v["extra"])
    if v.get("precios"):
        nt = nt.replace("- No agregues precios, cuotas, porcentajes, plazos, sellos", "- " + v["precios"] + "\n- No agregues cuotas, porcentajes, plazos, sellos")
    if v.get("sin_voz"):
        nt = nt.replace("- No cambies ni agregues palabras al guion. Los subtítulos dicen exactamente lo que se oye.\n", "")
    p.append(nt); p.append(ESTILO); p.append(REGLAS)
    p.append("MÚSICA\n" + v["musica"])
    p.append("GUION CON TIEMPOS (segundos)\n" + "\n".join(f"{t} · {d}  [{s}]" for t, d, s in v["guion"]))
    p.append("TEXTO EN PANTALLA Y TARJETAS (segundos)\n" + "\n".join(f"{t} · {q}" for t, q in v["pantalla"]))
    p.append(CTA_NUEVO.replace("{boton}", v["cta_boton"]) if nuevo else CTA)
    p.append("GANCHOS ALTERNOS PARA VARIANTES\n" + "\n".join(f"- {g}" for g in v["ganchos"]))
    p.append(EXPORTAR)
    return "\n\n".join(p)

def main():
    os.makedirs(SALIDA, exist_ok=True)
    for v in VIDEOS:
        adj = "".join("- `" + a.split(" (")[0] + "`\n" for a in v.get("adjuntos", []))
        md = f"""# Prompt de edición — Video {v['n']}

Adjunta al sistema de edición estos archivos y pega el prompt completo:

- `brand/ugc/{v['archivo']}`
- `brand/web/tesky-wordmark-blanco.png`
{adj}
## Prompt

```text
{prompt(v)}
```

## Para publicar

Texto: "{v['post']}"

Etiquetas: {v['tags']}

Al publicar, marca el video como contenido generado con IA.
"""
        open(f"{SALIDA}/video-{v['n']:02d}-prompt.md", "w").write(md)
        print("ok", v["n"], len(prompt(v)), "caracteres")

if __name__ == "__main__":
    main()
