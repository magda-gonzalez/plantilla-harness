---
name: parte-diario-chats
description: Arma el parte diario de chats SAC para el Jefe SAC con los chats de un día de Chattigo, con la lista de clientes para volver a contactar (con borrador) y los chats que no cumplieron por ejecutiva, con su causa probable. Úsala cuando la persona diga «parte diario», «parte de chats», «quién quedó sin respuesta ayer» o «revisa los chats de ayer».
---
# Parte diario de chats SAC

## Qué necesita

- **Detalle de primera respuesta** del tablero SAC (JSON, una entrada por chat), bajado a mano mientras no haya
  otro acceso.
- **Historial de conversaciones** de Chattigo (JSON por `id_chat`, con los mensajes).
- **La fecha** del día a revisar (normalmente, ayer). Si no la dice, pregunta.

Si falta uno de los dos archivos, dilo y pregunta. No inventes chats.

## Pasos

1. Corre el programa, que clasifica cada chat y cuenta el cumplimiento:
   `python3 -I .claude/skills/parte-diario-chats/parte_diario.py <detalle.json> <historial.json> <AAAA-MM-DD> <salida.md>`
2. Revisa que el resumen cuadre: chats en horario = cumplen + no cumplen.
3. Reemplaza cada `[[BORRADOR]]` por un mensaje que siga la regla
   [mensaje para volver a contactar](../../../areas/servicio-al-cliente/mensaje-recontacto.md): trato de «tú»,
   tres frases como máximo, retoma lo que escribió el cliente, sin promesas. Si la ficha del bot trae el nombre
   del cliente, úsalo; si no, «Hola».
4. Al final del parte, escribe tres líneas para el Jefe SAC: cómo le fue al equipo frente a la meta, la causa
   que más se repitió y a quién conviene llamar primero.
5. Muestra el parte en la conversación.

## Qué entrega

Un archivo `AAAA-MM-DD_parte-diario-chats.md` con: resumen del equipo, clientes para volver a contactar (con su
borrador), detalle por ejecutiva con causa probable y qué conversar, y las causas del día.

**Con datos reales, el parte se guarda fuera del repositorio** (por ejemplo, en
`proyectos/parte-diario-chats/partes/`, que Git no sube, o en el Drive del proyecto). Trae mensajes de clientes
y el repositorio es público.

## Cómo se comprueba

- Cada chat cae en un solo grupo, según [clasificar chats](../../../areas/servicio-al-cliente/clasificar-chats.md).
- Cada chat que no cumplió tiene una causa, según [causa probable](../../../areas/servicio-al-cliente/causa-probable.md).
- Cada borrador menciona lo que pidió ese cliente.
- Se prueba con `caso.md`, que trae un día inventado y lo que debe salir.

## Qué no hace

- No envía mensajes: los borradores los revisa y los envía una persona por Chattigo.
- No baja los datos del tablero: eso depende de un acceso que hoy no existe.
- No juzga a las ejecutivas: la causa es probable y se conversa.

## Conexiones

- `usa` [Meta de primera respuesta](../../../areas/servicio-al-cliente/meta-primera-respuesta.md): define cuándo un chat cumple y el horario
- `usa` [Clasificar los chats del día](../../../areas/servicio-al-cliente/clasificar-chats.md): reparte los chats en grupos
- `usa` [Causa probable](../../../areas/servicio-al-cliente/causa-probable.md): explica por qué no cumplió
- `usa` [Mensaje para volver a contactar](../../../areas/servicio-al-cliente/mensaje-recontacto.md): guía los borradores
- `parte-de` [Parte diario de chats SAC](../../../proyectos/parte-diario-chats/README.md): es la skill del tramo elegido
