# Caso literal (Fano, 2^p): lema del nervio y reducción

> **Actualización (PR #1, rama `cursor/puntos-privados-2751`):** Ver [`HIPERPLANO_Y_OBSTRUCCION.md`](HIPERPLANO_Y_OBSTRUCCION.md) (verificado en `control_fano_ar.py` / `control_fano_ar.log`): (i) **Teorema HF** (sin computadora): un único arreglo de 8 rectas realiza Fano (y no-Fano) en el hiperplano 6D $a_r = a_p + a_q$ no colineal; (ii) **Teorema OB-8** (sin computadora): ninguna realización genérica de 8 rectas existe para $a_6 = a_5 + w$ ni $a_6 = 2 a_5$; (iii) **Problema B resuelto** explícitamente (8 esquinas de grado 124 para `(Fano, 2^p)`); (iv) **Lema AT + censo exhaustivo**: ninguna de las 22.486 pilas reales anidadas de `(Fano, 2^p)` (ni de `odd` o `norel`) puede venir de ningún arreglo tropical. La Conjetura AR literal para `(Fano, 2^p)` sigue abierta.

Fecha: 29 de noviembre de 2026, 07:30 a 08:02 UTC. Autor: un sistema de IA (agente "fano-teoria"). Sin revisión humana.
"Probado" significa: prueba escrita aquí, sin revisión independiente.
Notación de `../arreglos/RESULTADO.md` (secciones 1 y 2) y de `../ar-generico/RESULTADO.md`.

## 0. Conclusión

**El caso queda abierto.** No hallé una prueba de imposibilidad ni un arreglo.
Avance principal: `K_A` depende solo del **nervio** del arreglo y de los pesos (Lema N). Eso da una reformulación polinomial exacta.

| # | Enunciado | Estado |
|---|---|---|
| N | Lema del nervio: `Φ_A(Q) = Σ_{S ∈ C, S ⊇ Q} (−1)^{|S∖Q|}`, con `C` el complejo de concurrencia en `X`. | **probado**; control: 5.400 arreglos al azar, 0 fallas |
| N′ | `Φ_A(Q) = 1 − κ_Q` (componentes del contacto en `Y_Q`); `Φ_A = 1` solo en caras maximales. | **probado**; control: 2.000 arreglos, 0 fallas |
| N1 | `K_A = K_N(a)` si y solo si `P_C^b(z) = P_N^a(z)` (sección 2). | **probado** |
| N2 | Rectas con el mismo ápice se funden en una sin cambiar `K_A`. | **probado** |
| N3 | `Φ_A` no matroidal obliga a dos rectas con dos vértices comunes: solapadas, par no PG. | **probado** (refina el Teorema B; no es una exclusión nueva) |
| N4 | Condiciones necesarias por raíces de la unidad (sección 3). | **probado** |
| H | Corrección: `h_j = C(j+2,2)` vale hasta `j = 28`. El primer generador tiene grado 29, no 15. | **probado** (cómputo de `K_N/(1−y)^3`) |
| B | Problema finito necesario: 8 esquinas de grado 124 con función de Hilbert `h`. Equivale a Stanley en este caso. | **abierto**; `pure3` cortado por tiempo; recocido sin solución (no decide) |
| – | Existencia de un arreglo para `(Fano, 2^p)`. | **abierto** |

## 1. Lema del nervio

Sea `A` un arreglo cualquiera. Para `∅ ≠ S ⊆ E`, sea `Y_S = X ∩ ⋂_{p∈S} L_p`.
Sea `C = { S ≠ ∅ : Y_S ≠ ∅ }`. Es un complejo simplicial sobre `E`: el **nervio**.

**Lema N (probado).** (i) Cada `Y_S` es vacío o conexo. (ii) `Σ_{Q ⊇ S} Φ_A(Q) = [S ∈ C]` para todo `S ≠ ∅`.
(iii) `Φ_A(Q) = Σ_{S ∈ C, S ⊇ Q} (−1)^{|S∖Q|}`. (iv) Todo par de rectas está en `C`.

Prueba.
- Paso 1: `X ∩ L_p` es un subárbol que contiene `c_p`.
  `T_p(c_p) = {1,2,3}`. Por el Lema 1 de `../arreglos`, `c_p ∈ X`.
  En el rayo `ρ_j(c_p)` vale `T_p = {1,2,3}∖{j}`. Un punto `q` del rayo está en `X` si y solo si `q ∈ K_j`.
  `K_j + C̄_j ⊆ K_j` y `e_j ∈ C̄_j`. Los puntos entre `q` y `c_p` son `q + s e_j`, con `s ≥ 0`.
  Luego `X ∩ ρ̄_j(c_p)` es un segmento inicial cerrado. Los tres segmentos se pegan en `c_p`.
- Paso 2: `L_p ∩ L_q` es conexo. Si `c_q − c_p` no es paralelo a ningún `e_j`, es un punto.
  Si `c_q = c_p − t e_j` con `t ≥ 0`, es `[c_q, c_p] ∪ ρ̄_j(c_q)`. (Hecho elemental de rectas tropicales.)
- Paso 3: en el árbol `L_p`, la intersección de subconjuntos conexos es conexa o vacía.
  Para `p ∈ S`: `Y_S = (X ∩ L_p) ∩ ⋂_{q ∈ S∖p} (L_p ∩ L_q)`. Luego `Y_S` es conexo o vacío. Eso da (i).
- Paso 4: `Y_S` es unión de celdas cerradas de `X`. El soporte es constante en el interior relativo y `L_q` es cerrado.
  Una 2-celda tiene soporte vacío. Luego `Y_S` es un grafo. Por (i) es un árbol o vacío.
  Su característica de Euler es `#{v : P_v ⊇ S} − #{e : P_e ⊇ S} = Σ_{Q ⊇ S} Φ_A(Q)`. Eso da (ii).
- Paso 5: (iii) es la inversión de Möbius de (ii) en el retículo booleano.
- Paso 6: sea `v ∈ L_p ∩ L_q`. `T_p(v)` y `T_q(v)` tienen dos elementos.
  Si son distintos, su unión es `{1,2,3}` y `v ∈ X` por el Lema 1 de `../arreglos`.
  Si son iguales, `v` está en rayos paralelos de las dos rectas: se solapan. Entonces `Y_{pq}` contiene el ápice inferior. Eso da (iv). ∎

Control (`nervio.py`): 5.400 arreglos al azar, de 2 a 7 rectas, ápices enteros con repeticiones y sin posición general.
Compara `Φ_A` de `../arreglos/arreglo.py` con la fórmula (iii) y controla (iv). Resultado: 0 fallas (`nervio.log`).

Lectura: `Φ_A(Q) = −χ̃(lk_C Q)`. Para un espacio lineal `N`, el nervio es el complejo de los subconjuntos de rectas: (iii) da `Φ_N`.

**Lema N′ (probado).** Sea `Q ∈ C`. Sea `Z_Q = ∪_{q ∉ Q} Y_{Q ∪ q}`, el conjunto de contacto dentro del árbol `Y_Q`. Sea `κ_Q` su cantidad de componentes.
Entonces `Φ_A(Q) = 1 − κ_Q`. Si `Q ∉ C`, `Φ_A(Q) = 0`.
Prueba. Las celdas de soporte exactamente `Q` son las celdas de `Y_Q` fuera de `Z_Q`.
`Z_Q` es un subcomplejo del árbol `Y_Q`: es un bosque con `χ(Z_Q) = κ_Q`. Luego `Φ_A(Q) = χ(Y_Q) − χ(Z_Q) = 1 − κ_Q`. ∎
Control: 2.000 arreglos al azar más; `Φ_A ≤ 1` y `Φ_A = 1` solo en las caras maximales; 0 fallas (`nervio.log`).
Consecuencias:
- `Φ_A(Q) ≤ 1`. Vale `Φ_A(Q) = 1` si y solo si `Q` es una cara maximal de `C` (ninguna otra recta toca `Y_Q`).
- Sea `c_m` el coeficiente de masa `m`: `c_m = F_m − D_m`. `F_m` = caras maximales de masa `m`. `D_m = Σ (κ_Q − 1) ≥ 0` sobre las caras no maximales de masa `m`.
- Luego cada masa de recta de Fano (11, 22, 44, 49, 69, 88, 98) es la masa de alguna cara maximal de `C`.
- Masa 1 (con `|E| ≥ 2`): `Σ_{b_p = 1} (κ_p − 1) = 2`. Cada `κ_p ≥ 1`. El exceso total de contactos en las rectas de peso 1 es 2.
- Masa 2: `Σ_{b_p = 2} (κ_p − 1) + Σ_{p, q de peso 1} (κ_{pq} − 1) = 2`. Un par maximal aporta `−1`.
- Suma total: `Σ_m D_m = F + 7`, con `F` la cantidad de caras maximales (sale de `Σ_Q Φ_A(Q) = 1 − β_A = −7`).

## 2. Reformulación polinomial

Sea `x_p = z^{b_p} − 1`. Sea `P_C^b(z) = Σ_{S ∈ C} Π_{p∈S} x_p`. Para `(N, a)` sea `P_N^a` lo mismo con el complejo de las rectas.

**N1 (probado).** `K_A = K_N(a)` si y solo si `P_C^b = P_N^a` como polinomios en `z`.
Prueba. Por (iii): `Σ_{Q ≠ ∅} Φ_A(Q) z^{b(Q)} = Σ_{S ∈ C} (Π_{p∈S} x_p − (−1)^{|S|})`.
Por el Teorema A, `K_A(y) = 1 − y^n (P_C^b(1/y) + c) − β_A y^n`, con `c` constante. Igual para `N`.
La igualdad de los `K` equivale a que `P_C^b − P_N^a` sea constante. Los dos se anulan en `z = 1`. ∎
Forma equivalente, con `n_A = n_N = 127`: `Σ_{S ∉ C, |S| ≥ 3} Π_{p∈S} x_p = Σ_{S ⊆ [7] no colineal, |S| ≥ 3} Π_{p∈S} (z^{2^p} − 1)`.

**N2 (probado).** Si `c_p = c_q`, las rectas `p, q` están juntas en cada cara de `C`.
Vale `x_p + x_q + x_p x_q = z^{b_p + b_q} − 1`. Fundirlas no cambia `P_C^b`. Suponé ápices distintos.

**N3 (probado).** Si dos caras maximales de `C` comparten dos rectas `p, q`, entonces `L_p ∩ L_q` tiene dos puntos.
Luego `p, q` se solapan: `c_q − c_p` es paralelo a algún `e_j`.
Sin pares solapados, las caras maximales se cortan en a lo sumo un punto y cubren los pares (iv).
Entonces `C` es el complejo de un espacio lineal `N'` y `Φ_A = Φ_{N'}` por (iii). El Teorema 5 de `../ar-generico` lo excluye.
Esto es el Teorema B de otra forma. El caso abierto es exactamente: ápices distintos, algún par solapado, y `C` no es de espacio lineal.

Qué gana el lema: el problema deja de depender de la geometría fina de las celdas.
Queda en dos partes separadas:
1. Álgebra: hallar un complejo `C` (con todos los pares) y pesos `b` de suma 127 con `P_C^b = P_N^a`, `C` no de espacio lineal.
2. Geometría: decidir si `C` es el nervio de un arreglo de rectas tropicales.
La construcción por grupos (`ι_*`) da soluciones de la parte 1. El Teorema 2 de `../ar-generico` las excluye en la parte 2.

## 3. Condiciones necesarias (probado)

- `z = −1`: sea `O` el conjunto de rectas de peso impar. `Σ_{∅ ≠ S ∈ C|_O} (−2)^{|S|} = −2`.
  En `N` solo el punto 0 tiene peso impar. Módulo 8 esto da `|O|` impar (también sale de `b(E) = 127`).
- `z = ζ`, raíz primitiva de orden `2^j`: `P_C^b(ζ)` solo ve las rectas con `2^j ∤ b_p`.
  Debe valer `P_N(ζ) = Σ_{S ⊆ {0,…,j−1} colineal} Π (ζ^{2^p} − 1)`.
  Para `j ≤ 3` no hay terna colineal dentro de `{0, …, j−1}`. Desde `j = 4` entra la recta `{0,1,3}`.
- Masa 1: el coeficiente de `z` pide `Σ_{b_p = 1} Φ_A({p}) = −2`. Hay rectas de peso 1.
  Sin solapamientos en `L_p`: `Φ_A({p}) = 1 − d_p`, con `d_p` la cantidad de puntos de `L_p` tocados por otras rectas.
- No exploré a fondo la estructura local por masas (idea 1 del pedido). Queda como paso siguiente.

## 4. Las cajas: problema finito necesario

Cálculo (`hfano.py`): las masas de rectas son 11, 22, 44, 49, 69, 88, 98. La mayor es 98.
Luego `K_N = 1 − y^{29} + …` y `h_j = C(j+2,2)` para `j ≤ 28`. El primer generador de `I_A` tiene grado 29 y es único.
Corrección al pedido: no es `127 − 112 = 15`. La terna `{4,5,6}` (masa 112) no es recta.
`|Γ| = Σ_j h_j = 80.264`. `h_124 = 8`.

**Problema B.** ¿Hay 8 puntos `c^F ∈ Z^3_{≥0}` con `|c^F| = 124` cuya unión de cajas `[0, c^F]` tenga función de Hilbert `h(Fano, 2^p)`?
Por el Teorema A (c), un arreglo con `K_A = K_N` da una solución (`c^F = s(F) − (1,1,1)`).
Una respuesta negativa cierra el caso para todo arreglo, sin mirar `C`.
Es finito: los puntos posibles son 7.875. Una búsqueda exhaustiva ingenua de 8 puntos no es viable. Hace falta poda.
Poda válida: toda subunión tiene función de Hilbert `≤ h` en cada grado. Además el numerador invertido es
`(8 − 2 Σ_p y^{2^p} + Σ_L y^{a(L)} − y^{127}) / (1−y)^3` en codegrado. Su término `−2y` fija los pares de esquinas a distancia 1 y las coordenadas nulas.
No llegué a programar la búsqueda exhaustiva.

**Observación (probado).** El Problema B equivale a: `h(Fano, 2^p)` es una O-sucesión pura de tipo 8.
Es la Conjetura de Stanley en este caso. Una respuesta negativa refutaría Stanley, no solo AR. No es una vía realista a la imposibilidad.
Una respuesta positiva no decide AR: falta que las 8 esquinas vengan de un arreglo.

Cómputo hecho:
- `../../pure3` (buscador exhaustivo del repositorio), entrada `entrada_pure3.txt`: corte por 100 s de CPU, sin salida (`pure3.log`). No decide.
- `cajas.py` (recocido, **no exhaustivo**), 3 corridas: mejor distancia `Σ_j |h_U(j) − h_j|` de 1.219, 420 y 217 (`cajas.log`). No decide.

## 5. Paso siguiente propuesto

1. Parte 1 de la sección 2: clasificar `(C, b)` con masas chicas, empezando por las rectas de peso 1 y 2. Usar N1 y la fórmula `Φ = −χ̃(lk_C)`.
2. Geometría de pares solapados: describir los nervios posibles de rectas con ápices en una misma dirección `e_j`.
3. Correr `pure3` con más tiempo. Si halla 8 esquinas, leer los coloreos y cruzarlos con N3.
Generadores (probado por el numerador): hasta grado 38, `I_A` tiene un solo generador, de grado 29. Hay uno solo de grado 39.
Razón: en grados menores que 39 los coeficientes de `K_N` son 0 salvo en 29. Una sicigia de grado `d` necesita dos generadores de grado menor que `d`.

## 6. Archivos

- `nervio.py`: control del Lema N. Uso: `python3 nervio.py semilla casos`. Registro: `nervio.log`.
- `hfano.py`: `h(Fano, 2^p)`, primer grado con falla y `|Γ|`.
- `cajas.py`: búsqueda local del Problema B. Registro: `cajas.log`.
- `entrada_pure3.txt`, `pure3.log`: corrida cortada de `../../pure3`.
