# Clasificar los chats del día

- **Fecha:** 2026-12-15
- **De dónde sale:** definiciones del README del proyecto 14 en el Drive de Magda (2026-12-14). La lista de
  palabras de cortesía es un supuesto de hoy.

## La regla

Cada chat del día cae en **un solo** grupo. Se revisa en este orden y gana el primero que se cumple:

| Orden | Grupo | Cuándo |
|---|---|---|
| 1 | **Cerrado sin respuesta** | Ninguna ejecutiva escribió en el chat, o Chattigo no registra primera respuesta. |
| 2 | **Cliente esperando al cierre** | El último mensaje es del cliente, nadie le respondió después y no es solo cortesía. |
| 3 | **No cumple** | Hubo respuesta, pero la primera tardó más de 3 minutos. |
| 4 | **Cumple** | La primera respuesta llegó en 3 minutos o menos. |

- **Solo cortesía:** el mensaje tiene únicamente palabras como «gracias», «ok», «ya», «listo», «dale», «perfecto»
  o emojis. Un mensaje así no deja al cliente esperando.
- Los grupos 1 y 2 van a la **lista para volver a contactar**.
- Los grupos 1, 2 y 3 que no cumplieron la meta van al **detalle por ejecutiva**, con su causa probable.
- Para el porcentaje de la meta, los grupos 1 y 3 no cumplen. El grupo 2 cumple o no según su primera respuesta.

## Ejemplo

El cliente pregunta por su visita, la ejecutiva responde a los 2 minutos y pide el RUT. El cliente envía el RUT
y el chat se cierra sin otra respuesta. Grupo: **cliente esperando al cierre**, porque el último mensaje es del
cliente y no es cortesía. Para la meta, sí cumple. Si el último mensaje hubiera sido «ok, gracias», el grupo
sería **cumple**.

## Conexiones

- `usa` [Meta de primera respuesta](meta-primera-respuesta.md): define qué es cumplir
- `parte-de` [Servicio al cliente](README.md): es una de las reglas del área
