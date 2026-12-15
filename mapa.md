# Mapa del repositorio

Lo genera `python3 scripts/grafo.py`. No se edita a mano.

```mermaid
flowchart LR
  n0["servicio-al-cliente/README.md"]
  n1["causa-probable.md"]
  n2["clasificar-chats.md"]
  n3["mensaje-recontacto.md"]
  n4["meta-primera-respuesta.md"]
  n5["parte-diario-chats/README.md"]
  n1 -->|usa| n2
  n1 -->|parte-de| n0
  n2 -->|usa| n4
  n2 -->|parte-de| n0
  n3 -->|usa| n2
  n3 -->|parte-de| n0
  n4 -->|parte-de| n0
  n5 -->|usa| n4
  n5 -->|usa| n2
  n5 -->|usa| n1
  n5 -->|usa| n3
```

## En una lista

- `areas/servicio-al-cliente/causa-probable.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `areas/servicio-al-cliente/causa-probable.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/clasificar-chats.md` usa `areas/servicio-al-cliente/meta-primera-respuesta.md`
- `areas/servicio-al-cliente/clasificar-chats.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/mensaje-recontacto.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `areas/servicio-al-cliente/mensaje-recontacto.md` parte-de `areas/servicio-al-cliente/README.md`
- `areas/servicio-al-cliente/meta-primera-respuesta.md` parte-de `areas/servicio-al-cliente/README.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/meta-primera-respuesta.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/clasificar-chats.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/causa-probable.md`
- `proyectos/parte-diario-chats/README.md` usa `areas/servicio-al-cliente/mensaje-recontacto.md`
