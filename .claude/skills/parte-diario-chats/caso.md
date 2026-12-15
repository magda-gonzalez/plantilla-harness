# Caso de prueba: miércoles 9 de diciembre de 2026 (inventado)

**Todo es inventado:** chats, ejecutivas (Ana Rojas, Berta Soto, Carla Díaz), clientes y mensajes. Sigue la
estructura real de los archivos del tablero SAC y del historial de Chattigo (proyecto 14 en el Drive de Magda).

## Entrada

- `caso/detalle_pra.json`: 12 chats del día, con su primera respuesta en segundos.
- `caso/historial.json`: los mensajes de cada chat.

| Chat | Ejecutiva | Hora | Primera respuesta | Qué pasa |
|---|---|---|---|---|
| C01 | Ana | 10:05 | 1 min | Responde y el cliente cierra con «gracias!» |
| C02 | Ana | 11:30 | 7 min | Responde tarde; el cliente dice «ok» |
| C03 | Ana | 17:25 | 5 min | Responde tarde, en la última hora |
| C04 | Berta | 09:40 | sin respuesta | El purificador gotea; nadie escribe |
| C05 | Berta | 12:10 | 2 min | Pide la boleta; el cliente la manda y nadie responde |
| C06 | Berta | 14:00 | 10 min | Llega transferido desde Carla |
| C07 | Berta | 17:40 | 8 min | Llega transferido desde Ana, en la última hora |
| C08 | Carla | 10:15 | 25 min | Demora larga en una baja |
| C09 | Carla | 15:00 | 1,5 min | Responde a tiempo |
| C10 | Carla | 16:20 | 3,3 min | Se pasa por poco; el cliente dice «ok 👍» |
| C11 | Carla | 11:00 | sin respuesta | Quiere cambiar la fecha de instalación; nadie escribe |
| C12 | Ana | 19:30 | sin respuesta | Fuera de horario; quiere actualizar su dirección |

## Lo que se espera (escrito antes de probar)

**Resumen:** 11 chats en horario, 3 cumplen (C01, C05 y C09), **27,3 %** contra una meta de 70 %. Un chat está fuera
de horario (C12). Hay 4 clientes para volver a contactar.

C05 cumple la meta (primera respuesta de 2 minutos), pero igual va a la lista para volver a contactar,
porque el cliente quedó esperando al cierre. No aparece en el detalle por ejecutiva.

**Clientes para volver a contactar:** C04 (gotea), C05 (cobro doble, envió la boleta), C11 (cambio de fecha de
instalación) y C12 (dirección, fuera de horario). Cada borrador menciona eso, trata de «tú» y usa el nombre de
la ficha del bot.

**Grupos:** C01 y C09 son «cumple». C02, C03, C06, C07, C08 y C10 no cumplen. C04, C11 y C12 son «cerrado sin
respuesta». C05 es «cliente esperando al cierre». C02 y C10 **no** son «cliente esperando», porque «ok» es
cortesía.

**Causas probables:**

| Ejecutiva | Chat | Causa |
|---|---|---|
| Ana | C02 | demora corta |
| Ana | C03 | última hora |
| Berta | C04 | cerró sin escribir |
| Berta | C06 | llegó transferido |
| Berta | C07 | llegó transferido (gana a «última hora») |
| Carla | C08 | demora larga |
| Carla | C10 | demora corta |
| Carla | C11 | cerró sin escribir |

**Por ejecutiva:** Ana 1 de 3 (33,3 %), Berta 1 de 4 (25 %), Carla 1 de 4 (25 %).
