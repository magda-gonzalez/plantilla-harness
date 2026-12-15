---
name: cerrar-conversacion
description: Cierra una conversación dejando escrito lo aprendido y el siguiente paso. Úsala cuando la persona diga «cierra», «terminamos», «hasta aquí», «qué aprendimos», se despida, o cuando el resultado ya se probó y no queda nada que construir.
---
# Cerrar la conversación

La próxima conversación parte sin saber lo que pasó en esta. Lo que no quede escrito se pierde.

## 1. Proponer

Muestra, antes de escribir:

- **Qué quedó funcionando** y con qué frase se pide.
- **Qué aprendimos** (a lo más 4 cosas): correcciones, preferencias, datos o fallas. Cada una con su destino:
  una regla en `areas/`, una skill, un hecho en `memory/` o una decisión en `decisiones/`.
- **Qué quedó pendiente** y el siguiente paso, incluido lo marcado «no la consigo hoy» y quién lo tiene.

Termina con una pregunta: «¿Lo guardo así?».

## 2. Escribir con un sí

Sin un sí, no se escribe lo aprendido. Con el sí:

1. Guarda cada cosa con `guardar-en-su-lugar`.
2. En el README del proyecto, actualiza «Estado y siguiente paso»: fecha, qué cambió, qué quedó pendiente,
   qué no tocar y el siguiente paso.
3. Corre `python3 scripts/grafo.py`, confirma y sube. Si quedó en una rama aparte, abre un pull request y
   di que hay que juntarlo para que la próxima conversación lo vea.

## 3. Despedir

Tres líneas: qué se guardó, dónde, y la frase para retomar (por ejemplo, «sigamos con <proyecto>»).
