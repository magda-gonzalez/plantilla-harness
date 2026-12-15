# Mapa del repositorio

Lo genera `python3 scripts/grafo.py`. No se edita a mano.

```mermaid
flowchart LR
  n0["parte-diario-chats/SKILL.md"]
  n1["servicio-al-cliente/README.md"]
  n2["causa-probable.md"]
  n3["clasificar-chats.md"]
  n4["mensaje-recontacto.md"]
  n5["meta-primera-respuesta.md"]
  n6["2026-12-15-recontacto-por-chattigo.md"]
  n7["acceso-github.md"]
  n8["formato-cifras.md"]
  n9["indice.md"]
  n10["repositorio-publico.md"]
  n11["2026-12-09_parte-diario-chats_caso-inventado.md"]
  n12["parte-diario-chats/README.md"]
  n0 -->|usa| n5
  n0 -->|usa| n3
  n0 -->|usa| n2
  n0 -->|usa| n4
  n0 -->|parte-de| n12
  n2 -->|usa| n3
  n2 -->|parte-de| n1
  n3 -->|usa| n5
  n3 -->|parte-de| n1
  n4 -->|usa| n3
  n4 -->|parte-de| n1
  n5 -->|parte-de| n1
  n6 -->|precisa| n4
  n7 -->|parte-de| n9
  n8 -->|parte-de| n9
  n10 -->|parte-de| n9
  n11 -->|sale-de| n0
  n11 -->|parte-de| n12
  n12 -->|usa| n5
  n12 -->|usa| n3
  n12 -->|usa| n2
  n12 -->|usa| n4
  n12 -->|usa| n0
```

## En una lista

- `.claude/skills/parte-diario-chats/SKILL.md` usa `areas/servicio-al-cliente/meta-primera-respuesta.md`
- `.claude/skills/parte-diario-chats/SKILL.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `.claude/skills/parte-diario-chats/SKILL.md` usa `areas/servicio-al-cliente/causa-probable.md`
- `.claude/skills/parte-diario-chats/SKILL.md` usa `areas/servicio-al-cliente/mensaje-recontacto.md`
- `.claude/skills/parte-diario-chats/SKILL.md` parte-de `proyectos/parte-diario-chats/README.md`
- `areas/servicio-al-cliente/causa-probable.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `areas/servicio-al-cliente/causa-probable.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/clasificar-chats.md` usa `areas/servicio-al-cliente/meta-primera-respuesta.md`
- `areas/servicio-al-cliente/clasificar-chats.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/mensaje-recontacto.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `areas/servicio-al-cliente/mensaje-recontacto.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/meta-primera-respuesta.md` parte-de `areas/servicio-al-cliente/README.md`
- `decisiones/2026-12-15-recontacto-por-chattigo.md` precisa `areas/servicio-al-cliente/mensaje-recontacto.md`
- `memory/acceso-github.md` parte-de `memory/indice.md`
- `memory/formato-cifras.md` parte-de `memory/indice.md`
- `memory/repositorio-publico.md` parte-de `memory/indice.md`
- `proyectos/parte-diario-chats/2026-12-09_parte-diario-chats_caso-inventado.md` sale-de `.claude/skills/parte-diario-chats/SKILL.md`
- `proyectos/parte-diario-chats/2026-12-09_parte-diario-chats_caso-inventado.md` parte-de `proyectos/parte-diario-chats/README.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/meta-primera-respuesta.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/causa-probable.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/mensaje-recontacto.md`
- `proyectos/parte-diario-chats/README.md` usa `.claude/skills/parte-diario-chats/SKILL.md`
