---
name: crear-skill
description: Convierte un trabajo en una skill propia del repositorio y la prueba con un caso. Úsala cuando haya un tramo elegido que construir, o cuando la persona diga «esto lo hago siempre», «déjalo listo para la próxima vez» o «hazme una skill».
---
# Crear una skill

Una skill es un archivo con las instrucciones que Claude sigue para un trabajo, para que salga igual la
próxima vez.

## 1. Antes de escribir

Ten claro qué recibe, qué entrega, qué reglas aplica y cómo se sabe que quedó bien. Lo que falte se pregunta,
una cosa por mensaje. Si viene de `partir-de-un-objetivo`, ya está en el README del proyecto.

## 2. Escribir

`.claude/skills/<nombre-en-minusculas-con-guiones>/SKILL.md`, de 80 líneas o menos. Claude pide permiso para
escribir en `.claude/`: avisa a la persona que lo apruebe. Si no se puede, dilo; no des la skill por hecha.

```
---
name: <igual que la carpeta>
description: <qué hace>. Úsala cuando <las palabras con que la persona lo pediría>.
---
# <Nombre>
## Qué necesita
## Pasos
## Qué entrega
## Cómo se comprueba
## Qué no hace
## Conexiones
- `usa` [<regla o dato>](../../../areas/<área>/<archivo>.md): <para qué>
```

Las reglas y los datos quedan en `areas/` y la skill los enlaza; así se corrigen en un solo lugar. Los pasos
que exigen contar o calcular se hacen con un programa guardado en la carpeta de la skill.

## 3. El caso de prueba

En la misma carpeta, `caso.md`: una entrada pequeña y lo que se espera que salga, escrito **antes** de probar.
Usa un caso de la persona; si no hay, invéntalo y rotúlalo «inventado».

## 4. Probar

Lee el `SKILL.md` recién escrito y síguelo al pie de la letra sobre la entrada del caso (una skill nueva
puede tardar en aparecer en la lista hasta la próxima conversación). Muestra el resultado y compáralo con lo
esperado, punto por punto. Si algo falló, corrige la skill o la regla, nunca solo el resultado, y prueba
de nuevo.

## 5. Dejarlo dicho

Corre `python3 scripts/grafo.py`, sube los cambios (ver `guardar-en-su-lugar`, paso 4) y dile a la persona
con qué frase se pide la próxima vez y qué todavía no hace.
