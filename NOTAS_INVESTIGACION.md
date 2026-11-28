# Notas de investigación (27 de noviembre de 2026)

Estas notas resumen el estado del trabajo. Sirven para retomar la investigación y para informar a otros agentes.
El documento formal es `RESULTADO.md`. Las definiciones están en sus secciones 2, 3 y 4. Los teoremas nuevos están en la sección 9.

## 1. Problema

- Conjetura de Stanley (1977): el h-vector de toda matroide es una O-sucesión pura.
- Caso atacado: `M` de corrango 3. Sea `N = M*`, de rango 3 y sin lazos.
- Puntos de `N`: clases paralelas, con peso `a_p` = tamaño de la clase. Rectas: planos de rango 2. `n` = suma de pesos.
- Objetivo: un ideal de orden puro `Γ ⊂ N^3` con función de Hilbert `h_N`.
- Fórmula: `(1−y)^3 h_N(y) = 1 − Σ_L y^(n−a(L)) + Σ_p (d_p−1) y^(n−a_p) − c y^n`, con `d_p` = rectas por `p`.

## 2. Método de la pila

- Pila: secuencia de borrado `j_1, j_2, …` (centros). Etapa `s`: clases = rectas por `j_s` cortadas con los puntos que quedan, en un orden elegido.
- Cortes de una etapa: sumas parciales propias de los pesos de las clases.
- Lema 4: la etapa `s+1` se anida en la etapa `s` si cada corte `l'` de la `s+1` tiene un corte `l` de la `s` con `l' ≤ l ≤ l' + a(j_(s+1))`.
- Forma por conjuntos: corte `(L', U')` cubierto por `(L, U)` si `a(L') ≤ a(L)` y `a(U') ≤ a(U)`.
- Teorema 1: pila anidada implica O-sucesión pura. El peso del primer centro no importa.
- Teorema 1': versión en tres direcciones (cada centro elige una dirección). Código: `threeway.py`, `threeway_check.py`.
- Recursión base: `h_N = y^a h_(N−p) + [a]_y h_(N/p)`.

## 3. Lenguaje de ladrillos (pesos unitarios)

- Una etapa es una fila de ladrillos: los tamaños de las clases en orden. Un corte es una junta entre ladrillos.
- Anidamiento: cada junta nueva `l'` necesita una junta previa en `l'` o en `l' + 1`.
- Un ladrillo de tamaño `c ≥ 3` en `[b, b+c]` prohíbe juntas de la etapa siguiente en `b+1, …, b+c−2`.
- Ese ladrillo es un "huésped". Necesita un "anfitrión": un ladrillo de la etapa siguiente que contenga `[b, b+c−1]`.
- Ladrillos de tamaño 1 y 2 nunca son huéspedes. Sirven de relleno.
- Condición necesaria tipo Hall: con perfiles ordenados de mayor a menor, `μ_i ≥ λ_i − 1` para todo `i` con `λ_i ≥ 3`.
- La recta que une dos centros seguidos se aloja a sí misma, con posición exacta.
- Con pesos: la tolerancia es `t = a(j')`. Un ladrillo de peso `w > t` en `[b, b+w]` prohíbe el intervalo abierto `(b, b + w − t)`.

## 4. Resultados probados

- Teorema 2 (computadora): toda matroide de rango 3 con hasta 9 clases paralelas, pesos arbitrarios.
- Teorema 3: orden `p_1..p_m` con `a(p_i) ≥ a(p_(i+2)) + … + a(p_m)` para `i ≥ 2`. Clase del punto siguiente en una punta, alternando.
- Teorema 4: espacio lineal sobre `Z_v` invariante por `x ↦ x+1`, pesos no crecientes. Incluye `PG(2,q)`.
- Teorema 5: pesos unitarios, cada punto en a lo sumo dos rectas de 4 puntos o más. Recorrido por rectas, clases largas en las puntas.
- Teorema 6: pesos unitarios, sin rectas de 5 puntos. Centro = punto con menos rectas de 4 puntos. Clases ordenadas de mayor a menor.
- Escala: una pila anidada con pesos unitarios sirve si todos los pesos valen `k`.
- Transición "por conjuntos" (vale para todo peso): el centro `j` tiene a lo sumo una clase de 2 puntos o más, y el centro siguiente está en ella.
- Rectas de hasta 3 puntos, una sola transición con centro siguiente = el más pesado: siempre hay órdenes compatibles (componentes del grafo de pares: caminos y ciclos). No está escrito en `RESULTADO.md`.

## 5. Pistas descartadas

- Reglas estáticas de borrado con pesos (más de 20).
- Perfil lexicográfico mínimo con clases ordenadas: falla en PG(2,5) y en espacios de 25 puntos.
- Regla voraz con un paso de anticipación: falla en 58 de 152 espacios grandes.
- "Siempre el más pesado" por dominancia: falla desde 5 puntos. Con primer centro libre: falla desde 7 puntos.
- Forma canónica por dominancia "recta final por los dos más livianos, primer centro libre, después peso decreciente": falla en 8 puntos (dos rectas de 4 puntos por el punto más pesado).
- Regla del Teorema 6 para rectas de 5 puntos: falla en diseños densos (PG(2,4), AG(2,5), S(2,5,41), S(2,5,61)).
- Empaquetar triángulos disjuntos (un generador por recta): imposible en espacios densos por densidad (a lo sumo 2/3).
- Órdenes canónicos de clases con pesos y rectas de 3 puntos (por peso, por máximo, puntas fijas): fallan entre 2 % y 35 %.
- Extensión hacia adelante: dado un orden de la etapa previa, no siempre existe un orden de la siguiente (ejemplo con dos pares pesados).

## 6. Problemas abiertos concretos

- P1. Rectas de hasta 3 puntos, pesos arbitrarios. Evidencia: "primer centro libre, después el más pesado" nunca falló (11.000 casos, STS de 13 y 15 puntos). Falta el argumento para encadenar etapas.
- P2. Pesos unitarios, espacios densos sin simetría (diseños con rectas de 5 puntos o más). Existen pilas en todas las pruebas. Falta un método general. Conjetura S: siempre existe una pila con clases ordenadas por tamaño.
- P3. Caso general con pesos. Conjeturas A, B y C de `RESULTADO.md`.
- P4. ¿Existe un espacio lineal sin pila (ni simple ni en tres direcciones)? Sería candidato a contraejemplo de la conjetura.

## 7. Herramientas

- `nested.py` (`search`), `nested_check.py` (`verify`: ideal de orden, pureza, Hilbert).
- `catalog3.py` (`load_catalog(m)`, `all_lines`): matroides simples de rango 3 hasta 10 puntos.
- `pgplanes.py` (`pg2`, `ag2`, `restrict`), `forced.py` (`random_linear_space`), `teo_pesos.py` (`difference_family`, `translates`).
- `sortedstack.py`: pilas con clases ordenadas (estado = conjunto y centro). `seqsearch.py`: secuencia fija, orden de clases libre, pesos unitarios.
- `heavyfirst.py` (`feasible_seq`): secuencia fija con pesos. `domstack.py`: dominancia. `revision/domlabel.cpp`: espacios etiquetados en C++.
- Cola de la Mac para cómputos pesados: `python3 ~/skills-compartidos/compartido/cola.py --gb <GB reales> --nombre <nombre> -- comando`, en segundo plano.

## 8. Idea nueva: empaquetado por coloreo, válido en todo corrango (27 de noviembre, tarde)

Estado: construcción verificada por código en casos al azar (`copaving.py`, corrangos 3, 4 y 5). Falta escribir el teorema en `RESULTADO.md` y pedir revisión.

- Marco: `M` de rango `r` y corrango `c ≥ 3`, `n = r + c`. `N = M*` es de pavimentación (todo conjunto de `c−1` puntos es independiente).
- Hipótesis: todo hiperplano de `N` tiene a lo sumo `c+1` puntos. Equivale a: todo circuito de `M` tiene al menos `r−1` elementos (y `N` de pavimentación).
- Sea `ρ` = cantidad de hiperplanos de `c+1` puntos y `λ` = cantidad de hiperplanos de `c` puntos.
- h-vector de `M`: `h_i = C(c+i−1, i)` para `i ≤ r−2`; `h_(r−1) = C(c+r−2, r−1) − ρ`; `h_r = C(c+r−1, r) − cρ − λ`.
- Identidad de conteo: `C(c+1, 2) ρ + c λ ≤ C(n, c−1)` (cada conjunto de `c−1` puntos está en un solo hiperplano).
- Construcción: variables `x_1..x_c`. Funcional `φ(m) = Σ (i−1) e_i mod (c+1)`.
  - `R` = `ρ` monomios de grado `r−1` con `φ = t`. Sus sombras superiores son disjuntas (monomios adyacentes tienen `φ` distinto).
  - `A` = monomios de grado `r−1` fuera de `R`.
  - `Λ` = `λ` monomios de grado `r` con `φ ∈ {t+1, …, t+c−1}`, fuera del ideal de `R`.
  - `B` = monomios de grado `r` fuera del ideal de `R` y fuera de `Λ`.
  - `Γ` = todos los monomios de grado `≤ r−2`, más `A`, más `B`.
- Por qué es puro: un `a ∈ A` con `φ(a) ≠ t` tiene un múltiplo con `φ = t−1`, que nunca está en el ideal de `R` ni en `Λ`. Un `a ∈ A` con `φ(a) = t` tiene el múltiplo `x_1 a`, con `φ = t`, fuera del ideal de `R` y fuera de `Λ`. Todo `u` de grado `r−2` tiene `c` múltiplos con `φ` distintos; a lo sumo uno está en `R`.
- Condiciones de conteo: `ρ ≤ K_t^(r−1)` y `λ ≤ |Mon_r| − K_t^(r) − K_(t−1)^(r) − (c−1)ρ`, con `K_s^(d)` = cantidad de monomios de grado `d` con `φ = s`.
- Tabla exacta del peor caso (usando solo la identidad de conteo): con `c = 3` alcanza para todo `n` de 5 a 69. Con `c = 4` falla solo en `n = 6..9`; `c = 5`: `n = 7..10`; `c = 6`: `n = 8..12`; `c = 7`: `n = 9..13`; `c = 8`: `n = 10..14`. Son casos de rango `r ≤ 6`; el rango `≤ 4` ya es conocido (Klee–Samper).
- Para una prueba general de los conteos: las clases de `φ` difieren en términos de orden menor. Con módulo primo `p ≥ c+1` y pesos `{0..c−1}` la desviación de cada clase es a lo sumo `2^(p−c)`.
- Extensiones posibles: hiperplanos de hasta `c+2` puntos (ápices a distancia ≥ 3: conjuntos de Sidon módulo `q ≈ c²`); corrango 3 con rectas de hasta 8 puntos por empaquetado de triángulos disjuntos (densidades de red: 6/7, 10/13, 15/19, 21/27; con 9 puntos la densidad 28/37 no alcanza); casos con "racimos" cuando `N` no es de pavimentación (un plano de nulidad 2 da `r` hiperplanos grandes cuyos ápices forman un camino).
- Límite del método: el empaquetado disjunto es imposible en diseños densos con rectas largas (PG(2,8) necesita ocupar el 80 %). Ahí hacen falta conos superpuestos, como en la pila de Singer.

## 9. Literatura (informe de un agente, 27 de noviembre)

- No encontró ninguna prueba del corrango 3 completo ni de R1 a R4 (Teoremas 3 a 6).
- Casos conocidos que se solapan: dual con simplificación uniforme y multiplicidades libres (Constantinescu–Varbaro, arXiv 1212.3226, Thm 3.5); dual con a lo sumo rango+2 clases paralelas (CKV, arXiv 1212.3426, Thm 2.18); tipo `h_s ≤ 5` (CKV Thm 3.3); toda truncación de una matroide (CKV Thm 1.10).
- Inferencia del agente: las truncaciones de matroides de corrango 2 dan `N` simple con rectas largas disjuntas dos a dos. Ese caso particular del Teorema 5 ya es conocido.
- Pavimentación: Merino–Noble–Ramírez-Ibáñez–Villarroel-Flores, arXiv 1008.2031. No encontró extensiones a "circuitos de tamaño ≥ r−1".
- Oh (arXiv 2609.17446): sistemas de fibras; prueba corrango 2, rango ≤ 4 y uniformes. Para corrango 3 falta la fibra del estrato completo. No menciona planos proyectivos.
- Klee–Samper (arXiv 1406.1951): reducción a rango `d` con a lo sumo `2d` elementos; rango 4 con computadora. No hay versión para corrango acotado.
- Tres variables: no hay caracterización de O-sucesiones puras. La conjetura del intervalo sigue abierta en tres variables.
- Sarmiento (arXiv 1805.07210): para `N` realizable, el problema equivale a una degeneración monomial con zócalo en un solo grado del ideal de cocircuitos.

## 10. Agentes en curso (lanzados el 27 de noviembre)

- Agente P1 (rectas de 3 puntos con pesos): escribe en `tmp/w3-stanley/`.
- Agente P2 (caso denso con pesos unitarios): escribe en `tmp/dense-stanley/`.
- Consumo semanal al lanzar: 35 %. Tope pedido por Alan: parar al llegar a 80 % usado, o al lograr un resultado de nivel 8 sobre 10.

## 11. Estado al cierre de la tarde del 27 de noviembre

- El Teorema 7 (todo corrango, dual de pavimentación con hiperplanos de hasta `c+1` elementos) está escrito en `RESULTADO.md`, sección 10, con Lema 8 (h-vector), Lema 9 (conteos) y Corolario 7.
- Verificación propia: 1.750 matroides al azar (`copaving.py`) y tabla exacta de conteos para `3 ≤ c ≤ 12`, `n ≤ 3500` (`copaving_counts.py`).
- Un agente revisor independiente está leyendo la sección 10. Escribe en `tmp/review-stanley-3/`.
- Rangos sin cubrir por los conteos: `r ≤ 5` con `c = 4, 5`; `r ≤ 6` con `6 ≤ c ≤ 11`; `r ≤ 7` con `c = 12`; `n < 2c³` con `c ≥ 13`.

Próximos pasos de esta línea (sin hacer):

1. Hiperplanos de hasta `c+2` elementos. h-vector: `h_(r−2) = U − ρ_2`, `h_(r−1) = U − cρ_2 − ρ_1`, `h_r = U − C(c+1,2)ρ_2 − cρ_1 − λ`. Presupuesto: `C(c+2,3)ρ_2 + C(c+1,2)ρ_1 + cλ ≤ C(n, c−1)`.
   - Ápices de altura 2 en una clase de un funcional con pesos de Sidon módulo `q_2` (ejemplos: `{0,1,3}` mod 7, `{0,1,3,9}` mod 13, `{0,1,4,14,16}` mod 21). Los conos quedan disjuntos.
   - Partir el símplice en dos regiones por `e_c ≥ θ`, con una franja libre de ancho 5. Región A para conos de altura 2; región B con el esquema del Teorema 7.
   - La densidad alcanza: `max(q_2 / C(c+2,3), 2/c) < 1`.
2. Familia general: hiperplanos de hasta `c+k`. La densidad alcanza para `c` grande con `k` fijo. En corrango 3 solo hasta `k = 5` (rectas de 8 puntos).
3. Caso con racimos (`N` no es de pavimentación): un plano de nulidad 2 y rango `c−2` da `r` hiperplanos grandes; sus ápices deben formar un camino de monomios adyacentes.
4. Idea de fondo sin resolver: en diseños densos con rectas largas hacen falta conos superpuestos con compensación. La pila de Singer es un ejemplo. No hay teoría general.

## 12. IDEA CLAVE: pilas virtuales (27 de noviembre, noche). Prioridad máxima.

Observación: con pesos unitarios, el h-vector depende solo de `n` y de la cantidad de rectas de cada tamaño. La pila no necesita geometría.

- Pila virtual: `k` filas. La fila `s` es una composición cualquiera de `n − s` (tamaños de ladrillos). Filas seguidas anidadas (cada junta nueva en una junta previa o una menos).
- `Γ` = unión de las escaleras de las filas, la fila `s` a altura `s − 1`. Es un ideal de orden puro de grado máximo `n − 3`.
- Serie de Hilbert: `Γ` tiene función de Hilbert `h_N` si y solo si, para todo `c ≥ 2`, la cantidad total de ladrillos de tamaño `c` (sumada sobre las filas) es
  `B_c = #{rectas con c+1 puntos o más} − [n − k ≥ c+1]`.
  (Cuenta: numerador `(1−y)·Σ_s y^(s−1)[1 − Σ_i y^(n−s−c_i) + …]`; el coeficiente de `y^(n−m)` da `B_(m−1) − B_m = λ_m − [m = n−k]` para `m ≥ 3`.)
- Transición unitaria: la fila siguiente es la misma lista de ladrillos con uno solo reducido en 1 (un ladrillo de tamaño 1 desaparece). Siempre es anidada.
- Con transiciones unitarias, el problema equivale a esto:
  - Elegir ladrillos iniciales de tamaños `μ_1, …, μ_d` con suma `n − 1`.
  - Cada celda `(i, c)` (la unidad `c` del ladrillo `i`) recibe un tiempo de vida `T(i,c)`: la última fila donde existe.
  - Los tiempos de las celdas removidas son `1, 2, …, k−1`, todos distintos. Las `n − k` celdas que sobreviven tienen tiempo `k`.
  - En cada ladrillo, `T(i,1) > T(i,2) > …` (las sobrevivientes forman un prefijo).
  - Condición: para cada `c ≥ 2`, la suma de la columna `c` es `𝔹_c = Σ_rectas (|ℓ| − c)^+ − (n − k − c)^+`.
- Es un problema de repartir los números `{1, …, k−1}` y `n−k` copias de `k` en columnas con sumas dadas e intercalado. No usa geometría.
- Si siempre tiene solución para las distribuciones de tamaños de rectas de espacios lineales, queda probado el corrango 3 completo sin pares en serie (pesos unitarios).
- Consecuencia inmediata ya válida: dos espacios lineales con la misma distribución de tamaños de rectas tienen el mismo h-vector. El Teorema 4 da entonces la conjetura para el dual de TODO plano proyectivo de orden potencia de primo (también los no desarguesianos), y para todo diseño con los parámetros de un diseño cíclico.
- Ejemplos: una recta de `K` puntos más puntos genéricos: un ladrillo de tamaño `K−1` que se achica una unidad por fila. PG(2,q) con `k = n−2`: `𝔹_c = v(q+1−c)`; sirve una fila inicial con dos ladrillos de cada tamaño `1..q`.
- Pendiente: (1) verificar por código la equivalencia y resolver casos chicos; (2) construcción general y demostración; (3) versión con pesos (filas con grosor `a_j` y tolerancia).

## 13. Pilas virtuales: estado al 27 de noviembre, noche (LEER PRIMERO)

Hecho central: con pesos unitarios el h-vector depende solo de `n` y de los tamaños de las rectas. Una pila no necesita geometría.

### 13.1 Modelos probados por código (todos verificados con `virtual_check.py`: ideal de orden, pureza, Hilbert)

- **Problema U** (`virtual_u.py`): transiciones unitarias. Arreglo `N[s][c]` decreciente en `s` y en `c`, filas con suma `n−s`, columnas con suma `𝔹_c = Σ_L (|L|−c)^+ − (f−c)^+`. Falla con algún `f` (ejemplo: `[5,5,3,3,3]` con `f=5`). Siempre sirvió algún `f` hasta 10 puntos.
- **Problema SA** (`virtual_sa.py`): filas ordenadas, cambios `−,+,−,…` alternados. Condición lineal: `R(s,c) = Σ_{c'≤c} N[s][c']` baja 0 o 1 por paso. Sirve en todo el catálogo con `f=K` y con `f=2`, y en 300 espacios al azar hasta 30 puntos.
- **Modelo C** (`virtual_c.py`): cadenas que solo se achican. En cada paso se achica un conjunto `E` de cadenas. Todas menos la de más a la derecha desprenden un ladrillo de tamaño 1. Arreglo `M[s][c]` (cadenas de tamaño `≥ c`, `c ≥ 2`): decrece en `s` y en `c`; `M[s+1][c−1] ≥ M[s][c]`; columna `c` suma `𝔹_c`; capacidad `2M[s][2] + M[s][3] + … ≤ n−s`. No pide suma exacta por fila: los unos rellenan.
- El Modelo C equivale a un tablero semiestándar (patrón de Gelfand-Tsetlin) con sumas de filas `R_j = Σ_i (m_i − j)^+` y cota de capacidad sobre el contenido. `m_i = K_i − 1`.

### 13.2 Evidencia del Modelo C

- Catálogo completo hasta 10 puntos: solución con `f=K` y con `f=2`.
- Diseños: `PG(2,q)` y `AG(2,q)` con `q ≤ 9`, `S(2,4,v)`, `S(2,5,v)` (parámetros; vale para todo espacio con esos tamaños).
- 2.500 presupuestos al azar con la condición diagonal `Σ_i (K_i − i)^+ ≤ k` (1.893 ajustados, 1.803 densos): todos con solución.
- Mínimo `k` con solución = cota de área en 20 de 21 familias probadas. Excepción: `[7,7,7]` con `K=8`.
- Enumeración `K ≤ 7`, `k ≤ 8`, hasta 4 rectas grandes: 1.189 casos con área suficiente, 7 fallas. Todas violan la condición diagonal y tienen `k` chico.

### 13.3 Conjetura H*

Si `Σ_i C(K_i,2) = C(n,2) − C(K,2)`, `K_i ≤ K` y `Σ_i (K_i − i)^+ ≤ k`, el Modelo C tiene solución. Todo espacio lineal cumple las tres hipótesis con `L_0` = recta mayor. H* implica la conjetura de Stanley para todo matroide de corrango 3 con dual simple.

### 13.4 Hechos probados útiles

- El promedio de las pilas reales sobre todos los órdenes es una solución fraccionaria de U, SA y C. Razón: `E[N_c(s)] = Σ_L (K'_L/k) P(ε_L + Hip(k−1, K'_L−1, k−s) ≥ c)` decrece en `s`.
- Los politopos de U y SA no son enteros en general. Con presupuestos de rectas, SA casi no tiene brecha.
- Partir las rectas en manojos da soluciones del Modelo C con conteos automáticos: cadena del manojo = unión ordenada de las escaleras. Solo falta chequear la capacidad. Un solo manojo sirve si `Σ_L (K_L − 2)^+ ≤ k`. Escaleras puras sirven si `Σ_{K_L ≥ 3} (K_L − 1) ≤ n − 1`.
- Sumar una recta de tamaño `m+1` = sumar `(m−1, m−2, …, 1)` a las filas del tablero. Cada incremento unitario de una etiqueta `v → v+1` agrega una celda en la fila `v+1` de la pila.

### 13.5 Pendiente

1. Demostrar H* (o una versión con hipótesis más fuerte). Ideas: inducción en rectas con incrementos unitarios; argumento de intercambio que mueve masa entre filas; estructura de Gelfand-Tsetlin.
2. Versión con pesos: filas de grosor `a_s`; condición ordenada `G(s,c) − G(s+1,c) ∈ [0, a_{s+1}]`.
3. Teorema computacional: enumerar todos los multiconjuntos de tamaños admisibles hasta `n` puntos y resolver el Modelo C.

## 14. Regla voraz explícita (27 de noviembre, noche). RESULTADO MÁS FUERTE HASTA AHORA.

### 14.1 Formulación con etiquetas

- `L_0`: recta mayor, `K` puntos. `k = n − K`. Rectas restantes: `m_i = K_i − 1`. `J = max m_i − 1`.
- Nivel `j` (1..J) cuenta cadenas de tamaño `≥ j+1`. Necesidad `R_j = Σ_i (m_i − j)^+`.
- Cadena = etiquetas `t_1 > t_2 > … > t_p`. `t_j` = última fila de la pila con tamaño `≥ j+1`. Etiquetas iguales a `k` pueden repetirse (cadena viva en la última fila).
- Suma por nivel: `Σ_cadenas t_j = R_j`.
- Capacidad ⟺ la partición de todas las etiquetas (con `t_1` contada dos veces) cabe en el tablero `τ = (k^K, k−1, …, 1)`.
- Holgura: `área(τ) − (2R_1 + R_2 + … + R_J) = b` = cantidad de rectas distintas de `L_0`. Por de Bruijn–Erdős, `b ≥ n − 1` = cantidad de filas del tablero.

### 14.2 Regla voraz (`virtual_greedy.py`)

Recorré las filas del tablero de la más larga a la más corta. Cada fila va al nivel con mayor necesidad restante, entre los niveles con cadena disponible (`cuenta[j] < cuenta[j−1]`). Empate: nivel menor.
El nivel 1 usa dos filas seguidas por cadena (la primera es el "nivel 0"). Etiqueta = `min(largo de la fila, necesidad, etiqueta previa − 1)`.

- Verificada (ideal de orden, pureza, Hilbert): todos los multiconjuntos admisibles con `n ≤ 13`; `PG(2,q)` y `AG(2,q)` con `q ≤ 13`; `S(2,3,v)`, `S(2,4,v)`, `S(2,5,v)`.
- 20.000 presupuestos al azar con condición diagonal (`K ≤ 12`, `k ≤ 30`): la regla termina siempre (sin verificación completa en esa corrida).
- Programación entera (Modelo C): todos los admisibles hasta `n = 19`, sin fallas.

### 14.3 Por qué funciona (modelo continuo)

En el continuo, los niveles activos comparten por igual las filas de cada largo `v`. El nivel `j` deja de recibir en `v = ℓ_j`, con `ℓ_j² − ℓ_(j+1)² = 2(j+1)β_j` y `β_j = R_j − R_(j+1)`. Entonces `ℓ_1²/2` = área total de ladrillos grandes: empaquetado perfecto. "Mayor necesidad primero" reproduce ese reparto.

### 14.4 Falta demostrar

Conjetura G: la regla voraz termina con todas las necesidades en cero para todo espacio lineal. Implica la conjetura de Stanley para todo matroide de corrango 3 con dual simple.
Dificultad: acotar el desperdicio del final (cuando la necesidad es menor que la fila). Desperdicio = cadenas (1 por cadena) + recortes finales. Cota fácil: cadenas `≤ (n−1)/2`.
Ideas: terminar los niveles de arriba hacia abajo; usar filas cortas de largo exacto para el resto; el régimen difícil es `K² ≳ n`.
Variante ascendente (filas de la más corta a la más larga, turnos J, J−1, …, 0): la primera ronda es la escalera pura de la recta mayor.

### 14.5 Resultados de los agentes (sin revisión independiente)

- Agente de redes (`tmp/dense-stanley/`): Teorema R. Red de orden `n` y grado `r`, `ν = n + 1 − r`. Si `3ν ≥ n − 1`, hay pila anidada real con pesos unitarios. Pilas reales verificadas en los 4 planos proyectivos de orden 9 y en los planos afines de orden 9.
- Agente de pesos (`tmp/w3-stanley/`): Teorema D (inyección de clases nuevas en previas con peso menor o igual ⟹ etapa anidada, cualquier matroide de rango 3). Teorema E (rectas de 3 puntos, a lo sumo dos clases pesadas por etapa). Contraejemplo de 14 puntos (dos Fano con pesos escalados) a la regla "primer centro libre, después el más pesado".
- Revisor del Teorema 7: sin errores; cotas duales (D1), (D2) incorporadas; el Lema 9 vale ahora para `3 ≤ c ≤ 12` en todo rango.

## 15. Estado al 27 de noviembre, fin de la noche

- `RESULTADO.md` tiene la sección 11 nueva (pilas virtuales, Teoremas 8, 9 y 10, Algoritmo G, Conjetura G). Copia previa: `RESULTADO.md.bak_antes_seccion11`.
- Sección 10 corregida con los 10 defectos del revisor y las cotas duales. El Lema 9 vale para `3 ≤ c ≤ 12` en todo rango.
- Cómputo hecho: Algoritmo G con verificación completa en todos los admisibles con `n ≤ 22` (662.540); diseños con `v ≤ 200` (170) con verificación completa; diseños con `v ≤ 1000` (1.035) y planos de orden `≤ 64` (125) con chequeo de etiquetas; programación entera hasta `n = 20`.
- En curso: corrida voraz de `n = 23` (`logs/virtual_greedy_14_23.log`); agente revisor de la sección 11; agente que intenta demostrar la Conjetura G (escribe en `agente_prueba/DEMOSTRACION.md`).
- Pendiente al recibir a los agentes: aplicar defectos; si hay demostración (total o parcial) de la Conjetura G, revisarla con cuidado antes de sumarla; actualizar `NMAX` si termina `n = 23`.
- Idea para pesos (sin desarrollar): pila virtual con filas de grosor `a_s`; cada ladrillo de peso `w` en fila de grosor `a` aporta `y^(n−w) − y^(n−a−w)`; condición ordenada `G(s,c) − G(s+1,c) ∈ [0, a_(s+1)]`. Con filas finas (grosor 1) hace falta `B_c = #{rectas de peso > c} − Σ_{a_p > c} (d_p − 1) − [f > c] ≥ 0`, que falla con 4 puntos pesados en posición general.

- Actualización: la corrida voraz de `n = 23` terminó sin fallas (545.462 casos). Total verificado con `4 ≤ n ≤ 23`: 1.208.002 multiconjuntos admisibles. `RESULTADO.md` ya dice 23.

## 16. Revisión de la sección 11 (27 de noviembre, noche): la Conjetura G es FALSA

- El revisor confirmó todos los lemas, teoremas y corolarios de la sección 11 con código propio (`revision/seccion11/`).
- La regla voraz (Algoritmo G) FALLA en espacios reales. Primer caso: `PG(2,11)` restringido a 4 rectas concurrentes, 45 puntos (`contraejemplo_G.py`). Otro: 5 rectas en posición general de un plano de orden 13, 60 puntos. Admisible no real: 34 puntos.
- Mecanismo: un nivel con necesidad apenas mayor que la fila actual toma la fila entera y le queda un resto chico. Dos niveles seguidos con resto 1 chocan en la misma cadena por el orden estricto (E1).
- En el caso de 45 puntos el Teorema 9 tiene solución entera (verificada). Ningún teorema cae.
- `RESULTADO.md` corregido: la sección 11 enuncia ahora la **Conjetura H** (existencia de solución entera de (a)–(e)) y documenta las fallas del Algoritmo G.
- Datos del revisor: su implementación de G termina bien en los 37.336.112 admisibles con `24 ≤ n ≤ 29`. En 1.448.371 espacios reales halló 2.587 fallas, todas con 45 puntos o más (`revision/seccion11/fallas_reales.pkl`).
- En curso: corrida propia `virtual_labels.py admisibles 24 29` (`logs/virtual_labels_admisibles_24_29.log`); corrida completa de 24 y 25 puntos; agente que busca una variante robusta de la regla y una demostración (avisado del contraejemplo).
- Ideas para una regla robusta: servir un nivel cuando la fila mide exactamente su necesidad; emparejar los niveles pendientes con filas por la condición de Hall (cada nivel recibe la fila más corta posible); terminar los niveles de arriba hacia abajo.

- Actualización: `virtual_fallas.py` resolvió por programación entera las 4 distribuciones reales (45 a 48 puntos) donde G falla. Todas con pila verificada. La Conjetura H sigue en pie.

- Actualización: corrida completa de `n = 24` (975.245) y `n = 25` (1.743.429) sin fallas. Total con verificación completa, `4 ≤ n ≤ 25`: 3.926.676. `RESULTADO.md` ya dice 25. Registro de diseños regenerado: 171 juegos con `v ≤ 200`.

- Actualización: corrida propia `virtual_labels.py admisibles 24 29` sin fallas (37.336.253 casos, incluye 141 vacíos; coincide con el revisor). Total `4 ≤ n ≤ 29`: 38.544.255. El Teorema 10 y el Corolario 10 dicen ahora 29 elementos.
