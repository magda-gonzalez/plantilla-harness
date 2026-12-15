# Causa probable de un chat que no cumplió

- **Fecha:** 2026-12-15
- **De dónde sale:** hallazgos del README del proyecto 14 en el Drive de Magda (2026-12-14). El orden y los
  cortes de 15 minutos son un supuesto de hoy y se validan con el Jefe SAC.

## La regla

A cada chat que no cumplió se le asigna **una** causa. Gana la primera que se cumple:

| Orden | Causa | Cuándo | Qué se conversa con la ejecutiva |
|---|---|---|---|
| 1 | **Cerró sin escribir** | La ejecutiva cerró el chat y nunca le escribió al cliente. | Por qué lo cerró y si le correspondía. |
| 2 | **Llegó transferido** | La primera asignación fue a otra persona y luego hubo una transferencia. | Ver con quien transfirió. Ojo: Chattigo podría medir el tiempo desde antes de la transferencia (por validar con Efraín Moraga). |
| 3 | **Última hora** | Se asignó en la última hora del horario (de 17:00 a 18:00, o de 15:00 a 16:00 el sábado). | Cómo se reparte la carga al final del día. |
| 4 | **Demora larga** | La primera respuesta tardó más de 15 minutos. | Qué estaba haciendo en ese momento. |
| 5 | **Demora corta** | La primera respuesta tardó entre 3 y 15 minutos. | Ritmo de respuesta, sin urgencia. |

Por qué este orden: según el proyecto 14, los chats transferidos cumplen 29,3 % contra 52,1 % de los
directos, y en la franja de las 17:00 el cumplimiento baja a 41 %.

## Ejemplo

Un chat entra a las 17:20, lo toma una ejecutiva, lo transfiere, y la segunda responde a los 9 minutos.
Cumple dos causas (transferido y última hora); gana **llegó transferido**, porque va antes en la lista.

## Conexiones

- `usa` [Clasificar los chats del día](clasificar-chats.md): decide qué chats no cumplieron
- `parte-de` [Servicio al cliente](README.md): es una de las reglas del área
