# Revisión de `avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md`

Fecha: 29 de noviembre de 2026. Revisor: IA, independiente y adversarial. Ningún humano revisó esto.
Rutas relativas a la carpeta base `stanley/`.

## 1. Veredicto global

(en redacción)

## 2. Cómputo independiente (tarea 1)

Programas propios, escritos desde cero. No usé `arreglo.py`, `verificar.py` ni `realizar.py`.
Aritmética exacta con `Fraction`. Coordenadas `(x, y) = (x, y, 0)`.

Controles por arreglo:
- Hecho 1: cada par de rectas se corta en un solo punto.
- (i) `Γ_A` finito y puro de grado `n − 3`.
- (ii) máximos de `Γ_A` = `{ s(F) − (1,1,1) : F región acotada }`, como conjuntos.
- (iii) función de Hilbert de `R/I_A` = `h` del dual de `(N_A, a)`.
  Calculé `h` por conteo de conjuntos generadores de `N`, sin usar la fórmula del numerador.
  Validé ese conteo contra fuerza bruta sobre los elementos (40 casos, 0 diferencias).
- Pasos 1 a 3: etiqueta de arista = máximo de sus extremos; etiqueta de región = máximo de sus vértices.
- Característica de Euler de `X` igual a 1.
- Paso 6 (en una submuestra): `X_{≤b}` conexo con `χ = 1` para todo `b` en la retícula de valores de etiquetas.
  En un complejo plano de dimensión 2, conexo con `χ = 1` implica acíclico.

Resultado, semilla 2 (`log_pg_2.txt`):

| Medida | Valor |
|---|---|
| Arreglos en PG probados (4 a 9 rectas, pesos 1 a 5) | 4.000 |
| Con al menos un bloque de 3 puntos | 3.312 |
| Bloques de 3 puntos en total | 4.015 |
| Con control completo de `X_{≤b}` (Paso 6) | 400 |
| Fallas de cualquier control | **0** |

Con 3 rectas en PG (semilla 1, 1.560 arreglos):
- 1.510 sin concurrencia: el teorema vale en todos.
- 50 con las tres rectas concurrentes: el cruce tiene etiqueta `(0,0,0)`. Entonces `I_A = R` y `Γ_A` es vacío. Es el caso excluido de rango 2.

Control extra de la observación de dualidad (§1 de la prueba, no se usa en la prueba):
1.500 arreglos en PG, todas las ternas. "Bloque de 3" coincide con "ápices sobre una recta tropical min, uno por rayo". 0 discrepancias (`dualidad.py`).

## 3. La prueba, paso por paso (tarea 2)

**Hecho 1.** Probado. `c_{p'} ∈ L_p` sii el máximo de `c_{p'} − c_p` se repite. PG lo impide.
Rayos superpuestos piden `c_{p'} − c_p ∈ R e_j` módulo `(1,1,1)`: dos coordenadas iguales. PG lo impide.
No hay rayos antiparalelos: las direcciones son `−e_1, −e_2, −e_3`. Sin ápice sobre la otra recta ni superposición, el corte es un punto transversal.

**Hecho 2.** Probado. Dos rectas por `v` con el mismo `j` dan `c − c' ∈ R e_j`. Además, por el Hecho 1 un cruce nunca es un ápice.

**Espacio lineal `N_A`.** Probado. Dos cruces distintos sobre `L_p` dan bloques distintos: si no, dos rectas se cortarían dos veces. Luego `d_p` = cruces sobre `L_p` = bloques por `p`.

**Paso 1.** Probado. Detalle implícito: una celda abierta `σ` está contenida en `L_p` o no la toca. Si toca `S_i(c_p)` y es conexa, queda dentro de `S_i(c_p)`.

**Lema de cruce.** Probado. El corte existe solo si `f_j(0) > f_β`. Si existe, es único y los sectores son los que dice. El ápice (`t = 0`) cuenta como "antes".

**Paso 2.** Probado. Rehice las cuentas. Coordenada `j`: `s(e)_j = s(u)_j ≥ s(u')_j`. Coordenadas `i ≠ j`: `s(e)_i = s(u')_i ≥ s(u)_i`. El caso del ápice está bien. El primer caso usa PG: `L_q` no contiene a `e`.

**Paso 3.** Probado. Verifiqué el cierre por mínimos de representantes.
Sea `r = min(q, q')` y `r_a = q_a`. Si `r_b = q_b`, entonces `r_a − r_b = q_a − q_b`. Si `r_b = q'_b`, entonces `r_a − r_b ≤ q'_a − q'_b`. Las dos cotas valen.
Con `f¹, f²` normalizados en `q_i = 0`: `u_j = f¹_j` y `u_k = f²_k`. Luego `u` maximiza las dos diferencias.
La clausura es compacta porque `F` es acotada. El borde de `F` sólo tiene aristas acotadas, así que el Paso 2 se aplica.

**Paso 4.** Probado. La definición `max(λ + q, μ + q')` es correcta en `R^3/R(1,1,1)`: sumar una constante a `q` o `q'` se absorbe en `λ` o `μ`.
"Por simetría" es legítimo: `i` está fijo y se elige qué término alcanza `q''_i`.
Contractibilidad: Develin–Sturmfels, "Tropical convexity", Teorema 2 ("todo conjunto tropicalmente convexo es contráctil").

**Paso 5.** Probado salvo detalles.
Detalle: la frase "`R_b` se retrae sobre `R_b ∩ D`" no está justificada para un disco euclídeo.
Arreglo: tomá `D = { q : |q_a − q_b| ≤ K }` con `K` grande. Es un politropo: tropicalmente convexo. Entonces `R_b ∩ D` es tropicalmente convexo y contráctil, sin retracción.
`R_b ∩ D` no es vacío: `R_b` es cerrado y unión de celdas, luego contiene un vértice. Tomá `K` mayor que los vértices.
El borde de `D` es un hexágono con lados en las direcciones `e_1, e_2, e_3`. Cada rayo sale por un lado no paralelo a él. Las celdas truncadas son polígonos convexos.
Una región truncada puede tocar el borde en varios lados (si contiene una esquina de `D`). Colapsá la región por un lado libre. Después colapsá los otros lados por su extremo libre. Después los rayos truncados.

**Paso 6.** Probado. `X` es un complejo poliedral (regiones acotadas convexas), luego regular.
Las etiquetas son el mcm de los vértices (Pasos 1 a 3). `X_{≤b}` = celdas acotadas de `R_b` = `B_b`, contráctil o vacío.
Es la hipótesis de Miller–Sturmfels, Proposición 4.5. Que algunas etiquetas de vértice no sean generadores mínimos no importa: la resolución sale no minimal.

**Paso 7.** Probado. Sobre una arista abierta de `L_p` no pasa otra recta (PG), luego `|s| = n − a_p`.
Un rayo con `k ≥ 0` cruces lleva `k` aristas acotadas. Un rayo sin cruces no aporta nada y no rompe la cuenta.
La fórmula de `β` sale de `χ(X) = 1`. Mi cómputo confirmó `χ(X) = 1` en los 4.000 casos.

**Paso 8.** Probado salvo un detalle de redacción.
Detalle: el coeficiente de `y^n` del numerador de `H_N` es una constante `D` sin fórmula en la sección 0.
Arreglo: el numerador de `H_N` se anula en `y = 1`. Eso da `D = −(1 − #rectas + Σ_p (d_p − 1))`.
Las rectas de `N_A` (incluidas las ordinarias) están en biyección con los cruces. Luego `D = −β` y los polinomios coinciden.
El resto está bien. Las cancelaciones unen sumandos de igual multigrado en grados homológicos vecinos. Las aristas tienen grado total `n − a_p < n`. Ningún generador de grado 3 se cancela.
`Tor_3` vive en los multigrados `s(F)`. El zócalo es `{ x^{s(F) − (1,1,1)} }`. En un álgebra monomial artiniana, cada monomio no nulo divide a uno del zócalo.
Consecuencia no escrita: regiones acotadas distintas tienen etiquetas distintas (cada multigrado del zócalo tiene dimensión 1). Mi cómputo lo confirma.

**Corolario (tipo universal).** No revisado. La prueba no lo justifica: sólo lo enuncia.
