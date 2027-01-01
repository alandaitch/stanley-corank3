# Conjetura de Stanley en corrango 3

Fechas: 26 y 27 de noviembre de 2026.

> Actualización del 28 de noviembre. La continuación demuestra D y refuta las conjeturas auxiliares B y C.
> El caso general con pesos sigue abierto.
> [Demostración de D](continuacion-2026-11-27/informe.md) · [Contraejemplo a B](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)

## 1. Resumen

La conjetura de Stanley (1977) dice: el h-vector de toda matroide es una O-sucesión pura.
La conjetura sigue abierta. De Loera, Kemper y Klee probaron el corrango 2. Su frase sobre el caso general:
"any counterexample to Stanley's conjecture must have at least ten elements, rank at least four, and corank at least three".

Este documento contiene dieciséis resultados.

1. **Teorema de la pila (Teoremas 1 y 1').** Una "pila anidada" produce una O-sucesión pura. La demostración es completa y no usa computadora.
2. **Teorema 2 (asistido por computadora).** Toda matroide de rango 3 sin lazos con a lo sumo 9 clases paralelas admite una pila anidada. El tamaño de las clases es arbitrario.
3. **Corolarios.** La conjetura vale para toda matroide `M` de corrango 3 sin colazos tal que `M*` tiene a lo sumo 9 clases paralelas. También vale para toda matroide de corrango 3 sin colazos con a lo sumo 10 elementos.
4. **Conjeturas A, B y C.** Cada una implica la conjetura de Stanley en corrango 3. Todas pasaron las pruebas numéricas.
5. **Teorema 3.** Existe una pila anidada si los pesos crecen rápido: cada peso vale al menos la suma de los pesos posteriores al siguiente. Vale para toda matroide simple subyacente.
6. **Teorema 4.** Existe una pila anidada en todo espacio lineal sobre `Z_v` invariante por traslación, con pesos monótonos. El caso principal es el dual matroidal de `PG(2,q)`.
7. **Teorema 5.** Con pesos unitarios, existe una pila anidada si cada punto está en a lo sumo dos rectas de 4 puntos o más.
8. **Teorema 6.** Con pesos unitarios, existe una pila anidada si ninguna recta tiene 5 puntos o más. Extiende en un paso el caso de pavimentación.

9. **Teorema 7.** La conjetura vale si el dual es de pavimentación y sus hiperplanos tienen a lo sumo `c + 1` elementos, en dos casos: corrango `3 ≤ c ≤ 12` con cualquier rango, y corrango `c ≥ 13` con `n ≥ 2c³` elementos. La construcción es directa, sin pilas.

10. **Teorema 8 (pilas virtuales).** Con pesos unitarios, el h-vector depende solo de la cantidad de puntos y de los tamaños de las rectas. Una "pila virtual" es una lista de composiciones con dos reglas numéricas. Toda pila virtual produce una O-sucesión pura. No usa puntos ni centros.
11. **Teorema 9 y Algoritmo G.** Un arreglo de "cadenas" que solo se achican da una pila virtual. El Algoritmo G es una regla voraz explícita que arma las cadenas. Si termina bien, la conjetura vale.
12. **Teorema 10 (asistido por computadora).** El Algoritmo G termina bien en los 38.544.255 multiconjuntos de tamaños admisibles con hasta 29 puntos, en los 1.035 juegos de parámetros de diseños `2-(v, m, 1)` con `v ≤ 1000` y en los planos de orden hasta 64. Entonces la conjetura vale para toda matroide de corrango 3 con dual simple y a lo sumo 29 elementos. También vale para el dual de todo diseño `2-(v, m, 1)` con `v ≤ 1000` y de todo plano proyectivo o afín de orden a lo sumo 64.

13. **Algoritmo D y Teorema 11.** El Algoritmo D es una regla nueva que arma las cadenas del Teorema 9. Un criterio sobre los datos garantiza que termina bien. La demostración es completa y no usa computadora.
14. **Teorema 12 (régimen ralo).** El Algoritmo D termina bien si `6n ≥ 7K² − 41K + 79`. `K` es el tamaño de la recta mayor del dual. Entonces la conjetura vale para toda matroide de corrango 3 con dual simple en ese rango. Con el Teorema 10 y una corrida más, vale también si ninguna recta del dual tiene 9 puntos o más.
15. **Teorema 13 (muchas rectas largas).** El Algoritmo D termina bien en todo diseño `2-(v, m, 1)`. Entonces la conjetura vale para el dual de todo sistema de Steiner `S(2, m, v)`. Incluye todo plano proyectivo y todo plano afín, de cualquier orden. No usa computadora.
16. **Teorema 14 (a lo sumo una recta larga).** El Algoritmo D termina bien si toda recta del dual, salvo quizás una, tiene a lo sumo 6 puntos. No usa computadora.

17. **Continuación del 27 y 28 de noviembre (Teorema A y Teorema B).** Codex (OpenAI) demuestra el Teorema A: toda matroide de corrango 3 con dual simple tiene h-vector O-sucesión pura. Demuestra también que el Algoritmo D termina, y resuelve la Conjetura D. Los resultados con dual simple quedan contenidos en el Teorema A, por ejemplo K ≤ 8 y 6n ≥ 7K² − 41K + 79. Solo sistemas de IA revisaron la continuación. Ver la sección 15.
18. **Ronda del 29 de noviembre (caso ponderado).** Ningún agente probó el caso general. Quedan criterios revisados para un punto pesado, que cubren todo espacio de hasta 10 puntos. Quedan teoremas parciales para pesos uno y dos y para rectas de tres puntos. Hay una construcción nueva, las pilas tropicales, con la Conjetura T. Cayeron seis conjeturas o hipótesis propias. Con las dos del 28 de noviembre suman ocho: T3a, 10.4, P↑, 10.2, 10.9, FC, UC y B. Apareció un teorema nuevo con prueba corta: el teorema de arreglos tropicales. La Conjetura AR sigue abierta. Una búsqueda final realizó el plano de Fano con pesos (1,…,7) al partir un punto en dos rectas. Con pesos sin relaciones del tipo a_i = a_j + a_k no apareció ningún arreglo. Solo sistemas de IA revisaron la ronda. Ver la sección 15.6.

Los Teoremas 3, 4, 5 y 6 valen para una cantidad arbitraria de puntos. Están en la sección 9. El Teorema 7 está en la sección 10. Los Teoremas 8, 9 y 10 están en la sección 11. Los Teoremas 11 a 14 están en la sección 12.

La **Conjetura H** dice: las condiciones del Teorema 9 tienen solución entera en todo espacio lineal. Implica la conjetura de Stanley para toda matroide de corrango 3 con dual simple. No está demostrada.
El Algoritmo G no alcanza para probarla: falla en un espacio lineal de 45 puntos. En ese espacio la solución existe igual.
El Algoritmo D resuelve ese espacio. La **Conjetura D** dice: el Algoritmo D termina bien en todo espacio lineal. Implica la Conjetura H. Queda abierta en el régimen denso: una segunda recta larga y pocos puntos fuera de la recta mayor.

El documento **no** demuestra la conjetura de Stanley. Tampoco demuestra el corrango 3 completo.

## 2. Definiciones

- `N`: matroide de rango 3 sin lazos.
- `P`: conjunto de clases paralelas de `N`. Cada clase es un "punto".
- `a_p`: tamaño de la clase `p`. Es el "peso" del punto.
- `n`: suma de los pesos.
- `S`: simplificación de `N`. Es un espacio lineal sobre `P`.
- Recta: plano de rango 2 de `S`. Dos puntos distintos están en una sola recta.
- `M = N*`: dual de `N`. Tiene rango `r = n − 3` y corrango 3. `M` no tiene colazos.
- h-vector de `M`: `Σ h_i x^(r−i) = T_M(x,1) = T_N(1,x)`.
- Para una matroide `K` sobre `E`: `h_K(y) = y^(|E| − r(K)) · T_K(1, 1/y)`. Entonces `h_N(y) = Σ h_i y^i`.
- `[k]_y = 1 + y + … + y^(k−1)`.

Para un conjunto `Q` de puntos y un punto `j` de `Q`:

- Clase en `j`: conjunto de puntos de `Q − j` sobre una misma recta por `j`.
- Las clases en `j` parten `Q − j`.
- Peso de una clase: suma de los pesos de sus puntos.

### Escalera

Tomá pesos ordenados `(w_1, …, w_d)` con `d ≥ 2`. Sea `W` su suma. Sea `l_i = w_1 + … + w_i`.
La escalera es

```
E(w) = unión para i = 1..d−1 de  [0, W − l_i) × [0, l_i)   ⊂  ℕ².
```

Un corte es un índice `i` con `1 ≤ i ≤ d−1`. Su valor es `l_i`.
Un corte parte los puntos en dos conjuntos: `L` (clases 1 a `i`) y `U` (clases `i+1` a `d`).

### Pila

Una pila para `(S, a)` es una lista `(j_1, π_1), …, (j_k, π_k)` con estas reglas.

- `Q_1 = P` y `Q_(s+1) = Q_s − j_s`.
- `Q_s` tiene rango 3 para `s ≤ k`. `Q_(k+1)` es colineal.
- `π_s` es un orden de las clases de `Q_s` en `j_s`.
- `E_s` es la escalera de los pesos de esas clases en el orden `π_s`.

Sea `c_s = a_(j_1) + … + a_(j_s)` y `c_0 = 0`. La pila es **anidada** si `E_(s+1) ⊆ E_s` para todo `s < k`.

El multicomplejo de la pila es

```
Γ = unión para s = 1..k de  E_s × [c_(s−1), c_s)   ⊂  ℕ³.
```

Un "tipo de pila" es la secuencia de puntos más los órdenes, sin pesos.

## 3. Teorema de la pila

**Teorema 1.** Sea `Γ` el multicomplejo de una pila anidada de `(S, a)`. Entonces:

1. `Γ` es un ideal de orden de monomios en 3 variables.
2. Todo elemento maximal de `Γ` tiene grado `n − 3`.
3. `Γ` tiene exactamente `h_i` elementos de grado `i`.

Por lo tanto el h-vector de `M = N*` es una O-sucesión pura.

### Lema 1 (rango 2)

Sea `N''` una matroide de rango 2 sin lazos. Sean `w_1, …, w_d` los tamaños de sus clases, con `d ≥ 2`.

- `T_N''(1,x) = (x^W − Σ x^(w_i) + d − 1) / (x − 1)²`.
- Para todo orden de las clases, `Σ_{(u,v) ∈ E(w)} y^(u+v) = h_N''(y)`.
- `E(w)` es un ideal de orden. Sus elementos maximales tienen grado `W − 2`.

*Demostración.* `T(1,x)` suma `(x−1)^(|A|−2)` sobre los conjuntos generadores `A`.
La suma de `(x−1)^|A|` sobre todos los subconjuntos vale `x^W`.
Un subconjunto no genera si cabe en una clase. Esos subconjuntos suman `Σ (x^(w_i) − 1) + 1`.
La resta da la primera fórmula.

La escalera es unión disjunta de franjas. La franja `i` tiene `v` en `[l_(i−1), l_i)` y `u` en `[0, W − l_i)`.
Su función generatriz es `y^(l_(i−1)) (1 − y^(w_i)) (1 − y^(W − l_i)) / (1−y)²`.
La suma sobre `i = 1..d−1` es telescópica. El resultado es
`(1 − Σ_{i=1..d} y^(W − w_i) + (d−1) y^W) / (1−y)²`.
Ese valor coincide con `y^(W−2) T_N''(1, 1/y)`.

`E(w)` es unión de cajas con vértice en el origen. Entonces es un ideal de orden.
Los vértices máximos son `(W − l_i − 1, l_i − 1)`. Su grado es `W − 2`. ∎

### Lema 2 (borrado de un punto)

Sea `p` un punto de peso `a`. Suponé que `P − p` tiene rango 3. Entonces

```
h_N(y) = y^a · h_(N−p)(y) + [a]_y · h_(N/p)(y).
```

`N − p` borra toda la clase. `N/p` es la matroide de rango 2 de las clases en `p`.

*Demostración.* Sea `e` un elemento de la clase. `e` no es lazo.
`e` no es colazo: con `a ≥ 2` tiene un paralelo; con `a = 1` vale la hipótesis de rango 3.
Entonces `T_N = T_(N−e) + T_(N/e)`.
En `N/e` los otros `a − 1` elementos de la clase son lazos. Entonces `T_(N/e)(1,x) = x^(a−1) T_(N/p)(1,x)`.
Repetí el paso `a` veces.
El resultado es `T_N(1,x) = T_(N−p)(1,x) + (1 + x + … + x^(a−1)) T_(N/p)(1,x)`.
Multiplicá por `y^(n−3)` y evaluá en `x = 1/y`. Los exponentes son `n−a−3` para `N−p` y `n−a−2` para `N/p`. ∎

### Lema 3 (último punto)

Sea `p` un punto de peso `a`. Suponé que `P − p` es colineal. Entonces `h_N(y) = [a]_y · h_(N−p)(y)`.
En este caso las clases en `p` son puntos sueltos. Entonces `N/p` y `N − p` coinciden.

*Demostración.* `N` es suma directa de `N − p` y la clase `p`. El polinomio de Tutte es multiplicativo.
`T` de la clase en `(1,x)` vale `1 + x + … + x^(a−1)`. ∎

### Demostración del Teorema 1

**Ideal de orden.** Tomá `(u,v,z)` en `Γ` con `z` en el tramo `s`.
Bajar `u` o `v` deja el punto en `E_s`. Bajar `z` lo deja en el tramo `s` o en uno anterior.
El anidamiento da `E_s ⊆ E_t` para `t < s`. Entonces el punto sigue en `Γ`.

**Función generatriz.** Sea `N_s` la restricción de `N` a `Q_s`. Sea `Γ_s` la parte de `Γ` desde el tramo `s`, bajada `c_(s−1)`.
Para `s = k`: el Lema 3 y el Lema 1 dan `gf(Γ_k) = [a_(j_k)]_y · h_(N_k − j_k) = h_(N_k)`.
Para `s < k`: `gf(Γ_s) = [a_(j_s)]_y · gf(E_s) + y^(a_(j_s)) · gf(Γ_(s+1))`.
El Lema 1 y la inducción dan `[a_(j_s)]_y · h_(N_s / j_s) + y^(a_(j_s)) · h_(N_(s+1))`.
El Lema 2 dice que esa suma es `h_(N_s)`. Con `s = 1` sale el punto 3.

**Pureza.** Sea `(u,v,z)` maximal con `z` en el tramo `s`.
Si `z < c_s − 1`, el punto `(u,v,z+1)` está en `Γ`. Entonces `z = c_s − 1`.
`(u,v)` es maximal en `E_s`. El Lema 1 da `u + v = W_s − 2`, con `W_s = n − c_s`.
El grado total es `(n − c_s − 2) + (c_s − 1) = n − 3`. ∎

## 4. Criterio de anidamiento

**Lema 4.** Sean `E` y `E'` las escaleras de dos etapas seguidas. Sea `j'` el punto borrado en la segunda.
`E' ⊆ E` vale si y solo si todo corte `l'` de `E'` tiene un corte `l` de `E` con

```
l' ≤ l ≤ l' + a_(j').
```

*Demostración.* `E' ⊆ E` equivale a que cada vértice máximo de `E'` esté en `E`.
El vértice `(W' − l' − 1, l' − 1)` está en `E` si existe `l` con `l' ≤ l` y `W' − l' ≤ W − l`.
Además `W − W' = a_(j')`. ∎

Las condiciones son desigualdades lineales en los pesos.

## 5. Versión por dominancia

Ordená los puntos del más pesado al más liviano. Sea `[k]` el conjunto de los `k` más pesados.
`B` está dominado por `A` si `|B ∩ [k]| ≤ |A ∩ [k]|` para todo `k`.

**Lema 5.** Si `B` está dominado por `A` y los pesos no crecen en el orden, entonces `a(B) ≤ a(A)`.

*Demostración.* Sumación de Abel: `a(A) = Σ_k (a_k − a_(k+1)) · |A ∩ [k]|`, con `a_(m+1) = 0`. ∎

Sean `(L, U)` un corte de una etapa y `(L', U')` un corte de la etapa siguiente. Vale `L ⊔ U = L' ⊔ U' ⊔ {j'}`.
Por esa identidad, la ventana del Lema 4 equivale a `a(L') ≤ a(L)` y `a(U') ≤ a(U)`.

Un tipo de pila es **anidado por dominancia** si cada corte `(L', U')` tiene un corte `(L, U)` de la etapa inmediata anterior con `L'` dominado por `L` y `U'` dominado por `U`.

**Corolario.** Un tipo anidado por dominancia es anidado para todos los pesos compatibles con el orden.
Si cada orden total de los puntos tiene un tipo así, todo vector de pesos tiene una pila anidada.

Esta versión es combinatoria pura. No depende de pesos ni de z3.

## 6. Generalización: tramos en tres direcciones

Una pila usa siempre la tercera coordenada para el punto borrado. La versión general elige una coordenada en cada etapa.

Definición. La etapa `t` tiene un punto `q_t`, una dirección `d_t` en `{1,2,3}` y un orden `π_t`.
Sean `e_t` y `f_t` las otras dos coordenadas, en un orden elegido.
La escalera `E_t` usa `e_t` como primera coordenada y `f_t` como segunda.
Definí `Γ_(k+1) = ∅` y, hacia atrás,

```
Γ_t = { v : v_(d_t) < a_(q_t)  y  (v_(e_t), v_(f_t)) ∈ E_t }  ∪  ( a_(q_t) · e_(d_t) + Γ_(t+1) ).
```

La pared de `Γ_(t+1)` es `{ (v_(e_t), v_(f_t)) : v ∈ Γ_(t+1), v_(d_t) = 0 }`.
La condición es: la pared de `Γ_(t+1)` está contenida en `E_t`, para todo `t < k`.

**Teorema 1'.** Bajo esa condición, `Γ_1` cumple las tres conclusiones del Teorema 1.

*Demostración.* Inducción hacia atrás sobre `t`. La hipótesis: `Γ_(t+1)` es un ideal de orden, tiene función generatriz `h_(N_(t+1))` y sus maximales tienen grado `a(Q_(t+1)) − 3`.
**Ideal de orden.** Bajar una coordenada distinta de `d_t` no saca de ninguna de las dos partes.
Bajar `v_(d_t)` desde la parte desplazada lleva a la parte desplazada o al tramo.
En el segundo caso el punto proyectado está en la pared. La condición lo deja en `E_t`.
**Función generatriz.** Las dos partes son disjuntas. Los Lemas 1, 2 y 3 dan `h_(N_t)`.
**Pureza.** Un maximal de la parte desplazada tiene grado `a(Q_(t+1)) − 3 + a_(q_t) = a(Q_t) − 3`.
Un maximal del tramo tiene `v_(d_t) = a_(q_t) − 1` y proyección maximal en `E_t`.
Su grado es `(a_(q_t) − 1) + (a(Q_t) − a_(q_t) − 2) = a(Q_t) − 3`. ∎

El caso `d_t` constante es la pila de la sección 2.

## 7. Teorema asistido por computadora

**Teorema 2.** Sea `N` una matroide de rango 3 sin lazos con a lo sumo 9 clases paralelas. Entonces `N` admite una pila anidada.

**Corolario 1.** Sea `M` una matroide de corrango 3 sin colazos. Suponé que `M*` tiene a lo sumo 9 clases paralelas.
Entonces el h-vector de `M` es una O-sucesión pura. El número de elementos de `M` es arbitrario.

**Corolario 2.** Toda matroide de corrango 3 sin colazos con a lo sumo 10 elementos cumple la conjetura.

*Demostración del Corolario 2.* `M*` tiene a lo sumo 10 clases paralelas.
Con 9 o menos vale el Corolario 1. Con 10 clases todos los pesos valen 1.
Ese caso está verificado para las 5.249 matroides simples de 10 puntos. ∎

Ejemplo del Corolario 1: `M*` igual al plano de Fano con cada punto repetido cualquier cantidad de veces.
Con algún punto repetido y `n ≥ 10`, ese caso no es cográfico, ni paving, ni positroide.
Tampoco entra en "tipo ≤ 5", "rango ≤ 4" ni "hasta 9 elementos". No encontré otra familia conocida que lo cubra.

De Loera, Kemper y Klee señalan ese caso como el obstáculo de su técnica de corrango 2.
Su frase: "these techniques may not be used to prove Stanley's conjecture when M is the Fano matroid, thus these techniques may not be extended to corank 3".
En esa frase `M` es la matroide de rango 3. En este documento esa matroide se llama `N = M*`.

### Método 1: dominancia sobre espacios etiquetados (sin z3)

1. Enumerar todos los espacios lineales etiquetados de rango 3 sobre `m` puntos.
2. Para cada uno, buscar un tipo de pila anidado por dominancia para el orden natural de los puntos.
3. Revisar cada tipo hallado con un chequeo directo e independiente.

Un espacio etiquetado es una matroide simple más un orden total de sus puntos.
La lista recorre todos los pares (matroide, orden). El corolario de la sección 5 da el Teorema 2.

| Puntos `m` | Espacios etiquetados de rango 3 | Fallas |
|---|---|---|
| 4 | 5 | 0 |
| 5 | 31 | 0 |
| 6 | 352 | 0 |
| 7 | 8.389 | 0 |
| 8 | 433.038 | 0 |
| 9 | 50.166.353 | 0 |

Programa: `revision/domlabel.cpp`. El caso `m = 3` tiene un solo espacio y una sola etapa.
Este método prueba además la Conjetura B hasta 9 puntos.

### Método 2: cobertura de todos los pesos con z3

1. Generar el catálogo de matroides simples de rango 3 con `m` puntos, salvo isomorfismo.
2. Para cada una, mantener una lista de tipos de pila.
3. Pedir a z3 pesos enteros `a ≥ 1` donde ningún tipo de la lista sea anidado.
4. Si z3 responde `sat`, buscar una pila para esos pesos y agregar su tipo.
5. Si z3 responde `unsat`, la lista cubre todos los pesos.

| Puntos `m` | Matroides | Probadas para todo peso | Máximo de tipos por matroide |
|---|---|---|---|
| 3 | 1 | 1 | 1 |
| 4 | 2 | 2 | 1 |
| 5 | 4 | 4 | 5 |
| 6 | 9 | 9 | 9 |
| 7 | 23 | 23 | 119 |
| 8 | 68 | 68 | 612 |
| 9 | 383 | ver nota | 2.768 |

Nota de 9 puntos: el método 2 terminó 192 de las 383 matroides. Las 192 dieron `unsat`. Detuve el resto para liberar la máquina. El método 1 cubre las 383.

### Verificaciones cruzadas

- Las cantidades del catálogo coinciden con los valores conocidos: 1, 2, 4, 9, 23, 68, 383 y 5.249.
- La suma de `m!/|Aut|` sobre el catálogo coincide con la tabla del método 1, de 4 a 9 puntos.
- `verify_cert.py` relee los certificados de z3 con código propio. Revisa cada tipo contra la geometría.
- El mismo script repite la consulta a z3 en enteros y en reales. Las 107 matroides de hasta 8 puntos dan `unsat`.
- El mismo script comprueba que los certificados cubren el catálogo completo.
- El script arma multicomplejos y los compara con el h-vector calculado por definición. Hizo 203 comparaciones.
- Pesos unitarios: las 383 matroides de 9 puntos y las 5.249 de 10 puntos tienen pila verificada.

### Revisión independiente

Un segundo agente revisó el documento y el código sin conocer mis conclusiones.

- Rehízo los Lemas 1 a 5 y los Teoremas 1 y 1'. No encontró errores.
- Enumeró 2.272.662 pilas de matroides de hasta 5 puntos. Las 1.800.258 anidadas cumplen el Teorema 1.
- Escribió su propia prueba sin z3 hasta 8 puntos. Ese programa es `revision/prueba_sin_z3.py`.
- Señaló 13 reparos menores. Todos están corregidos en esta versión.

### Supuestos de confianza

- El Teorema 2 depende de la corrección de `revision/domlabel.cpp`. El programa revisa cada pila que encuentra.
- La enumeración de espacios etiquetados está completa. Dos conteos independientes coinciden.
- El Corolario 2 depende además de `nested.py` y `nested_check.py` para 10 puntos.
- El método 2 depende de las respuestas `unsat` de z3. No es necesario para el Teorema 2.
- Ningún matemático humano revisó este trabajo.

## 8. Conjeturas

**Conjetura A.** Toda matroide de rango 3 sin lazos admite una pila anidada.

**Conjetura B (más fuerte).** Para todo espacio lineal y todo orden total de sus puntos existe un tipo de pila anidado por dominancia.

**Conjetura C.** Para toda matroide de rango 3 sin lazos y todo orden de sus puntos existe una pila en tres direcciones con ese orden de borrado.

Cada una de las tres conjeturas implica la conjetura de Stanley en corrango 3.

**Actualización.** Existe un contraejemplo de diez puntos a B.
C también queda refutada con un orden de borrado prescrito. A sigue abierta.
[Obstrucción a C](continuacion-ponderada/raiz/C_NUEVE.md) [Prueba y controles independientes](continuacion-ponderada/raiz/OBSTRUCCION_DOMINANCIA.md)

### Evidencia histórica

Los registros están en `logs/evidencia`. Cada línea informa cuántos casos agotaron el límite de búsqueda.

- Conjetura A: 14.000 espacios lineales al azar con pesos al azar, hasta 12 puntos. Todos tienen pila. Cada multicomplejo pasó la verificación completa.
- Conjetura A: planos proyectivos PG(2,3) y PG(2,5), y plano afín AG(2,5). Todos tienen pila.
- Conjetura B: todos los órdenes de todas las matroides de hasta 9 puntos. Cero fallas.
- Conjetura B: 1.500 órdenes al azar sobre K4, Fano, AG(2,3) y espacios al azar. Cero fallas.
- Conjetura C: 4.000 órdenes de borrado al azar, hasta 14 puntos. Cero fallas. Un caso agotó el límite de búsqueda.
- En 480 de esos casos la pila simple no existe para ese orden. La pila en tres direcciones sí existe.

### Qué falta

- No encontré una regla que elija la pila en general. Probé más de 20 reglas.
- La regla "borrar el punto de área máxima" sirvió con pesos iguales en todas las pruebas. Con pesos distintos falla.
- En los casos probados, cada orden de pesos admite un solo tipo de pila. Ese hecho sugiere una demostración combinatoria.
- Las pruebas sugieren que cualquier orden de borrado sirve con tres direcciones. Ese hecho sugiere una inducción sobre los puntos.
- La sección 9 describe el obstáculo central y las reglas descartadas el 27 de noviembre de 2026.

### Próximo paso de cómputo

El método 1 para 10 puntos recorre 13.480.967.629 espacios etiquetados. La estimación es de 90 a 100 horas de núcleo.
Ese cómputo extendería el Teorema 2 a 10 clases paralelas.

## 9. Cuatro familias infinitas nuevas (27 de noviembre de 2026)

Esta sección agrega cuatro teoremas. Cada uno vale para una cantidad arbitraria de puntos.
Las demostraciones son completas y no usan computadora. La computadora solo verifica las construcciones.

Un revisor independiente leyó esta sección y escribió su propio código. No encontró errores matemáticos.
Sus 12 reparos menores están aplicados. El revisor aportó la hipótesis débil del Teorema 3.

Notación: `a(S)` es el peso total de un conjunto `S`. La etapa `s` tiene centro `j_s` y conjunto `Q_s`. Sus clases cubren `Q_(s+1) = Q_s − j_s`.

Forma equivalente del Lema 4: un corte `(L', U')` de la etapa `s+1` queda cubierto por un corte `(L, U)` de la etapa `s` si `a(L') ≤ a(L)` y `a(U') ≤ a(U)`.

### Teorema 3 (pesos de crecimiento rápido)

**Teorema 3.** Sea `p_1, …, p_m` un orden de los puntos tal que

```
a(p_i) ≥ a(p_(i+2)) + a(p_(i+3)) + … + a(p_m)   para todo i ≥ 2.
```

Entonces la matroide admite una pila anidada con orden de borrado `p_1, p_2, …`. El peso de `p_1` es arbitrario.

La condición vale si cada punto pesa al menos la suma de todos los siguientes. Los pesos de Fibonacci también la cumplen.

*Construcción.* Sea `G_s` la clase de la etapa `s` que contiene a `p_(s+1)`. Existe en toda etapa.
Sea `H_s` la clase de la etapa `s` sobre la recta `p_(s−1) p_s`. `H_s` puede ser vacía. Vale `H_(s+1) = G_s − p_(s+1)`.

- Poné `G_1` en una punta del orden: primera o última.
- Poné `H_(s+1)` en la misma punta que `G_s`.
- Si `G_(s+1) ≠ H_(s+1)`, poné `G_(s+1)` en la punta opuesta. Esta regla vale también si `H_(s+1)` es vacía.
- Poné las demás clases en el medio, en cualquier orden.

*Demostración.* Sea `t = a(p_(s+1))`, `W' = a(Q_(s+2))` y `ρ = W' − a(p_(s+2))`. La hipótesis con `i = s+1` da `ρ ≤ t`.

Caso 1: `G_s` es la primera clase. La etapa `s` tiene el corte `l = a(G_s) = t + a(H_(s+1))`.
En la etapa `s+1`, `H_(s+1)` es la primera clase o es vacía.

- Caso 1a: `G_(s+1) ≠ H_(s+1)`. Entonces `G_(s+1)` es la última clase. Todo corte `l'` cumple `a(H_(s+1)) ≤ l' ≤ W' − a(G_(s+1)) ≤ ρ ≤ t`. Entonces `l' ≤ l ≤ l' + t`.
- Caso 1b: `G_(s+1) = H_(s+1)`. Todo corte es `l' = a(H_(s+1)) + σ` con `0 ≤ σ ≤ W' − a(H_(s+1)) ≤ ρ ≤ t`. Entonces `l − l' = t − σ` está en `[0, t]`.

Caso 2: `G_s` es la última clase. Sea `O = Q_(s+1) − G_s`. La etapa `s` tiene el corte `l = a(O)`. Vale `W' = a(O) + a(H_(s+1))`.
En la etapa `s+1`, `H_(s+1)` es la última clase o es vacía. Todo corte `l'` cumple `l' ≤ a(O) = l`.

- Caso 2a: `G_(s+1) ≠ H_(s+1)`. Entonces `G_(s+1)` es la primera clase. Todo corte cumple `l' ≥ a(G_(s+1)) ≥ a(p_(s+2))`. Entonces `l − l' ≤ W' − a(p_(s+2)) = ρ ≤ t`.
- Caso 2b: `G_(s+1) = H_(s+1)`. Entonces `l = W' − a(H_(s+1)) ≤ ρ ≤ t ≤ l' + t`.

El corte `l` es propio porque la etapa `s` tiene al menos dos clases. El Lema 4 da el anidamiento. ∎

**Corolario 3.** Sea `M` de corrango 3 sin colazos. Sean `s_1, …, s_m` los tamaños de las clases paralelas de `M*`, en algún orden.
Si `s_i ≥ s_(i+2) + … + s_m` para todo `i ≥ 2`, `M` cumple la conjetura de Stanley.
No hay condición sobre la matroide simple subyacente ni sobre la cantidad de clases.

Verificación: 1.500 instancias al azar de 4 a 12 puntos. El 70 % usa la hipótesis con holgura mínima.
848 pasaron la verificación completa del multicomplejo. Las otras 652 pasaron el chequeo de anidamiento.
El revisor probó con código propio 142.152 pilas con la hipótesis fuerte y 35.147 con la hipótesis débil.

### Teorema 4 (espacios cíclicos)

Los puntos son los elementos de `Z_v`, con `v ≥ 3`. Hipótesis: la traslación `x ↦ x + 1` lleva rectas en rectas.

Ejemplo: las trasladadas de un conjunto de diferencias perfecto de `q + 1` elementos, con `v = q² + q + 1`.
Singer (1938) probó que las rectas de `PG(2,q)` tienen esa forma, para toda potencia de primo `q`.
Otros ejemplos: los sistemas triples de Steiner cíclicos, con órbitas cortas o sin ellas.

**Teorema 4.** Si los pesos cumplen `a_0 ≥ a_1 ≥ … ≥ a_(v−1)`, la matroide admite una pila anidada. El orden de borrado es `0, 1, 2, …`.
El teorema vale en particular con pesos unitarios.

*Construcción.* Sean `K_1, …, K_d` las rectas por el punto 0, en un orden fijo. Sea `Δ_i = K_i − {0}`, visto dentro de `[1, v−1]`.
Los conjuntos `Δ_i` parten `[1, v−1]`. Las rectas por `s` son las trasladadas `K_i + s`.
La clase `i` de la etapa `s` es `C_s(i) = {s + δ : δ ∈ Δ_i, δ ≤ v − 1 − s}`. Ordená las clases no vacías por su índice `i`.

*Demostración.* Sea `I = {1, …, k}` un segmento inicial de índices. Sea `L_s(I)` la unión de las clases `C_s(i)` con `i ∈ I`. Sea `U_s(I)` la unión de las demás.

Vale `L_(s+1)(I) = {x + 1 : x ∈ L_s(I), x ≤ v − 2}`. Lo mismo vale para `U`.
Los pesos no crecen. Entonces `a(L_(s+1)(I)) ≤ a(L_s(I))` y `a(U_(s+1)(I)) ≤ a(U_s(I))`.

Sea `(L_(s+1)(I), U_(s+1)(I))` un corte de la etapa `s+1`. Los dos conjuntos de la etapa `s` son no vacíos.
Entonces `(L_s(I), U_s(I))` es un corte de la etapa `s`. El Lema 4 da el anidamiento. ∎

**Corolario 4.** Para toda potencia de primo `q`, el dual matroidal de `PG(2,q)` cumple la conjetura de Stanley.
Ese dual tiene corrango 3 y rango `q² + q − 2`.
El resultado vale también con multiplicidades no crecientes a lo largo de una órbita de Singer.

Verificación: planos cíclicos de orden 2, 3, 4, 5, 7, 8 y 9 con pesos unitarios. Cada multicomplejo pasó la verificación completa. El de orden 9 tiene 110.565 celdas.
Verificación con pesos: 20 pesos monótonos y 20 órdenes de rectas al azar por plano.
Verificación de 6 espacios cíclicos más: 4 familias con bloques de 3 y 4 puntos, y los sistemas triples cíclicos de 15 y 21 puntos, que tienen órbitas cortas.
El revisor probó con código propio 132 familias y 3.136 pilas.

### Teorema 5 (a lo sumo dos rectas largas por punto)

Esta parte usa pesos unitarios. Una recta larga tiene 4 puntos o más. Una clase larga tiene 3 puntos o más.

**Lema 6 (dos puntas).** La etapa `s` tiene primera clase `F` y última clase `B`. La etapa `s+1` tiene primera clase `F'` y última clase `B'`.
Las demás clases de las dos etapas tienen a lo sumo 2 puntos.
Si `|F'| ≥ |F| − 1` y `|B'| ≥ |B| − 1`, la etapa `s+1` está anidada en la etapa `s`.

*Demostración.* Sea `W` el total de la etapa `s`. Sus cortes van de `|F|` a `W − |B|`. Dos cortes seguidos difieren en 1 o en 2.
Los cortes de la etapa `s+1` están en `[|F'|, W − 1 − |B'|]`. Ese intervalo está dentro de `[|F| − 1, W − |B|]`.
Sea `l'` un entero de ese intervalo. Si `l'` no es corte de la etapa `s`, entonces `l' + 1` lo es.
El Lema 4 con `a_(j') = 1` da el anidamiento. ∎

**Teorema 5.** Si cada punto está en a lo sumo dos rectas largas, la matroide con pesos unitarios admite una pila anidada.

*Construcción.* Recorré una recta larga `u` con una punta asignada.

1. Para cada punto `y` de `u` que queda, sea `τ(y)` el tamaño de su otra clase larga. Si no tiene, `τ(y) = 0`.
2. Borrá los puntos de `u` en orden creciente de `τ`.
3. En la etapa de `y`, poné la clase de `u` en la punta asignada. Poné la otra clase larga en la otra punta.
4. Si falta alguna de las dos, poné en esa punta cualquier clase de a lo sumo 2 puntos.
5. Al terminar `u`, sea `y` su último punto. Si `τ(y) ≥ 3`, recorré la otra recta larga de `y` con la punta opuesta.
6. Si `τ(y) = 0`, elegí cualquier recta larga con puntos y cualquier punta.
7. Sin rectas largas con puntos, borrá los puntos que quedan en cualquier orden. Usá cualquier orden de clases.

Detené el proceso cuando el resto queda colineal.

*Demostración.* Toda clase larga está sobre una recta larga. Cada centro tiene entonces a lo sumo dos clases largas, y ambas están en las puntas.
`τ(y)` no cambia mientras se recorre `u`: la otra recta larga de `y` corta a `u` solo en `y`.

- Entre dos centros seguidos de `u`, la clase de `u` pierde un punto y conserva su punta. En la otra punta el tamaño no baja, o la clase anterior tenía a lo sumo 2 puntos.
- Al pasar de `u` a la otra recta `v` del último punto, la clase de `v` pierde un punto y conserva su punta. En la otra punta había una clase de a lo sumo 2 puntos.
- En los demás cambios, las dos puntas de la etapa anterior tienen a lo sumo 2 puntos.

El Lema 6 cubre los tres casos. ∎

**Corolario 5.** Sea `M` de corrango 3 sin colazos y sin pares en serie. Entonces `M*` es simple.
Si cada punto de `M*` está en a lo sumo dos rectas de 4 puntos o más, `M` cumple la conjetura de Stanley.

Verificación: 1.500 espacios al azar de hasta 30 puntos y hasta 11 rectas largas. La muestra incluye grillas y rectas extra de 3 puntos.
1.288 de esos espacios tienen clases de 2 puntos en el medio. Cada multicomplejo pasó la verificación completa.
El revisor probó con código propio 4.056.331 pilas. Incluyen los 441.815 espacios etiquetados de 4 a 8 puntos.

### Teorema 6 (sin rectas de 5 puntos)

Esta parte usa pesos unitarios. Toda recta tiene a lo sumo 4 puntos. Entonces toda clase tiene a lo sumo 3 puntos.
Sea `φ_Q(y)` la cantidad de clases de 3 puntos de `y` dentro de `Q`. Es la cantidad de rectas de 4 puntos de `Q` por `y`.

**Lema 7.** Una etapa tiene `k_3` clases de 3 puntos, `k_2` de 2 puntos y `k_1` de 1 punto. La etapa siguiente tiene `k_3'`, `k_2'` y `k_1'`.
Las dos etapas ordenan sus clases de mayor a menor.
Si `k_3' ≥ k_3 − 1`, y además `k_2' ≥ 1` cuando `k_3' = k_3 − 1`, la segunda etapa está anidada en la primera.

*Demostración.* Sea `W = 3 k_3 + 2 k_2 + k_1`. Sea `Λ` el conjunto de cortes de la primera etapa.

Afirmación: si `k_2 + k_1 ≥ 1`, todo entero `x` con `x ≥ 1` y `3 k_3 − 1 ≤ x ≤ W − 2` cumple `x ∈ Λ` o `x + 1 ∈ Λ`.
Razón: si `k_3 ≥ 1`, el número `3 k_3` es un corte. Si `k_3 = 0`, el primer corte es 1 o 2.
Después, dos cortes seguidos difieren en 1 o en 2. El último corte es al menos `W − 2`.

Los cortes de la segunda etapa son menores que `W − 1`. Hay dos tipos.

- Cortes `3i` con `i ≤ k_3` e `i ≤ k_3'`. Vale `3i < W`. Entonces `3i` es un corte de la primera etapa.
- Los demás cortes. Cada uno es al menos `3 k_3 − 1`: si `k_3' = k_3 − 1`, el primero es `3 k_3' + 2` porque `k_2' ≥ 1`. La afirmación los cubre.

Si `k_2 + k_1 = 0`, vale `W = 3 k_3` y no existen cortes del segundo tipo.
El Lema 4 con `a_(j') = 1` da el anidamiento. ∎

**Teorema 6.** Si ninguna recta tiene 5 puntos o más, la matroide con pesos unitarios admite una pila anidada.

*Construcción.* En cada etapa, el centro es un punto con `φ_Q` mínimo. Ordená las clases de mayor a menor.

*Demostración.* Sea `j` el centro en `Q`. Sea `j'` cualquier otro punto de `Q`.
Al borrar `j`, una sola clase de `j'` cambia: la clase sobre la recta `jj'` pierde un punto.
Entonces `φ_(Q−j)(j') ≥ φ_Q(j') − 1 ≥ φ_Q(j) − 1`.
Si vale la igualdad, la recta `jj'` tenía 4 puntos en `Q`. Esa recta da ahora una clase de 2 puntos de `j'`.
El Lema 7 da el anidamiento para todo `j'`. En particular vale para el centro siguiente. ∎

**Corolario 6.** Sea `M` de corrango 3 y rango `r`, sin colazos y sin pares en serie.
Si todo circuito de `M` tiene al menos `r − 1` elementos, `M` cumple la conjetura de Stanley.
La hipótesis equivale a: toda recta de `M*` tiene a lo sumo 4 puntos.
El caso "todo circuito tiene al menos `r` elementos" es el caso de las matroides de pavimentación, ya conocido.

Verificación: las 5.356 matroides del catálogo con rectas de hasta 4 puntos, de 4 a 10 puntos, con 4 cadenas al azar cada una.
Verificación: `PG(2,3)` y los sistemas de Steiner `S(2,4,25)`, `S(2,4,37)` y `S(2,4,49)`, con 20 cadenas al azar cada uno.
Verificación: 160 restricciones al azar de esos diseños y 1.500 espacios al azar de hasta 45 puntos. Cada multicomplejo pasó la verificación completa.
El revisor probó con código propio 3.217.109 pilas. Incluyen los 433.520 espacios etiquetados de 4 a 8 puntos y 9 sistemas `S(2,4,v)`.

**Observación (escala).** Las condiciones del Lema 4 son homogéneas. Una pila anidada con pesos unitarios sigue anidada si todos los pesos valen `k`.
Los Teoremas 4, 5 y 6 valen entonces cuando todas las clases paralelas de `M*` tienen el mismo tamaño.

### El obstáculo central

- Con pesos unitarios, una clase de 3 puntos o más exige una clase anfitriona en la etapa siguiente.
- La clase anfitriona tiene a lo sumo un punto menos y cubre la misma posición.
- Los espacios ralos se resuelven al seguir rectas (Teorema 5).
- Los planos proyectivos se resuelven con una simetría cíclica (Teorema 4).
- El caso intermedio exige coincidencias aritméticas entre las rectas de centros seguidos. No encontré un argumento general.

### Reglas descartadas

- Regla "centro de perfil lexicográfico mínimo, clases ordenadas por tamaño": vale en todos los espacios de hasta 10 puntos. Falla en PG(2,5) y en espacios al azar de 25 puntos.
- Regla voraz con un paso de anticipación: falla en 58 de 152 espacios grandes.
- Regla "borrar siempre el punto más pesado", versión por dominancia: falla desde 5 puntos. Con el primer centro libre falla desde 7 puntos.
- Pila con todas las transiciones unitarias: no existe en 6 de las 5.249 matroides de 10 puntos.
- Versión por dominancia con recta final por los dos puntos más livianos y borrado por peso: vale en las muestras de hasta 8 puntos. Falla en un espacio de 8 puntos con dos rectas de 4 puntos por el punto más pesado.
- Regla "siempre el punto más pesado" con rectas de hasta 3 puntos y pesos arbitrarios: falla en el plano de Fano (8 de 1.500 pesos).
- Regla del Teorema 6 con rectas de 6 puntos: falla en 129 de 300 espacios al azar, aun con orden de clases libre.

### Conjetura S

**Conjetura S.** Con pesos unitarios, todo espacio lineal admite una pila anidada con las clases de cada etapa ordenadas de mayor a menor.

La transición depende solo de los tamaños de las clases de dos centros seguidos.
Evidencia: las 383 matroides de 9 puntos, las 5.249 de 10 puntos y 77 de 81 espacios grandes. Los otros 4 agotaron el límite de búsqueda.
La Conjetura S implica la conjetura de Stanley para las matroides de corrango 3 sin colazos y sin pares en serie.

### Dos conjeturas parciales con evidencia

- Rectas de hasta 3 puntos, pesos arbitrarios: la secuencia "primer centro libre, después el más pesado" funcionó en 11.000 casos. La muestra incluye 4.000 pesos sobre Fano y 4.000 sobre AG(2,3).
- La misma secuencia funcionó en los sistemas triples de Steiner de 13 y 15 puntos, con 300 pesos cada uno.
- No tengo demostración de esa conjetura.
- Rectas de hasta 5 puntos, pesos unitarios: la regla del Teorema 6, con `φ` igual a la cantidad de clases de 3 puntos o más, funcionó en 300 espacios ralos al azar.
- Esa regla **falla** en los diseños densos con rectas de 5 puntos: PG(2,4), AG(2,5) y los sistemas `S(2,5,41)` y `S(2,5,61)`. El Teorema 6 no se extiende así a rectas de 5 puntos.

## 10. Un teorema en todo corrango: duales de pavimentación con hiperplanos chicos (27 de noviembre de 2026)

**Actualización del 25 de diciembre.** La [cota por vecinos](avances-2026-12-07/dos-pesos-mixtos/COTA_POR_VECINOS.md) extiende el Lema 9 a todo rango positivo.
Bajo (H1) y (H2), basta `c ≥ 3`.
La prueba candidata es a mano y tiene [revisión independiente por IA](avances-2026-12-07/dos-pesos-mixtos/REVISION_COTA_POR_VECINOS.md).
Se conserva abajo la versión histórica.

Esta sección no usa pilas. Usa una construcción directa por coloreo de monomios. Vale para todo corrango `c ≥ 3`.
Un revisor independiente leyó esta sección el 27 de noviembre de 2026. No encontró errores matemáticos.
Encontró 10 defectos menores. Todos están corregidos acá. Propuso además las cotas duales (D1) y (D2) del Lema 8.

### Marco

Sea `M` una matroide de rango `r` y corrango `c ≥ 3` sobre `n = r + c` elementos. Sea `N = M*`, de rango `c`.

Hipótesis:

- (H1) `N` es de pavimentación: todo conjunto de `c − 1` elementos de `N` es independiente.
- (H2) Todo hiperplano de `N` tiene a lo sumo `c + 1` elementos.

En términos de `M`: todo cocircuito tiene al menos `c` elementos (H1) y todo circuito tiene al menos `r − 1` elementos (H2).
Con `c = 3` las hipótesis dicen: `N` es simple y no tiene rectas de 5 puntos o más. Es el caso del Teorema 6.

Sea `ρ` la cantidad de hiperplanos de `N` con `c + 1` elementos. Sea `λ` la cantidad de hiperplanos con `c` elementos.

**Lema 8 (h-vector).** Bajo (H1) y (H2):

```
h_i     = C(c+i−1, i)              para 0 ≤ i ≤ r−2,
h_(r−1) = C(c+r−2, r−1) − ρ,
h_r     = C(c+r−1, r) − cρ − λ.
```

Además valen tres cotas:

```
(L8)  C(c+1, 2) ρ + c λ ≤ C(n, c−1),
(D1)  r λ + ρ ≤ C(n, r−1),
(D2)  C(r−1, 2) ρ ≤ C(n, r−3) si r ≥ 4;   ρ ≤ 1 si r ≤ 3;   ρ = 0 si r = 1.
```

*Demostración.* Los circuitos de `M` son los complementos de los hiperplanos de `N`. Tienen `r − 1`, `r` o `r + 1` elementos.
Todo conjunto de a lo sumo `r − 2` elementos es independiente en `M`. Hay `ρ` circuitos de `r − 1` elementos.
Dos hiperplanos distintos de `N` comparten a lo sumo `c − 2` elementos. Entonces dos circuitos de `r − 1` elementos no caben en un conjunto de `r` elementos.
Los conjuntos dependientes de `r` elementos son `(c+1)ρ + λ`.
El f-vector de `M` difiere del de la matroide uniforme en `−ρ` en el nivel `r − 1` y en `−(c+1)ρ − λ` en el nivel `r`.
La fórmula `Σ h_i y^i = Σ f_k y^k (1−y)^(r−k)` da el h-vector.
Cada conjunto de `c − 1` elementos de `N` genera un solo hiperplano. Un hiperplano de `s` elementos contiene `C(s, c−1)` de esos conjuntos. Eso da (L8).

Para (D1) y (D2) pasá a complementos. Dos hiperplanos comparten a lo sumo `c − 2` elementos. Entonces:

- dos circuitos de `r − 1` elementos comparten a lo sumo `r − 4`;
- dos circuitos de `r` elementos comparten a lo sumo `r − 2`;
- un circuito de `r − 1` y uno de `r` comparten a lo sumo `r − 3`.

Cada circuito de `r` elementos contiene `r` conjuntos de `r − 1` elementos. Ninguno de esos conjuntos está en otro circuito de `r` elementos ni es un circuito de `r − 1`. Eso da (D1).
Cada conjunto de `r − 3` elementos está en a lo sumo un circuito de `r − 1` elementos. Eso da (D2) con `r ≥ 4`.
Dos hiperplanos de `c + 1` elementos tienen unión de al menos `c + 4` elementos. Entonces `ρ ≤ 1` si `r ≤ 3`.
Un hiperplano no contiene todos los elementos. Entonces `ρ = 0` si `r = 1`. ∎

### Coloreo

Las variables son `x_1, …, x_c`. Para un monomio `m` con exponentes `e_1, …, e_c`:

```
φ(m) = Σ (i−1) e_i   módulo c+1.
```

Dos monomios del mismo grado son adyacentes si `m' = m x_l / x_k` con `l ≠ k`. Dos monomios adyacentes tienen `φ` distinto.
Sea `K_s(d)` la cantidad de monomios de grado `d` con `φ = s`. Sea `Mon(d)` el conjunto de monomios de grado `d`.

**Teorema 7.** Supongamos (H1) y (H2). Supongamos que existe un residuo `t` con

```
(N1)  ρ ≤ K_t(r−1),
(N2)  λ ≤ C(c+r−1, r) − K_t(r) − K_(t−1)(r) − (c−1)ρ.
```

Entonces el h-vector de `M` es una O-sucesión pura.

*Construcción.*

- `R`: `ρ` monomios de grado `r − 1` con `φ = t`. Sea `J` el conjunto de sus múltiplos de grado `r`.
- `A`: los monomios de grado `r − 1` fuera de `R`.
- `Λ`: `λ` monomios de grado `r` con `φ ∈ {t+1, …, t+c−1}`, fuera de `J`.
- `B`: los monomios de grado `r` fuera de `J` y fuera de `Λ`.
- `Γ`: todos los monomios de grado a lo sumo `r − 2`, más `A`, más `B`.

*Demostración.* Paso 1: `|J| = cρ`. Si `x_l m_1 = x_k m_2` con `m_1 ≠ m_2` en `R`, los dos serían adyacentes con el mismo `φ`. Eso es imposible.
Cada elemento de `R` tiene `c` múltiplos, con `φ = t, t+1, …, t+c−1`. Entonces `J` tiene `(c−1)ρ` elementos con `φ ∈ {t+1, …, t+c−1}`.
La condición (N2) deja lugar para `Λ`.

Paso 2: tamaños. `|A| = h_(r−1)` y `|B| = h_r` por el Lema 8.

Paso 3: `Γ` es un ideal de orden. Un divisor de grado `r − 1` de un elemento de `B` no está en `R`, porque `B` evita a `J`. Entonces está en `A`.

Paso 4: `Γ` es puro. Sea `a ∈ A` con `φ(a) = s`.

- Si `s ≠ t`, existe un único `l` con `s + (l − 1) ≡ t − 1`. El monomio `x_l a` tiene `φ = t − 1`. Ningún elemento de `J` ni de `Λ` tiene ese valor. Entonces `x_l a ∈ B`.
- Si `s = t`, el monomio `x_1 a` tiene `φ = t`. No está en `Λ`. Sus divisores de grado `r − 1` son `a` y monomios con `φ ≠ t`. Ninguno está en `R`. Entonces `x_1 a ∈ B`.

Sea `u` de grado `r − 2`. Sus `c` múltiplos de grado `r − 1` tienen valores de `φ` distintos. A lo sumo uno está en `R`. Otro está en `A`.
Todo monomio de grado menor divide a alguno de grado `r − 2`. Entonces todo elemento de `Γ` divide a un elemento de `B`.
Con `r = 1` no hay monomios de grado `r − 2`. El Lema 8 da `ρ = 0` y `A = {1}`. Los dos casos del paso 4 valen igual. ∎

### Conteos

**Lema 9.** Las condiciones (N1) y (N2) valen para algún `t` en estos casos:

- `3 ≤ c ≤ 12` y todo rango `r ≥ 1`;
- `c ≥ 13` y `n ≥ 2c³`.

*Demostración.* Sea `E(d)` la cantidad de monomios de grado `d` en `c − 1` variables.
La aplicación `m ↦ m x_2 / x_1` es una biyección entre los monomios con `φ = s` divisibles por `x_1` y los monomios con `φ = s + 1` divisibles por `x_2`.
Entonces `|K_(s+1)(d) − K_s(d)| ≤ E(d)`. Cada clase difiere del promedio en a lo sumo `⌊(c+1)/2⌋ E(d)`.

Por (L8), `ρ ≤ 2 C(n, c−1) / (c(c+1))` y `λ ≤ (C(n, c−1) − C(c+1, 2) ρ) / c`.
El peor caso de (N2) es `λ` máximo. Ahí `λ + (c−1)ρ = ⌊C(n, c−1)/c + (c−3)ρ/2⌋`. Ese valor no decrece en `ρ`. Entonces alcanza con `ρ` máximo, y el mismo `t` sirve para todo par `(ρ, λ)`.
El máximo de `λ + (c−1)ρ` es a lo sumo `2(c−1) C(n, c−1) / (c(c+1))`.
Con esas cotas, (N1) y (N2) se reducen a dos desigualdades:

```
(2/c) · n(n−1) / ((n−c+1)(n−c))  ≤  1 − (c+1)²(c−1) / (2(n−2)),
(2/c) · n / (n−c+1)              ≤  1 − (c+1)² / (n−1).
```

En las dos, el lado izquierdo decrece con `n` y el lado derecho crece con `n`. Alcanza con el `n` mínimo de cada rango.

- Para `c ≥ 13` y `n = 2c³`: los lados izquierdos valen menos de 0,16. Los lados derechos valen más de 0,73 y más de 0,95.
- Para `3 ≤ c ≤ 12` y `n = 3500`: el script `copaving_dual.py` evalúa las dos desigualdades con racionales exactos. Valen.

Para `3 ≤ c ≤ 12` y `n < 3500`, el script `copaving_dual.py` calcula las clases exactas. Prueba (N1) y (N2) contra todo par `(ρ, λ)` permitido por (L8), (D1) y (D2). Recorre todos los valores de `ρ`. No queda ningún par `(c, n)` sin residuo `t`.
Con (L8) sola quedan casos sin `t` en rangos `r ≤ 7`: los lista `copaving_counts.py`. Las cotas (D1) y (D2) los eliminan. ∎

**Corolario 7.** Sea `M` de rango `r` y corrango `c ≥ 3`. Supongamos que todo circuito de `M` tiene al menos `r − 1` elementos y todo cocircuito tiene al menos `c` elementos.
Si `3 ≤ c ≤ 12`, `M` cumple la conjetura de Stanley en todo rango.
Si `c ≥ 13` y `n ≥ 2c³`, `M` cumple la conjetura de Stanley.
Queda fuera el caso `c ≥ 13` con `n < 2c³`. El revisor verificó por números un esquema para `13 ≤ c ≤ 120`. Ese esquema no está escrito ni revisado.

Observaciones:

- El Teorema 7 da una segunda demostración del Corolario 6, sin pilas. No construye pilas.
- El caso "todo circuito tiene al menos `r` elementos" es el de pavimentación (Merino, Noble, Ramírez-Ibáñez y Villarroel-Flores). El Teorema 7 da un paso más, con la hipótesis extra (H1).
- El método no alcanza para hiperplanos grandes: el empaquetado disjunto es imposible en diseños densos con rectas largas.

Verificación propia: `copaving.py 800 2` arma 800 matroides al azar con `c = 3, 4, 5` y hasta 13 elementos, ralas y densas, desde `r = 1`. Calcula el h-vector de `M` por definición. Prueba todos los residuos `t`. Verifica el ideal de orden, la pureza y los tamaños. Falla si ningún `t` sirve.
Verificación del revisor, con código propio: 690.161 matroides reales, entre ellas todas las familias etiquetadas de 15 pares `(c, n)` y 17 diseños de Steiner. Ninguna falla.
Verificación de conteos: tabla exacta para `3 ≤ c ≤ 12` y `n ≤ 3500`.

## 11. Pilas virtuales y regla voraz (27 de noviembre de 2026)

Esta sección vale para pesos unitarios. `N` es una matroide simple de rango 3: un espacio lineal de `n` puntos.
`M = N*` tiene corrango 3. `M` no tiene colazos ni pares en serie.
Un revisor independiente leyó esta sección el 27 de noviembre de 2026. Rehízo todo con código propio.
No encontró errores en los lemas, teoremas y corolarios. Encontró que la conjetura original sobre el Algoritmo G era falsa. La sección ya no la afirma.
Sus otros 9 defectos eran menores y están corregidos.

Idea: el h-vector depende solo de los tamaños de las rectas. Una pila no necesita puntos ni centros.

### Lema 10 (el h-vector depende de los tamaños)

Sea `λ_m` la cantidad de rectas de `m` puntos. Entonces

```
(1−y)³ h_N(y) = 1 − Σ_{m=2..n−1} λ_m y^(n−m) + α y^(n−1) + β y^n,
```

con `α` y `β` enteros. El h-vector queda determinado por `n` y por los `λ_m`.

*Demostración.* `(x−1)³ T_N(1,x)` suma `(x−1)^|A|` sobre los conjuntos generadores `A`.
Un conjunto no genera si tiene a lo sumo un punto o si cabe en una recta. Un conjunto de 2 puntos o más cabe en a lo sumo una recta.
Entonces `(x−1)³ T_N(1,x) = x^n − 1 − n(x−1) − Σ_L [x^|L| − 1 − |L|(x−1)]`.
Vale `(1−y)³ h_N(y) = y^n (x−1)³ T_N(1,x)` con `x = 1/y`. Sale la fórmula.
Tomá dos polinomios de grado a lo sumo `n − 3` que cumplen la fórmula con los mismos `λ_m`.
Su diferencia por `(1−y)³` es `a y^(n−1) + b y^n`. Ese polinomio es divisible por `(1−y)³` solo si es nulo. ∎

### Pila virtual

Fijá `f` con `2 ≤ f ≤ n − 1`. Suponé que alguna recta tiene `f` puntos o más. Sea `k = n − f`.
Para `c ≥ 1`:

```
B_c = (cantidad de rectas con c+1 puntos o más) − [f ≥ c+1].
```

Una **fila** de total `W` es una composición de `W` con dos partes o más. Una parte es un "ladrillo".
Una **pila virtual** es una lista de filas `w^1, …, w^k`. La fila `w^s` tiene total `n − s`. Reglas:

- (V1) Anidamiento. Para todo corte `l'` de la fila `s + 1`: `l'` o `l' + 1` es un corte de la fila `s`.
- (V2) Conteo. Para cada `c ≥ 2`, las filas tienen en total `B_c` partes iguales a `c`.

El multicomplejo de la pila virtual es `Γ = unión para s = 1..k de E(w^s) × {s − 1}`.
Una pila anidada de la sección 2 con pesos unitarios es una pila virtual. La pila virtual no pide que las filas vengan de un punto.

**Teorema 8.** Si existe una pila virtual, entonces:

1. `Γ` es un ideal de orden de monomios en 3 variables.
2. Todo elemento maximal de `Γ` tiene grado `n − 3`.
3. `Γ` tiene exactamente `h_i` elementos de grado `i`.

Por lo tanto el h-vector de `M` es una O-sucesión pura.

*Demostración.* Por el Lema 1, cada `E(w^s)` es un ideal de orden y sus maximales tienen grado `n − s − 2`.
Por el Lema 4 con peso 1, (V1) da `E(w^(s+1)) ⊆ E(w^s)`. Entonces `Γ` es un ideal de orden.
Un maximal de `Γ` a altura `s − 1` es maximal en `E(w^s)`. Su grado es `(n − s − 2) + (s − 1) = n − 3`.

Función generatriz. Sea `b_c` la cantidad total de partes iguales a `c`. Sea `d_s` la cantidad de partes de la fila `s`. Sea `D = Σ_s (d_s − 1)`.
El Lema 1 da la función generatriz de cada fila. Entonces

```
(1−y)³ gf(Γ) = (1−y) Σ_s y^(s−1) [1 − Σ_i y^(n−s−w^s_i) + (d_s − 1) y^(n−s)]
             = 1 − y^k − Σ_c b_c (y^(n−1−c) − y^(n−c)) + D (y^(n−1) − y^n).
```

Para `2 ≤ m ≤ n − 1`, el coeficiente de `y^(n−m)` es `b_m − b_(m−1) − [m = f]`.
La suma de todas las partes da `Σ_c c·b_c = Σ_s (n − s) = C(n,2) − C(f,2)`.
También `Σ_c c·B_c = Σ_L C(|L|,2) − C(f,2) = C(n,2) − C(f,2)`. Con (V2) sale `b_1 = B_1`.
Además `B_m − B_(m−1) = −λ_m + [m = f]`. Entonces el coeficiente de `y^(n−m)` es `−λ_m`.
`gf(Γ)` y `h_N` cumplen la fórmula del Lema 10 con los mismos `λ_m`. Los dos tienen grado a lo sumo `n − 3`. Entonces coinciden. ∎

**Corolario 8 (invariancia).** La conjetura de Stanley para `M = N*`, con `N` simple de rango 3, depende solo de `n` y de los tamaños de las rectas.
Si un espacio lineal cumple la conjetura, todo espacio lineal con los mismos tamaños de rectas la cumple.

Consecuencias inmediatas con el Teorema 4:

- Vale para el dual de todo plano proyectivo de orden potencia de primo, desarguesiano o no.
- Vale para el dual de todo espacio lineal con los tamaños de rectas de un espacio cíclico.

### Lema 11 (transición con desprendimiento)

Sea `w = (w_1, …, w_d)` una composición de `W`. Sea `E` un conjunto no vacío de índices. Sea `e` el mayor índice de `E`.
Armá `w'` así:

- reemplazá `w_i` por las dos partes `w_i − 1, 1`, para cada `i` de `E` distinto de `e`;
- reemplazá `w_e` por `w_e − 1`;
- borrá las partes nulas.

Entonces `w'` es una composición de `W − 1`. Todo corte de `w'` es un corte de `w`, o un corte de `w` menos 1.

*Demostración.* Sean `l_0 = 0 < l_1 < … < l_d = W` las sumas parciales de `w`.
Para `i < e`, la suma parcial de `w'` después del bloque `i` vale `l_i`. Para `i ≥ e` vale `l_i − 1`.
Todo corte de `w'` es uno de estos valores: `l_i` con `i < e`; `l_i − 1` con `i ∈ E`, `i < e`; `l_i − 1` con `e ≤ i ≤ d − 1`.
En cada caso `l_i` es un corte de `w`, porque `1 ≤ i ≤ d − 1`. ∎

Lectura: cada ladrillo de `E` pierde una unidad. Todos menos el último desprenden un ladrillo de tamaño 1. El total baja 1.
Con `E` de un solo elemento, un ladrillo pierde una unidad. Con ese elemento de tamaño 1, el ladrillo desaparece.

### Teorema 9 (cadenas)

Fijá una recta `L_0` de `K` puntos. Tomá `f = K` y `k = n − K`. Para `c ≥ 2` sea

```
𝔹_c = Σ_{L ≠ L_0} (|L| − c)^+ = B_c + B_(c+1) + … .
```

**Teorema 9.** Suponé que existen enteros `M_c(s) ≥ 0`, para `1 ≤ s ≤ k` y `c ≥ 2`, con:

- (a) `M_c(s) ≥ M_(c+1)(s)` y `M_c(s) ≥ M_c(s+1)`;
- (b) `M_(c−1)(s+1) ≥ M_c(s)` para `c ≥ 3` y `s < k`;
- (c) `Σ_s M_c(s) = 𝔹_c` para cada `c ≥ 2`;
- (d) `M_2(s) + Σ_{c≥2} M_c(s) ≤ n − s` para cada `s`;
- (e) `Σ_{c≥2} M_c(s) ≤ n − s − 2` para cada `s`.

Entonces existe una pila virtual. El h-vector de `M` es una O-sucesión pura.

`M_c(s)` cuenta las "cadenas" de tamaño `c` o más en la fila `s`. Una cadena es un ladrillo que persiste y solo se achica.

*Demostración.* Para `1 ≤ i ≤ M_2(1)` definí el tamaño de la cadena `i` en la fila `s`:

```
z_i(s) = 1 + cantidad de valores c ≥ 2 con M_c(s) ≥ i.
```

Por (a), `z_i(s+1) ≤ z_i(s)`. Por (b), `z_i(s+1) ≥ z_i(s) − 1`: si `z_i(s) = z ≥ 3`, entonces `M_(z−1)(s+1) ≥ M_z(s) ≥ i`.
La suma de los tamaños de las cadenas con `z_i(s) ≥ 2` vale `M_2(s) + Σ_{c≥2} M_c(s)`.
Sea `o(s) = n − s −` esa suma. Por (d), `o(s) ≥ 0`.

Fila 1: las cadenas en orden, con sus tamaños `z_i(1)`, y después `o(1)` partes iguales a 1.
Paso de la fila `s` a la fila `s + 1`. Sea `E` el conjunto de cadenas con `z_i(s+1) = z_i(s) − 1`.

- Si `E` no es vacío, aplicá el Lema 11 con `E`. Una cadena que llega a tamaño 1 pasa a ser una parte común.
- Si `E` es vacío, borrá una parte igual a 1. Existe: las cadenas no cambian, entonces `o(s) = o(s+1) + 1 ≥ 1`.

En los dos casos la fila nueva tiene total `n − s − 1`. Sus cadenas tienen tamaños `z_i(s+1)`. Las demás partes valen 1.
El Lema 11 da (V1). La fila `s` tiene `M_c(s) − M_(c+1)(s)` partes iguales a `c ≥ 2`. Por (c), el total es `𝔹_c − 𝔹_(c+1) = B_c`. Eso da (V2).
La fila `s` tiene `n − s − Σ_{c≥2} M_c(s)` partes. Por (e) son 2 o más. Aplicá el Teorema 8. ∎

**Corolario 9 (etiquetas y tablero).** Sea `L_0` una recta con la mayor cantidad de puntos. Sea `m_L = |L| − 1` para `L ≠ L_0`.
Sea `J = max m_L − 1`, con `J ≥ 1`. Sea `R_j = Σ_{L ≠ L_0} (m_L − j)^+` para `1 ≤ j ≤ J`.
Suponé que existen cadenas `t(1), t(2), …`. Cada cadena es una lista de etiquetas `t_1 ≥ t_2 ≥ … ≥ t_p`, enteros entre 1 y `k`, con `p ≤ J`. Condiciones:

- (E1) En cada cadena, `t_j > t_(j+1)`, salvo `t_j = t_(j+1) = k`.
- (E2) Para cada nivel `j`, la suma de las etiquetas `t_j` de todas las cadenas vale `R_j`.
- (E3) Para cada `s` entre 1 y `k`: (cantidad de etiquetas `≥ s`) + (cantidad de etiquetas `t_1 ≥ s`) `≤ n − s`.

Entonces el h-vector de `M` es una O-sucesión pura.

La etiqueta `t_j` es la última fila donde la cadena tiene tamaño `j + 1` o más.
El Teorema 9 ordena las cadenas por tamaño en cada fila. Esas cadenas pueden no coincidir con las listas de etiquetas. La prueba solo usa los números `M_c(s)`.
El **tablero** tiene `K` filas de largo `k` y una fila de cada largo `k − 1, k − 2, …, 1`. Tiene `n − s` filas de largo `≥ s`.
(E3) vale si cada etiqueta ocupa una fila propia del tablero, de largo mayor o igual, y cada etiqueta `t_1` ocupa dos filas.

*Demostración.* Sea `M_c(s)` la cantidad de cadenas con `t_(c−1) ≥ s`. (a) sale de `t_(c−1) ≥ t_c`.
(b): si `t_(c−1) ≥ s`, entonces `t_(c−2) > t_(c−1) ≥ s`, o `t_(c−2) = k ≥ s + 1`. (c): `Σ_s M_c(s) = R_(c−1) = 𝔹_c`. (d) es (E3).
(e): sea `a` la cantidad de cadenas con `t_1 ≥ s`. Si `a ≥ 2`, (d) da (e). Si `a = 1`, la suma de (e) vale a lo sumo `J ≤ K − 2 ≤ n − s − 2`. Si `a = 0`, vale 0. ∎

Dos ejemplos del Corolario 9:

- Una sola cadena con etiquetas `t_j = R_j`. Sirve si `R_1 ≤ k`, es decir `Σ_{L ≠ L_0} (|L| − 2)^+ ≤ n − K`.
- Una cadena por recta, con etiquetas `(m_L − 1, m_L − 2, …, 1)`. Sirve si `Σ_{L ≠ L_0, |L| ≥ 3} (|L| − 1) ≤ n − 1`.

### Algoritmo G (regla voraz)

Datos: `K`, `k` y los valores `m_L`. Estado: necesidades `ν_j` (al inicio `R_j`), cuentas `q_j` (al inicio 0), lista de cadenas y una marca "abierta".
Recorré las filas del tablero de la más larga a la más corta. Para cada fila, de largo `v`:

1. Si la marca está puesta: creá una cadena nueva con etiqueta `t_1 = min(v, ν_1)`. Restá `t_1` de `ν_1`. Sumá 1 a `q_1`. Sacá la marca.
2. Si no: elegí el nivel `j` de mayor necesidad `ν_j > 0` entre los niveles disponibles. El nivel 1 está disponible si `ν_1 > 0`. El nivel `j ≥ 2` está disponible si `q_j < q_(j−1)`. Ante un empate, elegí el nivel menor. Si no hay nivel disponible, saltá la fila.
3. Si `j = 1`: poné la marca. Esta fila es la segunda fila de la etiqueta `t_1` de la cadena siguiente.
4. Si `j ≥ 2`: sea `p` la etiqueta de nivel `j − 1` de la cadena `q_j + 1`. La etiqueta nueva es `min(v, ν_j, p − 1)`. Excepción: si `p = k` y `v = k`, es `min(v, ν_j)`. Si la etiqueta es positiva, agregala a esa cadena, restala de `ν_j` y sumá 1 a `q_j`. Si no es positiva, la fila se pierde y el estado no cambia.

El algoritmo **termina bien** si al final todas las necesidades valen 0 y la marca no está puesta.

**Proposición G.** Si el Algoritmo G termina bien, sus cadenas cumplen (E1), (E2) y (E3). Entonces el h-vector de `M` es una O-sucesión pura.

*Demostración.* El paso 4 agrega el nivel `j` a la cadena `q_j + 1 ≤ q_(j−1)`. Esa cadena ya tiene el nivel `j − 1` y no tiene el nivel `j`.
El tope `p − 1` da (E1). Las necesidades nulas dan (E2).
Cada etiqueta usa una fila propia, de largo mayor o igual. La etiqueta `t_1` usa dos filas: la del paso 3 y la del paso 1. La primera es al menos tan larga como la segunda. Eso da (E3). ∎

### Teorema 10 (asistido por computadora)

**Lema 12 (admisibilidad).** Sea `L_0` una recta con la mayor cantidad `K` de puntos. Sean `K_1 ≥ K_2 ≥ …` los tamaños de las demás rectas de 3 puntos o más. Entonces:

- `K_i ≤ K`;
- `Σ_i C(K_i, 2) ≤ C(n,2) − C(K,2)`, y la diferencia es la cantidad de rectas de 2 puntos;
- (condición diagonal) `Σ_i (K_i − i)^+ ≤ n − K`.

*Demostración.* Cada par de puntos está en una sola recta. Eso da la segunda línea.
La recta `i` tiene al menos `K_i − 1` puntos fuera de `L_0`. Cada recta anterior le saca a lo sumo uno. Le quedan al menos `K_i − i` puntos nuevos fuera de `L_0`. Hay `n − K` puntos fuera de `L_0`. ∎

Un multiconjunto de tamaños es **admisible** para `(n, K)` si cumple las tres condiciones del Lema 12.

**Teorema 10.** El Algoritmo G termina bien en estos casos:

1. Todo multiconjunto admisible con `4 ≤ n ≤ 29`. Son 38.544.255 multiconjuntos. De ellos, 351 son vacíos: ninguna otra recta tiene 3 puntos. Ahí no corre el algoritmo y sirve la pila de unos.
2. Los parámetros de todo diseño `2-(v, m, 1)` con `m ≥ 3` y `v ≤ 1000` que cumplen las condiciones de divisibilidad y la cota de Fisher. Son 1.035 juegos de parámetros.
3. Los parámetros de los planos proyectivos y afines de orden `q`, para todo `q` entre 2 y 64. Son 125 casos.

En el punto 1 con `n ≤ 25` (3.926.676 casos) y en los 171 juegos del punto 2 con `v ≤ 200`, el script arma además la pila y verifica `Γ` completo. En el resto, el script verifica (E1), (E2) y (E3) de forma directa. Eso incluye los 34.617.579 casos del punto 1 con `26 ≤ n ≤ 29`.

**Corolario 10.**

1. La conjetura de Stanley vale para toda matroide de corrango 3 con a lo sumo 29 elementos cuyo dual es simple.
2. La conjetura vale para el dual de todo diseño `2-(v, m, 1)` con `v ≤ 1000`. Vale para el dual de todo plano proyectivo o afín de orden a lo sumo 64, exista o no una construcción algebraica.

*Demostración del Corolario.* Con rango 3, `N` es un espacio lineal con `K ≤ n − 1`. Si `K = 2`, todas las filas de unos forman una pila virtual. Si `K ≥ 3` y ninguna otra recta tiene 3 puntos, pasa lo mismo.
En otro caso el Lema 12 da un multiconjunto admisible. El Teorema 10 y la Proposición G terminan la prueba.
La parte 2 usa el Corolario 8: solo importan `v` y `m`. Un diseño `2-(v, m, 1)` cumple la divisibilidad y la cota de Fisher. ∎

Método de cómputo y controles:

- `virtual_greedy.py` enumera los multiconjuntos admisibles y corre el Algoritmo G.
- Para cada caso arma las filas de la pila con el Lema 11. Chequea (V1). Arma `Γ`. Verifica el ideal de orden, la pureza y la función de Hilbert contra el h-vector del Lema 10. El verificador es `virtual_check.py`.
- La fórmula del Lema 10 coincide con el h-vector por definición en 69 espacios lineales al azar de hasta 11 puntos.
- `virtual_labels.py` corre el Algoritmo G en los casos grandes y verifica (E1), (E2) y (E3) con código separado del algoritmo.
- Segundo método: programación entera sobre las condiciones del Teorema 9 (`virtual_enum.py`, solver HiGHS de SciPy). Da solución en todo multiconjunto admisible con `n ≤ 21`. Cada solución pasa el mismo verificador.

### Conjetura H y límites del Algoritmo G

**Conjetura H.** Para todo espacio lineal de rango 3 y toda recta mayor `L_0`, existen enteros `M_c(s)` con las condiciones (a)–(e) del Teorema 9.

La Conjetura H implica la conjetura de Stanley para toda matroide de corrango 3 con dual simple.

**El Algoritmo G no alcanza para probarla. Falla en algunos espacios lineales.** El revisor encontró estos casos:

- Un espacio real de 45 puntos: `PG(2,11)` restringido a 4 rectas concurrentes. Tiene 4 rectas de 12 puntos y 121 rectas de 4 puntos. `K = 12`, `k = 33` y `R = (272, 148, 24, 21, 18, 15, 12, 9, 6, 3)`.
- Un espacio real de 60 puntos: 5 rectas en posición general de un plano de orden 13.
- Un multiconjunto admisible de 34 puntos, que no viene de un espacio real.

Mecanismo en el caso de 45 puntos. El nivel 3 necesita 24 y entra cuando la fila mide 23. Toma 23 y le queda 1. El nivel 4 necesita 21, toma 20 y le queda 1.
El nivel 3 pone su etiqueta 1 en la cadena 2. El nivel 4 necesita esa misma cadena. El tope `p − 1` vale 0. Las filas siguientes se pierden.
La causa es el orden estricto (E1). No es la holgura: ese caso tiene holgura 124 y 44 filas.

En el caso de 45 puntos, las condiciones (a)–(e) sí tienen solución entera. La programación entera la encuentra y la pila pasa la verificación completa (`contraejemplo_G.py`).
El revisor verificó lo mismo en el caso de 60 puntos. Ningún lema, teorema o corolario de esta sección cae.

Evidencia de la Conjetura H:

- Teorema 10: 38.544.255 multiconjuntos admisibles, 1.035 juegos de parámetros de diseños y 125 planos. El Algoritmo G termina bien en todos.
- El revisor obtuvo el mismo resultado con su propia implementación del Algoritmo G en todos los multiconjuntos admisibles con `n ≤ 29`.
- Programación entera: solución en todo multiconjunto admisible con `n ≤ 21`, y en 2.500 multiconjuntos admisibles al azar de hasta 25 puntos, densos y ralos (`virtual_dc.py`).
- Programación entera: solución verificada en las 4 distribuciones reales distintas, de 45 a 48 puntos, donde el revisor guardó fallas del Algoritmo G (`virtual_fallas.py`).
- El revisor buscó fallas del Algoritmo G en 1.448.371 espacios reales. Encontró 2.587. Todas tienen 45 puntos o más.
- En parámetros de planos proyectivos de orden `q ≤ 40` y `q = 50, 64, 81, 100, 128`, el algoritmo termina con filas de sobra. El sobrante crece como `q` aproximadamente.

Por qué el Algoritmo G acierta casi siempre. La holgura del tablero es `área − (2R_1 + R_2 + … + R_J)`. Vale la cantidad de rectas distintas de `L_0`.
Por el teorema de de Bruijn y Erdős, un espacio lineal de rango 3 tiene al menos `n` rectas. Entonces la holgura es al menos `n − 1`, la cantidad de filas del tablero.
En el modelo continuo, los niveles con mayor necesidad comparten por igual las filas de cada largo. El nivel `j` recibe filas de largo hasta `ℓ_j`, con

```
ℓ_j² − ℓ_(j+1)² = 2 (j+1) (R_j − R_(j+1)),      ℓ_1² / 2 = 2R_1 + R_2 + … + R_J.
```

Ese reparto llena el tablero sin desperdicio. La regla "mayor necesidad primero" lo imita con enteros.
Faltan dos cosas para una demostración: una regla que respete siempre el orden estricto (E1), y una cota del desperdicio del final.

Otros modelos probados (sin teorema propio):

- Transiciones unitarias (`virtual_u.py`): cada paso achica un solo ladrillo. Equivale a una partición plana con sumas de filas y columnas dadas. Falla para algunos `f`.
- Filas ordenadas con cambios alternados (`virtual_sa.py`): sirve en todo el catálogo de hasta 10 puntos.
- El promedio de las pilas reales sobre todos los órdenes de borrado cumple las condiciones del Teorema 9 con números reales. No da por sí solo una solución entera.
- Las condiciones del Teorema 9 equivalen a un patrón de Gelfand–Tsetlin con sumas diagonales `R_j` y una cota de capacidad.

Límites de esta sección:

- Vale solo con pesos unitarios. El caso con clases paralelas en `N` no está cubierto.
- La Conjetura H no está demostrada. El Algoritmo G falla en espacios reales desde 45 puntos. La sección 12 da una regla mejor: el Algoritmo D.
- La regla voraz ascendente (filas de la más corta a la más larga) falla en planos de orden 4 o más.
- Ningún humano revisó esta sección.

## 12. Algoritmo D: teoremas sin cómputo (27 de noviembre de 2026)

Esta sección vale para pesos unitarios, igual que la sección 11. Usa el Corolario 9.
El Algoritmo D reemplaza al Algoritmo G. Sus teoremas no dependen de la computadora.
Las demostraciones completas están en `ALGORITMO_D.md`. Esta sección da los enunciados y la idea de cada prueba.
Correspondencia: el Teorema 11 es el Teorema A* de ese archivo. La Proposición S2 tiene el mismo nombre. El Teorema 12 es su Teorema B*. El Teorema 13 es su Teorema C. El Teorema 14 es su Teorema E.

Estado de revisión. Un agente revisor independiente leyó las secciones 1 a 5 de `ALGORITMO_D.md` y rehízo el código. No encontró errores.
Esas secciones prueban dos criterios más débiles (Teoremas A y A′), el Teorema 13 y una versión más débil del Teorema 12.
La sección 9 de ese archivo es posterior. Contiene la Proposición S2, el Teorema 11 en su forma actual, la cota actual del Teorema 12 y el Teorema 14.
Un segundo agente revisor leyó la sección 9 y escribió un motor propio del algoritmo. No encontró errores ni huecos.
Ningún humano revisó nada.

### Notación

`L_0`, `K`, `k = n − K`, `m_L`, `J` y `R_j` son los del Corolario 9. Además:

- `β_j`: cantidad de rectas `L ≠ L_0` con `m_L ≥ j + 1`, para `0 ≤ j ≤ J`. Son las rectas con `j + 2` puntos o más.
- `b = β_0`: cantidad de rectas distintas de `L_0`.

Vale `β_0 ≥ β_1 ≥ … ≥ β_J ≥ 1`. Vale `R_j = β_j + β_(j+1) + … + β_J`.
Todo espacio lineal de rango 3 cumple tres hechos:

- (F1) `Σ_(j=0..J) (j+1) β_j = kK + C(k,2)`. Los dos lados cuentan los pares de puntos que no están los dos en `L_0`.
- (F2) `b ≥ n − 1`. Es el teorema de de Bruijn y Erdős.
- (F3) `J ≤ K − 2` y `J ≤ k − 1`. Una recta `L ≠ L_0` tiene al menos `m_L` puntos fuera de `L_0`.

Por (F1), el área del tablero menos `2R_1 + R_2 + … + R_J` vale `b`.

### El algoritmo

Estado: necesidades `ν_1, …, ν_J` (al inicio `ν_j = R_j`). El conjunto de filas libres (al inicio, todo el tablero). Un entero `p` (al inicio `p = J`).
Los niveles `1, …, p` están **activos**. `|f|` es el largo de la fila `f`.

Repetí rondas mientras `p ≥ 1`:

1. Ordená las filas libres por largo decreciente: `f_0, f_1, f_2, …`. La fila `f_i` se ofrece al nivel `i`.
2. Sea `q` el mayor índice `≤ p` tal que, para todo `i` entre 1 y `q`, la fila `f_i` existe y `ν_i ≥ |f_i|`. Si el nivel 1 no cumple, `q = 0`.
3. Etiquetas **regulares**. Si `q ≥ 1`: el nivel `i` recibe la etiqueta `|f_i|`, para `i = 1, …, q`. Restá `|f_i|` de `ν_i`. Sacá las filas `f_0, …, f_q`. La fila `f_0` es la segunda fila de la etiqueta de nivel 1.
4. **Salidas**. Para `i = q+1, …, p`, en ese orden: sea `ρ_i = ν_i` el **resto**. Si `ρ_i ≥ 1`, el nivel `i` recibe la etiqueta **final** `ρ_i`. Sacá la menor fila libre de largo `≥ ρ_i`. Si `i = 1`, sacá las dos menores. Poné `ν_i = 0`.
5. La cadena de la ronda tiene las etiquetas regulares y después las finales. Poné `p = q`.

El algoritmo **termina bien** si en cada ronda pasan dos cosas:

- los restos cumplen `ρ_i > ρ_(i+1)`, o `ρ_i = ρ_(i+1) = 0`, para `q < i < p`;
- el paso 4 encuentra cada fila que busca.

**Proposición D.** Si el Algoritmo D termina bien, sus cadenas cumplen (E1), (E2) y (E3). Entonces el h-vector de `M` es una O-sucesión pura.

*Demostración.* (E2): cada nivel recibe etiquetas hasta que su necesidad vale 0.
(E1), parte regular: `|f_1| ≥ … ≥ |f_q|`. Dos filas distintas de igual largo miden `k`.
(E1), parte final: si `ρ_(q+1) ≥ 1` y `q ≥ 1`, la fila `f_(q+1)` existe. Si no, el paso 4 fallaría.
El nivel `q + 1` no cumple el paso 2. Entonces `ρ_(q+1) < |f_(q+1)| ≤ |f_q|`. Los restos siguientes decrecen. Un resto nulo no da etiqueta, y los siguientes son nulos.
(E3): cada etiqueta tiene una fila propia, de largo mayor o igual. La etiqueta de nivel 1 tiene dos. Aplicá el Corolario 9. ∎

Diferencias con el Algoritmo G. Todos los niveles arrancan activos. Cada ronda arma una cadena con filas consecutivas.
Un nivel sale cuando su necesidad es menor que su fila. Paga el resto con una fila de largo casi exacto. Los niveles profundos salen primero.
Ningún nivel deja una etiqueta chica en una cadena que otro nivel necesita. Ese era el defecto del Algoritmo G.

Ejemplo. Plano proyectivo de orden 3: `K = 4`, `k = 9`, `R = (24, 12)`. El Algoritmo D da las cadenas `(9, 9)`, `(8, 3)`, `(6)`, `(1)`.

### Teorema 11 (criterio)

Sea `1 ≤ j ≤ J − 1` con `R_(j+1) ≥ k`. Sea `ĉ_j` el mayor entero `c ≥ 0` con `k + c + (j+2)·C(c, 2) ≤ R_(j+1)`.
Sea `e_j = min( ⌊(n−1)/(j+2)⌋ − 1 , ĉ_j )`. Depende solo de los datos.

**Teorema 11.** Suponé (F1) y (F3). Suponé además:

- (S2) `⌊k/2⌋ + (J−1)(J+2)/2 ≤ b`;
- (S1*) para cada `j` con `1 ≤ j ≤ J − 1`: `R_(j+1) ≤ k`, o `e_j + (J − j) ≤ β_j`.

Entonces el Algoritmo D termina bien.

**Proposición S2.** Todo espacio lineal de rango 3 con `J ≥ 1` cumple (S2).

Entonces, en un espacio lineal de rango 3, la condición (S1*) sola alcanza.
La Proposición S2 usa la cota de Stanton y Kalbfleisch: `b ≥ K² k / (K + k − 1)`. Su prueba ocupa cinco líneas y está en `ALGORITMO_D.md`.

Idea de la prueba del Teorema 11. Una fila **reservada** es una fila sacada en el paso 4. La prueba tiene cinco piezas:

- Orden de consumo. El paso 3 saca siempre las filas libres más largas. Entonces una fila no libre, más corta que una fila libre, está reservada.
- Identidad de área. Al inicio de cada ronda, el área libre vale `2ν_1 + ν_2 + … + ν_p + b − W`. `W` es el **desperdicio**: largo de las filas sacadas, menos lo pagado.
- Cota del desperdicio. Mientras el nivel 1 está activo, `W ≤ ⌊k/2⌋ + C(J, 2)`. Con (S2), el primer nivel que sale tiene una fila libre.
- Diferencias. `ν_j − ν_(j+1)` vale `β_j` al inicio. Baja solo en las rondas donde el nivel `j + 1` recibe una fila de largo menor que `k`. Baja 1, más la cantidad de filas reservadas intermedias.
- Cota de vida. Esas rondas son a lo sumo `e_j`. Cada una saca `j + 2` filas, y las etiquetas del nivel `j + 1` suman a lo sumo `R_(j+1)`.

Con (S1*), el intervalo entre dos restos consecutivos tiene más largos que filas reservadas. Entonces cada resto tiene una fila libre propia.
Un argumento de intercambio muestra que el paso 4 encuentra esas filas.

Historia. `ALGORITMO_D.md` prueba primero dos criterios más débiles, los Teoremas A y A′. El Teorema 11 los contiene.

### Teorema 12 (régimen ralo)

**Teorema 12.** El Algoritmo D termina bien en todo espacio lineal de rango 3 con `k > (J−1)(J−2) + (J − 1/2)²/6`.
En particular, termina bien si `6n ≥ 7K² − 41K + 79`. `K` es el tamaño de la recta mayor.

Idea de la prueba. La Proposición S2 da (S2). Para (S1*): `R_(j+1) ≤ (J − j) β_j`.
Si (S1*) fallara, la definición de `ĉ_j` daría `k ≤ (J−1)(J−2) + (J − 1/2)²/6`. Eso contradice la hipótesis.
La segunda frase usa `J ≤ K − 2`.

Menor `n` cubierto para cada `K`: todo `n` si `K ≤ 4`; 9 si `K = 5`; 15 si `K = 6`; 23 si `K = 7`; 34 si `K = 8`; 47 si `K = 9`; 62 si `K = 10`; 100 si `K = 12`.
La cota crece como `7K²/6`.

### Teorema 13 (muchas rectas largas)

**Teorema 13.** Suponé (F1), (F2) y (F3). Si `J = 1`, el Algoritmo D termina bien.
Si `J ≥ 2`, `k ≥ J² − J − 4` y `β_(J−1) ≥ ⌊(n−1)/3⌋ + 2J − 4`, el Algoritmo D termina bien.

`β_(J−1)` cuenta las rectas distintas de `L_0` con al menos `J + 1` puntos. La prueba verifica las hipótesis del Teorema 11.

El Teorema 13 cubre tres familias. Las cuentas están en `ALGORITMO_D.md`.

- **Diseños.** Los parámetros de todo diseño `2-(v, m, 1)` con `m ≥ 3` y `v > m`. Ahí `β_j = b ≥ n − 1` para todo `j`, por la cota de Fisher.
- **Planos pinchados y extendidos.** Un plano proyectivo de orden `q ≥ 3` menos `s` puntos de una recta, con `0 ≤ s ≤ q − 1`. Un plano afín de orden `q ≥ 3` más `s` puntos impropios, con `1 ≤ s ≤ q + 1`.
- **Rectas concurrentes.** La restricción de un plano proyectivo de orden `q ≥ 2` a `c` rectas concurrentes, con `3 ≤ c ≤ q + 1`. Esta familia usa el Teorema 11 de forma directa. El caso `q = 11`, `c = 4` es el espacio de 45 puntos donde falla el Algoritmo G.

### Teorema 14 (a lo sumo una recta larga)

**Teorema 14.** El Algoritmo D termina bien en todo espacio lineal de rango 3 con `J ≤ 4`.

`J ≤ 4` dice: toda recta distinta de `L_0` tiene a lo sumo 6 puntos. `L_0` puede tener cualquier tamaño.

Idea de la prueba. La condición diagonal del Lema 12 da `R_(j+1) ≤ k + C(β_(j+1) − j − 1, 2)`.
Con esa cota, (S1*) vale para todo `j ≥ (J − 2)/2`. Si `J ≤ 4`, eso cubre todo `j`.

### Corolario 15 (conjetura de Stanley)

**Corolario 15.** Sea `M` una matroide de corrango 3 cuyo dual `N` es simple. Sea `K` el tamaño de la recta mayor de `N`.
La conjetura de Stanley vale para `M` en cada uno de estos casos:

1. `6n ≥ 7K² − 41K + 79`.
2. Toda recta de `N`, salvo quizás una, tiene a lo sumo 6 puntos.
3. `K ≤ 8`: ninguna recta de `N` tiene 9 puntos o más.
4. `N` es un diseño `2-(v, m, 1)`, es decir un sistema de Steiner `S(2, m, v)`. Incluye todo plano proyectivo y todo plano afín, de cualquier orden, desarguesiano o no.
5. `N` es un plano pinchado o extendido del Teorema 13.
6. `N` es la restricción de un plano proyectivo a `c ≥ 3` rectas concurrentes.

*Demostración.* Si ninguna recta distinta de `L_0` tiene 3 puntos, sirve la pila de unos (Corolario 10).
En otro caso, los Teoremas 12, 13 y 14 y la Proposición D dan los puntos 1, 2, 4, 5 y 6.
Punto 3: `K ≤ 8` da `J ≤ 6`. Si `J ≤ 4`, vale el punto 2. Si `J = 5`, el Teorema 12 cubre `k ≥ 16`. Si `J = 6`, cubre `k ≥ 26`.
En los casos restantes `n ≤ 33`. El Teorema 10 cubre `n ≤ 29`. Si `30 ≤ n ≤ 33`, vale `J = 6` y `K = 8`: lo cubre la corrida de abajo. ∎

El punto 3 usa la computadora solo si `J ≥ 5`: una segunda recta tiene 7 puntos o más. Los otros puntos no usan la computadora.
El punto 4 mejora el Corolario 10: saca las cotas `v ≤ 1000` y orden `≤ 64`.
El punto 2 mejora el Teorema 6, que pedía rectas de a lo sumo 4 puntos.

Corrida con `K = 8`: el Algoritmo D termina bien en los 44.305.124 multiconjuntos admisibles con `30 ≤ n ≤ 33`. El script chequea (E1), (E2) y (E3) en cada caso. Registro: `logs/virtual_d_k8_30_33.log`.

### Verificación por computadora

Los teoremas de esta sección no dependen de estas corridas. Las corridas controlan los enunciados.

- `virtual_d.py` es una implementación propia del Algoritmo D. Coincide con la del autor en los 195.101 multiconjuntos admisibles con `4 ≤ n ≤ 20`. En todos arma la pila y verifica `Γ` completo.
- La misma verificación completa pasa en las 4 distribuciones reales de 45 a 48 puntos donde falla el Algoritmo G, en planos de orden hasta 8 y en 11 diseños de hasta 66 puntos.
- El autor corrió el Algoritmo D con chequeo de (E1), (E2) y (E3) en los 361.524 admisibles con `n ≤ 21`, en `K = 5` con `22 ≤ n ≤ 36` (1.262.974 casos) y en `K = 6` con `22 ≤ n ≤ 33` (4.979.211 casos). También en planos de orden hasta 30, 171 juegos de parámetros de diseños, 364 familias reales y 1.500 admisibles al azar de hasta 427 puntos. No hubo fallas.
- `agente_prueba/teoremaA.py` chequea los lemas en cada ronda: 105.227 admisibles con `8 ≤ n ≤ 19`, 364 familias y 5.000 casos al azar.
- El revisor reimplementó el algoritmo. Chequeó los lemas en 2.074.071 datos exhaustivos y 1.500.000 al azar. No halló violaciones ni contraejemplos.
- `virtual_d_hip.py` controla el Teorema 11, la Proposición S2 y el Teorema 14. En 120.000 datos al azar con (F1) y (F3), 89.211 cumplen (S2) y (S1*): el Algoritmo D termina bien en todos. En 1.728 de ellos (S2) vale con igualdad. Sin las hipótesis, el Algoritmo D falla en 1.218.
- El mismo script recorre los 1.053 datos de área hasta 40, sin contraejemplos. Verifica la Proposición S2 en 1.081.278 ternas `(K, k, J)` con `K ≤ 45`.
- Admisibles con (F2) y la cota de Stanton y Kalbfleisch, `6 ≤ n ≤ 18`: el Teorema 11 cubre los 46.251 casos. Con los criterios anteriores quedaban casos sin cubrir desde `n = 16`.
- Revisor de la sección 9 (`revision/seccion9/`): motor propio que chequea cada hecho en cada ronda. 634.113 datos exhaustivos de área hasta 140 y 600.000 al azar hacia los bordes de (S2) y (S1*): sin contraejemplos. 405.861 espacios lineales reales: el Lema SK, la Proposición S2, el Lema F4 y los Teoremas B* y E no fallan.

### Conjetura D

**Conjetura D.** El Algoritmo D termina bien en todo espacio lineal de rango 3.

La Conjetura D implica la Conjetura H. Entonces implica la conjetura de Stanley para toda matroide de corrango 3 con dual simple.

Qué falta para demostrarla. Queda un solo hueco: los pares `j < (J − 2)/2` con `R_(j+1) > k` y `β_j < e_j + (J − j)`.
Ese hueco pide `k ≤ (J−1)(J−2) + (J − 1/2)²/6` y `J ≥ 5`. Es el régimen denso: una segunda recta con más de `√(6k/7)` puntos, aproximadamente.
La condición (S1*) no es necesaria. El revisor halló 754 espacios lineales reales donde no vale. El Algoritmo D termina bien en todos.
En toda prueba hecha con datos admisibles, el Algoritmo D termina bien.
Rango pendiente: `J ≥ 5`, `K ≥ 9`, `n ≥ 30` y `6n < 7K² − 41K + 79`.

### Límites de esta sección

- Vale solo con pesos unitarios. El caso con clases paralelas en `N` no está cubierto.
- La Conjetura D no está demostrada. Los teoremas cubren el régimen ralo y las familias con muchas rectas largas.
- Ningún humano revisó esta sección.

## 13. Reproducción

Ejecutá los comandos desde la carpeta `stanley`.

Método 1 (sin z3). El caso de 9 puntos tarda unos 15 minutos por parte.

```bash
c++ -O2 -std=c++17 -o revision/domlabel revision/domlabel.cpp
```

```bash
for m in 4 5 6 7 8; do ./revision/domlabel $m; done
```

```bash
for k in 0 1 2 3; do ./revision/domlabel 9 4 $k; done
```

Método 2 (z3) y verificación de certificados.

```bash
python3 catalog3.py 10
```

```bash
for m in 3 4 5 6 7 8; do python3 cegar_all.py $m; done
```

```bash
python3 verify_cert.py logs/cert_m3_0_1.json logs/cert_m4_0_2.json logs/cert_m5_0_4.json logs/cert_m6_0_9.json logs/cert_m7_0_23.json logs/cert_m8_0_68.json
```

Pesos unitarios, cruce de conteos y evidencia.

```bash
python3 unit_all.py 10
```

```bash
python3 autcount.py 9
```

```bash
./evidencia.sh
```

Teoremas 3, 4, 5 y 6 y Conjetura S (sección 9).

```bash
python3 teo_pesos.py super 1500 1
```

```bash
python3 teo_pesos.py ciclico
```

```bash
python3 teo_dos_rectas.py 1500 1
```

```bash
python3 teo_cuatro.py 1500 1
```

Teorema 7 (sección 10).

```bash
python3 copaving.py 800 2
```

```bash
python3 copaving_counts.py 12 3500
```

```bash
python3 copaving_dual.py 12 3500
```

Sección 11: Algoritmo G sobre todos los multiconjuntos admisibles, con verificación completa. Los casos de 24 y 25 puntos tardan varias horas en total.

```bash
python3 virtual_greedy.py 4 25
```

Sección 11: parámetros de diseños.

```bash
python3 virtual_designs.py 200
```

```bash
python3 virtual_labels.py disenos 1000
```

```bash
python3 virtual_labels.py planos 64
```

Sección 11: multiconjuntos admisibles de 26 a 29 puntos, con chequeo de etiquetas. Tarda varias horas.

```bash
python3 virtual_labels.py admisibles 26 29
```

Sección 11: segundo método, con programación entera (necesita SciPy).

```bash
for n in 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21; do python3 virtual_enum.py resolver $n; done
```

Sección 11: controles, evidencia de la Conjetura H y contraejemplo al Algoritmo G.

```bash
python3 virtual_check.py 300 1
```

```bash
python3 virtual_greedy_stats.py 20000 1
```

```bash
python3 virtual_margin.py 6 17
```

```bash
python3 contraejemplo_G.py
```

Sección 12 (Algoritmo D). El primer comando verifica la pila completa en los casos donde falla el Algoritmo G, en planos y en diseños.
El segundo verifica la pila completa en todo multiconjunto admisible de hasta 20 puntos. El tercero cubre `K = 8` con `30 ≤ n ≤ 33` y 6 procesos.
Los cuatro siguientes controlan el Teorema 11, la Proposición S2 y el Teorema 14.
Los tres últimos son del autor del algoritmo: hipótesis de los corolarios, lemas en cada ronda y datos adversarios.

```bash
python3 virtual_d.py casos
```

```bash
python3 virtual_d.py completo 4 20
```

```bash
python3 virtual_d.py kpar 8 30 33 6
```

```bash
python3 virtual_d_hip.py azar 1 60000
```

```bash
python3 virtual_d_hip.py chico 40
```

```bash
python3 virtual_d_hip.py sk 45
```

```bash
python3 virtual_d_hip.py adm 6 18
```

```bash
python3 agente_prueba/corolarios.py
```

```bash
python3 agente_prueba/teoremaA.py adm 8 19
```

```bash
python3 agente_prueba/adversario.py 1 300000
```

```bash
python3 sortedstack.py catalogo 10
```

```bash
python3 hardcases.py 300000
```

Archivos principales:

- `nested.py`: búsqueda de pilas anidadas.
- `nested_check.py`: verificación del multicomplejo contra el h-vector.
- `cegar.py` y `cegar_all.py`: prueba para todos los pesos con z3.
- `verify_cert.py`: verificación independiente de certificados.
- `domstack.py` y `domall.py`: pilas por dominancia en Python.
- `revision/domlabel.cpp`: prueba sin z3 sobre espacios etiquetados.
- `revision/prueba_sin_z3.py`: prueba sin z3 escrita por el revisor.
- `catalog3.py`: catálogo de matroides simples de rango 3.
- `unit_all.py`: verificación con pesos unitarios de todo el catálogo.
- `autcount.py`: cruce de conteos con automorfismos.
- `threeway.py` y `threeway_check.py`: pilas en tres direcciones y su verificación.
- `teo_pesos.py`: construcciones de los Teoremas 3 y 4 y su verificación.
- `teo_dos_rectas.py`: construcción del Teorema 5 y su verificación.
- `teo_cuatro.py`: construcción del Teorema 6 y su verificación.
- `virtual_check.py`: verificador independiente de pilas virtuales (ideal de orden, pureza, función de Hilbert) y h-vector por tamaños.
- `virtual_greedy.py`: Algoritmo G, enumeración de multiconjuntos admisibles y verificación completa.
- `virtual_enum.py` y `virtual_c.py`: condiciones del Teorema 9 por programación entera y armado de filas con el Lema 11.
- `virtual_designs.py`: Algoritmo G en parámetros de diseños, con verificación completa.
- `virtual_labels.py`: Algoritmo G en casos grandes, con chequeo directo de (E1), (E2) y (E3).
- `virtual_margin.py`, `virtual_greedy_stats.py`, `virtual_dc.py`, `virtual_kmin.py` y `virtual_fail.py`: evidencia de la Conjetura H y límites del Algoritmo G.
- `contraejemplo_G.py`: espacio real de 45 puntos donde el Algoritmo G falla y el Teorema 9 tiene solución.
- `virtual_fallas.py`: resuelve el Teorema 9 en los espacios reales donde el Algoritmo G falla.
- `ALGORITMO_D.md`: demostraciones completas de la sección 12 (Algoritmo D, lemas, Teoremas A, A′, B y C).
- `virtual_d.py`: implementación propia del Algoritmo D. Enumera multiconjuntos admisibles, arma la pila y verifica el multicomplejo completo.
- `virtual_d_hip.py`: controles numéricos del Teorema 11, la Proposición S2 y el Teorema 14.
- `revision/algoritmo_D/` y `revision/seccion9/`: código de los dos revisores de `ALGORITMO_D.md`.
- `agente_prueba/`: código y registros del autor del Algoritmo D. `teoremaA.py` chequea cada lema en cada ronda. `corolarios.py` chequea las hipótesis de los corolarios.
- `logs/virtual_d_*.log`: registros de la sección 12.
- `revision/seccion11/`: código y registros del revisor de la sección 11.
- `virtual_u.py`, `virtual_sa.py`, `virtual_rrup.py`: otros modelos de pila virtual (transiciones unitarias, filas ordenadas, regla ascendente).
- `logs/virtual_greedy_*.log`, `logs/virtual_enum_*.log` y `logs/virtual_designs_200.log`: registros de la sección 11.
- `copaving.py`: construcción por coloreo del Teorema 7 y su verificación.
- `copaving_counts.py`: tabla exacta de las condiciones de conteo del Lema 9, con la cota (L8) sola.
- `copaving_dual.py`: la misma tabla con las cotas (L8), (D1) y (D2), y las desigualdades del Lema 9 con racionales exactos.
- `seqsearch.py`, `heavyfirst.py`, `sts_test.py` y `domline2.py`: pruebas de las conjeturas parciales y de las reglas descartadas.
- `sortedstack.py` y `hardcases.py`: búsqueda de pilas ordenadas por tamaño (Conjetura S).
- `lexbig.py`, `greedybig.py`, `alivegreedy.py`, `unittrans.py` y `domheavy.py`: pruebas de las reglas descartadas.
- `logs/cert_m*.json`: certificados de z3.
- `logs/domlabel_3_8.log` y `logs/domlabel9_*.log`: salida del método 1.
- `logs/verify_m3_8.log`: salida de la verificación de certificados.
- `logs/evidencia/`: registros de las pruebas de las conjeturas.

## 14. Fuentes

- De Loera, Kemper, Klee. *h-vectors of small matroid complexes*. https://arxiv.org/abs/1106.2576
- Hà, Stokes, Zanello. *Pure O-sequences and matroid h-vectors*. https://arxiv.org/abs/1006.0325
- Constantinescu, Kahle, Varbaro. *Generic and special constructions of pure O-sequences*. https://arxiv.org/abs/1212.3426
- Oh. *Relaxed coparking functions and Stanley's conjecture for matroid h-vectors*. https://arxiv.org/abs/2609.17446
- Singer. *A theorem in finite projective geometry and some applications to number theory*. Trans. Amer. Math. Soc. 43 (1938).
- Merino, Noble, Ramírez-Ibáñez, Villarroel-Flores. *On the structure of the h-vector of a paving matroid*. https://arxiv.org/abs/1008.2031
- Klee, Samper. *Lexicographic shellability, matroids and pure order ideals*. https://arxiv.org/abs/1406.1951
- Constantinescu, Varbaro. *h-vectors of matroid complexes*. https://arxiv.org/abs/1212.3226
- de Bruijn, Erdős. *On a combinatorial problem*. Indagationes Mathematicae 10 (1948).
- Stanton, Kalbfleisch. *The λ–μ problem: λ = 1 and μ = 3*. Proc. Second Chapel Hill Conf. on Combinatorial Mathematics (1970).

## 15. Continuación y revisión (27 y 28 de noviembre de 2026)

Esta sección no cambia las secciones 1 a 14.
Codex (OpenAI) escribió la continuación. Instancias de Claude la revisaron.
Ningún humano revisó nada. Tratá cada enunciado como una afirmación.

### 15.1 Hechos

1. **Teorema A.** Toda matroide de corrango 3 con dual simple tiene h-vector O-sucesión pura. La demostración no usa computadora. Usa el algoritmo D′.
   - Fuente: [informe.md](continuacion-2026-11-27/informe.md), secciones 1 a 4.
   - Artículo en inglés: [simple_dual.tex](paper/simple_dual.tex) y [simple_dual.pdf](paper/simple_dual.pdf).
   - Revisión adversarial por IA: no halló errores ([INFORME.md](revision/continuacion/teoremaA/INFORME.md)).
   - Implementación independiente: [virtual_dprima.py](virtual_dprima.py) y los registros `logs/virtual_dprima_*.log`.
2. **Teorema B.** El Algoritmo D original siempre termina. La revisión lo da por probado, salvo detalles de redacción ([INFORME.md](revision/continuacion/teoremaB/INFORME.md)). Esto resuelve la Conjetura D de la sección 12.
3. **Caso ponderado (dual no simple).** Hay resultados parciales.
   - Un punto de peso a, los demás unitarios: [revisión](revision/continuacion/un-punto/INFORME.md).
   - Hasta tres puntos dobles: [revisión](revision/continuacion/dobles/INFORME.md).
   - Nueve y diez clases: [revisión](revision/continuacion/nueve-diez/INFORME.md).
   - Lista completa de resultados: [INVENTARIO.md](revision/continuacion/INVENTARIO.md).
   - Un esbozo sin demostración: [ESCALA_CRITICA.md](continuacion-ponderada/geometry/ESCALA_CRITICA.md).
4. **Avances del 28 de noviembre.** Un punto pesado sobre diseños transversales ([RESULTADO.md](avances-2026-11-28/un-punto-pesado/RESULTADO.md)). Pesos uno y dos ([RESULTADO.md](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md)). Revisión: [INFORME.md](revision/continuacion/avances/INFORME.md).
5. **Estrategia.** Dos conjeturas, A_L (pila real que termina en una recta completa) y V_L (versión virtual, más débil). Ninguna tiene demostración. Ver [PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md) y [MAPA.md](avances-2026-11-28/estrategia/MAPA.md).
6. **Abierto.** El caso ponderado general. Equivale a completar el corrango 3.
7. **Contención.** Los resultados con dual simple quedan contenidos en el Teorema A. Entre ellos están K ≤ 8, la cota 6n ≥ 7K² − 41K + 79, los diseños de Steiner y las conclusiones de pesos unitarios (Teoremas 5, 6 y 8 a 14). Los resultados con pesos (Teoremas 2, 3 y 4) y el Teorema 7 no quedan contenidos.

### 15.2 Veredictos de la revisión por IA

| Bloque | Veredicto | Informe |
|---|---|---|
| Teorema A | Sin errores ni huecos. Dos motores propios coinciden en 7.579.275 datos. | [teoremaA](revision/continuacion/teoremaA/INFORME.md) |
| Teorema B | Probado, salvo detalles de redacción. | [teoremaB](revision/continuacion/teoremaB/INFORME.md) |
| Un punto de peso a (a = 3, 4, 5, SEIS_EXTERIORES, UN_PESO_Y_MUCHOS_PUNTOS) | Probado, salvo detalles. | [un-punto](revision/continuacion/un-punto/INFORME.md) |
| Un punto de peso a (ESCALA_CRITICA) | No probado. Esbozo con constantes implícitas. | [un-punto](revision/continuacion/un-punto/INFORME.md) |
| Una clase doble | Probado. | [dobles](revision/continuacion/dobles/INFORME.md) |
| Dos y tres clases dobles | Probado, salvo detalles. Tres dobles tienen más riesgo. | [dobles](revision/continuacion/dobles/INFORME.md) |
| Nueve clases | Probado, salvo detalles. | [nueve-diez](revision/continuacion/nueve-diez/INFORME.md) |
| Diez clases con recta de 5 o más | Probado, salvo detalles. | [nueve-diez](revision/continuacion/nueve-diez/INFORME.md) |
| Diez clases con pesos 1 o 2 | Probado. | [nueve-diez](revision/continuacion/nueve-diez/INFORME.md) |
| Avances: Teorema 3, Teorema I, Teorema U, Teorema D | Probado. | [avances](revision/continuacion/avances/INFORME.md) |
| Avances: Teorema D6 | Probado, salvo detalles (el grupo G₁ puede ser vacío). | [avances](revision/continuacion/avances/INFORME.md) |
| Avances: Lema 7.1 | Probado. | [avances](revision/continuacion/avances/INFORME.md) |
| Conjeturas A_L y V_L | Sin demostración. Sin contraejemplo en las pruebas. | [PROPUESTA.md](avances-2026-11-28/estrategia/PROPUESTA.md) |

"Probado" significa: un revisor de IA rehízo las pruebas y no halló errores. No significa revisión humana.

### 15.3 Intentos fallidos nuevos

- [intentos-y-limites.md](continuacion-2026-11-27/intentos-y-limites.md)
- [INTENTOS.md de la continuación ponderada](continuacion-ponderada/INTENTOS.md)
- [INTENTOS.md de un punto pesado](avances-2026-11-28/un-punto-pesado/INTENTOS.md)
- [INTENTOS.md de pesos uno y dos](avances-2026-11-28/pesos-uno-y-dos/INTENTOS.md)

### 15.4 Cómo verificar

Ejecutá desde la raíz del repositorio:

```bash
python3 virtual_dprima.py casos
```

```bash
cd continuacion-2026-11-27 && python3 reproducir.py todo
```

Las instrucciones completas están en [LEEME.md](continuacion-2026-11-27/LEEME.md).

### 15.5 Avances posteriores

Estos resultados vienen después de la primera ronda de revisión.
Tratan el caso ponderado: el dual tiene clases paralelas y cada punto tiene un peso.
Afirmamos cada resultado. Ningún humano lo revisó.
"Revisión por IA" significa que otra instancia de IA rehízo las pruebas y escribió código propio.
Los estados repiten el veredicto del revisor: "probado", "probado salvo detalles", "no probado".
Cuando el revisor corrigió los detalles en el texto, la tabla lo dice.
"Revisión pendiente" significa que aún no existe una revisión independiente final. Tratá esas filas como afirmaciones sin revisar.
Ocho conjeturas o hipótesis de trabajo cayeron el 28 y el 29 de noviembre: T3a, 10.4, P↑, 10.2, 10.9, FC, UC y B. Las tablas las marcan.
La sección 15.6 lista los resultados del 29 de noviembre.

| Resultado | Enunciado | Estado de la revisión por IA | Enlace |
|---|---|---|---|
| Rectas de tres puntos, Teorema B (puntas pesadas) | Un orden de borrado R1 que cumple la hipótesis (H) admite órdenes de bloques anidados. Las rectas pueden ser largas. | Probado salvo detalles. El revisor corrigió los detalles en el texto. | [Nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corolario B1 | Las rectas tienen hasta 3 puntos. Cada punto está en dos rectas de 3 puntos como máximo. Entonces existe una pila real anidada con R1 para todo vector de pesos y todo primer centro. | Probado. La hipótesis es ajustada (testigo en Fano). | [Nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres/INFORME.md) |
| Corolario B2 | Las rectas tienen hasta 3 puntos. Los pesos cumplen `b(i+2) + b(i+3) <= b(i) + 1`. Los pesos de tipo Padovan la cumplen. Entonces existe una pila real anidada con R1. | Probado. La constante es ajustada (testigo en Fano). | [Nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres/INFORME.md) |
| Lema G (pesos genéricos) | Con las hipótesis (U1) y (U2), `V_L` equivale a `A_L` para cada recta `L` y cada orden. | Probado salvo detalles. El revisor corrigió las hipótesis y dos pasos en el texto. El revisor conjetura que (U1) basta. No hay prueba. | [Nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres/INFORME.md) |
| R1 falla con rectas de 4 puntos | Diez puntos, tres rectas de 4 puntos, masa 145. Ningún primer centro completa una pila R1. Existe una pila con orden de borrado libre. | Confirmado por dos programas del autor y por el programa del revisor. | [Nota, sección 8](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres/INFORME.md) |
| Conjetura T3a, falsa | La conjetura decía: si toda recta tiene hasta 3 puntos, la regla Pa admite una pila real anidada. Contraejemplo de 9 puntos con pesos casi iguales y masa 1.084. Tres programas no hallan pila. Las variantes A y B de Pa también fallan. Las 33.000 instancias anteriores usaban sobre todo pesos generales. | Confirmado por la revisión. T3a es falsa. Dos programas del revisor reproducen los contraejemplos. | [Nota, sección 5](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres-2/INFORME.md) |
| Rectas de tres puntos, segunda nota: Lemas S, R y D, Teorema D | Lema S: invertir todos los órdenes de bloques conserva el anidamiento. Lema R: con pesos casi iguales, el anidamiento se reduce a la condición (C). Lema D: una comparación vale en todo el cono de rangos si y solo si es una dominancia. Teorema D: con pesos casi iguales, Pa admite una pila real anidada en toda geometría de 5 a 8 puntos y en AG(2,3). Sin tercer punto en la recta `h_1 h_2`, sirve la variante A o la B. | Lemas S y R: probados. Lema D: probado salvo detalles. Teorema D: probado por cómputo exhaustivo; el revisor reprodujo las cuatro familias con un programa propio. | [Nota, secciones 1 a 4](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres-2/INFORME.md) |
| Conjetura T3 (regla R1, primer centro libre), falsa | Si toda recta tiene hasta 3 puntos, la regla R1 con primer centro libre admite una pila real anidada. T3 sobrevive a todos los contraejemplos de T3a. | Falsa con 14 puntos. Fila actualizada el 19 de diciembre: antes decía «Abierta». El contraejemplo es el espacio de la nota DOS_NUCLEOS, del 14 de diciembre: dos copias del plano de Fano con dos escalas de pesos. La Proposición 0 del puente, del 18 de diciembre, lo traduce a la regla R1. Ahí R1 no admite pila anidada con ningún primer centro. La prueba es a mano y usa un cómputo de 7 puntos. Una revisión por IA la confirmó. El cómputo directo con 14 puntos decide solo los primeros centros de la copia pesada. Antes del contraejemplo: 0 fallas en 32.000 instancias y 410.000 evaluaciones dirigidas. La conjetura vale hasta 9 puntos, por un cómputo sin revisión independiente. De 10 a 13 puntos no hay dato. T3 con orden de borrado libre sigue abierta. Casos parciales del 29 de noviembre: ver 15.6. Ningún humano revisó esta fila. | [Nota, sección 6](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [Segunda nota, sección 8](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Puente, Proposición 0](avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md) · [Revisión del puente](avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md) |
| Un punto pesado: Lema P | Un ideal puro de peso uno, con la sección dentro de la pared, da el Teorema H: vale para todo peso `a` del punto pesado. | Probado. | [Nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Revisión](revision/continuacion/un-punto-2/INFORME.md) |
| Un punto pesado: Lema E | Para `a >= W`, una pila fina con masa final de al menos `a + 1` pasa de `a` a `a + 1`. | Probado. El lema cubre solo pilas con masa final de al menos `a + 1`. El revisor corrigió el texto. | [Nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Revisión](revision/continuacion/un-punto-2/INFORME.md) |
| Un punto pesado: Teorema T y Corolarios T1 a T3 | Un programa entero chico (torres flexibles) certifica el Teorema H para todo `a`. T2: planos afines de orden `q >= 3`. T3: planos proyectivos de orden `q >= 3` menos un punto. | Probado. | [Nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Revisión](revision/continuacion/un-punto-2/INFORME.md) |
| Conjetura de la pared (conjetura P) | Para todo espacio lineal simple de rango 3 y todo punto existe una pila fina con el primer piso dentro de la pared. Implica el Teorema H. | No probado. El revisor no halló contraejemplo. | [Nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Revisión](revision/continuacion/un-punto-2/INFORME.md) |
| Pesos uno y dos: Teorema U4 | Pesos 1 y 2, al menos dos dobles. Las rectas por una unidad pesan hasta 4. Un orden de las unidades limita las rectas de masa 3. Entonces `h` es una O-sucesión pura. | Probado. | [Nota, sección 9](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Revisión](revision/continuacion/avances-2/INFORME.md) |
| Pesos uno y dos: Proposiciones 9.1 y 9.2 | 9.1: una pila toda gruesa existe solo si `sigma = 0`. 9.2: con las condiciones (G1) y (G2), la construcción G realiza `h`. | Probado. La segunda pasada confirma 9.2 tras la reescritura con (G1), (G2) y el Lema 9.2′. | [Nota, secciones 9 y 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Revisión, segunda pasada](revision/continuacion/avances-2/INFORME.md) |
| Pesos uno y dos: Lema 10.0 y Teoremas 10.1 y 10.1′ | Todos los puntos pesan `b`, salvo un punto `x` de peso `a`. Si las rectas por `x` son cortas (10.1) o cumplen la condición (★) (10.1′), `h` es una O-sucesión pura. | Probado. La segunda pasada confirma 10.0′ y 10.1′. | [Nota, secciones 10 y 11](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Revisión, segunda pasada](revision/continuacion/avances-2/INFORME.md) |
| Pesos uno y dos: Corolario 10.2 | Sistema de Steiner `S(2, k, v)` distinto del triángulo, con un punto de peso `a` y los demás de peso `b`. Entonces `h` es una O-sucesión pura. | Probado. La segunda pasada excluye el triángulo. El revisor no verificó la lista de novedad de la nota. | [Nota, sección 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Revisión, segunda pasada](revision/continuacion/avances-2/INFORME.md) |
| Pesos uno y dos: Proposición 10.3 | Con pesos en {1, 2}, `sigma >= 0`. | Probado. | [Nota, sección 10](avances-2026-11-28/pesos-uno-y-dos/RESULTADO.md) · [Revisión](revision/continuacion/avances-2/INFORME.md) |
| Conjetura 10.4 (regla M), falsa | La conjetura decía: si `b' < 0`, existe una pila con los pisos gruesos de la regla M. Tres espacios de 9 puntos la refutan. Cada uno tiene `n` = 13, `K` = 4 y `sigma` > `K`. La conjetura de Stanley vale en los tres. La regla M funciona en 3.388 de los 3.391 perfiles del catálogo con `b' < 0`. | Probado por revisión de IA. El enunciado de 10.4 es falso. El revisor reprodujo los contraejemplos. | [Nota, sección 3](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| D′ grueso: Lema B (balance) y Proposición 3.1 | Lema B: toda pila virtual que realiza `h` cumple un balance exacto entre las partes finas y el área de los pisos gruesos. Proposición 3.1: la regla M existe solo si `sigma` ≤ `K` (`H` impar) o `sigma` ≤ 2`K` (`H` par, `sigma` > 0). | Probado. | [Nota, secciones 2 y 3](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| D′ grueso: Teorema F6 y Corolario F6.1 | F6: pesos 1 y 2, todas las unidades en una recta `L_0`, toda otra recta de masa hasta 6 y condición (C). Entonces `h` es una O-sucesión pura. F6.1: parábolas en AG(2,q), `q` impar, `q` ≥ 7. | F6: probado. F6.1: probado salvo detalles. La revisión halló la familia ya conocida para `q` = 7. Es nueva desde `q` = 9. El revisor corrigió el texto. La condición (C) parece removible. No hay prueba. | [Nota, sección 6](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| D′ grueso: Lema N y Lema P (cadenas de particiones) | Lema N: si toda clase tiene dos rectas con `w(L) - a_p` ≥ 4, `b' < 0` y aparecen los dos pesos, el Teorema I de la nota de pesos uno y dos no aplica. Lema P: una cadena de particiones anidadas da una pila virtual. | Lema N: probado salvo detalles. El revisor corrigió el texto. Lema P: probado. | [Nota, secciones 5 y 6](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| D′ grueso: Teorema 9.1 (criterio) y desigualdades D1 a D5 | Teorema 9.1: las unidades son defectos de un D′ dilatado de los dobles. Si vale una desigualdad de colas, la lista es una pila virtual que realiza `h`. D1 a D5: desigualdades para rectas con pesos 1 y 2. Los análogos gruesos de la desigualdad (2) son falsos. | Teorema 9.1: probado como criterio. La condición se calcula caso por caso. No hay prueba de que valga siempre. D1 a D5: probado. Análogos falsos: probado (testigo reproducido). | [Nota, sección 9](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| Conjetura M↑ | Mismos pisos gruesos que la regla M, con los pisos finos abajo. Si `b' < 0`, la regla M↑ admite una pila virtual. | Abierta. Revisión de IA: no probado (conjetura, sin contraejemplo). Evidencia del autor: 3.391 de 3.391 perfiles del catálogo y 300 de 300 geometrías al azar. Muestra propia del revisor: 3.000 de 3.000 espacios al azar y 400 de 400 perfiles del catálogo. | [Nota, sección 4](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| Conjetura G0 | Si `H` es par y `sigma` = 0, existe una pila virtual toda gruesa. | Abierta. Revisión de IA: no probado (conjetura, sin contraejemplo). Evidencia del autor: 1.108 de 1.108 perfiles del catálogo. | [Nota, sección 7](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso/INFORME.md) |
| Ataque a M↑: Lema σ0 y Teorema P | Lema σ0: con `U_e` par, `sigma` = 0 si y solo si todas las unidades están en `L_0` o todas están en otra recta. Teorema P: un sistema de pistas de haz da una pila virtual toda gruesa. Entonces `h` es una O-sucesión pura. | Probado. | [Nota, secciones 2 y 3](avances-2026-11-28/m-arriba/RESULTADO.md) · [Revisión](revision/continuacion/m-arriba/INFORME.md) |
| Ataque a M↑: Teorema H y Corolarios H.1 y H.2 | Teorema H: todas las unidades en `L_0`, `u_0` ≥ 1, hipótesis (H1) a (H3). El Algoritmo H da un sistema de pistas. H.1: `L_0` con muchos dobles y muchos puntos exteriores. Es una familia infinita con masas de 7 o más. H.2: unidades exteriores genéricas y pisos finos abajo. | Probado. El revisor controló cada reemplazo contra los Lemas 2 y 3 del informe de dual simple. Control: 1.824 instancias con las hipótesis de H, 0 fallas. | [Nota, secciones 4 a 6](avances-2026-11-28/m-arriba/RESULTADO.md) · [Revisión](revision/continuacion/m-arriba/INFORME.md) |
| Ataque a M↑: límites y Conjetura P↑ | El Algoritmo H no es universal: 49 fallas en 4.546 instancias del catálogo. Un sistema de pistas puede fallar con `a_0` = 0: contraejemplo de 16 puntos con `n` = 21. Conjetura P↑: si todas las unidades están en `L_0` y `a_0` ≥ 1, existe un sistema de pistas. | Los dos límites: confirmados. **La Conjetura P↑ es falsa.** El revisor halló un contraejemplo en PG(2,7): `a_0` = 1, `u_0` = 7, `x` = 7, `n` = 23. Allí existe otra pila toda gruesa: la conjetura de Stanley vale en ese caso. M↑ vale en dos familias (Teorema H y Corolario H.2). M↑ sigue abierta en general. | [Nota, secciones 7 y 8](avances-2026-11-28/m-arriba/RESULTADO.md) · [Revisión](revision/continuacion/m-arriba/INFORME.md) |
| Pesos casi iguales (experimento) | 26.640 instancias `(N, pesos)` en los modos `A` y `A_L`. Ninguna quedó sin pila real. `A_L` y `V_L` siguen en pie. | Solo evidencia. Ninguna revisión por IA de la nota. Otros dos programas del proyecto cruzaron la búsqueda. | [Nota](avances-2026-11-28/casi-iguales/RESULTADO.md) |

Notas sobre la tabla.

- "Teorema B (puntas pesadas)" pertenece a la nota de rectas de tres puntos. No es el Teorema B de 15.1 (terminación del algoritmo D).
- R1 es una regla de borrado. Después del primer centro, borrá un punto de peso máximo. Pa es una regla para el primer centro. Tomá los dos puntos más pesados. Usá un tercer punto de su recta si existe. Si no existe, usá uno de los dos.
- Teorema H: un punto de peso `a` y los demás de peso 1. El h-vector del dual es una O-sucesión pura para todo `a >= 1`.
- Choques de nombres del 28 de noviembre. "Teorema P" y "Teorema H" de `m-arriba` (pistas de haz) no son los resultados de punto pesado con las mismas letras. Allí el Lema P es la independencia del peso, el Teorema H es "un punto pesado, todo peso `a`" y la Conjetura P es la conjetura de la pared. El "Lema P" de `dprima-grueso` (cadenas de particiones) es un tercer resultado. El "Teorema 9.1" de `dprima-grueso` no es la Proposición 9.1 de la nota de pesos uno y dos. Citá siempre la carpeta.
- La segunda pasada de la revisión califica el Teorema D6 corregido como "probado". La tabla de 15.2 lo califica "probado salvo detalles".
- Revisión del artículo: un revisor de IA no halló errores matemáticos en [simple_dual.tex](paper/simple_dual.tex). No halló huecos en sus secciones 2 a 5. Corrigió procedencia, citas y niveles de revisión. No revisó las pruebas de las afirmaciones (b) a (e) de la sección 7. Falta la revisión humana. [Informe](revision/articulo/INFORME.md)
- Búsqueda de antecedentes: una búsqueda por IA no halló una prueba previa del corrango 3, con dual simple o sin él. No halló una refutación. No es prueba de novedad. La búsqueda no usó MathSciNet ni zbMATH. Existen casos parciales conocidos: rango hasta 4, hasta 9 elementos, dual con hasta 5 clases paralelas y simplificación uniforme. [Informe](revision/novedad/INFORME.md)
- Ejemplo trabajado del algoritmo D′ sobre PG(2,3): [PDF](paper/ejemplo/worked_example.pdf) y [programa](paper/ejemplo/ejemplo.py).

### 15.6 Avances del 29 de noviembre

Una última ronda de agentes de IA atacó el caso ponderado en siete frentes. Ningún agente probó el caso general.
La tabla lista lo que afirma cada nota y lo que halló un revisor independiente de IA.
Cada revisor trabajó sobre una copia congelada (`RESULTADO_congelado.md` en su carpeta) y escribió código propio.
Ningún humano revisó ninguna fila. Los enunciados completos en inglés están en [WEIGHTED_RESULTS.md](WEIGHTED_RESULTS.md).

| Resultado | Enunciado | Estado de la revisión por IA | Enlace |
|---|---|---|---|
| **Teorema de arreglos tropicales (nuevo, 29 de noviembre)** | Un arreglo de rectas tropicales en posición general define un espacio lineal `N_A` con rectas de 2 o 3 puntos. Para **todo** vector de pesos `a`, los tipos estrictos de las regiones acotadas dan un ideal de orden puro explícito con el vector h del dual de `(N_A, a)`. Entonces la conjetura de Stanley vale, con todos los tamaños de clases paralelas, para toda matroide de corrango 3 cuyo dual se simplifica a un `N_A`. La prueba es corta: una resolución celular (criterio de Bayer y Sturmfels) y la convexidad tropical. | Dos revisores independientes: **probado, salvo detalles menores de redacción** (corregidos en el texto). Revisión 1: código propio sobre 6.530 arreglos, 0 fallas; control directo del criterio de Bayer y Sturmfels en 400. Revisión 2: cada paso de la lógica; los números de Betti multigraduados coinciden en 42 arreglos. Alcance: por búsqueda, 51 de las 57 geometrías del catálogo con rectas de 3 puntos, de 4 a 8 puntos, son un `N_A`; el plano de Fano no. Toda geometría cuyas rectas de 3 puntos forman un bosque es un `N_A` (Revisión 3, C2: probado salvo detalles). El corolario de tipos universales no tiene prueba en el archivo y quedó sin revisar. Sin revisión humana. | [Prueba](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [Nota en inglés (PDF, 11 páginas)](paper/tropical/tropical_arrangements.pdf) · [Revisión 1](revision/continuacion/arreglos-29/INFORME.md) · [Revisión 2](revision/continuacion/arreglos-29/INFORME_2.md) |
| Arreglos tropicales: teorema general y familias | Teorema A: para **todo** arreglo de rectas tropicales, con posición general o sin ella, el complejo acotado soporta una resolución celular y `Γ_A` es un ideal de orden puro. Entonces todo arreglo da una O-sucesión pura. Teorema B′: si el conteo de celdas `Φ_A` es igual a `Φ_N`, `Γ_A` certifica `(N, a)` para todo `a`. Familias con todos los pesos: redes de tres direcciones `N(X,Y,G)`, bosques de ternas y las matroides de arreglos de rectas reales con a lo sumo tres pendientes (rectas de cualquier tamaño). Censo: los arreglos realizan las 15 geometrías de hasta 6 puntos, 21 de las 23 de 7 puntos (todas menos Fano y no-Fano) y al menos 57 de las 68 de 8 puntos. | Un revisor, con código propio: Teorema A, Teorema B′, los bosques, las redes de tres direcciones y el caso uniforme: probados. La familia de tres pendientes: probada; el revisor completó los detalles. Controles: 1.000 arreglos sin posición general, 500 bosques y 120 redes, 0 fallas. El censo es cómputo del autor. Sin revisión humana. | [Nota](avances-2026-11-29/arreglos/RESULTADO.md) · [Revisión](revision/continuacion/arreglos-29/INFORME_3.md) |
| Arreglos tropicales: censo de rectas largas | Arreglos fieles hallados para 42 de las 49 geometrías de 5 a 8 puntos con una recta de 4 puntos o más. Un criterio exacto por conteo de celdas (alcanza probar pesos en {1,2}). Lema R: la clase de geometrías con arreglo fiel es cerrada por restricción; entonces la describen menores excluidos; Fano y no-Fano quedan excluidos. Construcciones explícitas: casi-haces, una recta de `k` puntos más puntos genéricos, dos rectas largas secantes. | Revisado por IA. El criterio exacto y la cerradura por restricción: probados, condicionales al Teorema A. Lema R: probado salvo detalles. El Corolario C (una condición suficiente) es falso como está escrito; la revisión da un contraejemplo y la condición corregida. Familia F(a,b): probada salvo detalles. Familia F(c): hueco. El revisor verificó 30 realizaciones guardadas. La primera receta de la IA coordinadora para rectas largas es falsa como estaba escrita. | [Nota](avances-2026-11-29/rectas-largas/RESULTADO.md) · [Revisión](revision/continuacion/rectas-largas-29/INFORME.md) |
| **Conjetura AR y su evidencia** | Conjetura AR: todo vector h de una matroide de corrango 3 es la función de Hilbert de `Γ_A` para algún arreglo de rectas tropicales. Las rectas del arreglo no tienen que corresponder a los puntos. Con el Teorema A implica la conjetura de Stanley en corrango 3. Resultados de búsqueda: los 522 vectores h de masa 5 a 9 hallados por el autor; 751 geometrías simples de 8 a 10 puntos; el plano de Fano con pesos uno (7 rectas; el revisor cuenta 9 incidencias de un ápice sobre un rayo, no 2 superposiciones). Los arreglos realizan también O-sucesiones puras que no son vectores h de matroides, y no realizan algunas, por ejemplo (1,3,6,3). Herramienta: `H_{A∪L} = y^a H_A + [a]_y H2(m_1, …, m_t)` al agregar una recta transversal; el autor la calculó en 443 de 443 casos. | Conjetura abierta. Evidencia de búsqueda del autor; dos programas controlaron cada arreglo. La IA coordinadora volvió a controlar el arreglo de Fano con código propio. Revisión independiente por IA: los 1.323 certificados verifican con otro código, 0 fallas; la lista de vectores h de masa 5 a 9 estaba incompleta (faltaba el triángulo con pesos) y quedó completa: 543 de 543 vectores tienen arreglo; 71 de 71 objetivos más, de masa 10 y 11, se realizaron; la fórmula de borrado y restricción quedó probada, condicional al Teorema A. La conjetura sigue abierta: toda la evidencia es por búsqueda, con pesos chicos y muchas veces repetidos. **Límite:** un ataque teórico prueba que, para el plano de Fano con pesos genéricos (2^p), no existe arreglo en cuatro clases naturales. La nota agrega que una realización pediría coincidencias de masas; el revisor marca esa lectura como hueco. La forma más fuerte, "un arreglo, con sus rectas asignadas a los puntos, para un cono abierto de pesos", es falsa para Fano y no-Fano ([ataque](avances-2026-11-29/ar-generico/RESULTADO.md); un revisor de IA da por probada la cadena principal de esa nota: [revisión](revision/continuacion/ar-generico-29/INFORME.md)). **Prueba de estrés con pesos distintos:** 16 de 20 objetivos hallados. Con una recta por punto, la búsqueda no halló Fano con pesos (1,…,7), con siete primos ni con potencias de 2, ni no-Fano con potencias de 2. **Una búsqueda posterior con más rectas que puntos halló Fano con pesos (1,…,7) y con siete primos:** 8 rectas, con un punto partido en dos rectas de rayos superpuestos; los dos arreglos verifican contra el vector h ([segunda búsqueda](avances-2026-11-29/fano-generico/RESULTADO.md)). Los dos usan una relación a_i = a_j + a_k entre los pesos. Con tres vectores de pesos sin esas relaciones, 2^p incluido, las búsquedas no hallaron arreglo tras 2 a 4 millones de evaluaciones cada una ([última búsqueda](avances-2026-11-29/fano-sin-relaciones/RESULTADO.md) · [estrés](avances-2026-11-29/ar-estres/RESULTADO.md)). | [Nota](avances-2026-11-29/realizar/RESULTADO.md) · [Prueba, C5 y C6](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) · [Revisión](revision/continuacion/realizar-29/INFORME.md) |
| Un punto pesado, tablero de rayos | Teoremas 1 y 2: el Teorema H no depende del peso `a`. Teoremas 10, 17, 24 y 26 con los Corolarios 12, 18 a 20, 22 y 27: criterios cerrados para el Teorema H. Corolario 20: si toda recta que evita `p` tiene hasta 3 puntos, vale el Teorema H. Todo par `(N, p)` de hasta 10 puntos cumple el Corolario 18, el 19 o el 20. | Dos revisores: probado. Solo detalles de redacción. Un revisor confirmó los 52.489 pares de 10 puntos, sin muestreo. Hallazgo D7 de la revisión: existen "torres virtuales"; el problema sin peso tiene un parámetro más. | [Nota](avances-2026-11-29/rayos/RESULTADO.md) · [Revisión 1](revision/continuacion/rayos-29/INFORME_parte1.md) · [Revisión 2](revision/continuacion/rayos-29/INFORME_parte2.md) |
| Un punto pesado, pared | Teorema D: D′ corre dentro del tablero de la pared con las torres reales de los rayos. Lema S y Teorema M: pegan grupos de rayos. Teorema E3: toda recta que evita `p` tiene hasta 3 puntos. Corolario Q4: `p` está en 4 rectas como máximo. Teoremas C, HT, L, Q y R. Cada uno da el Teorema H. | Dos revisores: probado. Lema 2.1, Lema S, Teorema M, Teorema HT y Corolario C1: probados salvo detalles. Corolario M1: sin revisar (depende del Teorema L). La revisión los lista y da el argumento corregido para rayos unitarios. | [Nota](avances-2026-11-29/pared/RESULTADO.md) · [Revisión 1](revision/continuacion/pared-29/INFORME_parte1.md) · [Revisión 2](revision/continuacion/pared-29/INFORME_parte2.md) |
| Un punto pesado: lo que los criterios no cubren | Los criterios cerrados de las dos notas no cubren todo par. Resiste un par de 43 puntos dentro de PG(2,8): tres rectas por `p` y un triángulo con un vértice en cada una. Allí existe un certificado. El criterio (B″) de la fila siguiente cubre ese par. | Cómputo de los autores. La revisión del algoritmo T reconstruyó este par y controló (B″) en él (fila siguiente). El Teorema H sigue abierto en general. | [Rayos, sección 14](avances-2026-11-29/rayos/RESULTADO.md) · [Pared, sección 10](avances-2026-11-29/pared/RESULTADO.md) |
| Un punto pesado: criterio (B″) | Teorema 1′ y Lema 1′: torres virtuales. Lema 28 y Teorema 29: un criterio cerrado más fino, (B″), para la terminación del algoritmo T. Corolario 30: los dos pares duros dentro de PG(2,8), de 43 y 48 puntos, cumplen (B″). Con el Teorema M de la nota de la pared, los criterios cerrados cubren los 284 pares duros conocidos. | Probado, con dos detalles de redacción. El revisor reconstruyó los dos pares y corrió 1,87 millones de pruebas de (B″) sin fallas. Ninguna cota por conteo de este tipo cubre todo espacio: el Teorema H sigue abierto en general. | [Nota](avances-2026-11-29/algoritmo-t/RESULTADO.md) · [Revisión](revision/continuacion/algoritmo-t-29/INFORME.md) |
| Un punto pesado, tercera ronda | Teoremas TX, TX′, TP y TL: torres flexibles con ranuras compuestas y puentes. Lema 10.5: forma explícita de la condición (★). | Correctos como criterios. Cada caso cubierto pide un programa entero. No son teoremas de existencia. Lema 10.5: probado. | [Nota, secciones 9 a 14](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [Revisión](revision/continuacion/un-punto-3/INFORME.md) |
| Pesos uno y dos: dos capas | Lema A, Lema M y Teorema C (sistemas de ladrillos). Proposiciones V1 y V1.1: D′ sobre el perfil a medias termina con las unidades en la recta terminal. Teorema W: todas las unidades en una recta y `u_0` ≥ 7`|D|` + 4. | Probado. Proposición V1, Teorema V y parte (b) del Teorema W: probados salvo detalles. El Teorema V es condicional. | [Nota](avances-2026-11-29/dos-capas/RESULTADO.md) · [Revisión](revision/continuacion/dos-capas-29/INFORME.md) |
| Pesos uno y dos: sistemas bicolores | Teorema P″: un sistema bicolor con arena da una pila virtual toda gruesa. Teorema Q: pisos finos de arena más un sistema bicolor dan el patrón M↑. Un algoritmo explícito da pila verificada en 23.504 perfiles. Su terminación está abierta (Conjetura B). | Teoremas P″ y Q, Lemas S1 a S3 y Lema R: probados. Proposición 15.1: probada salvo un detalle de definición. El revisor confirmó el algoritmo en una muestra de 6.200 perfiles. | [Nota, secciones 10 a 15](avances-2026-11-28/m-arriba/RESULTADO.md) · [Revisión](revision/continuacion/m-arriba-2/INFORME.md) |
| Pesos uno y dos: D′ bicolor, tercera ronda | **La Conjetura B es falsa como está escrita** (dual de un hiperóvalo de PG(2,8), `n` = 65; la pila existe igual). Teorema P‴: el Teorema P″ vale con la condición más débil (B3*). Teorema U1: con una unidad en una recta terminal de masa máxima y una hipótesis numérica cerrada, el D′ bicolor termina y da la pila. La Conjetura B* reemplaza a B. | El contraejemplo quedó confirmado. Teoremas P‴ y U1 y Lemas U0, D1 y D2: probados. La hipótesis (U) de U1 falla en AG(2,q) menos una recta para `q` = 7, 11 y 13. | [Nota](avances-2026-11-29/bicolor/RESULTADO.md) · [Revisión](revision/continuacion/bicolor-29/INFORME.md) |
| Colas de D′ | **Las Conjeturas 10.2 y 10.9 son falsas.** Teorema A: la cota correcta de las colas. Teorema C: los Teoremas 10.7 y 10.8 de la nota de D′ grueso sin hipótesis sobre D′, para `u_0` ≥ 2. Corolario C1: G0 vale si `a_0` ≥ `J` + 1 y `u_0` ≥ 4. | Probado. El revisor reprodujo cada contraejemplo y construyó uno más (un espacio de masa 262). | [Nota](avances-2026-11-29/colas/RESULTADO.md) · [Revisión](revision/continuacion/colas-29/INFORME.md) |
| D′ grueso, sección 10 | Proposición 10.1, Lema 10.4, Teoremas 10.5 y 10.8. Teorema 10.7 (criterio). | Probado. Teorema 10.7: probado como criterio. **Conjetura 10.2: falsa** (red de 7 clases paralelas de AG(2,7), 49 puntos). Lema 10.6: falso y sin uso. | [Nota, sección 10](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [Revisión](revision/continuacion/dprima-grueso-2/INFORME.md) |
| Rectas de tres puntos, orden de borrado libre | Teorema 7: T3 vale con pesos casi iguales de desvíos superincrecientes, si algún primer centro no tiene terna dañina. Lemas 1 y 1′: cadenas universales de nivel 1. La nota proponía dos hipótesis de trabajo sin fallas en sus pruebas: FC (todo punto sirve de primer centro) y UC (cadenas universales). | Teorema 7, Lema 3c, Lemas 1, 1′, 2, 2b, 3 y 5, Proposición 4 y Corolarios 1 y 3: probados. Lema 6 y Corolario 2: probados salvo un detalle cada uno. **Las hipótesis FC y UC son falsas.** Contraejemplo del revisor en AG(2,3): pesos (50, 46, 41, 2, 14, 1, 29, 23, 31), primer centro 4. Los otros ocho puntos sirven: T3 sigue en pie. | [Nota](avances-2026-11-29/t3/RESULTADO.md) · [Revisión](revision/continuacion/t3-29/INFORME.md) |
| Rectas de tres puntos, tercera ronda | Proposición E: T3 con pesos casi iguales es un enunciado finito. Teorema D9: vale en toda geometría de hasta 9 puntos (59.149.440 órdenes de rangos). Teorema U: T3 con todo vector de pesos en las geometrías de 5 a 8 puntos y en AG(2,3). | Proposición E: probada salvo detalles. Teorema U: probado con cómputo; el revisor repitió la certificación con código propio (1.365.480 órdenes de rangos) y controló 11.340 vectores de pesos al azar. Teorema D9: probado con cómputo, salvo un detalle (3 y 4 puntos); el revisor confirmó la lista de 163 geometrías y una muestra de 5.000 órdenes, y no repitió la corrida completa. | [Nota, secciones 10 a 14](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [Revisión](revision/continuacion/rectas-de-tres-3/INFORME.md) |
| Pilas tropicales (construcción nueva) | Teorema 2.1 (inflado tropical) y Teorema 2.3 (inserción): generalizan el Lema P. Un punto se engorda sobre cualquier recta tropical monótona, no solo sobre un eje. Proposición 4.2: el plano de Fano no tiene tipo universal. **Conjetura T:** todo orden de los elementos admite una pila tropical. Implica la conjetura de Stanley en corrango 3. | Teoremas 2.1 y 2.3, Corolario 2.2 y Proposición 4.2: probados. Proposiciones 3.2 y 3.3: probadas después de que el revisor completó los detalles. Lema 5.2: hueco (sin prueba escrita). Conjetura T: abierta. Evidencia: más de 23.000 órdenes, sin fallas. | [Nota](avances-2026-11-29/general/RESULTADO.md) · [Revisión](revision/continuacion/general-29/INFORME.md) |
| Nueve clases, verificación completa | Un código independiente verifica el teorema "a lo sumo 9 clases paralelas, tamaños arbitrarios": 50.166.353 certificados en 9 puntos, 0 fallas. | Verificación independiente por IA. Los conteos coinciden con OEIS A001200 y A056642. | [Informe](revision/continuacion/nueve-completo/INFORME.md) |
| Experimento: ideales iniciales puros (negativo) | Pregunta: ¿la reducción artiniana `K` del anillo de Stanley–Reisner tiene siempre un ideal inicial puro, después de un cambio lineal de coordenadas? **No.** Para `N` = U(3,4) con pesos (1,2,2,2), ningún cambio de coordenadas y ningún orden monomial da un ideal inicial puro en característica distinta de 2. AG(2,3) sobre F_3 también falla (exhaustivo). | Revisado por IA. El teorema para U(3,4): probado salvo detalles; el revisor lo repitió en 400 marcos de coordenadas sobre F_5 y F_7. Esto cierra una ruta algebraica. | [Nota](avances-2026-11-29/grobner/RESULTADO.md) · [Revisión](revision/continuacion/ultimas-29/INFORME.md) |
| Conjetura AR: inducción por rectas transversales | Lema de ejes: criterio exacto para una recta transversal por un punto dado. Teorema I: si las rectas de `N` tienen hasta 3 puntos y los puntos se ordenan de modo que cada punto nuevo completa a lo sumo una recta, entonces `N = N_A` en posición general; luego la conjetura de Stanley vale para `N` con todos los pesos. De 1.558 arreglos al azar con el vector h de M(K_4), 291 tienen una transversal con masas de cruce (2,2,2); al agregarla sale el vector h del plano de Fano. Ninguno es fiel. El experimento propio de la IA coordinadora arma torres de transversales en 110 de 123 instancias chicas; Fano con pesos pide rayos superpuestos. | Revisado por IA. El lema de ejes y su corolario: probados. **El Teorema I tiene un hueco:** el invariante de la inducción no se conserva. El enunciado valió en 100 de 100 instancias calculadas y queda sin prueba. El resto es cómputo de los autores. [Revisión](revision/continuacion/rectas-largas-29/INFORME.md) | [Nota](avances-2026-11-29/ar-induccion/RESULTADO.md) · [Torres, C7](avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md) |
| Un punto pesado por inflado tropical | Lema N, Proposición 4, Lema 5 y el "Teorema R" de esa nota: una pila real fina anidada con recta final por `p`, con las muescas del bloque de `p` en cadena, da el Teorema H. Su "Conjetura R" (todo par admite esa pila) vale en 4.226 de 4.226 pares de 5 a 9 puntos. "D′ se infla en todo punto" es falso. | Revisado por IA. Lema N, Lema 5 y "Teorema R": probados; el "Teorema R" es condicional a un teorema anterior del proyecto. Proposición 4 y Corolario N: probados salvo un detalle cada uno. | [Nota](avances-2026-11-29/inflado/RESULTADO.md) · [Revisión](revision/continuacion/ultimas-29/INFORME.md) |
| Lema de extensión para pilas tropicales | El lema de extensión por estados no falló nunca para un punto nuevo en hasta 3 rectas previas (64.450 pruebas). Falla en el paso paralelo (un elemento repetido): contraejemplo de masa 5. Probado en esa nota: E(0) con pesos hasta 2 y las Proposiciones A′, B y C. | Revisado por IA. El Teorema A de esa nota y las Proposiciones A′, B y C: probados. El contraejemplo al paso paralelo: confirmado. | [Nota](avances-2026-11-29/extension/RESULTADO.md) · [Revisión](revision/continuacion/ultimas-29/INFORME.md) |
| Búsqueda adversaria | Ascenso de colinas sobre los pesos contra las Conjeturas A y `A_L`. Ataque a la Conjetura T con código independiente. | Solo evidencia: sin fallas. Para la Conjetura T: las 931.014 palabras de 4 puntos con pesos hasta 3 tienen pila tropical; seis palabras grandes quedan sin decidir. | [Nota](avances-2026-11-29/adversario/RESULTADO.md) · [Tropical](avances-2026-11-29/adversario/TROPICAL.md) |

Lectura de la ronda.

- Las revisiones del 29 de noviembre confirmaron la mayoría de los enunciados probados. Hallaron huecos en el Teorema I de `ar-induccion`, la Familia F(c) de `rectas-largas` y el Lema 5.2 de `general`. El Corolario C de `rectas-largas` es falso como está escrito. Ese día cayeron seis conjeturas o hipótesis de trabajo (P↑, 10.2, 10.9, FC, UC y B).
- El patrón del proyecto se mantiene: cada regla fija para armar la pila falla en algún caso, y la existencia nunca falla.
- El candidato nuevo para el caso general es la Conjetura T (pilas tropicales). Permite una inducción elemento por elemento. No tiene prueba.
- Casos conocidos con pesos arbitrarios, para comparar: `N` = M(K_4) con pesos sale de Merino (2001, matroides cográficas); `N` transversal de rango 3 sale de Oh (2013, matroides cotransversales); hasta 5 puntos sale de Constantinescu, Kahle y Varbaro. Ningún humano verificó estas atribuciones contra los artículos.

Conjeturas abiertas vigentes. Ninguna tiene demostración general. Ninguna tiene contraejemplo.

- `A`: toda matroide de rango 3 sin lazos admite una pila real anidada ([sección 8 de este informe](#8-conjeturas)).
- `A_L` y `V_L`: [propuesta](avances-2026-11-28/estrategia/PROPUESTA.md).
- Conjetura AR (todo vector h de corrango 3 es la función de Hilbert de un arreglo de rectas tropicales): [nota](avances-2026-11-29/realizar/RESULTADO.md). Con el Teorema A implica el corrango 3. Su evidencia usa pesos chicos y repetidos. Incluye Fano con pesos (1,…,7). Con pesos de Fano sin relaciones a_i = a_j + a_k no apareció ningún arreglo.
- Conjetura T, fuerte y débil (pilas tropicales): [nota](avances-2026-11-29/general/RESULTADO.md). La forma fuerte pide todo orden de los elementos. Cada forma implica el corrango 3.
- Conjetura de la pared (un punto pesado, Teorema H): [nota](avances-2026-11-28/un-punto-pesado-2/RESULTADO.md) · [rayos](avances-2026-11-29/rayos/RESULTADO.md) · [pared](avances-2026-11-29/pared/RESULTADO.md).
- Conjetura T3 (rectas de hasta 3 puntos, orden de borrado libre, primer centro libre): [nota](avances-2026-11-28/rectas-de-tres/RESULTADO.md) · [segunda nota](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [orden libre](avances-2026-11-29/t3/RESULTADO.md). Sigue abierta con orden de borrado libre. Con la regla R1 es falsa: ver la lista de abajo.
- Conjetura M↑ (pesos uno y dos, `b' < 0`): [nota](avances-2026-11-28/dprima-grueso/RESULTADO.md). Vale en dos familias revisadas: [ataque](avances-2026-11-28/m-arriba/RESULTADO.md).
- Conjetura G0 (`H` par, `sigma` = 0): [nota](avances-2026-11-28/dprima-grueso/RESULTADO.md). Vale con las hipótesis del Corolario C1: [colas](avances-2026-11-29/colas/RESULTADO.md).
- Conjetura B* (el D′ bicolor termina y cumple la condición débil (B3*), con las unidades en una recta terminal de masa máxima): [nota](avances-2026-11-29/bicolor/RESULTADO.md). Reemplaza a la Conjetura B, que es falsa.

Conjeturas e hipótesis refutadas el 28 y el 29 de noviembre:

- Conjetura T3a (regla Pa): contraejemplo de 9 puntos ([nota](avances-2026-11-28/rectas-de-tres-2/RESULTADO.md) · [revisión](revision/continuacion/rectas-de-tres-2/INFORME.md)).
- Conjetura 10.4 (regla M para `b' < 0`): contraejemplos de 9 puntos ([nota](avances-2026-11-28/dprima-grueso/RESULTADO.md) · [revisión](revision/continuacion/dprima-grueso/INFORME.md)).
- Conjetura P↑ (sistemas de pistas): contraejemplo en PG(2,7), `n` = 23, hallado por el revisor ([revisión](revision/continuacion/m-arriba/INFORME.md)).
- Conjetura 10.2 (colas de D′): contraejemplos de 32, 49 y 83 puntos ([colas](avances-2026-11-29/colas/RESULTADO.md) · [revisión](revision/continuacion/dprima-grueso-2/INFORME.md)).
- Conjetura 10.9 (pérdida de a lo sumo `x` − 1): contraejemplo de 24 puntos ([colas](avances-2026-11-29/colas/RESULTADO.md) · [revisión](revision/continuacion/colas-29/INFORME.md)).
- Hipótesis FC y UC de la nota de T3: contraejemplo en AG(2,3), hallado por el revisor ([revisión](revision/continuacion/t3-29/INFORME.md)).
- Conjetura B de `m-arriba` (el D′ bicolor da un sistema bicolor): contraejemplo en el dual de un hiperóvalo de PG(2,8), `n` = 65. La pila existe igual ([nota](avances-2026-11-29/bicolor/RESULTADO.md)).

Conjetura refutada después, en diciembre:

- Conjetura T3 con la regla R1 y primer centro libre: contraejemplo de 14 puntos ([DOS_NUCLEOS](avances-2026-12-07/dos-pesos-mixtos/DOS_NUCLEOS.md) · [puente, Proposición 0](avances-2026-12-07/dos-pesos-mixtos/DOMINANCIA_DE_UN_LADO.md) · [revisión](avances-2026-12-07/dos-pesos-mixtos/REVISION_DOMINANCIA_DE_UN_LADO.md)). La fila de la sección 15.5 se actualizó el 19 de diciembre. Las notas de noviembre conservan su texto fechado.

Intentos fallidos nuevos:

- [Un punto pesado, segunda nota](avances-2026-11-28/un-punto-pesado-2/INTENTOS.md)
- [Rectas de tres puntos](avances-2026-11-28/rectas-de-tres/INTENTOS.md)
- [Rectas de tres puntos, segunda nota](avances-2026-11-28/rectas-de-tres-2/INTENTOS.md)
- [D′ grueso](avances-2026-11-28/dprima-grueso/INTENTOS.md)
- [Ataque a M↑](avances-2026-11-28/m-arriba/INTENTOS.md)
- [Tablero de rayos](avances-2026-11-29/rayos/INTENTOS.md)
- [Pared](avances-2026-11-29/pared/INTENTOS.md)
- [Dos capas](avances-2026-11-29/dos-capas/INTENTOS.md)
- [Colas de D′](avances-2026-11-29/colas/INTENTOS.md)
- [T3 con orden libre](avances-2026-11-29/t3/INTENTOS.md)
- [Pilas tropicales](avances-2026-11-29/general/INTENTOS.md)
