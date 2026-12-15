#!/usr/bin/env python3
"""El control del repositorio.

Bloquea claves y contraseñas, en el mensaje de la persona y en lo que Claude va a escribir, ejecutar o subir.
Ante datos personales (documento de identidad, correo, teléfono, tarjeta) solo avisa y deja seguir.
Reconoce formas conocidas: es una red de apoyo y puede dejar pasar cosas."""
import json
import os
import pathlib
import re
import subprocess
import sys

LLAVE = re.compile(
    r"(?<![\w-])(?:sk-ant-[\w-]{10,}|sk-(?:proj-)?[A-Za-z0-9_-]{20,}|sk_live_[A-Za-z0-9]{16,}"
    r"|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}"
    r"|xox[abprs]-[A-Za-z0-9-]{10,}|eyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,})"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----")
# "contraseña: x", "**Contraseña:** x", "la clave es x", "clave de acceso: x", "API_KEY=x"
ESCRITA = re.compile(
    r"(?i)(password|passwd|contraseña|contrasena|clave|api[_-]?key|secret|token)"
    r"(?:[ \t]+(?:de|del|para)(?:[ \t]+[\wáéíóúñ-]+){1,3}?)?[*_`\"']{0,3}[ \t]{0,3}"
    r"(?:[:=]|(?<=[ \t*_`])es\b)[ \t*_`\"']{0,6}(\S+)")

PERSONALES = {
    "un número de identidad": re.compile(r"\b\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]\b"),
    "un correo": re.compile(r"(?<![\w.+-])(?!git@)[\w.+-]+@(?!ejemplo\.|example\.|anthropic\.com|users\.noreply)"
                            r"[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b"),
    "un teléfono": re.compile(r"(?<![\w.,])(?:\+\d{1,3}[ -]?(?:\d[ -]?){7,10}\d|9[ -]?\d{4}[ -]?\d{4})(?![\w]|[.,]\d)"),
}
TARJETA = re.compile(r"(?<![\w.,-])(?:\d[ -]?){14,18}\d(?![\w]|[.,]\d)")


def es_clave(texto):
    if LLAVE.search(texto):
        return True
    for nombre, valor in ESCRITA.findall(texto):
        valor = valor.strip("*_`\"'.,;:()[]{}<>¿?¡!")
        # Prosa corriente como "idea clave: revisar los informes" o "fecha clave: 2026-01-09" pasa.
        if len(valor) < 6 or not re.search(r"[\d!@#$%^&*+=?~]", valor) or "$" == valor[0] or "(" in valor:
            continue
        if nombre.lower() in ("clave", "token") and not re.search(r"[A-Za-z]", valor):
            continue
        return True
    return False


def es_tarjeta(numero):
    cifras = [int(c) for c in numero if c.isdigit()]
    suma = sum(c if i % 2 == 0 else sum(divmod(c * 2, 10)) for i, c in enumerate(reversed(cifras)))
    return cifras[0] in (3, 4, 5, 6) and suma % 10 == 0


def datos_personales(texto):
    hallados = [nombre for nombre, forma in PERSONALES.items() if forma.search(texto)]
    if any(es_tarjeta(m.group()) for m in TARJETA.finditer(texto)):
        hallados.append("un número de tarjeta")
    return hallados


def textos(valor):
    """Todos los textos de la entrada de una herramienta, salvo lo que se va a quitar (old_string)."""
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for nombre, v in valor.items():
            if nombre not in ("old_string", "old_str"):
                yield from textos(v)
    elif isinstance(valor, list):
        for v in valor:
            yield from textos(v)


def archivos_por_subir(carpeta):
    """(nombre, texto) de lo nuevo o cambiado: lo que un commit podría llevarse."""
    def git(*a):
        try:
            r = subprocess.run(["git", "-C", carpeta, *a], capture_output=True, timeout=15)
        except (OSError, subprocess.TimeoutExpired):
            return []
        return [x for x in r.stdout.decode("utf-8", "replace").split("\0") if x] if r.returncode == 0 else []

    raiz = git("rev-parse", "--show-toplevel")
    if not raiz:
        return
    raiz = raiz[0].strip()
    carpeta = raiz
    nombres = git("diff", "--name-only", "-z", "--diff-filter=d", "HEAD")
    nombres += git("diff", "--cached", "--name-only", "-z", "--diff-filter=d")
    nombres += git("ls-files", "-z", "--others", "--exclude-standard")
    for nombre in dict.fromkeys(nombres):
        ruta = pathlib.Path(raiz, nombre)
        if ruta.is_file() and ruta.stat().st_size < 1_000_000:
            yield nombre, ruta.read_text(encoding="utf-8", errors="replace")


def responder(evento, aviso_persona, aviso_claude):
    print(json.dumps({"systemMessage": aviso_persona,
                      "hookSpecificOutput": {"hookEventName": evento, "additionalContext": aviso_claude}},
                     ensure_ascii=False))


def bloquear(mensaje):
    print(mensaje, file=sys.stderr)
    sys.exit(2)


def main():
    try:
        pedido = json.load(sys.stdin)
    except ValueError:
        return
    evento = pedido.get("hook_event_name") or "PreToolUse"
    if evento == "UserPromptSubmit":
        texto = pedido.get("prompt", "")
        if es_clave(texto):
            bloquear("Bloqueado: tu mensaje parece traer una clave o contraseña y no se envió. Bórrala y escribe "
                     "de nuevo. Si esa clave ya se compartió en otra parte, cámbiala.")
    else:
        entrada = pedido.get("tool_input", {})
        texto = "\n".join(textos(entrada))
        if es_clave(texto):
            bloquear("Bloqueado: lo que se iba a escribir o enviar parece traer una clave o contraseña. No la "
                     "reescribas de otra forma: avísale a la persona y deja el valor fuera del repositorio.")
        comando = entrada.get("command", "") if pedido.get("tool_name") == "Bash" else ""
        if re.search(r"\bgit\b[^;&|]*\b(commit|push)\b", comando):
            malos = [n for n, t in archivos_por_subir(pedido.get("cwd") or os.getcwd()) if es_clave(t)]
            if malos:
                bloquear("Bloqueado: no se puede confirmar ni subir. Parece haber una clave o contraseña en "
                         + ", ".join(malos[:5]) + ". Avísale a la persona.")
    hallados = datos_personales(texto)
    if hallados:
        que = ", ".join(hallados)
        responder(evento,
                  f"Aviso: hay datos personales ({que}). Se deja seguir. Revisa que haga falta guardarlos.",
                  f"El control detectó datos personales ({que}). No está bloqueado. Dile a la persona en una línea "
                  "que los viste y pregunta si hace falta guardarlos o si conviene reemplazarlos por inventados.")


if __name__ == "__main__":
    main()
