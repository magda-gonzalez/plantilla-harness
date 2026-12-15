#!/usr/bin/env python3
"""El grafo del repositorio: qué archivo se apoya en cuál y por qué. Solo usa la biblioteca estándar.

Cada archivo .md declara sus relaciones al final, con rutas relativas a su propia carpeta:

    ## Conexiones

    - `usa` [Criterios de revisión](../../areas/cobranza/criterios.md): decide qué casos entran

Uso:
    python3 scripts/grafo.py                  comprueba y dibuja el mapa en mapa.md
    python3 scripts/grafo.py --comprobar      solo comprueba
    python3 scripts/grafo.py vecinos RUTA     lo que sale de un archivo y lo que llega a él
"""
import os
import pathlib
import re
import sys
import urllib.parse

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MAPA = RAIZ / "mapa.md"
TIPOS = ("usa", "sale-de", "parte-de", "precisa", "copia-de")
LINEA = re.compile(r"^[-*] `([^`]+)` \[([^\]]*)\]\((<[^>]+>|[^)]+)\)(?:\s*(?::|—|-)\s*(.*))?$")
CARPETAS_CON_CONTENIDO = ("areas", "proyectos", "decisiones", "memory")
SIN_CONECTAR_PERMITIDO = ("README.md", "indice.md", "caso.md")


def documentos():
    for carpeta, subcarpetas, archivos in os.walk(RAIZ):
        subcarpetas[:] = sorted(s for s in subcarpetas if s not in (".git", "node_modules", "__pycache__"))
        for nombre in sorted(archivos):
            ruta = pathlib.Path(carpeta, nombre)
            if nombre.endswith(".md") and ruta != MAPA:
                yield ruta


def rel(ruta):
    return ruta.relative_to(RAIZ).as_posix()


def leer():
    """(conexiones, errores, avisos)"""
    conexiones, errores, avisos = [], [], []
    for ruta in documentos():
        dentro = en_codigo = False
        propias = 0
        for numero, linea in enumerate(ruta.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if linea.lstrip().startswith("```"):
                en_codigo = not en_codigo
                continue
            if en_codigo:
                continue
            if linea.startswith("#"):
                dentro = linea.strip().lower() == "## conexiones"
                continue
            if not dentro or not linea.startswith(("- ", "* ")):
                continue
            donde = f"{rel(ruta)}, línea {numero}"
            m = LINEA.match(linea.rstrip())
            if not m:
                errores.append(f"{donde}: la forma es - `tipo` [Título](ruta): por qué")
                continue
            tipo, _, destino, porque = m.groups()
            destino = destino.strip("<>")
            if re.match(r"[a-z]+://|mailto:", destino):
                continue
            meta = pathlib.Path(os.path.normpath(ruta.parent / urllib.parse.unquote(destino.split("#")[0])))
            if not meta.is_relative_to(RAIZ) or not meta.exists():
                errores.append(f"{donde}: apunta a {destino}, que no existe")
                continue
            if not (porque or "").strip():
                errores.append(f"{donde}: falta decir por qué")
            if tipo not in TIPOS:
                avisos.append(f"{donde}: el tipo `{tipo}` no está en la lista ({', '.join(TIPOS)})")
            propias += 1
            conexiones.append((rel(ruta), tipo, rel(meta)))
        partes = ruta.relative_to(RAIZ).parts
        propio = partes[0] in CARPETAS_CON_CONTENIDO or (partes[:2] == (".claude", "skills") and ruta.name == "SKILL.md"
                 and ruta.parent.name not in ("partir-de-un-objetivo", "guardar-en-su-lugar", "crear-skill",
                                              "cerrar-conversacion"))
        if propio and not propias and ruta.name not in SIN_CONECTAR_PERMITIDO:
            avisos.append(f"{rel(ruta)}: no tiene conexiones")
    return conexiones, errores, avisos


def nombre_corto(ruta):
    p = pathlib.PurePosixPath(ruta)
    return f"{p.parent.name}/{p.name}" if p.name in ("README.md", "SKILL.md") and p.parent.name else p.name


def dibujar(conexiones):
    nodos = sorted({c[0] for c in conexiones} | {c[2] for c in conexiones})
    ident = {n: f"n{i}" for i, n in enumerate(nodos)}
    lineas = ["# Mapa del repositorio", "", "Lo genera `python3 scripts/grafo.py`. No se edita a mano.", ""]
    if not conexiones:
        return "\n".join(lineas + ["Todavía no hay conexiones.", ""])
    lineas += ["```mermaid", "flowchart LR"]
    lineas += [f'  {ident[n]}["{nombre_corto(n)}"]' for n in nodos]
    lineas += [f"  {ident[o]} -->|{t.replace('|', ' ')}| {ident[d]}" for o, t, d in conexiones]
    lineas += ["```", "", "## En una lista", ""]
    lineas += [f"- `{o}` {t} `{d}`" for o, t, d in conexiones]
    return "\n".join(lineas) + "\n"


def main():
    argumentos = sys.argv[1:]
    conexiones, errores, avisos = leer()
    if argumentos[:1] == ["vecinos"] and len(argumentos) == 2:
        nodo = argumentos[1].removeprefix("./")
        salen = [f"  {t} {d}" for o, t, d in conexiones if o == nodo]
        llegan = [f"  {o} ({t})" for o, t, d in conexiones if d == nodo]
        print("\n".join([f"Desde {nodo}:"] + (salen or ["  nada"]) + ["Hacia él:"] + (llegan or ["  nada"])))
        return
    if argumentos not in ([], ["--comprobar"]):
        sys.exit(__doc__)
    for texto in errores:
        print("ERROR  " + texto)
    for texto in avisos[:10]:
        print("aviso  " + texto)
    if len(avisos) > 10:
        print(f"aviso  y {len(avisos) - 10} más")
    print(f"{len(conexiones)} conexiones, {len(errores)} errores, {len(avisos)} avisos")
    if not argumentos:
        MAPA.write_text(dibujar(conexiones), encoding="utf-8")
        print("Mapa dibujado en mapa.md")
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
