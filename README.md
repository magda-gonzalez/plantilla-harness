# Plantilla de harness

Un harness es el conjunto de archivos que le explican a Claude cómo trabajas, para que no partas de cero
en cada conversación. Este sirve para cualquier tema.

**Para empezar:** crea tu copia con el botón «Use this template», ábrela en claude.ai/code y escribe qué
quieres lograr, con tus palabras. Antes de construir, Claude pregunta y te muestra cómo se podría hacer de
nuevo, para que no aceleres un proceso que conviene rediseñar.

| Carpeta o archivo | Qué guarda |
|---|---|
| `CLAUDE.md` | Las reglas que Claude lee en cada conversación |
| `areas/` | Lo permanente: responsabilidades, reglas y datos |
| `proyectos/` | Lo que tiene principio y fin, cada uno con su estado |
| `decisiones/` | Qué se decidió, quién y por qué |
| `memory/` | Hechos sueltos, uno por archivo |
| `.claude/` | Cuatro skills, las reglas por carpeta y el control que frena claves |
| `scripts/grafo.py` | Comprueba y dibuja cómo se conectan los archivos |

## Si ya tienes un harness

Puedes sumar las cuatro skills y el grafo sin cambiar tus carpetas. En la página de GitHub de esta
plantilla, usa «Code» y «Download ZIP», y descomprime. Abre Claude en tu computador, en la carpeta de tu
repositorio, y pega esta instrucción con la ruta de la carpeta descomprimida en la primera línea:

```
La plantilla está en: (ruta de la carpeta)
Copia de ahí a este repositorio las cuatro carpetas de .claude/skills y el archivo scripts/grafo.py, sin
reemplazar nada mío; si ya tengo un archivo con ese nombre, avísame y conserva el mío. Agrega a mi CLAUDE.md
que, cuando yo escriba algo que quiero lograr, uses la skill partir-de-un-objetivo, y respeta los nombres de
mis carpetas. Corre python3 scripts/grafo.py --comprobar, muéstrame lo que cambiaste y súbelo.
```

El control de claves es opcional: copia `.claude/hooks/` y la sección `hooks` de `.claude/settings.json`.
