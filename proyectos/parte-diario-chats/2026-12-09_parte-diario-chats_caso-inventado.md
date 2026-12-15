# Parte diario de chats SAC · 2026-12-09

*Caso de prueba: todos los chats, ejecutivas y clientes son inventados.*

## Resumen del equipo

| Chats en horario | Cumplen (≤ 3 min) | Cumplimiento | Meta | Fuera de horario | Para volver a contactar |
|---|---|---|---|---|---|
| 11 | 3 | **27,3 %** | 70 % | 1 | 4 |

## Clientes para volver a contactar

### Chat C04 · 09:40 · Berta Soto · cerrado sin respuesta

Lo que escribió el cliente:
> El purificador gotea por abajo desde ayer

Ficha del bot: Cliente: Camila Vera. Consulta: falla

Borrador:

> Hola Camila, te escribe Maihue. Ayer nos contaste que tu purificador gotea por abajo y no te respondimos a tiempo, lo siento. ¿Sigue goteando, para verlo hoy mismo?

### Chat C05 · 12:10 · Berta Soto · cliente esperando al cierre

Lo que escribió el cliente:
> Me cobraron dos veces este mes
> Te mando la foto, me cobraron $25.990 dos veces

Ficha del bot: Cliente: Jorge Castro. Consulta: cobro

Borrador:

> Hola Jorge, te escribe Maihue. Ayer nos mandaste la foto de la boleta por el cobro doble de $25.990 y quedaste esperando nuestra respuesta, lo siento. ¿Lo revisamos hoy contigo?

### Chat C11 · 11:00 · Carla Díaz · cerrado sin respuesta

Lo que escribió el cliente:
> Necesito cambiar la fecha de instalación, no voy a estar el viernes

Ficha del bot: Cliente: Diego Soto. Consulta: instalación

Borrador:

> Hola Diego, te escribe Maihue. Ayer nos pediste cambiar la fecha de tu instalación porque no vas a estar el viernes y no te respondimos a tiempo, lo siento. ¿Qué día te acomoda?

### Chat C12 · 19:30 · Ana Rojas · cerrado sin respuesta · fuera de horario

Lo que escribió el cliente:
> Me cambié de casa, ¿cómo actualizo la dirección?

Ficha del bot: Cliente: Paula Reyes. Consulta: dirección

Borrador:

> Hola Paula, te escribe Maihue. Anoche nos preguntaste cómo actualizar tu dirección porque te cambiaste de casa y no alcanzamos a responderte, lo siento. ¿Me compartes la nueva dirección para actualizarla hoy?

## Por ejecutiva (chats en horario)

| Ejecutiva | Chats | Cumplen | Cumplimiento |
|---|---|---|---|
| Ana Rojas | 3 | 1 | 33,3 % |
| Berta Soto | 4 | 1 | 25,0 % |
| Carla Díaz | 4 | 1 | 25,0 % |

### Ana Rojas

| Chat | Hora | Primera respuesta | Causa probable | Qué conversar |
|---|---|---|---|---|
| C02 | 11:30 | 7,0 min | demora corta | ritmo de respuesta, sin urgencia |
| C03 | 17:25 | 5,0 min | última hora | cómo se reparte la carga al final del día |

### Berta Soto

| Chat | Hora | Primera respuesta | Causa probable | Qué conversar |
|---|---|---|---|---|
| C04 | 09:40 | sin respuesta | cerró sin escribir | por qué lo cerró sin escribir y si le correspondía |
| C06 | 14:00 | 10,0 min | llegó transferido | ver con quien transfirió; validar cómo mide Chattigo el tiempo del transferido |
| C07 | 17:40 | 8,0 min | llegó transferido | ver con quien transfirió; validar cómo mide Chattigo el tiempo del transferido |

### Carla Díaz

| Chat | Hora | Primera respuesta | Causa probable | Qué conversar |
|---|---|---|---|---|
| C08 | 10:15 | 25,0 min | demora larga | qué estaba haciendo en ese momento |
| C10 | 16:20 | 3,3 min | demora corta | ritmo de respuesta, sin urgencia |
| C11 | 11:00 | sin respuesta | cerró sin escribir | por qué lo cerró sin escribir y si le correspondía |

## Causas del día

| Causa | Chats |
|---|---|
| demora corta | 2 |
| cerró sin escribir | 2 |
| llegó transferido | 2 |
| última hora | 1 |
| demora larga | 1 |

## Para el Jefe SAC

- El equipo cumplió **27,3 %** (3 de 11 chats en horario), muy lejos de la meta de 70 %.
- Ninguna causa domina: demora corta, cerró sin escribir y llegó transferido suman 2 chats cada una. Las dos de
  «cerró sin escribir» son clientes que nadie atendió.
- Llama primero a Camila (C04, el purificador gotea) y a Jorge (C05, cobro doble); después a Diego (C11) y
  a Paula (C12).

## Conexiones

- `sale-de` [Skill parte-diario-chats](../../.claude/skills/parte-diario-chats/SKILL.md): es su primera prueba, sobre el caso inventado
- `parte-de` [Parte diario de chats SAC](README.md): es el resultado del paso 4 del tramo
