# El encargo
---
Cada turno [inicio, fin] cubre ambos días, numerados del 1 al 24. Devuelve la cobertura en orden cronológico, uniendo los turnos que se solapen o sean consecutivos. Los turnos de entrada pueden venir desordenados y contenerse unos a otros.
---

## Ejemplos

```
Ejemplo 1
unirGuardias([[7, 9], [1, 3], [3, 5]])
→[[1, 5], [7, 9]]

Ejemplo 2
unirGuardias([[12, 12], [13, 17]])
→[[12, 17]]
```