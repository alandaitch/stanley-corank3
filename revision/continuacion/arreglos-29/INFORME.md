# Revisión de `avances-2026-11-29/arreglos/PRUEBA_COORDINADOR.md`

Fecha: 29 de noviembre de 2026. Revisor: IA, independiente y adversarial. Ningún humano revisó esto.
Rutas relativas a la carpeta base `stanley/`.

## 1. Veredicto global

**Teorema: probado salvo detalles menores de redacción.** No hallé ningún hueco ni contraejemplo.
Revisé la versión con Hecho 1 y Paso 5 en "versión 2" (aviso del coordinador). Las dos versiones nuevas están bien.
Corrección del enunciado: cambiá "`m ≥ 4`" por "`m ≥ 3`, rectas no todas concurrentes". Con PG y `m ≥ 4` es lo mismo.
El Corolario sobre el tipo universal no tiene prueba en el archivo: queda sin revisar.

Cómputo independiente: 4.000 arreglos en PG al azar (3.312 con bloques de 3), más 1.510 con 3 rectas y 1.020 sobre testigos del catálogo. **0 fallas.**
Realizabilidad: 51 de las 57 geometrías con rectas de 3 puntos (4 a 8 puntos) son `N_A`. Fano no aparece. Tampoco el no-Fano.

| Paso | Veredicto |
|---|---|
| Hecho 1 (versión 2) | Probado |
| Hecho 2 | Probado |
| Espacio lineal `N_A`, `d_p` | Probado |
| Paso 1 (monotonía) | Probado |
| Lema de cruce | Probado |
| Paso 2 (arista = máximo de extremos) | Probado |
| Paso 3 (regiones; `u = min(f¹, f²)`) | Probado |
| Paso 4 (convexidad tropical de `R_b`) | Probado |
| Paso 5 versión 1 (disco) | Probado salvo detalles (retracción no justificada; se arregla con un politropo) |
| Paso 5 versión 2 (ventana `W`, `h_t`) | Probado |
| Paso 6 (Bayer–Sturmfels) | Probado |
| Paso 7 (conteo) | Probado |
| Paso 8 (nivel, zócalo, pureza) | Probado salvo detalle (fijar `D = −β` con el valor en `y = 1`) |
| Hipótesis `m ≥ 4` | Innecesaria; corregir a "no todas concurrentes" |
| Corolario (tipo universal) | Sin prueba en el archivo; no revisado |
| Observación de dualidad (§1) | Correcta (cómputo, 0 discrepancias); no se usa |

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

### 3.1 Versiones 2 (aviso del coordinador, 06:05 UTC)

**Hecho 1, versión 2.** Probado. Rehice cada paso.
- Si el máximo de `f` se repite tres veces, `f` es constante y `f − d` tiene máximo único (en `γ`). Bien.
- El máximo de `f − d` debe incluir a `k`, porque `f_i − d_i ≠ f_j − d_j`. Bien.
- Las desigualdades dan `d_k < d_i < d_j`, o sea `k = γ`, `i = β`, `j = α`. Bien.
- Comprobé la fórmula: `v − c_p = −(d_β − d_γ) e_γ` da `f = (0, 0, −(d_β − d_γ))` en `(α, β, γ)`. `v − c_{p'}` da `(−d_α, −d_β, −d_β)`: máximo doble. Las dos expresiones de `v` coinciden módulo `(1,1,1)`.
- `v ≠ c_p` porque `d_β > d_γ`. `v ≠ c_{p'}` porque `d_α > d_β`.
- Consecuencia útil: el cruce de `p` y `p'` cae en `ρ_γ(c_p)` y en `ρ_α(c_{p'})`. Mi cómputo concuerda.

**Paso 5, versión 2.** Probado. Reemplaza mi arreglo de la versión 1 y lo cubre.
- `W = { |q_i − q_j| ≤ M }` es cerrado por `max` de representantes: si `r_i = λ + q_i`, entonces `r_i − r_j ≤ q_i − q_j ≤ M`. Luego `K = R_b ∩ W` es tropicalmente convexo y compacto.
- La homotopía `h_t(q) = max(q, p_0 + t(1,1,1))` con representantes `q_3 = 0` es continua en `(t, q)`. Es una combinación tropical de `q` y `p_0`, luego queda en `K`. Para `t ≪ 0` es la identidad. Para `t ≫ 0` vale `p_0 + t(1,1,1) ≡ p_0`. Bien. Ya no hace falta citar a Develin–Sturmfels.
- "Una región no acotada no contiene una recta completa": cierto. El cono de recesión de una región con sectores usados `U ≠ ∅` es `{ d_i ≥ d_j : i ∈ U }`. Es puntiagudo módulo `(1,1,1)`.
- "El borde es un solo camino rayo–aristas–rayo": cierto para un polígono convexo no acotado y puntiagudo.
- `F ∩ W` es un polígono convexo. `∂F ∩ W` es conexo porque cada rayo sale de `W` una vez. El resto del borde es un solo arco `α_F`.
- El arco abierto `α_F` sólo está en la clausura de `F`. Dos rayos no salen por el mismo punto de `∂W`: se cortarían en un vértice fuera del interior de `W`.
- Detalle menor: el colapso trata a `α_F` como una sola 1-celda, aunque doble en una esquina del hexágono. Es válido en un complejo CW regular.

## 4. Hipótesis (tarea 3)

- **`m ≥ 4`.** No hace falta. La hipótesis real es "las rectas no son todas concurrentes".
  Con PG y `m ≥ 4` eso es automático (Hecho 2: a lo sumo 3 rectas por punto).
  Con `m = 3` no concurrentes, el teorema vale (1.510 de 1.510). `N_A = U_{3,3}` con pesos.
  Con `m = 3` concurrentes, `N_A` tiene rango 2. El cruce tiene etiqueta `0`, `I_A = R`, `Γ_A = ∅`. El enunciado lo excluye bien ("no hay un bloque con todos los puntos").
  Enunciado corregido sugerido: "Sea `A` un arreglo en PG de `m ≥ 3` rectas, no todas concurrentes".
- **Rayo sin cruces.** No rompe nada. No aporta aristas acotadas. El Paso 7 cuenta `k = 0`. Está en mis 4.000 casos.
- **Todas las rectas por un punto.** Sólo posible con `m ≤ 3` en PG. Ver arriba.

## 5. Realizabilidad (tarea 4)

Catálogo: `catalog3_8.pkl` (todas las geometrías simples de rango 3, 4 a 8 puntos). Filtré las de rectas de exactamente 3 puntos: 57.
Métodos:
- Azar: ápices enteros en cajas `[−K, K]^2`, `K = 2..6`, 50 s. Halló 27.
- Construcción dirigida (`realiza2.py`): coloca ápices uno a uno. Si `p` cierra un bloque `{p, q, r}`, pone `c_p` sobre el rayo libre del cruce de `L_q` y `L_r`. Reinicios al azar, hasta 22 s por geometría. Halló 24 más.
- Cada testigo pasó el control completo del teorema con 20 vectores de pesos al azar: 1.020 casos, 0 fallas (`testigos.py`).

| Puntos | Geometrías con rectas de ≤ 3 puntos | Realizadas como `N_A` en PG | No halladas |
|---|---|---|---|
| 4 | 2 | 2 | – |
| 5 | 3 | 3 | – |
| 6 | 6 | 6 | – |
| 7 | 14 | 12 | (7,14) no-Fano; (7,21) **Fano** |
| 8 | 32 | 28 | (8,28) no-Fano + punto libre; (8,51) Fano + punto libre; (8,52) no-Fano + punto sobre una recta nueva; (8,60) Möbius–Kantor 8_3 |
| Total | 57 | 51 | 6 |

Índices `(m, i)` = posición `i` en la lista `catalog3_8.pkl[m]`. Testigos en `realiza_out2.pkl`.
Fano no aparece: ni al azar ni por construcción dirigida. Coherente con la Proposición 4.2 de `avances-2026-11-29/general/RESULTADO.md`.
Las 6 no halladas contienen a Fano, al no-Fano o son Möbius–Kantor. Patrón: el no-Fano parece no realizable en PG. Esto es evidencia de búsqueda, no una prueba.

## 6. Sin PG (tarea 5)

Arreglos con ápices enteros en cajas `[−K, K]^2`, `K = 1..3`, sin PG (todos con rayos superpuestos). `I_A` generado por las etiquetas de cruces y ápices.
"Espacio de concurrencia": conjuntos maximales de rectas por un vértice común.

| Medida | Valor |
|---|---|
| Arreglos sin PG no todos concurrentes (`sin_pg.py`, dos semillas, y `sin_pg_mat.py`) | 565 + 155 + 41 = 761 |
| `Γ_A` infinito | 0 |
| `Γ_A` no puro | **0** |
| Concurrencia es espacio lineal | 426 |
| … y Hilbert = `h` del dual de ese espacio con pesos `a` | 426 de 426 |
| Concurrencia no es espacio lineal (un par de rectas comparte un segmento con 2 vértices) | 67 + 41 |
| … y Hilbert = `h` de alguna perturbación en PG (25 intentos) | 0 de 67 |
| … y Hilbert = `h` de alguna geometría simple de rango 3 con los mismos pesos (catálogo completo, toda etiqueta; `m ≤ 6`) | 10 de 41 |

Lectura:
- La pureza parece sobrevivir sin PG. Es evidencia para la conjetura (a) de §4 de la prueba.
- Si dos rectas comparten un segmento, la función de Hilbert casi nunca es `h` de una matroide de rango 3 con esas clases paralelas.
  Ejemplo: ápices `(0,1), (2,1), (−1,0), (1,0), (−1,2)`, pesos `(2,2,1,1,1)`. `Γ_A` es puro con Hilbert `1, 3, 4, 5, 3`. Ninguna geometría simple de rango 3 sobre 5 puntos con esos pesos da ese vector.
- Conclusión: sin PG, `Γ_A` no certifica una matroide prefijada. Rehacer los Pasos 2, 3 y 7 no basta: hay que decidir de qué matroide es certificado.

## 7. Programas

Todos en `revision/continuacion/arreglos-29/`. Un hilo, menos de 3 minutos cada uno.

| Programa | Qué hace | Salida |
|---|---|---|
| `trop.py` | Biblioteca: sectores, tipo estricto, cruces, aristas, regiones acotadas, `I_A`, `Γ_A`, control de `X_{≤b}`, `h` del dual por conjuntos generadores | – |
| `brute_h.py` | `h` del dual por fuerza bruta sobre elementos (control de `trop.h_dual`) | 40 casos, 0 diferencias |
| `run_pg.py` | Tarea 1: arreglos en PG al azar, controles (i), (ii), (iii), Pasos 1 a 3, `χ`, Paso 6 | `log_pg_2.txt`, `fallas_pg_*.pkl` (vacías) |
| `dualidad.py` | Control de la observación de dualidad | 0 discrepancias |
| `realiza.py` | Tarea 4: búsqueda al azar e isomorfismo con el catálogo | `log_realiza.txt`, `realiza_out.pkl` |
| `realiza2.py` | Tarea 4: construcción dirigida | `realiza_out2.pkl` |
| `testigos.py` | Teorema sobre los 51 testigos, 20 pesos cada uno | `log_testigos.txt` |
| `sin_pg.py` | Tarea 5: arreglos sin PG; concurrencia y perturbaciones | `log_sin_pg.txt`, `log_sin_pg2.txt` |
| `sin_pg_mat.py` | Tarea 5: busca una geometría del catálogo con la misma función de Hilbert | salida en pantalla, resumida en §6 |

Nota: la primera corrida de `realiza2.py` tenía un error de signo en la dirección `e_3`. Lo corregí. Las cifras de §5 son de la versión corregida.
No quedan procesos corriendo.
