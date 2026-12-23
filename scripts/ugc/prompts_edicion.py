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
         ("23,4 – 24,6","No hay que pagarlo todo de una.","Selfie, la mano dice no"),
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
            ("23,4 – 24,6","Titular: «No hay que pagarlo todo de una»."),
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
]

def prompt(v):
    p = []
    p.append(f"Edita este video vertical de Tesky para TikTok, Reels y Shorts. Tesky es una tienda de celulares nuevos de Colombia: se pagan a cuotas, financiados o de contado.")
    p.append(f"ARCHIVO\n{v['archivo']} · {v['dur']} segundos · vertical · con voz en español, sin texto ni música.")
    p.append(f"QUÉ ES\n- Tipo de anuncio: {v['tipo']}.\n- Quién habla: {v['quien']}.\n- Idea: {v['idea']}\n- Objetivo: que la persona vea el video completo y entre a la web a pedir su cupo.")
    nt = NO_TOCAR + "".join("\n- " + e for e in v["extra"])
    p.append(nt); p.append(ESTILO); p.append(REGLAS)
    p.append("MÚSICA\n" + v["musica"])
    p.append("GUION CON TIEMPOS (segundos)\n" + "\n".join(f"{t} · {d}  [{s}]" for t, d, s in v["guion"]))
    p.append("TEXTO EN PANTALLA Y TARJETAS (segundos)\n" + "\n".join(f"{t} · {q}" for t, q in v["pantalla"]))
    p.append(CTA)
    p.append("GANCHOS ALTERNOS PARA VARIANTES\n" + "\n".join(f"- {g}" for g in v["ganchos"]))
    p.append(EXPORTAR)
    return "\n\n".join(p)

def main():
    os.makedirs(SALIDA, exist_ok=True)
    for v in VIDEOS:
        md = f"""# Prompt de edición — Video {v['n']}

Adjunta al sistema de edición estos dos archivos y pega el prompt completo:

- `brand/ugc/{v['archivo']}`
- `brand/web/tesky-wordmark-blanco.png`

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
