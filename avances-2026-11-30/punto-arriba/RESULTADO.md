# Un punto pesado borrado arriba (variante TA del Teorema H)

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/punto-arriba/`. `MT` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`. `OD` abrevia `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| TA0 | Reformulación: el Teorema H equivale a servir todo el lápiz de `p` con una sola cadena (la torre). | **Probado sin computadora** (§2) |
| TA1 | Teorema TA: si D original termina en el tablero `B'(N, p, L_0)` con `L_0 ∌ p`, Stanley vale para todo peso `a_p ≥ T`. | **Probado sin computadora**, condicional a D. `T` = máximo de etiquetas iguales a `k'` en una cadena (`T ≤ J`) |
| TA2 | Verificación completa del multicomplejo (ideal de orden, pureza, Hilbert) | **Cómputo exacto**: 16.884 casos del catálogo `m = 5..9` y 32 casos en `PG(2,5)`, `PG(2,7)` y restricciones |
| TA3 | D original termina en `B'` en todo el catálogo `m ≤ 10` (52.489 de 52.490 pares; el par restante no tiene `L_0 ∌ p`) | Cómputo |
| TA4 | Caza en restricciones densas de `PG(2,q)` (`q = 5, 7, 11, 13`): ninguna falla de D, ni en `MT` ni en `TA` | Cómputo, 11.430 pares |
| TA5 | Comparación: el criterio cerrado OD cubre todos los tableros `MT` del catálogo; en `TA` falla en 154 pares | Cómputo. `TA` no mejora a `MT` en el catálogo |

Lectura corta: `TA` es una segunda construcción válida para el Teorema H, con `L_0` libre fuera de `p`.
No resuelve el obstáculo de `OD` §5 (agujeros agrupados abajo). `MT` sigue siendo la ruta natural.

## 1. Construcción

Datos: `N` simple de rango 3, un punto `p` de peso `a_p`, los demás de peso 1.
Elegí una recta `L_0` que no pasa por `p`, con `K = |L_0|`. Sea `k'` la cantidad de puntos fuera de `L_0 ∪ {p}`.

- Rectas por `p`: `L_1, …, L_d`, con `m_i = |L_i| − 1` puntos además de `p`.
- Saltos de torre: `z'_c = Σ_i (m_i − c)^+` para `c = 1, …, max m_i − 1`.
- Perfil de la torre: `x_s = #{c : z'_c ≥ s}` para `s = 1, …, k'`. Es no creciente y baja de a 1.
- Tablero `B'`: `K − [z'_1 = k']` filas de largo `k'` y una fila de cada largo en `[1, k'−1]` menos los `z'_c`.
- Demandas: `E_i = Σ_F (|F| − 1 − i)^+` sobre las rectas `F` que no pasan por `p` y distintas de `L_0`.

Pila virtual:

1. Pisos finos `s = 1, …, k'` (un punto unitario fuera de `L_0` por piso).
   Ítems en orden fijo: los ladrillos de las cadenas de D, la arena y la torre al final.
   La torre mide `a_p + x_s`. Las transiciones siguen la construcción de `MT` §1 (ventana 1).
2. Piso grueso final (grosor `a_p`): `p` se borra. Su composición son los `K` puntos de `L_0`, uno por clase.

## 2. TA0: el lápiz como una sola cadena

- El multiconjunto de los anchos de la torre es `{0^{d−K}} ∪ {x ≥ 1 con multiplicidad #{i : m_i > x}}`.
- Coincide con las clases de `p` en la pila geométrica que borra `p` al final.
- Los agujeros `{z'_1, …, z'_h}` son exactamente las filas que ocupa la cadena `(z'_2, …, z'_h)`: el nivel 1 usa las filas `z'_1` y `z'_2`.
- La demanda que falta respecto de `N ∖ p` es `R_i(N∖p) − E_i = z'_{i+1}`.
- Conclusión: el problema es el de `N ∖ p` con una cadena prefijada, la del lápiz de `p` fusionado.
- Identidad de área: `área(B') = 2E_1 + Σ_{i≥2} E_i + b'`, con `b'` = rectas sin `p` distintas de `L_0`.
  La holgura es exactamente `b'`, como en el caso simple.

La misma cuenta vale para `MT` (con `p ∈ L_0` y los rayos distintos de `L_0`).

## 3. TA1: Teorema TA

**Teorema TA.** Suponé que D original termina en `B'` con cadenas válidas (C1)+(C2) de `OD` §2.
Sea `T` el máximo, sobre las cadenas, de la cantidad de etiquetas iguales a `k'`.
Entonces, para todo `a_p ≥ max(1, T)`, el vector `h` del dual de `(N, a)` es una O-sucesión pura.

*Prueba.*

- Pisos finos: la capacidad del piso `s` para cadenas es `K + k' − s − x_s`. Coincide con las filas de `B'` de largo al menos `s`. (C2) da arena no negativa.
- Transiciones finas: la torre y los ladrillos bajan a lo sumo 1 por piso. Vale la construcción de `MT` §1, con ventana 1.
- Transición al piso final (ventana `a_p`): el piso `k'` es `(arena, ladrillos con etiqueta k', torre)`.
  Sus cortes, más el borde de la torre, dejan huecos de largo a lo sumo `T`. Un ladrillo con `t` etiquetas `k'` mide `1 + t`.
  Todo corte `l'` del piso final (`1 ≤ l' ≤ K − 1`) tiene un corte del piso `k'` en `[l', l' + a_p]` si `a_p ≥ T`.
- Función de Hilbert: en pisos finos solo cuenta el multiconjunto global de partes (cada parte `π` del piso `s` aporta `y^{n−1−π}` al numerador, sin depender de `s`).
  Las partes de las cadenas reproducen las rectas sin `p` (`MT`, cuenta `(C_a)`). La torre reproduce las clases de `p` (§2). El piso final reproduce la recta `L_0`.
- Pureza e ideal de orden: Teorema 1 de la raíz, sección 3, con capas anidadas. ∎

Límite: para `2 ≤ a_p < T` la última transición puede fallar. Ejemplo: `PG(2,5)`, `L_0 ∌ p`. D da la cadena `(24, 24, 24, 24)` y `T = 4`.
Truncar las filas llenas a `k' − 1` no arregla el problema: los empates pasan a `k' − 1` y el ladrillo no cae en un solo piso.

## 4. Controles

- `construye_arriba.py`: construcción completa con filas truncadas y verificación del multicomplejo. Catálogo `m = 5..9`, pesos `a_p ∈ {1, 2, 3, 5}`: 16.884 de 16.884 correctos (en el catálogo no aparecen empates en el máximo).
- `construye_arriba_v2.py`: versión `B'` con la condición `a_p ≥ T`. `PG(2,5)`, restricciones de 26 puntos y de `PG(2,7)` con 45 puntos: 32 de 32 correctos con `a_p ≥ T`.
- `tablero_arriba.py`: D original en `B'` y en el tablero de `MT`, catálogo `m ≤ 10`.
- `caza_pg.py`: caza de fallas en restricciones de `PG(2,q)`.
- `compara_criterio.py`: criterio cerrado OD en los dos tableros.

## 5. Familia extremal para el Teorema H

`S_q = {p} ∪ L_0 ∪ R_2 ∪ F*` dentro de `PG(2,q)`: dos rectas completas por `p` y una recta completa `F*` sin `p`.
Los otros `q − 1` rayos de `p` tienen un solo punto (el de `F*`).

- Tablero `MT`: `r = q` filas de largo `k = 2q − 1`, agujeros `{1, …, q − 1}` (todos abajo y consecutivos).
- (N1) es justa: `k = h + J + 1 = 2q − 1`.
- Demandas: `ν_1 = q(q − 1)` y `ν_i = q − i` para `2 ≤ i ≤ q − 1`. Holgura `e = b_rem = q²`.
- D original termina para `q = 3, 5, 7, 11, 13, 17, 19, 23` (`familia_tres_rectas.log`).
- El desperdicio total es **exactamente** `W = e = q²`: al final no queda ninguna fila libre.
- La primera cadena es `(2q − 1, q − 2, q − 3, …, 1)`: las salidas saltan todos los agujeros bajos.
- Criterio OD: falla sin simular la ronda 1 para `q ≥ 7` (margen `−6, −32, −51`); pasa con la ronda 1 (margen `6` a `9`).
- Con dos a seis rectas largas sin `p` (`familia_t_rectas.py`, 90 casos): D termina siempre. El peor margen `e − W` es 0 (`q = 7`, dos rectas). Con más rectas el margen sube (80 y 93 en `q = 11, 13`).

Lectura: cualquier prueba general de terminación debe ser exacta en `S_q`. No hay margen de área que perder.

## 6. Control independiente de la construcción de `MT`

- `construye_arriba.py` reutiliza el procedimiento de transiciones de `MT` §1 (reemplazo `(w − 1, 1)` y borrado de una unidad).
- Los 16.916 multicomplejos verificados confirman ese procedimiento por cómputo, en la variante `TA`.
- Rederivé por separado la cuenta `(C_a)` de `MT`: coincide con `c_μ = #{L : w(L) > μ} − Σ_x (d_x − 1)[a_x > μ] − [K > μ]`.

## 7. Lectura para quien continúe

- El cuello de botella del Teorema H es probar que D termina en tableros perforados por una torre.
- Los agujeros bajos agrupados aparecen cuando el segundo rayo mayor de `p` es mucho más largo que el tercero (`MT`) o cuando `p` tiene una sola recta larga (`TA`).
- `MT` evita el segundo caso: pone la recta más larga por `p` como `L_0`.
- Sugerencia: probar que los restos de salida de D no bajan de `g_2 − g_3` en ese régimen. Es el obstáculo que `OD` §5 deja abierto.
