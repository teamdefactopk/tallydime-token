# Architecture (OPS-DOC-01, ARC-01..04)

> Source diagrams (Mermaid/PlantUML/draw.io) live here and are exported to SVG/PNG in `docs/architecture/` on every release.

## System Context
```mermaid
flowchart LR
  User["User / Client"] --> Edge["Edge / WAF"]
  Edge --> App["Application"]
  App --> DB[("Primary DB")]
```

## Data Classes & Trust Boundaries
- **C1 Public / C2 Internal / C3 Confidential / C4 Restricted:** See `docs/data-dictionary.yaml`.
