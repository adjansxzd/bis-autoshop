# Diagram sources

The pictures in `docs/diagrams/` are generated, so they always match the code.

| Picture | Source | How to rebuild |
|---|---|---|
| `use_case.png` | `usecase.py` (UML use-case diagram drawn as SVG) | `python docs/diagrams/source/usecase.py docs/diagrams/use_case.svg` (needs `rsvg-convert`) |
| `er_diagram.png` | `er.py` reads the **real Django models** and writes Graphviz | from `src/backend`: `python ../../docs/diagrams/source/er.py er.dot` → `dot -Tpng er.dot -o ../../docs/diagrams/er_diagram.png` |
| `architecture.png` | `arch.dot` (Graphviz) | `dot -Tpng docs/diagrams/source/arch.dot -o docs/diagrams/architecture.png` |
| `er_week9_first_design.png` | Week 9 class task (first database design, 6 tables) | — kept to show how the design grew |
