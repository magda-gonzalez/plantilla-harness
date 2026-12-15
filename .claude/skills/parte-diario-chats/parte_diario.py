#!/usr/bin/env python3
"""Arma el parte diario de chats SAC con las reglas de areas/servicio-al-cliente/.

Uso: python3 -I parte_diario.py <detalle_pra.json> <historial.json> <AAAA-MM-DD> [salida.md]

- detalle_pra.json: lista de chats del tablero SAC (id_chat, ejecutivo, fecha_inicio, hora_inicio,
  t_1a_resp_agent_seg, sin_respuesta, cumple_3min, q_transferencias, ...).
- historial.json: {id_chat: {"m": [[fecha, tipo, estado, remitente, texto, adjunto], ...]}}.
Los borradores quedan marcados [[BORRADOR]] para que Claude los escriba con mensaje-recontacto.md."""
import json, re, sys, unicodedata
from datetime import datetime

CORTESIA = set("gracias muchas mil ok oka okey okay ya si super listo perfecto igualmente a ustedes usted "
               "tambien dale genial buenisimo excelente bueno vale de nada saludos que tenga buen dia tarde "
               "ud igual muy amable amables entendido entiendo sale bkn bacan".split())
QUE_CONVERSAR = {
    "cerró sin escribir": "por qué lo cerró sin escribir y si le correspondía",
    "llegó transferido": "ver con quien transfirió; validar cómo mide Chattigo el tiempo del transferido",
    "última hora": "cómo se reparte la carga al final del día",
    "demora larga": "qué estaba haciendo en ese momento",
    "demora corta": "ritmo de respuesta, sin urgencia",
}
META = 70.0


def plano(t):
    return unicodedata.normalize("NFKD", (t or "").lower()).encode("ascii", "ignore").decode().strip()


def es_cortesia(t):
    s = plano(t)
    palabras = re.findall(r"[a-z]+", s)
    if len(s) > 60:
        return False
    return "?" not in s if not palabras else all(p in CORTESIA for p in palabras)


def actor(tipo, rem):
    if tipo == "INBOUND": return "cliente"
    if tipo == "INTERNAL": return "nota"
    if tipo in ("NOTIFICATION", "STATE_CHAT", "MASSIVE"): return "aviso"
    return "bot" if rem == "Autorespuesta" or rem.startswith("Bot ") else "ejecutiva"


def en_horario(d):
    h = d.hour + d.minute / 60
    return 9 <= h < 18 if d.weekday() < 5 else (9 <= h < 16 if d.weekday() == 5 else False)


def ultima_hora(d):
    return (d.weekday() < 5 and d.hour == 17) or (d.weekday() == 5 and d.hour == 15)


def analizar(p, h):
    msgs = [dict(f=m[0], tipo=m[1], estado=m[2], rem=m[3] or "", txt=m[4] or "") for m in (h or {}).get("m", [])]
    for m in msgs:
        m["a"] = actor(m["tipo"], m["rem"])
    cli = [m for m in msgs if m["a"] == "cliente"]
    ej = [m for m in msgs if m["a"] == "ejecutiva"]
    asig = [m for m in msgs if m["a"] == "aviso" and m["txt"].startswith("CHAT ASIGNADO A AGENTE")]
    transf = [m for m in msgs if m["a"] == "aviso" and m["estado"] == "TRANSFER"]
    inicio = datetime.strptime(p["fecha_inicio"] + " " + p["hora_inicio"], "%Y-%m-%d %H:%M")
    primero = asig[0]["txt"].replace("CHAT ASIGNADO A AGENTE", "").strip() if asig else ""
    transferido = bool(asig) and plano(primero) != plano(p["ejecutivo"]) and bool(transf)
    sin_resp = bool(p["sin_respuesta"]) or (bool(msgs) and not ej)
    esperando = bool(cli) and (not ej or cli[-1]["f"] > ej[-1]["f"]) and not es_cortesia(cli[-1]["txt"])
    cumple = bool(p["cumple_3min"]) and not sin_resp
    pra = None if sin_resp or p["t_1a_resp_agent_seg"] is None else round(p["t_1a_resp_agent_seg"] / 60, 1)
    grupo = ("cerrado sin respuesta" if sin_resp else "cliente esperando al cierre" if esperando
             else "cumple" if cumple else "no cumple")
    causa = None
    if not cumple:
        causa = ("cerró sin escribir" if sin_resp else "llegó transferido" if transferido
                 else "última hora" if ultima_hora(inicio) else "demora larga" if (pra or 0) > 15 else "demora corta")
    pedido = [m["txt"] for m in cli if not es_cortesia(m["txt"])][-4:]
    ficha = next((m["txt"] for m in msgs if m["a"] == "nota"), "")
    return dict(id=p["id_chat"], ejecutiva=p["ejecutivo"], hora=p["hora_inicio"], horario=en_horario(inicio),
                grupo=grupo, cumple=cumple, pra=pra, causa=causa, pedido=pedido, ficha=ficha[:300])


def pct(a, b):
    return coma(100 * a / b if b else 0.0)


def coma(x):
    """Decimal con coma, como se escribe en Chile: 27,3."""
    return f"{x:.1f}".replace(".", ",")


def armar(chats, fecha):
    hor = [c for c in chats if c["horario"]]
    ok = sum(c["cumple"] for c in hor)
    recontactar = [c for c in chats if c["grupo"] in ("cerrado sin respuesta", "cliente esperando al cierre")]
    L = [f"# Parte diario de chats SAC · {fecha}", "", "## Resumen del equipo", "",
         "| Chats en horario | Cumplen (≤ 3 min) | Cumplimiento | Meta | Fuera de horario | Para volver a contactar |",
         "|---|---|---|---|---|---|",
         f"| {len(hor)} | {ok} | **{pct(ok, len(hor))} %** | {META:.0f} % | {len(chats) - len(hor)} | {len(recontactar)} |",
         "", "## Clientes para volver a contactar", ""]
    if not recontactar:
        L.append("Ningún cliente quedó sin respuesta.")
    for c in recontactar:
        L += [f"### Chat {c['id']} · {c['hora']} · {c['ejecutiva']} · {c['grupo']}"
              + ("" if c["horario"] else " · fuera de horario"), "",
              "Lo que escribió el cliente:"] + [f"> {t[:200]}" for t in c["pedido"]] + [""]
        if c["ficha"]:
            L += [f"Ficha del bot: {c['ficha']}", ""]
        L += ["Borrador:", "", "[[BORRADOR]]", ""]
    L += ["## Por ejecutiva (chats en horario)", "",
          "| Ejecutiva | Chats | Cumplen | Cumplimiento |", "|---|---|---|---|"]
    ejecutivas = sorted({c["ejecutiva"] for c in hor})
    for e in ejecutivas:
        mias = [c for c in hor if c["ejecutiva"] == e]
        n_ok = sum(c["cumple"] for c in mias)
        L.append(f"| {e} | {len(mias)} | {n_ok} | {pct(n_ok, len(mias))} % |")
    for e in ejecutivas:
        malos = [c for c in hor if c["ejecutiva"] == e and not c["cumple"]]
        if malos:
            L += ["", f"### {e}", "", "| Chat | Hora | Primera respuesta | Causa probable | Qué conversar |",
                  "|---|---|---|---|---|"]
            L += [f"| {c['id']} | {c['hora']} | {'sin respuesta' if c['pra'] is None else coma(c['pra']) + ' min'} "
                  f"| {c['causa']} | {QUE_CONVERSAR[c['causa']]} |" for c in malos]
    causas = {}
    for c in hor:
        if c["causa"]:
            causas[c["causa"]] = causas.get(c["causa"], 0) + 1
    L += ["", "## Causas del día", "", "| Causa | Chats |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(causas.items(), key=lambda x: -x[1])]
    return "\n".join(L) + "\n"


def main():
    pra_ruta, hist_ruta, fecha = sys.argv[1:4]
    pra = [p for p in json.load(open(pra_ruta, encoding="utf-8")) if p["fecha_inicio"] == fecha]
    hist = json.load(open(hist_ruta, encoding="utf-8"))
    texto = armar([analizar(p, hist.get(p["id_chat"])) for p in pra], fecha)
    if len(sys.argv) > 4:
        open(sys.argv[4], "w", encoding="utf-8").write(texto)
    print(texto)


if __name__ == "__main__":
    main()
