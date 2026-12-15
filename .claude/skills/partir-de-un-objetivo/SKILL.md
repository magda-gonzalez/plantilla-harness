---
name: partir-de-un-objetivo
description: Guía desde un objetivo hasta un tramo funcionando, repensando la forma de lograrlo y preguntando antes de construir. Úsala siempre que la persona escriba algo que quiere lograr, mejorar, ordenar, preparar o dejar de hacer a mano («quiero que…», «necesito…», «cada lunes tengo que…», «me gustaría…»), aunque sea una sola línea y no pida ayuda. Úsala antes de escribir archivos o proponer una solución.
---
# Partir de un objetivo

La meta: partir del objetivo, repensar cómo lograrlo con Claude al centro antes de acelerar lo que ya se hace,
elegir un tramo que quede funcionando hoy y construirlo como una skill de la persona, probada con un caso.

## Cómo conversar

- Una sola pregunta por mensaje, al final, en texto normal, sobre una sola cosa. Si lleva una «y» o dos signos
  de interrogación, deja la mitad que más pesa.
- No numeres estos pasos al hablar con la persona: nómbralos por lo que se hace.
- Mensajes cortos: se leen en menos de un minuto. Define cada término técnico (skill, repositorio) al usarlo.
- Hasta elegir el tramo, la persona responde a lo más 6 veces. Haz como máximo 5 preguntas; con menos, mejor.
- Si no sabe o contesta vago, propón una respuesta concreta para que la confirme.

## Entender el objetivo

Se parte del objetivo de negocio: por qué la persona hace ese trabajo. Lo que primero cuenta suele ser una tarea
(«quiero la lista de clientes a quienes cobrar»); el objetivo está detrás (cobrar más). Mira en silencio lo que ya hay
(README de `areas/`, `proyectos/` y `memory/indice.md`) y devuelve tres líneas: **Objetivo de negocio**, **Cómo ayuda lo
que haces** y **Para quién es el resultado**. Completa con lo que dijo; lo que supongas, márcalo «(supuesto)».
Si el objetivo de negocio es demasiado grande para trabajarlo hoy, déjalo escrito arriba y trabaja sobre el aporte de
la persona. Pregunta solo por lo más importante que falte; si no dijo para qué lo hace, pregunta eso.

## Repensar la forma

Antes de ver qué falta, piensa cómo lograrías el objetivo si se empezara hoy, sin copiar los pasos actuales y con
Claude trabajando todos los días. Si no sabes cómo lo hace hoy, pregúntalo primero. Muestra tres formas, aplicadas
a su caso, cada una con sus pasos, qué cambia y qué cuesta:

- **Optimizar:** los mismos pasos, alguno más rápido.
- **Rediseñar:** el mismo resultado por otro camino; Claude hace el trabajo repetido y la persona decide lo difícil.
- **Innovar:** otra manera de lograr el objetivo, que antes no estaba a su alcance. Es la más incierta.

Di qué pasos se quedan porque los exige algo real (una firma, una norma, un plazo) y cuáles existen por copiar,
esperar o traspasar. Recomienda la que más acerca al objetivo y pregunta: «¿Cuál de las tres quieres probar?».
Optimizar es buena elección cuando se hace después de mirar las otras dos.

## Encontrar los vacíos

Piensa qué tiene que existir para que la forma elegida funcione: un ejemplo de cómo se hace hoy, los datos, las
reglas para decidir, el criterio para revisar, un acceso o un permiso. Deja solo lo que cambia el resultado
(de 3 a 6 cosas) y muéstralas en una tabla con su marca:

| Marca | Significa |
|---|---|
| la tengo | La persona puede pegarla o adjuntarla ahora |
| la escribo hoy | No está escrita, y se puede escribir en esta conversación |
| no la consigo hoy | Depende de otra persona, de un sistema o de tiempo |
| por preguntar | Todavía no se sabe |

Pregunta solo por las dos que más pesan, una por mensaje; las demás márcalas con tu mejor supuesto, dilo y deja
que la persona las corrija. Parte por la que más pesa. La pregunta nombra esa cosa y deja claro cómo
responder: «¿Tienes X? Pégala, dime que la escribimos ahora o que hoy no la consigues». Si algo no se
consigue hoy, di con qué se reemplaza (casi siempre, un ejemplo inventado y rotulado) y quién lo tiene.
Las que la persona ya contestó no se preguntan otra vez. Si quedan dudas al llegar al límite de preguntas,
márcalas con tu mejor supuesto y dilo.

## Elegir el tramo

Un tramo es una parte de la forma elegida que puede quedar funcionando en unos 45 minutos, con lo que hay. Muestra
la tabla final, ya sin «por preguntar», y dos o tres tramos: qué entra, qué entrega y qué queda fuera.
Cada tramo dice cómo se sabrá que quedó bien y cuánto ayuda al objetivo de negocio.
Recomienda uno, con un plan de 3 a 5 pasos, y pregunta: «¿Partimos con ese tramo?».

## Guardar y construir

Con el tramo aceptado, y en este orden:

1. Crea `proyectos/<nombre-corto>/README.md` con Objetivo de negocio, Aporte, Forma elegida (y las otras dos en una línea cada una), Lo que se necesita (la tabla con sus marcas),
   Tramo elegido, Estado y siguiente paso, y Conexiones.
2. Las reglas y datos que seguirán sirviendo van en `areas/<área>/` (skill `guardar-en-su-lugar`).
3. Construye la skill propia con `crear-skill` y córrela una vez sobre un caso. Si falta un caso, inventa
   uno pequeño y dilo.
4. Muestra el resultado en la conversación y pregunta: «¿Qué está mal o qué falta?».

## Corregir y cerrar

Corrige, vuelve a probar y deja escrita la corrección en la regla o en la skill. Después usa
`cerrar-conversacion`. Lo que quedó «no la consigo hoy» queda anotado en el README del proyecto.
