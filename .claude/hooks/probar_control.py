#!/usr/bin/env python3
"""Casos de prueba del control. Las claves se arman al correr, para que este archivo no tenga ninguna."""
import json
import pathlib
import subprocess
import sys
import tempfile

CONTROL = pathlib.Path(__file__).with_name("control.py")
LLAVE = "sk-" + "ant-" + "a1b2c3d4e5f6g7h8"
TOKEN = "gh" + "p_" + "A1" * 18
VALOR = "Sol2026" + "!verde"
SECRETO = "contraseña" + ": " + VALOR
IDENTIDAD = "12.345." + "678-5"
CORREO = "ana.soto" + "@" + "correo-inventado.cl"
TELEFONO = "+56 9 " + "8765 4321"
TARJETA = "4111 " + "1111 1111 1111"


def mensaje(texto):
    return {"hook_event_name": "UserPromptSubmit", "prompt": texto}


def herramienta(nombre, **entrada):
    return {"hook_event_name": "PreToolUse", "tool_name": nombre, "tool_input": entrada}


def correr(pedido):
    r = subprocess.run([sys.executable, str(CONTROL)], input=json.dumps(pedido), capture_output=True, text=True)
    if r.returncode == 2:
        return "bloquea"
    if r.returncode:
        return "falla"
    return "avisa" if "systemMessage" in r.stdout else "deja"


CASOS = [
    ("llave en el mensaje", mensaje("usa " + LLAVE), "bloquea"),
    ("contraseña en el mensaje", mensaje("el acceso: " + SECRETO), "bloquea"),
    ("contraseña del portal", mensaje("la contraseña del portal es " + VALOR), "bloquea"),
    ("clave de acceso", mensaje("clave de acceso: " + VALOR), "bloquea"),
    ("clave del wifi", mensaje("la clave del wifi: " + VALOR), "bloquea"),
    ("llave al escribir un archivo", herramienta("Write", file_path="a.md", content=TOKEN), "bloquea"),
    ("llave en una orden", herramienta("Bash", command="echo " + LLAVE), "bloquea"),
    ("identidad en el mensaje", mensaje("el cliente " + IDENTIDAD), "avisa"),
    ("correo al escribir", herramienta("Write", file_path="a.md", content=CORREO), "avisa"),
    ("teléfono en el mensaje", mensaje("llamar al " + TELEFONO), "avisa"),
    ("tarjeta en el mensaje", mensaje("pagó con " + TARJETA), "avisa"),
    ("quitar una llave ya escrita", herramienta("Edit", old_string=LLAVE, new_string="[quitada]"), "deja"),
    ("prosa con la palabra clave", mensaje("La idea clave: revisar los informes cada lunes"), "deja"),
    ("fecha clave", mensaje("Fecha clave: 2026-12-15"), "deja"),
    ("la clave del éxito", mensaje("la clave del éxito es responder en 24h"), "deja"),
    ("la clave de la cobranza", mensaje("la clave de la cobranza es llamar antes del 15"), "deja"),
    ("montos y fechas", mensaje("Vendimos 1.234.567 el 2026-12-01, folio 100234"), "deja"),
    ("correo de ejemplo", mensaje("escribir a persona@ejemplo.cl"), "deja"),
]


def caso_commit():
    with tempfile.TemporaryDirectory() as carpeta:
        subprocess.run(["git", "init", "-q", carpeta], check=True)
        pathlib.Path(carpeta, "nota.md").write_text("llave " + LLAVE, encoding="utf-8")
        pedido = herramienta("Bash", command="git add -A && git commit -m nota")
        pedido["cwd"] = carpeta
        return correr(pedido)


def main():
    resultados = [(nombre, correr(pedido), esperado) for nombre, pedido, esperado in CASOS]
    resultados.append(("commit de un archivo con llave", caso_commit(), "bloquea"))
    malos = 0
    for nombre, salio, esperado in resultados:
        malos += salio != esperado
        print(f"{'bien' if salio == esperado else 'MAL '}  {nombre}: {salio} (se espera: {esperado})")
    print(f"{len(resultados) - malos} de {len(resultados)} casos bien")
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
