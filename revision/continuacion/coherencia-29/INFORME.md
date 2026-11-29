# Control de coherencia del 29 de noviembre de 2026

Editor: una instancia de IA. Sin revisión humana.
Fuente de verdad: las tablas de veredictos de `revision/continuacion/*/INFORME*.md` del 29 de noviembre.
No agregué resultados. No cambié veredictos sin un informe que los respalde.

## 1. Enlaces

Programé un control de enlaces relativos (formato `[texto](ruta)`, con anclas).
Archivos: `README.md`, `RESULTADO.md`, `CONTINUATION.md`, `ANEXO_CONTINUACION.md`, `WEIGHTED_RESULTS.md`, `paper/ARXIV_METADATA.md`.
Resultado antes y después de editar: 0 enlaces rotos. El ancla `#8-conjeturas` existe.

## 2. Correcciones

| Archivo | Línea | Corrección | Fuente |
|---|---|---|---|
| README.md | 34 | "Una realización pediría coincidencias aritméticas" pasa a lectura de la nota, marcada como hueco. | ar-generico-29, fila "Lectura del Teo. 2" |
| README.md | 129 | El corolario de bosques figuraba "sin revisar". Ahora: Revisión 3, C2, probado salvo detalles. Corolario de tipo universal: sin revisar. | arreglos-29/INFORME_3.md (C2); INFORME.md (Corolario) |
| README.md | 132 | Fano con pesos uno: el revisor cuenta 9 incidencias ápice-rayo, no 2 superposiciones. | realizar-29, fila 3 |
| README.md | 132 | Coincidencias de masas: marcadas como hueco. | ar-generico-29 |
| README.md | 132 | Fila alineada con la tabla en español: rectas sin correspondencia con puntos, fórmula C5 (443 casos del autor), enlace a C5 y C6. | RESULTADO.md 15.6 |
| README.md | 134 | Pared: C2 figuraba "salvo detalles"; el revisor dice "probado". Agregado: Corolario M1 sin revisar. | pared-29, partes 1 y 2 |
| README.md | 135 | "Sin revisión por IA": la revisión del algoritmo T reconstruyó el par de 43 puntos. | algoritmo-t-29, Corolario 30 |
| README.md | 144 | Teorema D9: agregado "salvo un detalle (3 y 4 puntos)". | rectas-de-tres-3 |
| README.md | 145 | Lema 5.2: "hueco". | general-29 |
| README.md | 155 | "Cada revisión halló correctos los enunciados probados" era falso. Ahora nombra los huecos (Teorema I, F(c), Lema 5.2) y el Corolario C falso. | ar-induccion en rectas-largas-29; general-29 |
| RESULTADO.md | 38 | Ítem 18: lista de las ocho refutadas y advertencia de AR con pesos genéricos. | — (coherencia) |
| RESULTADO.md | 1536, 1539, 1541, 1542, 1551, 1552, 1562 | Las mismas correcciones que README 129 a 155. | ídem |
| CONTINUATION.md | 9 | "Two AI reviewers rate it proved": agregado "up to minor details" y "no human". | arreglos-29 |
| CONTINUATION.md | 9 | "Including the Fano plane" pasa a "Fano with weights one". Agregados: pesos chicos y repetidos; AR abierta y dudosa con pesos genéricos; enlaces a las revisiones. | realizar-29, ar-generico-29 |
| CONTINUATION.md | 9 | Fórmula C5: "no written proof" era viejo. El revisor la probó, condicional al Teorema A, con 1.000 casos. | realizar-29, fila 4 |
| CONTINUATION.md | 12 | Conjetura B figuraba como objetivo. Es falsa. Objetivo nuevo: B*. | bicolor-29, fila 1′ |
| CONTINUATION.md | 15 | Lista de refutadas: las ocho del 28 y 29 de noviembre; B y C de la sección 8 aparte. | — (coherencia) |
| ANEXO_CONTINUACION.md | 9, 12, 15 | Las mismas correcciones que CONTINUATION.md. | ídem |
| WEIGHTED_RESULTS.md | 13 | "They settle Stanley's conjecture" pasa a "they give". | tono |
| WEIGHTED_RESULTS.md | 1098 | Fano E2: agregado el conteo del revisor (9 incidencias). | realizar-29 |
| WEIGHTED_RESULTS.md | 1192 | ar-generico: "No independent review" era viejo. Agregado el enlace a la revisión. | ar-generico-29 |
| WEIGHTED_RESULTS.md | 1199 | W118: veredictos del revisor (Lema 1, Corolario 1, Teorema 1: probado; 1′ y Obs. 1: salvo detalles). | ar-generico-29 |
| WEIGHTED_RESULTS.md | 1208 | W119: Teoremas 2 a 5 probados; la lectura del Teorema 2 es hueco; la viñeta "AR universal" dice más de lo probado. | ar-generico-29 |
| WEIGHTED_RESULTS.md | 1211, 1212 | W120: coincidencias de masas marcadas como hueco; sección 6 no revisada en detalle. | ar-generico-29 |
| WEIGHTED_RESULTS.md | 1313 | Evidencia de AR: 543 vectores tras la completitud del revisor (decía 522). | realizar-29, fila 2 |
| paper/ARXIV_METADATA.md | 34 a 51 | Bloque nuevo para la tercera nota (11 páginas), con resumen del `.tex`, math.CO y la declaración de uso de IA. | `paper/tropical/tropical_arrangements.tex` |

## 3. Controles sin cambios

- Conteo de páginas: README, CONTINUATION y ANEXO ya decían 11 páginas para la nota tropical.
- Lista de conjeturas abiertas: README, RESULTADO.md 15.6 y WEIGHTED_RESULTS.md §2 coinciden (A, `A_L`, `V_L`, AR, T, pared, T3, M↑, G0, B*).
- `CITATION.cff`: sin errores hallados.
- Privacidad: ningún archivo editado tiene rutas absolutas ni correos.

## 4. Pendiente fuera de alcance

- `CONTINUATION.md` y `ANEXO_CONTINUACION.md`, líneas 34 y 35 (bloque del 28 de noviembre): dicen "review pending" para T3a y para las familias de `m-arriba`. Las revisiones existen. Ese bloque no estaba entre los editables.
- `WEIGHTED_RESULTS.md` línea 679: "Theorem U9: AI review pending". El informe rectas-de-tres-3 no lista U9. Sin cambio.
