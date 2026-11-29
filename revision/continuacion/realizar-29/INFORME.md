# Revisión adversarial de `realizar` (Conjetura R) y de C5

Fecha: 29 de noviembre de 2026. Revisor: IA independiente. Ningún humano revisó este texto.
Rutas relativas a `revision/continuacion/realizar-29/`, salvo aviso.
Todo el código es propio. No importa `nucleo.py`, `verificar.py` ni `busqueda.py` del autor.

## Tabla de resultados

| # | Control | Veredicto |
|---|---|---|
| 1 | Certificados guardados (15 archivos `.jsonl` de `avances-2026-11-29/realizar/`) | **1323 verificados, 0 fallan.** 7 registros sin arreglo (huecos, `mejor_dist > 0`). h del objetivo recalculado por un método propio: 1323 de 1323 iguales. |
| 2 | Completitud de E8 (n = 5 a 9) | **Cifras del autor exactas, pero la lista es incompleta.** Con el triángulo los totales son 9, 22, 55, 133, 324 (autor: 7, 19, 51, 128, 317). Faltan 2 + 3 + 4 + 5 + 7 = 21 vectores, todos del triángulo con pesos. Arreglos guardados: n = 8, 9 sí (128, 317); n = 5, 6, 7 sólo 5, 9, 17 de 7, 19, 51. Con mi búsqueda: **543 de 543 realizados y verificados**. |
| 3 | Fano, pesos 1, 7 rectas (`fijo.jsonl`) | **Correcto** (h = (1,3,6,10,8), puro, grado 4). La descripción del autor está incompleta: hay 9 incidencias ápice-sobre-rayo, no 2 superposiciones. |
| 4 | Fórmula C5 | **Probado** (condicional al Teorema A: numerador por celdas acotadas, sin PG). Control: 1000 de 1000. Con superposición vale una fórmula general (J), 400 de 400. |
| 5 | Ataque a R, masa 10 y 11 | Ningún contraejemplo. Ver sección 5 para lo no hallado y el esfuerzo. |

## 1. Verificación de los certificados

Programas: `lib.py`, `verificar_todo.py`. Registro: `verificar_todo.log`.

- `Γ_A` desde cero. Vértices: ápices más todos los cortes rayo contra rayo de pares de rectas (rayos cerrados, aritmética exacta con `Fraction`). Rayos paralelos colineales aportan el ápice que cae en el otro rayo.
- Tipo estricto con sectores abiertos. `I_A` generado por los tipos de los vértices. `Γ_A` = monomios fuera de `I_A`, hasta grado `n + 1`.
- Controles: finito (nada en grado `≥ n − 2` y potencias puras en los generadores), ideal de orden, puro, grado máximo `n − 3`, Hilbert igual al `h` guardado.
- Vector h propio: suma de rango ponderada, `T_M(1,y) = Σ_{S ⊆ E(N), r(S)=3} Π_{p∈S} (y^{a_p} − 1) / (y − 1)^3`; `h_i` = coeficiente de `y^{n−3−i}`. Segundo método de control (`hvec_dc`): fuerza bruta sobre subconjuntos del multiconjunto. 0 diferencias en 60 casos al azar.
- El h objetivo se recalculó desde el nombre de cada registro (catálogo, Fano, no-Fano, AG(2,3), cuadrilátero, uniformes, recta+k). En el cuadrilátero y en Fano con pesos, el orden de los puntos del autor no es seguro: acepté cualquier permutación de los pesos.

Resultado: 1323 arreglos con hallazgo, **1323 correctos, 0 fallan**. 0 discrepancias entre el h guardado y el h recalculado. Coincide con la cifra del autor (1323).

## 2. Completitud de E8

Programas: `enumerar_M.py` (registro `enumerar_M.log`, datos `M_n.json`), `cubrir.py`, `cobertura.py`.

Enumeré todas las geometrías simples de rango 3 de 3 a n puntos (catálogo `catalog3_10.pkl`: 1, 2, 4, 9, 23, 68, 383 de 3 a 9 puntos) con todas las composiciones de n como pesos.

| n | h distintos (con triángulo) | sin triángulo | autor | sólo del triángulo |
|---|---|---|---|---|
| 5 | 9 | 7 | 7 | (1,1,1), (1,2,1) |
| 6 | 22 | 19 | 19 | (1,1,1,1), (1,2,2,1), (1,3,3,1) |
| 7 | 55 | 51 | 51 | 4 vectores |
| 8 | 133 | 128 | 128 | 5 vectores, entre ellos (1,3,5,5,3,1) |
| 9 | 324 | 317 | 317 | 7 vectores, entre ellos (1,3,6,7,6,3,1) |

- Las cifras del autor son exactas para "N con 4 a n puntos". El autor excluyó el triángulo `U_{3,3}` con pesos. Ese caso es una matroide sin lazos de rango 3. E8, tal como está escrito ("todo vector h de (N,a)"), omite 21 vectores.
- Los 21 vectores se realizan fácil (tres rectas sin punto triple). Mi búsqueda los halló todos. El hueco es de enunciado, no de fondo.
- Arreglos guardados por el autor: para n = 8 y 9 cubren exactamente los 128 y 317 vectores. Para n = 5, 6 y 7 cubren sólo 5, 9 y 17 vectores. La afirmación para n ≤ 7 descansa en el muestreo de `espectro.py`, sin arreglos guardados.
- Mi búsqueda propia (`buscar.py`: arranques al azar más ascenso de colinas) halló arreglos para los 4 + 13 + 38 + 5 + 7 = 67 vectores sin arreglo guardado. Tres de n = 7 pidieron una segunda corrida (`cubrir2.jsonl`). Todos verificados con `check_cert`.
- **Total: 543 de 543 vectores de n = 5 a 9 tienen un arreglo verificado** (476 del autor, 67 míos).

## 3. Fano con pesos 1, arreglo de 7 rectas

Programa: `fano.py`. Arreglo (de `fijo.jsonl`), rectas 0 a 6: `(6,−1) (3,0) (5,−1) (6,2) (0,−3) (0,2) (6,3)`, pesos 1.

- `Γ_A`: finito, ideal de orden, puro, zócalo en grado 4, h = (1,3,6,10,8). Correcto.
- 14 vértices. 7 tienen masa 3: `(0,−1)` {0,2,5}, `(2,−1)` {0,2,4}, `(3,−1)` {0,1,2}, `(5,2)` {1,3,4}, `(6,−1)` {0,3,6}, `(6,0)` {2,3,6}, `(6,3)` {1,4,6}. Sus tipos dan los 7 generadores de grado 4: (0,1,3), (1,0,3), (2,0,2), (1,2,1), (4,0,0), (3,1,0), (1,3,0).
- Generadores de grado 5: (0,0,5), (0,3,2), (0,4,1), (0,5,0). Luego `h_3 = 10` y `h_4 = 15 − 7 = 8`.
- Zócalo: (0,0,4), (0,2,2), (0,3,1), (0,4,0), (1,1,2), (2,1,1), (2,2,0), (3,0,1). Son 8 regiones acotadas.
- Verificación a mano de un vértice: en `(5,2)`, la recta 1 (ápice (3,0)) pasa por su rayo NE; la recta 3 (ápice (6,2)) por su rayo O; la recta 4 (ápice (0,−3)) por su rayo NE. Masa 3, tipo |s| = 7 − 3 = 4. Coincide.
- **Corrección a la descripción del autor.** El autor habla de "dos pares de rayos superpuestos y dos concurrencias". Hay 9 incidencias ápice-sobre-rayo del mismo sentido, o sea 9 pares de rayos superpuestos:
  - haz NE triple: ápice 1 sobre el rayo NE de 4, ápice 6 sobre los rayos NE de 1 y de 4;
  - haz S triple en `x = 6`: ápice 3 sobre el rayo S de 6, ápice 0 sobre los rayos S de 3 y de 6;
  - pares O: 2 sobre 0 (`y = −1`), 5 sobre 3 (`y = 2`); par S: 4 sobre 5 (`x = 0`).
  - Las "concurrencias propias" `(5,2)` y `(6,3)` están sobre el haz NE de {1,4}. No son cruces genéricos.
- Lectura: el arreglo es muy degenerado. Cada vértice de masa 3 es un rayo doble más una recta, o un ápice sobre un rayo doble. La conclusión del autor (la función de Hilbert no ve la matroide) se sostiene.

## 4. Fórmula C5

Programa: `c5.py`. Registro: `c5.log`.

### 4.1 Control

| Lote | Casos | C5 | Fórmula J |
|---|---|---|---|
| L transversal, ápices en [0,4]², muy degenerados | 500 | 500 bien | 500 bien |
| L transversal, ápices en [0,40]², casi PG | 500 | 500 bien | 500 bien |
| L superpuesta con una recta vieja | 400 | no aplica | 400 bien |

- 2 a 6 rectas viejas, pesos 1 a 3, peso de L de 1 a 3. Comparé series truncadas en grado `n + a + 3`.
- En todos los casos transversales `Σ m_i = n`.
- Transversal significa: x, y y x − y del ápice de L distintos de los de cada ápice viejo. Eso equivale a "L corta cada recta vieja en un solo punto".

### 4.2 Prueba

Hipótesis usada: el Teorema A de `avances-2026-11-29/arreglos/RESULTADO.md` en la forma
`(1−y)^3 Hilb_A = 1 − y^n χ_w(X_A)`, con `χ_w(X) = Σ_{σ celda acotada} (−1)^{dim σ} y^{−w(σ)}`.
Aquí `w(σ)` es la masa de las rectas que contienen a `σ`. Vale `|s(σ)| = n − w(σ)`, porque una recta cuenta en `s` si y solo si `σ` no está sobre ella. La forma dada es la del Teorema A: vértices con signo −, aristas acotadas con +, regiones con `−y^n`.

**Paso 1 (integral de Euler).** Sea `Ω_A = Σ_{σ toda celda} (−1)^{dim σ} y^{−w(σ)}`. Cada celda abierta de dimensión d tiene `χ_c = (−1)^d` (las regiones son convexas). Luego `Ω_A = ∫_P y^{−w_A} dχ_c`, con `w_A(q)` = masa de las rectas por `q`. Esta integral no depende de la subdivisión.

**Paso 2 (parte no acotada).** Las celdas no acotadas son rayos y regiones no acotadas. En un círculo grande alternan. Hay tantas regiones no acotadas como rayos distintos, y las regiones tienen `w = 0`. Luego `Ω_A = χ_w(X_A) + U_A`, con `U_A = Σ_{ρ rayo no acotado} (1 − y^{−w(ρ)})`.

**Paso 3 (agregar L).** Sea `A' = A ∪ L`, `n' = n + a`. Vale `w_{A'} = w_A + a·1_L`. Luego
`Ω_{A'} − Ω_A = ∫_L (y^{−w_A−a} − y^{−w_A}) dχ_c = (y^{−a} − 1) ∫_L y^{−w_A} dχ_c`.
Con L transversal, `w_A` vale 0 en L salvo en los t puntos `v_i` de masa `m_i`. Además `χ_c(L) = 1 − 3 = −2`. Luego `∫_L y^{−w_A} dχ_c = Σ_i y^{−m_i} − t − 2`.

**Paso 4 (rayos).** L transversal no comparte rayos no acotados con A. Cada rayo viejo conserva su cola no acotada con la misma masa. L suma 3 rayos de masa a. Luego `U_{A'} − U_A = 3(1 − y^{−a})`.

**Paso 5.** Restando: `χ_w(X_{A'}) − χ_w(X_A) = (y^{−a} − 1)(Σ_i y^{−m_i} − t + 1)`. Entonces
`N_{A'} = 1 − y^{n+a} χ_w(X_{A'}) = y^a N_A + (1 − y^a)(1 − Σ_i y^{n−m_i} + (t − 1) y^n)`.
Divido por `(1−y)^3`: `H_{A'} = y^a H_A + [a]_y · H2(m_1, …, m_t)`. ∎

Observaciones:
- La prueba no usa `Σ m_i = n`. Esa igualdad sale sola: cada recta vieja corta L en un punto.
- Vale también si A es concurrente o tiene 2 rectas (`H_A = 0`). El control incluyó esos casos.
- Detalle sobre el Teorema A: su enunciado dice "arreglo cualquiera", pero si todas las rectas pasan por un punto (por ejemplo, 2 rectas) el tipo de ese punto es 0, `I_A = R` y `Γ_A = ∅`. Entonces (c) falla tal cual (no hay zócalo de grado `n − 3`). La versión del coordinador (C3) excluye ese caso. La fórmula del numerador sí vale ahí (da 0), y mi control la incluye.
- Uso la forma del numerador por celdas (C3 del coordinador). La identifico con (b) del Teorema A por `β_A = 1 − #vértices + #aristas`; no revisé la notación `Φ_A(Q)` en detalle.
- Detalle pendiente: la prueba hereda todo lo que pida el Teorema A. Si el Teorema A excluye arreglos con todas las rectas por un punto, la fórmula para esos A queda sólo controlada por cómputo.
- Veredicto: **probado**, condicional al Teorema A sin PG.

### 4.3 L superpuesta con una recta vieja

C5 tal cual no aplica: L corta una recta vieja en un rayo. Los Pasos 1 a 3 valen igual. En el Paso 4, una cola de L que se superpone con una cola vieja de masa b cambia `1 − y^{−b}` por `1 − y^{−b−a}`. Resultado general:

`H_{A∪L} = y^a H_A + [a]_y · K_L / (1 − y)^2`, con
`K_L = 1 − Σ_{v vértice de L} y^{n − w_A(v)} + Σ_{e arista acotada de L} y^{n − w_A(e)}`.

Los vértices de L incluyen su ápice. Las colas no acotadas se cancelan con su punto al infinito y no aparecen. Es el conteo de celdas del árbol acotado de L, con las masas de A. En el caso transversal da `H2(m_1, …, m_t)`. Control: 400 de 400.
- `K_L/(1−y)^2` no es siempre la función de Hilbert de una matroide de rango 2: una arista acotada de L superpuesta con masa b > 0 aporta `+y^{n−b}` sin vértice compañero.

## 5. Ataque a la Conjetura R

Programa: `ataque.py` (búsqueda `buscar.py`: caja inicial [0,8]², movimientos de ápice, alineación sobre rayos, mover, partir y unir pesos; reinicio tras 300 pasos sin mejora). Registros: `ataque_A.jsonl`, `ataque_B.jsonl`.

Todo arreglo informado como hallado pasó `check_cert` (finito, orden, puro, grado `n − 3`, Hilbert igual al h objetivo).

### 5.1 Objetivos elegidos a mano

| Objetivo | n | h | Resultado | Evaluados |
|---|---|---|---|---|
| PG(2,3) menos 3 puntos colineales | 10 | (1,3,6,10,15,21,25,18) | hallado, 8 rectas | 55 |
| PG(2,3) menos un triángulo | 10 | (1,3,6,10,15,21,24,18) | hallado, 9 rectas | 190 |
| PG(2,3) menos 2 puntos | 11 | (1,3,6,10,15,21,28,30,21) | hallado | 1 196 |
| AG(2,3) w = (2,1^8) | 10 | (1,3,6,10,15,21,24,16) | hallado | 167 |
| AG(2,3) w = (2,2,1^7) | 11 | (1,3,6,10,15,21,27,27,16) | hallado | 149 |
| AG(2,3) w = (3,1^8) | 11 | (1,3,6,10,15,21,24,24,16) | hallado | 495 |
| Fano w = (4,1^6) | 10 | (1,3,6,10,12,12,12,8) | hallado | 563 |
| Fano w = (3,2,1^5) | 10 | (1,3,6,10,14,16,14,8) | hallado | 285 |
| Fano w = (2,2,2,1^4), pesos 2 en una recta | 10 | (1,3,6,10,14,18,16,8) | no hallado en 2 corridas (4 405 en 19 s; 6 452 en 27 s); hallado en la 3ª (4 387) y por C5 | ver 5.3 |
| Fano w = (2,2,2,1^4), pesos 2 en un triángulo | 10 | (1,3,6,10,15,18,16,8) | hallado | 167 |
| Fano w = (3,3,1^5) | 11 | (1,3,6,10,14,18,18,14,8) | hallado | 1 133 |
| Fano w = (1,1,1,2^4), pesos 2 fuera de una recta | 11 | (1,3,6,10,15,21,22,18,8) | hallado | 1 151 |
| Fano w = (2^4,1^3), recta más punto | 11 | (1,3,6,10,15,20,22,18,8) | hallado | 441 |
| Fano w = (3,2,2,1^4) en una recta | 11 | (1,3,6,10,14,18,20,16,8) | hallado | 135 |
| no-Fano w = (2,2,2,1^4) en una recta | 10 | (1,3,6,10,14,18,17,9) | 1ª corrida no hallado (7 362 en 38 s); hallado después (1 854) y por C5 | — |
| 2 geometrías de 10 puntos más densas del catálogo | 10 | (1,3,6,10,15,21,25,18), (1,3,6,10,15,21,27,21) | halladas | 55, 101 |
| geometría densa de 9 puntos, w = (2,1^8) | 10 | (1,3,6,10,15,21,25,17) | hallada | 113 |

### 5.2 Muestra al azar sesgada a geometrías densas

`muestra.py`: 28 objetivos con n = 10 y 25 con n = 11. Geometrías del décimo más denso de cada catálogo de 7 a 10 puntos, pesos al azar.
- 1ª pasada (5 a 6 s por objetivo): 22 de 28 y 19 de 25 hallados.
- Reintento de los 12 restantes (24 s cada uno, `reintento.py`): 10 hallados.
- Los 2 últimos se hallaron por construcción C5 (`c5gen.py`):
  - no-Fano w = (1^6, 4), h = (1,3,6,10,12,12,12,9): borré el punto pesado; arreglo de 6 rectas del borrado más una recta de peso 4 con cruces de masas {2,2,2}. Hallado en 1 s.
  - recta de 8 puntos (un peso 2) más un coloop, h = (1,2,3,4,5,6,7,7): 8 rectas concurrentes (`H_A = 0`) más una transversal de peso 1. Hallado en 3 s.

### 5.3 Construcción por C5 (ruta de prueba del autor)

`c5build.py`, `c5build2.py`, `c5gen.py`. Para Fano w = (2,2,2,1^4) en la recta {0,1,2}: borré e = 3. Las clases de `N/e` son {0,4}, {1,5}, {2,6}, de masa 3 cada una.
Busqué arreglos de `N∖e` (h = (1,3,6,9,12,12,6)) y una recta L de peso 1 transversal con cruces {3,3,3}. El octavo arreglo de `N∖e` sirvió. Arreglo final verificado:
`(−3,−6,2) (−5,2,2) (0,8,2) (−5,−6,1) (−3,−3,1) (0,−6,1)` más `L = (−4,−12,1)`.
Lo mismo para no-Fano (primer arreglo de `N∖e`). Esto muestra que C5 sirve como búsqueda dirigida: los casos más resistentes a la búsqueda local salieron en segundos.

### 5.4 Veredicto del ataque

- 71 objetivos de masa 10 y 11. **71 hallados. Ningún contraejemplo a R.**
- Los objetivos más resistentes a la búsqueda local fueron: pesos 2 sobre una recta de 3 puntos, un punto de peso 4, y estructuras con coloop. Ninguno resistió la construcción por C5.
- "Hallado" es un certificado. "No hallado" no habría refutado nada: la búsqueda usa cajas chicas.

## 6. Observaciones para el autor

1. E8 debe decir "N con al menos 4 puntos" o sumar los 21 vectores del triángulo (ya realizados aquí).
2. E8 para n = 5, 6 y 7 no tenía arreglos guardados (sólo 31 de 77 vectores). Ahora los 77 tienen arreglo en `cubrir.jsonl` y `cubrir2.jsonl`.
3. La descripción del arreglo de Fano de 7 rectas (sección 3 del autor) omite 7 de las 9 superposiciones de rayos.
4. C5 está probado con la integral de Euler (sección 4.2), condicional al Teorema A. La versión con superposición (fórmula `K_L`) también vale por el mismo argumento.
5. Toda la evidencia de R sigue siendo por búsqueda. La ruta C5 necesita, para cada `N`, un elemento `e` y un arreglo de `N∖e` con una transversal de masas dadas. Ese paso no tiene prueba general.

## 7. Archivos

- `lib.py`: `Γ_A`, controles, vector h (dos métodos), Fano, AG(2,3), cuadrilátero.
- `verificar_todo.py` → `verificar_todo.log`, `hs_realizados.json`.
- `enumerar_M.py` → `enumerar_M.log`, `M_n.json`. `cubrir.py`, `cobertura.py` → `cubrir.jsonl`, `cubrir2.jsonl`.
- `fano.py`: tarea 3.
- `c5.py` → `c5.log`: tarea 4.
- `buscar.py`, `ataque.py`, `ataque2.py`, `muestra.py`, `reintento.py`, `c5build.py`, `c5build2.py`, `c5gen.py` y sus `.jsonl` y `.log`: tarea 5.
