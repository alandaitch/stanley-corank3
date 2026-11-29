# Rectas de tres puntos, segunda parte: el régimen casi igual

Fecha: 28 de noviembre de 2026.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-28/rectas-de-tres-2`.
`PREV` abrevia `avances-2026-11-28/rectas-de-tres`. Notación de `PREV/RESULTADO.md`, sección 1.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| **Conjetura T3a** (Pa con tercer punto) | **Falso.** Contraejemplo de 9 puntos con pesos casi iguales. Tres programas. |
| Variante A de Pa (recta `h_1 h_2` sin tercer punto, primer centro `h_1`) | Falso. Contraejemplo de 8 puntos con pesos casi iguales. Tres programas. |
| Variante B de Pa (primer centro `h_2`) | Falso. Falla numérica en 9 y en 10 puntos. *Corrección de la revisión: antes no había pesos para 10 puntos.* |
| Pa con elección libre entre A y B | Falso. Contraejemplo de 9 puntos. *Corrección de la revisión: dos programas de la revisión lo confirman.* |
| T3 (R1, primer centro libre) en los contraejemplos | Sobrevive. Otros primeros centros dan pila. |
| Lema S: invertir todos los órdenes conserva el anidamiento | Probado. |
| Lema R: reducción del régimen casi igual a la condición (C) | Probado. |
| Lema D: una comparación vale en todo el cono de rangos si y solo si es una dominancia | Probado. |
| Teorema D: Pa con pesos casi iguales en todas las geometrías de 5 a 8 puntos y en AG(2,3) | Probado con cómputo exhaustivo. Sin tercer punto, sirve A o B según el caso. |
| Corolario D1: hay un tipo de pila común a cada cono de rangos casi igual, en esas geometrías | Probado con cómputo exhaustivo. |
| Conjetura D: el Teorema D vale en toda geometría con rectas de 3 puntos como máximo | Falso desde 9 puntos. |
| Cierre de la clase "admite" en pisos 2 o más, pesos numéricos casi iguales, Pa | Evidencia. Falso en el modelo de dominancia. |
| `G` en una punta en todo piso, pesos casi iguales, Pa | Falso. |
| Una regla fija para elegir el orden superior | Falso para ocho reglas. |
| Idea J1 | Probada, con una salvedad. |
| Idea J2 | Probada en la forma exacta de la condición (C). |

El resultado principal es negativo: T3a es falsa. El régimen casi igual la refuta.
La evidencia previa de 33.000 instancias usaba sobre todo pesos generales.
T3, con primer centro libre, sigue abierta. No apareció contraejemplo.
El teorema positivo más fuerte es el Teorema D: el régimen casi igual se reduce a un problema finito de rangos.
Ese problema se resolvió por completo hasta 8 puntos y en AG(2,3).

**Tercera ronda (secciones 10 a 15).**

| Enunciado | Estado |
|---|---|
| Proposición E: T3 casi igual equivale a un enunciado finito sobre órdenes de rangos y comparaciones | Probado. |
| Teorema D9: T3 casi igual en todas las geometrías de hasta 9 puntos, con primer centro libre | Probado con cómputo exhaustivo (59.149.440 órdenes en 9 puntos). |
| Teorema U: T3 con **todo** vector de pesos en las geometrías de 5 a 8 puntos y en AG(2,3) | Probado con cómputo exhaustivo y certificados por subconos. |
| Teorema U9 y Corolario U: T3 con todo vector de pesos en **todas** las geometrías de hasta 9 puntos con rectas de 3 puntos como máximo | Probado con cómputo exhaustivo por órbitas (21.286.940 órbitas en 9 puntos). |
| Contraejemplo a T3 casi igual | No apareció, de 9 a 15 puntos. |
| Regla de primer centro que dependa solo del rango | Falso para todo rango fijo, ya en Fano. |
| Tipo común en el cono general con primer centro libre | Probado de 5 a 8 puntos: una pila D sirve en todo el cono. En AG(2,3) hace falta partir 17 de 840 órbitas. |

## 1. Simetría de inversión

**Lema S.** Invertí el orden de bloques de cada piso. La pila invertida está anidada si y solo si la original lo está.

*Prueba.* Un corte inferior `u` pasa a `W_s − u`. Un corte superior `l′` pasa a `W′ − l′ = W_s − τ − l′`.
Vale `l′ ≤ u ≤ l′ + τ` si y solo si `W_s − τ − l′ ≤ W_s − u ≤ W_s − l′`.
Esa es la ventana del corte invertido. ∎

Consecuencia: "`G` primero" y "`G` último" tienen la misma suerte. `AQUI/INTENTOS.md`, sección 1, lo confirma.

## 2. Reducción del régimen casi igual

**Hipótesis (CI).** `N` tiene `m` puntos y rectas de 3 puntos como máximo.
Sea `w_0` el peso mínimo y `D` la diferencia entre el peso máximo y el mínimo.
Escribí `a_x = w_0 + ε_x` con `0 ≤ ε_x ≤ D`. Suponé `w_0 > (m − 2) D`.
Ejemplo: `a_x = w + ε_x` con `w` grande y `ε` chicos. Ahí todo bloque de dos puntos es pesado.

Fijá una pila con R1 desde el piso 2. Fijá la transición `s`, con `q = p_(s+1)` de peso máximo en `Q_(s+1)`.
Sea `n = |Q_(s+1)|`. Sea `U` el conjunto de tamaños de los prefijos inferiores. Vale `U ⊆ [1, n − 1]`.
`T_t` es el prefijo inferior de tamaño `t`, si existe. `ε(X)` es la suma de los `ε_x` de `X`.

**Lema R.** Suponé (CI). Sea `S` un prefijo superior de tamaño `l`. Su corte cae en una ventana si y solo si vale una de estas:

- (a) `l ∈ U` y `l + 1 ∈ U`;
- (b) `l ∈ U` y `ε(S) ≤ ε(T_l)`;
- (c) `l + 1 ∈ U` y `ε(S) + ε_q ≥ ε(T_(l+1))`.

Además `l ∈ U` o `l + 1 ∈ U`.

*Prueba.* Vale `1 ≤ l ≤ n − 2`. Los bloques tienen uno o dos puntos.
Entonces dos tamaños seguidos de `[1, n − 1]` no faltan los dos en `U`. Vale `l ∈ U` o `l + 1 ∈ U`.
Todo `ε(X)` con `|X| ≤ n − 1` cumple `0 ≤ ε(X) ≤ (m − 2) D < w_0`. Uso esto en cada paso.

Caso `T = T_l`. Vale `a(T) − a(S) = ε(T) − ε(S)`. Es menor que `w_0 ≤ τ`.
Entonces `T` está en la ventana si y solo si `ε(S) ≤ ε(T)`. Esto es (b).

Caso `T = T_(l+1)`. Vale `a(T) − a(S) = w_0 + ε(T) − ε(S)`. Es positivo.
Es `≤ τ = w_0 + ε_q` si y solo si `ε(T) ≤ ε(S) + ε_q`. Esto es (c).

Otros tamaños no sirven. Si `|T| ≤ l − 1`: `a(T) − a(S) ≤ −w_0 + (l − 1) D < 0`.
Si `|T| ≥ l + 2`: `a(T) − a(S) ≥ 2 w_0 − l D > w_0 + D ≥ τ`. Usa `(l + 1) D ≤ (m − 2) D < w_0`.

Caso (a). Sea `z` el punto de `T_(l+1) − T_l`. Vale `ε_z ≤ ε_q` porque `q` tiene peso máximo.
Si (b) falla, `ε(S) > ε(T_l)`. Entonces `ε(T_(l+1)) = ε(T_l) + ε_z < ε(S) + ε_q`. Vale (c). ∎

Llamá condición (C) a "todo prefijo superior cumple (a), (b) o (c)". Por el Lema R, (C) equivale al anidamiento.
El tamaño `w_0` ya no interviene. Solo cuentan los tamaños y las sumas de desvíos.

**Lectura.** Sea `α + 1` la posición de `G`. Un prefijo inferior antes de `G` no contiene a `q`.

- Antes de `G`, (b) pide `ε(S) ≤ ε(T_l)`: el superior va debajo del inferior. (c) es débil.
- Después de `G`, (c) pide `ε(S) ≥ ε(T_(l+1) − q)`: el superior va encima del inferior. (b) es débil.

Esta es la forma exacta de la idea J2. Las condiciones débiles no son automáticas.
Ejemplo: `ε_q = 10`, otros desvíos 9, 9, 9, 0, 0, 0. `S` de dos nueves y `T_l − q` de un cero violan (b) después de `G`.
Los bloques de un punto entran por el caso (a). No hacen falta bloques virtuales.

**Idea J1.** Suponé `G` primero. Sea `P_i` la unión de los primeros `i` bloques inferiores, sin `q`.

- `S = P_i` y `S = P_i ∪ {e}` caen en ventana. El testigo es `T_i`. Pide `i ≤ d − 1`.
- `S = P_i ∪ {x, x′}`, con `{x, y}` el bloque `i + 1`: cae en ventana si `a_(x′) ≥ a_y` o si `a_x + a_(x′) ≤ a_q`.
  El testigo es `T_(i+1)` o `T_i`. El primer caso pide `i + 1 ≤ d − 1`.

La prueba es la regla de cubrimiento del Lema T de `PREV`. J1 es correcta con esas cotas sobre `i`.

*Corrección de la revisión.* En J1, `T_i` es la unión de los primeros `i` bloques inferiores. No es el prefijo de tamaño `i` de la sección 2.
Vale `1 ≤ i`. El testigo `T_i` del tercer caso pide también `i ≥ 1`. J1 no usa (CI).

## 3. Dominancia de rangos

Ordená los puntos por peso no creciente. Desempatá por número. El rango 0 es el más pesado.
El cono de rangos es el conjunto de vectores `ε` no crecientes en ese orden, con `0 ≤ ε_x ≤ D`.
`Top_r` es el conjunto de los `r` puntos de menor rango.

**Definición.** Sean `X` e `Y` del mismo tamaño. `X` *domina* a `Y` si `|X ∩ Top_r| ≥ |Y ∩ Top_r|` para todo `r`.

**Lema D.** `ε(X) ≥ ε(Y)` para todo `ε` del cono si y solo si `X` domina a `Y`.

*Corrección de la revisión.* El recíproco pide `D > 0`. Con `D = 0` el cono es `{0}` y toda comparación vale.
El Corolario R1 usa solo la ida. La ida vale también con `D = 0`.

*Prueba.* Sea `ε_(r)` el desvío del punto de rango `r − 1`. Poné `ε_(m+1) = 0`.
La suma de Abel da `ε(X) = Σ_r (ε_(r) − ε_(r+1)) |X ∩ Top_r|`. Los coeficientes son `≥ 0`.
Si `X` domina a `Y`, cada término de `ε(X) − ε(Y)` es `≥ 0`.
Recíproco: tomá `ε = D` en `Top_r` y `ε = 0` fuera. Ese vector está en el cono. Da `D |X ∩ Top_r| ≥ D |Y ∩ Top_r|`. ∎

**Pila por dominancia.** Fijá un orden de rangos y el orden de borrado de Pa por rangos.
Una pila de órdenes de bloques está *anidada por dominancia* si todo prefijo superior `S` de tamaño `l` cumple:

- (a) `l ∈ U` y `l + 1 ∈ U`;
- (b′) `l ∈ U` y `T_l` domina a `S`;
- (c′) `l + 1 ∈ U` y `S ∪ {q}` domina a `T_(l+1)`.

La condición depende solo del orden de rangos. `AQUI/dominio.py` la implementa.

**Corolario R1.** Suponé (CI). Sea el orden de rangos el de los pesos `a`. Sea una pila anidada por dominancia.
Entonces la pila real con esos órdenes está anidada.

*Prueba.* El orden de borrado de Pa por rangos es un orden de Pa para `a`. Los desempates eligen pesos máximos.
`ε` está en el cono. Por el Lema D, (b′) da (b) y (c′) da (c), porque `q` no está en `S`.
Por el Lema R, cada corte superior cae en una ventana. ∎

## 4. Teorema D

**Teorema D.** Sea `N` una geometría con rectas de 3 puntos como máximo. Suponé que `N` cumple una de estas:

- `N` tiene de 5 a 8 puntos y rango 3;
- `N` es AG(2,3).

Sea `a` un vector de pesos con (CI). Sean `h_1` y `h_2` los dos puntos más pesados, con el desempate por número.
Primer centro: el tercer punto de la recta `h_1 h_2`. Si no existe, `h_1` o `h_2`, uno de los dos.
Después vale R1. Entonces `N` admite una pila real anidada con ese orden de borrado.
Su ideal tiene función de Hilbert `h(M)`, por el Teorema 1 del `RESULTADO.md` de la carpeta base.

*Prueba.* Por el Corolario R1 alcanza con una pila anidada por dominancia para cada orden de rangos.
El número de órdenes de rangos es finito. Los programas recorren todos:

| Familia | Geometrías | Órdenes de rangos | Con pila por dominancia | Programa y registro |
|---|---:|---:|---:|---|
| Catálogo de 5 a 7 puntos | 23 | 75.240 | todos, en las tres variantes | `exh_cat.py`, `registros/exh_cat_5_7.log` |
| Catálogo de 8 puntos | 32 | 1.290.240 | todos con tercer punto (639.360); sin tercer punto, A o B en los 650.880 | `exh_cat.py`, `registros/exh_cat_8_8_*.json` |
| AG(2,3) | 1 | 362.880 | 362.880 | `exh_dom.py`, `registros/exh_ag23_*.json` |

El catálogo de 5 a 7 puntos contiene a Fano. `exh_dom.py fano` recorrió aparte sus 5.040 órdenes.
Cada orden de rangos sin tercer punto prueba las variantes A (`h_1`) y B (`h_2`).
En ningún orden de rangos fallan las dos. Con tercer punto no hubo ninguna falla. ∎

Controles del programa:

- Coherencia: 20.206 pares anidados por dominancia en AG(2,3) se probaron con pesos numéricos del cono. Todos anidaron.
- `verif_h.py` arma la pila, comprueba el anidamiento numérico y verifica el ideal contra `h`. Resultado: 300 de 300 anidadas y 300 ideales correctos (`registros/verif_h_2.json`).
  Los pesos cumplen (CI) con `D` de 1 a 3. Cada verificación comprueba cierre, pureza y conteo por grado.

**Corolario D1.** En esas geometrías, cada cono de rangos casi igual tiene un tipo de pila común.
Un tipo es una lista de órdenes de bloques, uno por piso.

*Prueba.* La pila por dominancia depende solo de los rangos. Vale para todo `ε` del cono por el Corolario R1. ∎

Contraste: `PREV/RESULTADO.md`, sección 7, punto 1, mostró que no hay tipo común en el cono de pesos generales.
El régimen casi igual sí lo tiene. `tipo_comun.py` lo confirmó antes por muestreo, sin usar dominancia:
300 órdenes de rangos en Fano y 60 en AG(2,3), todos con tipo común.

## 5. Contraejemplos a Pa

**Contraejemplo T3a.** Puntos 0 a 8. Los puntos 2 a 8 forman un plano de Fano.
Rectas de 3 puntos: `{0,1,8}`, `{2,3,8}`, `{2,4,7}`, `{2,5,6}`, `{3,4,6}`, `{3,5,7}`, `{4,5,8}`, `{6,7,8}`.
Pesos `(114, 129, 123, 118, 124, 116, 113, 121, 126)`. Masa 1.084. Vale `w_0 = 113 > 7 · 16`. Cumple (CI).
Los pesos son distintos. `h_1 = 1` y `h_2 = 8`. El tercer punto de la recta `{1, 8}` es 0.
Pa empieza en 0. Su orden de borrado es 0, 1, 8, 4, 2, 7, 3.
Con ese orden no hay pila real anidada. Tres programas lo deciden:
`pila_num` de `vivos.py`, `PorBloques` de `PREV/bloques.py` y `buscar_r1` de `PREV/nucleo.py`.
Los primeros centros 1 a 8 sí dan pila R1. T3 no cae.
Programa: `contraejemplo_T3a.py`. Registro: `registros/contraejemplo_T3a.log`.
No verifiqué el ideal contra `h`: tiene unos `2 · 10^8` monomios. Un contraejemplo no necesita ideal.

*Corrección de la revisión.* La falla vive en los pisos 3 a 7, sobre el plano de Fano. El piso 3 no tiene órdenes vivos.
Fano con los pesos de 2 a 8 y primer centro 8, el de peso máximo, tampoco tiene pila R1.
La revisión verificó contra `h` las pilas con primer centro 1 y 2. Usó pesos `(2, 9, 6, 4, 7, 3, 1, 5, 8)`.
Esos pesos tienen el mismo orden de rangos y la misma pila anidada. `|Γ| = 8.590 = Σ h_i`.

El origen fue el modelo de dominancia. `exp_cat_azar.py` halló el orden de rangos en el catálogo de 9 puntos.
`caso9.py` lo confirmó con pesos del cono: 4 de 6 muestras sin pila (`registros/caso9_2.json`).
Lectura: la falla depende de las masas, no solo de los rangos.

**Contraejemplo A.** Puntos 0 a 7. Rectas de 3 puntos: `{1,4,7}`, `{1,5,6}`, `{2,4,6}`, `{2,5,7}`, `{3,4,5}`, `{3,6,7}`.
El punto 0 no está en ninguna recta de 3 puntos.
Pesos `(50, 46, 45, 44, 49, 48, 47, 43)`. Vale `w_0 = 43 > 6 · 7`. Cumple (CI).
`h_1 = 0` y `h_2 = 4`. La recta `{0, 4}` tiene 2 puntos.
Con primer centro 0 no hay pila real anidada. El orden de borrado es 0, 4, 5, 6, 1, 2.
Tres programas lo deciden: `buscar_r1`, `PorBloques` y `vivos.py`.
Los primeros centros 1 a 7 sí dan pila R1. La variante B (centro 4) da una pila. Su ideal pasó el control contra `h`.
Programa: `contraejemplo_A.py`. Registro: `registros/contraejemplo_A.log`.

**Falla de A y de B a la vez.** Geometría: el plano de Fano en 2 a 8 y dos puntos libres 0 y 1.
Pesos `(7153, 7000, 6876, 6672, 6790, 6404, 6515, 6259, 6260)`. Cumple (CI).
`h_1 = 0` y `h_2 = 1`. La recta `{0, 1}` tiene 2 puntos.
`pila_num` no halló pila con primer centro 0 ni con primer centro 1 (`registros/caso9_0.log`, `registros/caso9_1.log`).
Tres muestras del cono fallaron con A y con B.
Estado: evidencia con un programa. `PorBloques` y `buscar_r1` agotaron su límite de nodos (`contraejemplo_AB.py`).

*Corrección de la revisión.* Dos programas de la revisión deciden el caso: no hay pila con primer centro 0 ni 1.
El piso 3 no tiene órdenes vivos. Los pisos 3 a 7 no dependen de los pisos 1 y 2.
Ver `revision/continuacion/rectas-de-tres-2/INFORME.md`. Estado: probado por cómputo.

*Corrección de la revisión.* La sección no da pesos para la falla de B en 10 puntos. La revisión halló un testigo.
Geometría y orden de rangos de `registros/cat_azar_10_1.json`. Pesos `(90, 88, 81, 85, 84, 89, 87, 83, 91, 86)`. Cumple (CI).
Con primer centro 0 (variante B) no hay pila. Dos programas lo deciden. La variante A (centro 8) da pila.

Consecuencias:

- La regla Pa de `PREV` es falsa en sus tres variantes. Su evidencia usaba sobre todo pesos generales.
- R1 con primer centro de peso máximo falla con pesos casi iguales.
- En el catálogo de 8 puntos, A falla en 648 órdenes de rangos y B en otros 648. Ningún orden falla con las dos.
- Los contraejemplos tienen puntos en una sola recta grande, o en ninguna.
- T3, con primer centro libre, sobrevive en todos ellos.

## 6. Estructura de los órdenes vivos

Un orden del piso `s` está *vivo* si admite pisos `s + 1, …, k` anidados. `vivos.py` calcula los vivos de arriba hacia abajo.
Un orden *admite* si tiene un orden superior anidado.

Hechos medidos con pesos `10^6 + ε`, `ε` distintos en `[0, 1000)`, y Pa:

1. Muchos pisos tienen todos sus órdenes vivos. Ejemplo: en STS(13) los pisos con 5 bloques de dos puntos.
2. En los pisos 2 o más, vivo equivale a admite. 0 excepciones en las cinco familias (`registros/cierre_1.json`).
   En el piso 1 no: hay órdenes que admiten y no están vivos.
3. `G` en una punta no alcanza (`AQUI/INTENTOS.md`, sección 1).
4. Ninguna de ocho reglas fijas elige un superior que admita (`AQUI/INTENTOS.md`, sección 2).

El hecho 2 sugiere una inducción con hipótesis "el piso admite". Esa hipótesis falla en el modelo de dominancia.
Falla también con pesos generales y con otros primeros centros. Ver `AQUI/INTENTOS.md`, sección 3.

Tarea 2 de la consigna. El Lema R caracteriza cuándo un orden superior dado sirve.
La existencia de un orden superior es un problema de ordenar bloques con cotas de dominancia por tamaño.
No encontré una condición cerrada más simple.

Tarea 3. La clase "admite" está cerrada en la evidencia numérica, en pisos 2 o más. No está cerrada en el modelo de dominancia.
Las clases por posición de `G` no están cerradas.

Tarea 4. Pa estorba: fija un primer centro que puede fallar (sección 5). R1 con primer centro libre no falló.
El orden de borrado libre no hizo falta en los casos medidos.

## 7. Conjetura D: falsa desde 9 puntos

**Conjetura D.** Sea una geometría con rectas de 3 puntos como máximo y un orden de rangos.
Si la recta `h_1 h_2` tiene tercer punto, Pa admite una pila anidada por dominancia. Si no, la admite A o B.

Por el Corolario R1, la Conjetura D implicaría T3a en el régimen (CI). Es falsa:

| Familia | Órdenes de rangos | Fallas | Registro |
|---|---:|---:|---|
| STS(13) | 300 | 0 | `registros/dom_sts13_1.json` |
| Restricciones de STS(13) | 194 | 0 | `registros/dom_sub13_1.json` |
| Restricciones de STS(15) | 171 | 0 | `registros/dom_sub15_1.json` |
| Catálogo de 9 puntos | 20.000 | 2: una con tercer punto, una con A y B | `registros/cat_azar_9_1.json` |
| Catálogo de 10 puntos | 20.000 | 1: B | `registros/cat_azar_10_1.json` |

Los sistemas de Steiner no fallaron. Las fallas aparecen en geometrías con pocas rectas grandes.

## 8. Qué falta

- Reemplazar Pa por una regla de primer centro que funcione. R1 con primer centro libre no falló.
- Pregunta abierta: ¿T3 vale en el régimen (CI)? El Lema R la vuelve finita para cada geometría y cada orden de rangos.
  Para refutarla hace falta un orden de rangos sin pila por dominancia para todo primer centro, y una masa testigo.
- Una prueba de T3 necesita una hipótesis de inducción más fuerte que "el piso admite".
- El Lema R vale para pesos casi iguales. Fuera de ese régimen, (C) no es exacta.
- T3 con pesos generales y tres o más bloques pesados sigue abierta.

## 9. Reproducción

Desde `AQUI`:

```
python3 exh_dom.py fano                  # Teorema D en Fano
python3 exh_dom.py ag23 0 4              # Teorema D en AG(2,3), parte 0 de 4
python3 exh_cat.py 5 7 0 1               # Teorema D, catálogo de 5 a 7 puntos
python3 exh_cat.py 8 8 0 4               # Teorema D, catálogo de 8 puntos, parte 0 de 4
python3 verif_h.py 300 2                 # control contra h
python3 exp_dom.py sts13 300 1           # Conjetura D y cierre; familias sts13, sub13, sub15, azar
python3 exp_cat_azar.py 9 20000 1        # Conjetura D en el catálogo de 9 puntos
python3 tipo_comun.py fano 300 300 2     # tipo común por muestreo numérico
python3 contraejemplo_A.py               # contraejemplo a la variante A
python3 contraejemplo_T3a.py             # contraejemplo a T3a
python3 caso9.py 2 6 1                   # control numérico de una falla por dominancia
python3 exp_cierre.py 100 1              # cierre con pesos numéricos
python3 exp_clases.py                    # clases por posición de G
python3 exp_canonica.py                  # reglas fijas para el orden superior
```

`correr_dom.sh` lanza las corridas largas. La variable `COLA` puede traer el prefijo de la cola de la Mac.
Requisitos: Python 3.9 o posterior. Los programas importan `PREV` y `avances-2026-11-28/estrategia`.

---

# Tercera ronda: T3 casi igual por conos de rangos

Fecha: 29 de noviembre de 2026. Las secciones 10 en adelante son nuevas.
Notación de las secciones 1 a 4. "Pila D" abrevia "pila anidada por dominancia".

## 10. T3 casi igual como enunciado combinatorio

Fijá `N` con `m` puntos y rectas de 3 puntos como máximo.

**Datos.**

- Un *orden de rangos* `ρ` es una biyección de los puntos en `{0, …, m − 1}`. El rango 0 es el más pesado.
- El *cono* `C_ρ` es el conjunto de vectores `ε` con `ε_x ≥ ε_y` cuando `ρ(x) < ρ(y)`.
- Un *sistema de comparaciones* `σ` asigna un signo a cada par `(X, Y)` de conjuntos del mismo tamaño.
- `σ` es *realizable en `C_ρ`* si existe `ε` en `C_ρ` con `σ(X, Y) = signo(ε(X) − ε(Y))` para todo par.
- Para un primer centro `p_1`, el orden de borrado `π(p_1, ρ)` es `p_1` y después los rangos crecientes, hasta un resto colineal.

**Condición (C_σ).** Fijá `p_1` y un orden de bloques por piso. En cada transición, sea `q` el centro superior.
Cada prefijo superior `S` de tamaño `l` cumple una de estas:

- (a) `l ∈ U` y `l + 1 ∈ U`;
- (b) `l ∈ U` y `σ(T_l, S) ≥ 0`;
- (c) `l + 1 ∈ U` y `σ(S ∪ {q}, T_(l+1)) ≥ 0`.

**Enunciado T3-CI(N).** Para todo `ρ` y todo `σ` sin ceros, realizable en `C_ρ`, existen `p_1` y órdenes de bloques que cumplen (C_σ).
"Sin ceros" pide `ε(X) ≠ ε(Y)` para conjuntos distintos del mismo tamaño. Llamá *genérico* a ese `ε`.

**Proposición E.** Suponé rectas de 3 puntos como máximo. Son equivalentes:

- (i) T3 vale para `N` y todo `a` con (CI);
- (ii) T3 vale para `N` y todo `a` con (CI) y `a − w_0` genérico;
- (iii) T3-CI(N).

*Prueba.* (ii) ⇔ (iii). Los pesos genéricos racionales bastan: se escalan a enteros. Sea `a` con (CI) y `ε = a − w_0` genérico. Los pesos son distintos. Sea `ρ` su orden.
R1 con primer centro `p_1` da el orden `π(p_1, ρ)`. Por el Lema R, un orden de bloques anida si y solo si cumple (C_σ).
Recíproco: todo `σ` sin ceros realizable en `C_ρ` viene de un `ε` genérico del cono. Sumá una constante para tener `ε ≥ 0`.
Elegí `w_0 > (m − 2) max ε`. El vector `a = w_0 + ε` cumple (CI) y tiene ese sistema.

(ii) ⇒ (i). Las ventanas son desigualdades lineales homogéneas en `a`. Valen igual para pesos reales y para `t · a`.
Sea `a` con (CI), con empates. Tomá pesos reales `a_n → a` con (CI) y desvíos genéricos.
Hay finitos órdenes de rangos y finitos pares `(p_1, órdenes)`. Una subsucesión usa los mismos.
El orden de rangos común es una extensión lineal del orden de `a`. Entonces `π(p_1, ρ)` es un orden R1 para `a`.
Las condiciones (b) y (c) son desigualdades no estrictas. Pasan al límite. El Lema R da el anidamiento para `a`. ∎

**Lectura geométrica.** Cada par `(p_1, órdenes)` define un cono poliedral cerrado `K` dentro de `C_ρ`.
Sus desigualdades son `ε(X) ≥ ε(Y)` con `|X| = |Y|`. T3-CI(N) dice: para cada `ρ`, los conos `K` cubren `C_ρ`.
Es un problema finito: hay `m!` órdenes de rangos y finitos pares `(p_1, órdenes)`.

**Enunciado fuerte T3-D(N).** Para todo `ρ` existen `p_1` y una pila D. Es decir, un solo `K` es todo `C_ρ`.
Por el Lema D, T3-D(N) implica T3-CI(N). El recíproco puede fallar: varios `K` pueden cubrir `C_ρ` sin que uno solo lo haga.
T3-D(N) solo depende de `ρ` y de las rectas. Es un enunciado sobre permutaciones y conteos `|X ∩ Top_r|`.

**Cómo refutar T3 casi igual.** Hace falta `ρ` sin pila D para ningún `p_1`, y un `ε` del cono sin pila para ningún `p_1`.
El primer paso es barato. El segundo pide la búsqueda numérica completa, con todos los primeros centros.

## 11. T3-D en todas las geometrías de 9 puntos

**Teorema D9.** Sea `N` una geometría de rango 3 con rectas de 3 puntos como máximo y a lo sumo 9 puntos.
Para todo orden de rangos `ρ` existe un primer centro `p_1` con pila D.
En consecuencia, T3 vale para `N` en el régimen (CI). Vale también con empates de pesos.

*Prueba.* Por el Lema D y la Proposición E, T3-D(N) da T3 en (CI).
De 5 a 8 puntos lo da el Teorema D. Para 9 puntos, `exh9.py` recorre las 163 geometrías y sus `9!` órdenes:

| Dato | Cantidad |
|---|---:|
| Órdenes de rangos | 59.149.440 |
| Con pila D para el primer centro de Pa (tercer punto, o A o B) | 59.146.236 |
| Pa falla y otro primer centro sirve | 3.204 |
| Sin primer centro con pila D | 0 |
| Búsquedas cortadas por el tope de nodos | 0 |

Registros: `registros/exh9_9_*_10.json`, resumen en `registros/exh9_resumen.log`. ∎

El catálogo de 9 puntos es el de la carpeta base. El revisor lo reprodujo hasta 8 puntos con un generador propio.
Para 9 puntos no lo crucé con otro catálogo. El Teorema D9 depende de que el catálogo sea completo.

Control contra `h` (`verif_h9.py`): 40 geometrías de 9 puntos con pesos chicos con (CI) y `D` de 1 o 2. 40 pilas D anidadas e ideales correctos.

Qué primer centro rescata a Pa. `exh9.py` prueba, después de Pa, del más liviano al más pesado.
En los 3.204 casos, el más liviano sirvió en 2.952. El segundo más liviano sirvió en los 252 restantes.

## 12. Muestras de 10 a 15 puntos: búsqueda de contraejemplos

`colinas_dom.py` hace ascenso de colinas sobre `ρ`. Minimiza la *holgura*: el número de primeros centros con pila D.
Cada paso intercambia dos rangos. Si la holgura llega a 0, prueba pesos numéricos del cono con todos los primeros centros.

| Familia | Puntos | Arranques | Evaluaciones | Holgura mínima alcanzada | Holgura 0 |
|---|---:|---:|---:|---|---:|
| Catálogo de 10 puntos | 10 | 300 | 45.300 | 9 (2 veces); 10 en el resto | 0 |
| STS(13) | 13 | 40 | 4.040 | 11 | 0 |
| Restricciones de STS(13) | 6 a 12 | 200 | 30.200 | 6 | 0 |
| Restricciones de STS(15) | 6 a 14 | 100 | 10.100 | 6 | 0 |
| Espacios al azar | 10 a 13 | 26 | 3.926 | 8 | 0 |
| Fano con 2 a 6 puntos agregados | 9 a 13 | 36 | 7.236 | 9 | 0 |

No apareció ningún orden de rangos sin pila D. Tampoco ningún candidato numérico.
La holgura queda alta: casi todos los primeros centros sirven. El ascenso no la baja de 9 en 10 puntos.
Lectura: con primer centro libre, T3-D es mucho más robusta que Pa. La falla de Pa es una falla de un solo centro.

Las dos últimas corridas quedaron parciales: las detuve para liberar la cola.
La holgura se mide en primeros centros; un espacio de `m` puntos tiene `m` candidatos.
Estado de T3 casi igual de 10 a 15 puntos: evidencia.

## 13. Reglas leídas en los certificados

**Rango fijo.** Ningún rango fijo de primer centro sirve siempre, ni en el modelo D.
En el catálogo de 7 puntos, cada rango falla en 576 de 70.560 órdenes (`regla_rango.py cat 7`, `registros/regla_cat_7_0_1.json`).
En Fano, cada rango falla en 504 de 5.040 órdenes: 3 de las 30 estructuras de rangos (`registros/fano_rangos.log`).
Ejemplo: con `p_1` de rango 0, Fano falla en 3 de sus 30 estructuras de rangos. Las tres tienen la recta de rangos `{1, 2, 3}`.

**Papel geométrico.** El tercer punto de la recta `h_1 h_2` sirve en todo el catálogo hasta 8 puntos (Teorema D).
En 9 puntos falla en 3.204 de 59.149.440 órdenes. Ahí sirve el punto más liviano (2.952 casos) o el segundo más liviano (252).

**Regla observada R9.** Primer centro de Pa; si no tiene pila D, el más liviano; si tampoco, el segundo más liviano.
R9 da pila D en todas las geometrías de hasta 9 puntos. Es una lectura del cómputo, no una regla canónica: pide decidir si Pa tiene pila.
No encontré una regla que dependa solo de `ρ` y de las rectas, sin búsqueda.

**Sistemas de Steiner triples.** Ahí la recta `h_1 h_2` siempre tiene tercer punto.
Pa dio pila D en todos los órdenes de Fano y AG(2,3), y en STS(13) en 300 órdenes al azar (`registros/dom_sts13_1.json`). La corrida ampliada (`exp_sts_pa.py`) no entró en la cola.
Conjetura S: en un sistema de Steiner triple, Pa tiene pila D para todo orden de rangos. Evidencia; sin prueba.
Con pesos generales Pa no alcanza: en Fano tiene certificado de una hoja en 3.360 de 5.040 órdenes (`registros/unif_geo_fano_0_1.json`).

## 14. Del régimen casi igual al general

### 14.1. Certificados uniformes

Fijá `ρ`. El *cono general* `G_ρ` es el conjunto de pesos reales `a ≥ 0` con `a_x ≥ a_y` cuando `ρ(x) < ρ(y)`.
Todo vector de pesos positivos está en `G_ρ` para algún `ρ`: el orden por peso con desempate por número.

**Lema U1.** Sea `f(a) = Σ c_x a_x`. Vale `f ≥ 0` en todo `G_ρ` si y solo si `Σ_(ρ(x) < r) c_x ≥ 0` para `r = 1, …, m`.

*Prueba.* `G_ρ` es el cono generado por los vectores `1_(Top_r)`, `r = 1, …, m`.
En efecto, `a = Σ_r (a_(r) − a_(r+1)) 1_(Top_r)`, con `a_(r)` el peso de rango `r − 1` y `a_(m+1) = 0`. Los coeficientes son `≥ 0`.
Una forma lineal es `≥ 0` en un cono si y solo si lo es en sus generadores. `f(1_(Top_r))` es la suma parcial. ∎

**Definición.** Fijá `p_1` y órdenes de bloques. La pila es *uniforme* para `ρ` si en cada transición todo prefijo superior `S` tiene un *testigo*:
un prefijo inferior `T` con `a(T) − a(S) ≥ 0` y `a(S) + a_q − a(T) ≥ 0` en todo `G_ρ`. `q` es el centro superior.
Por el Lema U1, la condición es finita: sumas parciales de vectores con coeficientes en `{−1, 0, 1, 2}`.

**Lema U2.** Sea una pila uniforme para `ρ` con primer centro `p_1`. Sea `a` un vector de pesos positivos en `G_ρ`.
Entonces el orden de borrado `π(p_1, ρ)` es un orden R1 para `a`, y la pila real con esos órdenes está anidada.

*Prueba.* `π(p_1, ρ)` borra después de `p_1` un punto de rango mínimo. Ese punto tiene peso máximo en `a`. Es R1.
Para cada corte superior `S`, el testigo `T` da `a(S) ≤ a(T) ≤ a(S) + a_q`. Esa es la ventana. ∎

El Lema U2 no usa (CI) ni la longitud de las rectas. Vale para pesos generales, con empates.

**Lema U3 (cortes del cono).** Sea `K` el cono generado por `g_1, …, g_n`. Sea `h` una forma lineal.
Entonces `K ∩ {h ≥ 0}` es el cono generado por los `g_i` con `h(g_i) ≥ 0` y por los rayos `h(g_i) g_j − h(g_j) g_i` con `h(g_i) > 0 > h(g_j)`.

*Prueba.* Cada rayo nuevo está en `K` y cumple `h = 0`. Entonces el cono generado está en `K ∩ {h ≥ 0}`.
Recíproco: sea `x = Σ λ_i g_i` con `λ ≥ 0` y `h(x) ≥ 0`. Sean `P` y `M` los índices con `h > 0` y `h < 0`.
Si `M` es vacío, listo. Si no, `Σ_P λ_i h(g_i) ≥ Σ_M λ_j |h(g_j)| > 0`.
Escribí `μ_ij = λ_i λ_j / Σ_P λ_k h(g_k)` para `i ∈ P`, `j ∈ M`. Vale `Σ_(i,j) μ_ij (h(g_i) g_j − h(g_j) g_i) = Σ_M λ_j g_j + Σ_P c_i g_i`.
Ahí `c_i = λ_i Σ_M λ_j |h(g_j)| / Σ_P λ_k h(g_k) ≤ λ_i`. Entonces `x` es esa suma más `Σ_P (λ_i − c_i) g_i` y la parte con `h = 0`. Todos los coeficientes son `≥ 0`. ∎

**Certificado por árbol.** Un árbol corta `G_ρ` con formas `h` en subconos, por el Lema U3.
Cada hoja lleva un primer centro y una pila con testigos válidos en todo el subcono de la hoja.
Los testigos se controlan en los generadores de la hoja. Todo peso de `G_ρ` cae en alguna hoja.
El Lema U2 vale igual en cada hoja: el orden de borrado sigue siendo `π(p_1, ρ)`.

**Teorema U.** Sea `N` una geometría de rango 3 con rectas de 3 puntos como máximo. Suponé que `N` cumple una de estas:

- `N` tiene de 5 a 8 puntos (incluye el plano de Fano);
- `N` es AG(2,3);

Entonces, para todo orden de rangos `ρ`, `G_ρ` tiene un certificado por árbol. De 5 a 8 puntos alcanza una sola hoja.
En consecuencia, **T3 vale para `N` con todo vector de pesos positivos**, con empates. El ideal tiene función de Hilbert `h(M)`.

*Prueba.* Todo vector de pesos está en algún `G_ρ`. Por el Lema U2 y el Lema U3 alcanza con un certificado por orden de rangos.

| Familia | Geometrías | Órdenes de rangos | Una hoja | Árbol con cortes | Sin certificado | Registro |
|---|---:|---:|---:|---:|---:|---|
| Catálogo de 5 puntos | 3 | 360 | 360 | 0 | 0 | `registros/unif_cat_5_0_1.json` |
| Catálogo de 6 puntos | 6 | 4.320 | 4.320 | 0 | 0 | `registros/unif_cat_6_0_1.json` |
| Catálogo de 7 puntos | 14 | 70.560 | 70.560 | 0 | 0 | `registros/unif_cat_7_0_1.json` |
| Fano (aparte) | 1 | 5.040 | 5.040 | 0 | 0 | `registros/unif_geo_fano_0_1.json` |
| AG(2,3), por órbitas | 1 | 840 órbitas (362.880 órdenes) | 823 | 17, con 2 o 3 hojas | 0 | `registros/cono_ag23_orbitas.json` |
| Catálogo de 8 puntos, por órbitas | 32 | 231.577 órbitas (1.290.240 órdenes) | 231.577 | 0 | 0 | `registros/cono_orbitas_cat_8.json` |
| Catálogo de 7 puntos, por órbitas (control) | 14 | 5.596 órbitas (70.560 órdenes) | 5.596 | 0 | 0 | `registros/cono_orbitas_cat_7.json` |

Fano a mano: PGL(3,2), de orden 168, actúa de forma simplemente transitiva sobre las ternas ordenadas no colineales. Hay 30 órbitas.
`certificados_fano.py` exporta los 30 certificados con cada testigo (`registros/fano_certificados.json`). Se revisan a mano con el Lema U1.

Órbitas de AG(2,3): el grupo AGL(2,3), de orden 432, actúa de forma simplemente transitiva sobre las ternas ordenadas no colineales.
Cada orden de rangos tiene un único transformado con rango 0 en `A`, rango 1 en `B` y `C` como el punto de menor rango fuera de `AB`.
Un automorfismo lleva certificados a certificados. Programa: `unif_ag23_orbitas.py`. Los 17 árboles están en el registro.

Órbitas del catálogo: `exh_cono.py orbitas_cat m` calcula el grupo de automorfismos de cada geometría por fuerza bruta.
Un automorfismo que fija un orden de rangos fija cada punto. Entonces cada órbita tiene `|Aut|` órdenes.
El programa marca la órbita entera de cada representante y comprueba `órbitas · |Aut|` = órdenes marcados.
La suma de órdenes cubiertos da `8! · 32 = 1.290.240`. Los grupos van de orden 2 a `8!`.
El teorema depende de que el catálogo sea completo. El revisor lo reprodujo hasta 8 puntos con un generador propio. ∎

**Teorema U9a (grupos grandes).** Sea `N` una de las 26 geometrías de 9 puntos con rectas de 3 puntos como máximo y `|Aut(N)| ≥ 24`.
Entonces T3 vale para `N` con todo vector de pesos positivos.
La lista incluye las dos geometrías de los contraejemplos a Pa de la sección 5:
la de T3a (`|Aut| = 48`) y la de la falla de A y B (Fano con dos puntos libres, `|Aut| = 336`).
Con pesos generales, esas geometrías cumplen T3 aunque Pa falle.

*Prueba.* `exh_cono.py orbitas_cat 9 24` recorre un representante por órbita en esas 26 geometrías.

| Dato | Cantidad |
|---|---:|
| Órbitas | 161.780 |
| Órdenes cubiertos | 9.434.880 = 26 · 9! |
| Con hoja única | 161.715 |
| Con árbol, de hasta 7 hojas | 65, en tres geometrías densas |
| Sin certificado | 0 |
| Fallas del control numérico de los árboles | 0 |

Registros: `registros/cono_orbitas_cat_9_aut24_parte1.json`, `registros/cono_orbitas_cat_9_aut24.json`, resumen en `registros/cono_orbitas_cat_9_aut24_resumen.json` (`resumen_aut9.py`).
La identificación de las dos geometrías usa la forma canónica del revisor. ∎

Las búsquedas tienen un tope de nodos. Un tope cortado cuenta como falla de ese primer centro. Eso no afecta los resultados positivos.

**Teorema U9 completo.** Sea `N` una geometría de rango 3 con 9 puntos y rectas de 3 puntos como máximo.
Entonces T3 vale para `N` con todo vector de pesos positivos.

*Prueba.* El recorrido por órbitas siguió con todas las geometrías de 9 puntos. Resumen (`resumen_u9.py`, `registros/u9_resumen.json`):

| Dato | Cantidad |
|---|---:|
| Geometrías | 163 de 163 |
| Órbitas | 21.286.940 (coincide con `orbitas9.py`) |
| Órdenes de rangos cubiertos | 59.149.440 = 163 · 9! |
| Con hoja única | 21.286.853 |
| Con árbol, de hasta 7 hojas | 87 |
| Sin certificado | 0 |
| Fallas del control numérico de los árboles | 0 |

Registros: `registros/cono_orbitas_cat_9_*.json`. La corrida se cortó una vez y se reanudó por geometrías (`INTENTOS.md`, sección 11). ∎

**Corolario U.** T3 vale con todo vector de pesos en toda geometría de rango 3 con rectas de 3 puntos como máximo y a lo sumo 9 puntos.
Depende de que el catálogo de la carpeta base sea completo. El revisor lo reprodujo hasta 8 puntos; para 9 puntos no está cruzado.

Controles:

- `verif_unif.py`, semilla 1: 300 pesos generales chicos, con empates. 299 pilas uniformes; el anidamiento y el ideal contra `h` dieron bien.
  El caso restante era de AG(2,3) sin hoja única: `(3,5,4,1,2,2,3,2,2)`. Ese peso tiene pila R1 con los nueve primeros centros.
- `verif_unif.py`, semilla 2, con árboles: 400 de 400 bien, uno con cortes.
- `verif_arboles.py`: los 17 árboles de AG(2,3), 12 pesos cada uno. 204 de 204 anidadas e ideales correctos.
- `exh_cono.py` controla cada árbol con 40 pesos al azar del cono: 0 fallas.
- Segundo programa (`segundo_unif.py`): geometría, pisos, máscaras y búsqueda de arriba hacia abajo propias. No importa `uniforme.py`, `cono.py` ni `dominio.py`.
  Coincide en 6 y 7 puntos (271 y 5.596 órbitas, todas con hoja única) y en AG(2,3) (823 de 840 órbitas con hoja única; `segundo_ag23.py`).
  La corrida de 8 puntos no corrió: la cola de la Mac no arrancó trabajos (`INTENTOS.md`, sección 11).
  Los 17 árboles de AG(2,3) tienen un solo programa, más el control numérico y el control contra `h`.

### 14.2. Tipo común en el cono general, con primer centro libre

Pregunta 4 de la consigna. El obstáculo 1 de `PREV` fija el orden de borrado y no halla tipo común en el cono.
Con primer centro libre la respuesta cambia.

- El Teorema U da más que un tipo común: para cada orden de rangos de 5 a 8 puntos hay un `(p_1, órdenes)` válido en todo `G_ρ`.
  En AG(2,3) hace falta, en 17 órbitas de 840, partir `G_ρ` en 2 o 3 subconos.
- En AG(2,3), 17 órbitas no tienen certificado de una hoja. No sé si tienen tipo común.
  Un tipo común permite cambiar de corte testigo dentro del cono. Un certificado de una hoja no lo permite.
- Muestreo (`tipo_general.py`): pesos generales de seis familias, 60 a 120 muestras por orden de rangos.

| Geometría | Órdenes de rangos | Con tipo común para algún `p_1` | Con tipo común para el `p_1` de Pa | Registro |
|---|---:|---:|---:|---|
| Fano | 300 | 300 | 217 | `registros/tipo_general_fano_2.json` |
| AG(2,3) | 60 | 60 | 32 | `registros/tipo_general_ag23_2.json` |
| Restricción de AG(2,3), 6 puntos | 100 | 100 | 63 de 63 con tercer punto | `registros/tipo_general_subag_2.json` |

Lectura: el obstáculo 1 es un obstáculo del primer centro fijo. Con primer centro libre, el muestreo siempre halló tipo común.
De 5 a 8 puntos esto queda probado por el Teorema U, que da un tipo común exacto por orden de rangos.

**Proposición P (puente).** Toda pila uniforme para `ρ` es una pila D para `ρ`.

*Prueba.* Los pesos casi iguales `a = w_0 + ε`, con `ε ∈ C_ρ` y `ε ≥ 0`, están en `G_ρ`. Sea `S` un corte superior de tamaño `l` y `T` su testigo uniforme.
Con (CI), el Lema R dice que `|T|` vale `l` o `l + 1`. Si `|T| = l`, la ventana da `ε(T) ≥ ε(S)` para todo `ε` del cono.
Por el Lema D, `T` domina a `S`: vale (b′). Si `|T| = l + 1`, la ventana da `ε(S) + ε_q ≥ ε(T)` en todo el cono. Por el Lema D vale (c′). ∎

Consecuencia para la pregunta 4. De 5 a 8 puntos, para cada `ρ` hay una pila D que anida con **todos** los pesos de `G_ρ` (Teorema U).
En AG(2,3) eso vale en 823 de 840 órbitas. En las otras 17 hace falta cambiar de pila según el subcono.

Muestreo directo (`tipo_puente.py`, Fano, 300 órdenes de rangos, 120 pesos generales cada uno):

| Dato | Cantidad |
|---|---:|
| Pares (orden de rangos, `p_1`) | 2.100 |
| La primera pila D hallada anida con las 120 muestras | 926 |
| Hay una pila D que anida con las 120 muestras | 1.488 |
| Hay un tipo común con las 120 muestras | 1.488 |
| Órdenes de rangos con algún `p_1` que sirve | 300 de 300 |

Lectura: cada vez que hubo tipo común general, hubo uno que además es pila D. La primera pila D hallada no basta: hay que elegirla.
Registro: `registros/tipo_puente_fano_4.json`.

### 14.3. Certificados generales en muestras de 9 a 15 puntos

`exh_cono.py azar` toma geometría y orden de rangos al azar. Busca una hoja única; si no hay, un árbol de subconos.
Cada árbol se controla con 40 pesos al azar del cono.

| Familia | Órdenes de rangos | Una hoja | Árbol con cortes | Sin certificado | Registro |
|---|---:|---:|---:|---:|---|
| Catálogo de 9 puntos | 3.000 + 20.000 | 22.995 | 5, con 2 o 3 hojas | 0 | `registros/cono_azar_9_1.json`, `registros/cono_azar_9_2.json` |
| Catálogo de 10 puntos | 3.000 + 20.000 | 23.000 | 0 | 0 | `registros/cono_azar_10_1.json`, `registros/cono_azar_10_2.json` |
| STS(13) | 100 + 400 | 499 | 1, con 2 hojas | 0 | `registros/cono_azar_sts13_1.json`, `registros/cono_azar_sts13_2.json` |
| STS(15) | 40 | 40 | 0 | 0 | `registros/cono_azar_sts15_1.json` |

Las muestras de 9 puntos quedan como control: el Teorema U9 completo cubre ese caso.
Estado de T3 general desde 10 puntos: evidencia, sin contraejemplo.

### 14.4. Ascenso de colinas contra T3 general

`colinas_unif.py` minimiza el número de primeros centros con certificado de una hoja.
Si llega a 0, busca un árbol. Si no hay árbol, prueba 10 pesos generales del cono con todos los primeros centros.

| Familia | Arranques | Evaluaciones | Mínimo alcanzado (centros con certificado de `m`) | Sin árbol | Candidatos | Registro |
|---|---:|---:|---|---:|---:|---|
| Catálogo de 10 puntos | 15 | 465 | 8 de 10 (una vez); 10 de 10 en el resto | 0 | 0 | `registros/colinas_unif_cat10_1.json` |
| Fano con 2 a 6 puntos agregados | 6 | 186 | 2 de 9; 4 de 10; 5 de 11 (dos veces); 7 de 10; 10 de 11 | 0 | 0 | `registros/colinas_unif_fanoext_2.json` |

Con pesos generales, en 10 puntos casi todo primer centro tiene certificado de una hoja.
Las extensiones de Fano son el caso difícil: el mínimo bajó a 2 centros de 9. No llegó a 0.
La corrida quedó parcial: la detuve para dar lugar al recorrido completo de 9 puntos.
En esta corrida un tope de nodos cortado cuenta como falla. Eso puede bajar la holgura medida, nunca subirla.

## 15. Qué falta y qué cambió

- T3 casi igual queda probada hasta 9 puntos. El paso a 10 puntos pide `10!` órdenes por geometría y 1.681 geometrías. No es viable con estos programas.
- T3 con pesos generales queda probada en todas las geometrías de hasta 9 puntos (Corolario U). Desde 10 puntos hay muestras (secciones 14.3 y 14.4).
- La ruta "certificados por subconos" es mecánica y exacta. Sirve para cualquier geometría chica, también con rectas largas.
  Su límite es el número de órdenes de rangos, `m!`.
- No hay una regla de primer centro por rango. Pa sirve casi siempre; cuando falla, sirvió el punto más liviano o el segundo.
- Pregunta abierta: ¿una pila D bien elegida vale en todo el cono general? Sí de 5 a 8 puntos. En 9 puntos hay 87 órbitas que necesitan partir el cono.
- La ruta de inducción general es de otro agente (`avances-2026-11-29/t3/`). Esta carpeta no la toca.
