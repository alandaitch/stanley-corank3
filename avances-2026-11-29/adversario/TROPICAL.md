# Ataque a la Conjetura T (pilas tropicales)

Fecha: 29 de noviembre de 2026. En curso.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-29/adversario`.
`GEN` abrevia `avances-2026-11-29/general`. Definiciones: `GEN/RESULTADO.md`, secciones 1 a 3.

## 1. Programas propios

| Programa | Función |
|---|---|
| `trop.py` | Buscador propio. Retroceso sobre firmas monótonas y caras nuevas. Memoria de estados fallidos. |
| `trop2.py` | Segundo programa. Fuerza bruta: 3^|T| firmas filtradas, todas las combinaciones de caras nuevas. |
| `exh_trop.py` | Exhaustivo de todas las palabras de `(N, pesos)` por árbol de prefijos. |

Detalles de `trop.py`:

- Vector `h` propio: `T_N(1,x) = (x−1)^(−3) · Σ_S Π_{p∈S} (x^{a_p} − 1)`, con `S` soporte no colineal.
- `h_i` es el coeficiente de `x^(d−i)`. Es la fórmula de conteo de conjuntos generadores.
- `trop2.py` usa borrado-contracción (`hvec_recursivo` de `EST/geom.py`). Ningún código compartido con `trop.py`.
- Firmas monótonas: asignación con propagación. Si `σ(t)=i` y `t'` domina a `t` en el eje `i`, se fuerza `σ(t')=i`.
- Caras nuevas: monomios de grado `d+1` sobre la recta tropical, regla literal de la sección 3.1.
- Un paso vale si la clausura tiene exactamente `H_{N+e}` en cada grado.
- Un elemento paralelo a un punto presente no agrega caras.

Exhaustivo por prefijos: el estado es `(cuentas, R)`. `R` es el conjunto de todos los certificados alcanzables.
Una palabra tiene pila tropical si y solo si su `R` final no es vacío. Dos prefijos con igual estado tienen igual futuro.

## 2. Validación

| Prueba | Resultado |
|---|---|
| `h` propio contra `hvec_recursivo`, 120 casos de 4 a 7 puntos, pesos ≤ 3 | 0 diferencias |
| Pasos de `trop.py` contra `trop2.py`: conjunto completo de sucesores, 365 estados al azar | 0 diferencias |
| 4 puntos, pesos ≤ 2, todas las palabras | 6.510 palabras, todas con pila. Coincide con la tabla del autor. |

## 3. Resultados

### 3.1 (a) Exhaustivo en 4 y 5 puntos

| Blanco | Vectores de pesos | Palabras | Con pila | Sin pila | Completa |
|---|---:|---:|---:|---:|---|
| 4 puntos, pesos ≤ 2 | 32 | 6.510 | 6.510 | 0 | sí |
| 4 puntos, pesos ≤ 3 | 162 | 931.014 | 931.014 | 0 | sí |

### 3.2 Control cruzado con el programa del autor

`cruce_autor.py`, semilla 1. Palabras al azar de 4 a 6 puntos, pesos ≤ 3 (≤ 2 en 6 puntos).
Plazo de `trop.py`: 10 s por palabra. Límite de `construir.py`: 20.000 nodos.

| Mío \ Autor | si | no | límite |
|---|---:|---:|---:|
| si | 199 | 0 | 0 |
| límite | 1 | 0 | 0 |

Ninguna diferencia de respuesta. No hubo ningún "no" en ninguno de los dos programas.
Entonces el cruce no prueba la rama negativa. La rama negativa la cubre el cruce de pasos con `trop2.py` (sección 2).

### 3.3 (b) Palabras que separan las copias de un punto pesado

Exhaustivo (`exh_pesado.py`): todas las palabras, con el punto pesado en cada posición y en cada geometría.
Las palabras que separan sus copias están incluidas. La búsqueda es completa.

(tabla en la sección 3.6)

Muestra dirigida (`trop_exp.py separa`, semilla 1): 5 a 7 puntos, un punto de peso 4 a 7, los demás de peso 1 o 2.
Base sin el punto pesado; sus copias repartidas a distancia máxima. Plazo de 20 s por palabra.

| Palabras | Con pila | Sin pila | Sin decidir |
|---:|---:|---:|---:|
| 454 | 451 | 0 | 3 |

Las 3 sin decidir tienen 6 o 7 puntos y masa 15 a 18. Dos son uniformes (sin rectas de 3 puntos).
La Proposición 3.3 del autor da pila para las uniformes. No la verifiqué.

### 3.4 (c) y (d) Fano, AG(2,3) y familias de obstrucciones

Plazo de 20 a 30 s por palabra. Los pesos grandes vuelven lenta la búsqueda completa.

| Caso | Palabras | Con pila | Sin pila | Sin decidir |
|---|---:|---:|---:|---:|
| Fano y AG(2,3), pesos dispares (masa 30 a 70) | 6 | 1 | 0 | 5 |
| PALOMAR m = 2 (masa 16) | 1 | 1 | 0 | 0 |
| PALOMAR m = 3 (masa 48) | 1 | 0 | 0 | 1 |
| RESTO_FANO U = 3 (masa 31) | 1 | 1 | 0 | 0 |

La palabra de RESTO_FANO U = 3 quedó sin decidir con 30 s. Con 165 s apareció la pila.
Es la instancia más dura hallada (sección 4).
