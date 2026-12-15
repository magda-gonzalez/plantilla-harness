---
name: guardar-en-su-lugar
description: Guarda información en la carpeta que corresponde, la conecta y la sube. Úsala cuando la persona diga «guarda», «anota», «recuerda», «agrega», entregue un dato, una regla, un documento o una decisión que debe quedar, o cuando otra skill produzca algo que debe durar.
---
# Guardar en su lugar

## 1. Elegir dónde

Si este repositorio nombra sus carpetas o tiene programas propios, manda lo que diga su `CLAUDE.md`.

| Lo que llega | Dónde va |
|---|---|
| Un hecho suelto (un nombre, una fecha, una preferencia) | `memory/<hecho>.md` y una línea en `memory/indice.md` |
| Una regla o un dato que seguirá sirviendo | `areas/<área>/` |
| Algo de un trabajo con fin | `proyectos/<proyecto>/` |
| Algo que se decidió | `decisiones/AAAA-MM-DD-tema.md` |
| Cómo se hace un trabajo, paso a paso | una skill (`crear-skill`) |

Si la persona no dijo dónde, elige tú y dilo. Pregunta solo si dos lugares cambian quién lo va a usar.

## 2. Revisar antes de escribir

- Busca si ya existe: se actualiza en vez de duplicar. Si contradice lo anterior, muestra ambos y pregunta.
- Sin claves ni contraseñas. Si hay datos personales, pregunta si hacen falta.

## 3. Escribir y conectar

- Un archivo por cosa, con título, fecha y de dónde salió.
- Si la carpeta es nueva, créale un `README.md` de 10 líneas o menos.
- Al final del archivo, una conexión con aquello de lo que depende, con ruta relativa:

```
## Conexiones

- `usa` [Criterios de revisión](../../areas/cobranza/criterios.md): decide qué casos entran
```

Los tipos son `usa`, `sale-de`, `parte-de`, `precisa` y `copia-de`. Sin relación clara, conéctalo con el
README de su carpeta usando `parte-de`, también con su porqué.

## 4. Comprobar y subir

1. Corre `python3 scripts/grafo.py`. Corrige los errores hasta que diga 0.
2. Confirma el cambio (commit) y súbelo (push). Si estás en una rama que no es la principal, abre un pull
   request (una propuesta de cambio) y explica que al juntarlo queda para las próximas conversaciones.
3. Responde en tres líneas: qué guardaste, dónde y si quedó subido. Si no se pudo subir, dilo.
