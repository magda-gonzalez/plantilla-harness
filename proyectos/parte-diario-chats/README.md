# Parte diario de chats SAC

- **Inicio:** 2026-12-15
- **Dueña:** Magda González, Head of Customer Support (Maihue)
- **Para qué se hace:** entrega del curso de Claude e IA. Es el rediseño de un proceso de servicio al cliente,
  hecho con la skill `partir-de-un-objetivo`.

## Objetivo

**Objetivo de negocio:** que ningún cliente que escribe por chat se quede esperando o sin respuesta, para
cuidar su satisfacción y evitar bajas (supuesto).

**Aporte de Magda:** define cómo se atiende, la meta de primera respuesta (3 minutos o menos en al menos el
70 % de los chats en horario) y cómo se revisa a cada ejecutiva.

**Para quién es el resultado:** el Jefe SAC, que recibe el parte cada mañana, y las ejecutivas, que reciben
comentarios al día siguiente. Además, la entrega del curso.

**Cómo se sabe que quedó bien:** al correr la skill sobre un día de chats, cada chat cae en el grupo que
dictan las reglas, y cada borrador para volver a contactar a un cliente menciona lo que ese cliente pidió.

### El problema, con cifras

Del README del proyecto 14 de Magda en Drive (`14_Tiempos-respuesta-chats`), chats en horario entre el 1 de
noviembre y el 10 de diciembre de 2026:

- Solo el **49,1 %** se respondió en 3 minutos o menos (noviembre 51,2 %, diciembre 43,3 %). La meta es 70 %.
- Los chats que llegan transferidos cumplen **29,3 %**, contra 52,1 % de los que se asignan directo.
- **138** chats se cerraron sin que ninguna ejecutiva respondiera (7,1 %).
- En **179** chats, el último mensaje fue del cliente y quedó sin respuesta.
- En la franja de las 17:00, el cumplimiento baja a 41 %.

## Cómo se hace hoy

Todo pasa por Chattigo. Vambe lo va a reemplazar, pero sigue en implementación.

1. El cliente escribe por WhatsApp y el bot le responde primero.
2. El bot deja una ficha (nota interna) y Chattigo asigna el chat a una ejecutiva.
3. La ejecutiva responde o transfiere el chat a otra ejecutiva.
4. La ejecutiva cierra el chat con una tipificación.
5. El tablero SAC muestra el cumplimiento al día siguiente, desde las 09:00. Para ver el detalle chat por chat,
   Magda baja los datos a mano.

Nadie revisa a diario qué clientes quedaron sin respuesta. Los comentarios a cada ejecutiva llegan tarde o no
llegan.

## Forma elegida: rediseñar

Cada mañana, Claude revisa los chats del día anterior y entrega al Jefe SAC un **parte diario**:

1. **Clientes para volver a contactar:** chats cerrados sin respuesta y clientes que quedaron esperando al
   cierre, cada uno con un borrador de mensaje listo para revisar y enviar.
2. **Por ejecutiva:** su cumplimiento del día y los chats que no cumplieron, con la causa probable (llegó
   transferido, se cerró sin escribir al cliente, franja de las 17:00, demora larga).
3. **Resumen del equipo:** cumplimiento del día comparado con la meta.

El Jefe SAC decide a quién recontactar y qué conversar con cada ejecutiva. Claude no envía nada.

**Pasos que se quedan porque los exige algo real:** la respuesta de una persona cuando el caso la necesita, y
la meta de 3 minutos, que está en el KPI y en la remuneración variable del equipo.

**Pasos que existían por esperar, copiar o traspasar:** la revisión al día siguiente o a fin de mes, el cruce
manual de los datos y las transferencias sin seguimiento.

**Las otras dos formas, que se miraron y se dejaron:**

- *Optimizar:* el mismo proceso, con un informe semanal que arma Claude. Llega tarde y no rescata al cliente.
- *Innovar:* que la IA avise al cliente cuánto va a esperar y deje a la ejecutiva una respuesta lista al
  derivar. Depende de Vambe, que aún no está en uso.

## Lo que se necesita

| Qué se necesita | Marca | Detalle |
|---|---|---|
| Formato de la entrega | la tengo | Lo que deja en este repositorio la skill `partir-de-un-objetivo`: este README, las reglas en `areas/` y una skill probada con un caso. |
| Reglas para clasificar cada chat | la tengo | Salen de las definiciones del proyecto 14. Se copian en `areas/servicio-al-cliente/`. |
| Cómo escribir el mensaje para volver a contactar a un cliente | la escribo hoy | Corto, se disculpa por la demora, retoma lo que el cliente pidió y ofrece resolverlo. |
| Caso de prueba | la escribo hoy | Un día con unos 12 chats **inventados** que siguen la estructura real de Chattigo. No se suben datos de clientes. |
| Bajar los datos cada día sin entrar con usuario al tablero | no la consigo hoy | Depende de Efraín Moraga (tablero SAC). Mientras tanto, se bajan a mano el detalle del tablero y el historial de conversaciones. |

## Tramo elegido

**Parte diario completo.** Entra la lista de clientes para volver a contactar con sus borradores, los chats que
no cumplieron por ejecutiva con su causa probable, y el resumen del equipo. Queda fuera la bajada automática de
los datos.

Plan:

1. Crear este README. ✔
2. Guardar las reglas de clasificación y del mensaje en `areas/servicio-al-cliente/`. ✔
3. Crear la skill `parte-diario-chats` con `crear-skill`. ✔
4. Armar el día inventado y correr la skill sobre él. ✔
5. Mostrar el parte a Magda y corregir lo que haga falta. ✔

## Estado y siguiente paso

- **2026-12-15:** se eligió el rediseño y el tramo del parte diario completo. README creado.
- **2026-12-15:** reglas guardadas en `areas/servicio-al-cliente/`: meta, clasificación, causa probable y
  mensaje para volver a contactar.
- **2026-12-15:** Magda confirma que el recontacto se envía por Chattigo como mensaje libre y que al cliente se
  le trata de «tú».
- **2026-12-15:** skill `parte-diario-chats` creada, con su programa (`parte_diario.py`) y un caso inventado
  de 12 chats (`caso.md`), con lo esperado escrito antes de probar. Los partes con datos reales van en
  `partes/`, que Git no sube.
- **2026-12-15:** prueba sobre el caso inventado: los 12 chats cayeron en el grupo esperado, con 27,3 % de
  cumplimiento, 4 clientes para volver a contactar y 8 causas. Correcciones a la skill: decimales con coma; el
  ejemplo de la regla del mensaje tenía cuatro frases y quedó en tres. Resultado:
  [parte del caso](2026-12-09_parte-diario-chats_caso-inventado.md).
- **2026-12-15:** Magda revisó el parte del caso inventado y lo aprobó sin cambios. Tramo terminado.
- **2026-12-15 (cierre):** se guardaron en `memory/` tres hechos: cifras con coma decimal, repositorio
  público y acceso a GitHub. Se abrió una propuesta de cambio (pull request) para juntar la rama con `main`.
- **No tocar:** el caso inventado (`caso.md` y `caso/`), porque es la prueba de la skill. Si se cambia una
  regla, se corrige el caso y se vuelve a probar.
- **Pendiente:** validar el orden de las causas con el Jefe SAC, y con Efraín Moraga cómo mide Chattigo los
  chats transferidos.
- **Siguiente paso:** correr la skill con un día real (bajando a mano los dos archivos) y guardar el parte en
  `partes/`, que no se sube.
- **Por confirmar con el Jefe SAC:** el orden de las causas probables.
- **Queda pendiente:** que Efraín Moraga dé un acceso a los datos sin entrar con usuario al tablero. Sin eso,
  el parte depende de que alguien baje los archivos cada mañana.

## Conexiones

- `sale-de` [Proyecto 14 en Drive](https://drive.google.com/drive/folders/1DYDGpVFXURh05vnqgElsz2fSgsCVAnVs): de ahí vienen las cifras, las definiciones y la estructura de los datos
- `usa` [Meta de primera respuesta](../../areas/servicio-al-cliente/meta-primera-respuesta.md): define cuándo un chat cumple
- `usa` [Clasificar los chats del día](../../areas/servicio-al-cliente/clasificar-chats.md): reparte los chats en grupos
- `usa` [Causa probable](../../areas/servicio-al-cliente/causa-probable.md): explica por qué un chat no cumplió
- `usa` [Mensaje para volver a contactar](../../areas/servicio-al-cliente/mensaje-recontacto.md): guía los borradores
- `usa` [Skill parte-diario-chats](../../.claude/skills/parte-diario-chats/SKILL.md): arma el parte cada día
