# Rectas de tres puntos, segunda parte: el régimen casi igual

Fecha: 28 de noviembre de 2026.
Las rutas son relativas a la carpeta base. `AQUI` abrevia `avances-2026-11-28/rectas-de-tres-2`.
`PREV` abrevia `avances-2026-11-28/rectas-de-tres`. Notación de `PREV/RESULTADO.md`, sección 1.

## 0. Resumen

| Enunciado | Estado |
|---|---|
| **Conjetura T3a** (Pa con tercer punto) | **Falso.** Contraejemplo de 9 puntos con pesos casi iguales. Tres programas. |
| Variante A de Pa (recta `h_1 h_2` sin tercer punto, primer centro `h_1`) | Falso. Contraejemplo de 8 puntos con pesos casi iguales. Tres programas. |
| Variante B de Pa (primer centro `h_2`) | Falso. Falla numérica en 10 puntos. |
| Pa con elección libre entre A y B | Falso en el modelo de dominancia en 9 puntos. Falla numérica con un programa. |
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

## 3. Dominancia de rangos

Ordená los puntos por peso no creciente. Desempatá por número. El rango 0 es el más pesado.
El cono de rangos es el conjunto de vectores `ε` no crecientes en ese orden, con `0 ≤ ε_x ≤ D`.
`Top_r` es el conjunto de los `r` puntos de menor rango.

**Definición.** Sean `X` e `Y` del mismo tamaño. `X` *domina* a `Y` si `|X ∩ Top_r| ≥ |Y ∩ Top_r|` para todo `r`.

**Lema D.** `ε(X) ≥ ε(Y)` para todo `ε` del cono si y solo si `X` domina a `Y`.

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
