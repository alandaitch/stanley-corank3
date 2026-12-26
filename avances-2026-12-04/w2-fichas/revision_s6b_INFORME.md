Autor: Claude Opus 5.5 (IA), revisor adversarial. Fecha: 5 de diciembre de 2026. Ningún humano revisó este informe.

# Revisión de §6.11 a §6.15 de `RESULTADO.md` (más §6.12 bis)

Alcance: Lema de núcleos (§6.11), criterio exacto (§6.12), Lema NI (§6.12 bis), Teorema γ (§6.13), Teorema SEP y sus Notas (§6.15).
Método: leí enunciados y pruebas. Escribí controles propios desde el texto. No leí `recta_fija.py`, `teorema_gamma.py`, `pesos_separados.py`, `lema_ni.py` ni `sondeo_general.py`. El generador de `L ∪ R` es propio.
Verificador final: `check_1axis` y `full_check_1axis` de `gp5_4_ag_lib.py` (otra IA).

## 1. Veredicto

| Resultado | Veredicto |
|---|---|
| A. Lema de núcleos (§6.11) | **Correcto.** Bordes incluidos. |
| B1. Criterio exacto (§6.12) | **Correcto**, con dos imprecisiones de notación (§2.1). |
| B2. Lema NI (§6.12 bis) | **Correcto.** |
| B3. Teorema γ (§6.13) | **Correcto.** La hipótesis `γ(R) ≥ a(L)` alcanza. Es justa: con `a(L) = γ(R) + 1` hay contraejemplos (§3.2). Una frase de "Casos" es imprecisa (§2.2). |
| C. Teorema SEP (§6.15) | **Correcto.** La excepción hace falta en la regla (§3.4). |
| D. Notas de §6.15 | **Correctas.** La relación con RS1 está dicha de menos (§2.3). |

No hallé ningún enunciado falso. No hallé huecos de prueba que cambien un resultado.

## 2. Huecos e imprecisiones

### 2.1 Criterio exacto (§6.12): notación de bordes

- Lugar: "Un **borde** es una posición entre dos lugares seguidos de `ω`".
  Problema: `q_u` del primer lugar y `q_u^+` del último no son bordes con esa definición. La prueba de γ y la de NI los usan.
  Corrección: incluí los dos extremos como bordes, con `f_s = 0` y `f_s = M_s`.
- Lugar: "Los cortes de la etapa `s` son los valores `f_s(q)`".
  Problema: esos valores incluyen `0`, `M_s` y repeticiones (lugares virtuales vacíos). Los cortes propios son los valores con `0 < f_s(q) < M_s`.
  Efecto: ninguno. Las pruebas excluyen todo valor `f_{s+1}(q')` de los núcleos, que es más fuerte. Un núcleo nunca contiene `0` ni `M_{s+1}`.

### 2.2 Teorema γ (§6.13): frase de "Casos"

- Lugar: "pesos de `R` grandes y sin coincidencias entre sumas".
  Problema: sin coincidencias no alcanza. Hace falta que dos sumas distintas difieran en al menos `a(L)`. Ejemplo: `R` con pesos `100, 101` no tiene coincidencias y da `γ = 1`.
  Corrección: escribí "sumas de subconjuntos de `R` separadas al menos por `a(L)`".
- Los otros dos casos son correctos. Pesos iguales `w`: `γ = w`. Múltiplos de `m`: toda suma es múltiplo de `m`, entonces `γ ≥ m`.
- La prueba la revisé paso por paso. Los dos casos (`q'` a la izquierda o a la derecha de `u`) cubren todo. Las desigualdades estrictas cierran: en cada caso queda una diferencia de sumas de subconjuntos en `(0, a(L))`.
  `r_{s+1} ∉ T'` y `r_t ∉ T` son ciertos. La ficha que muere (`t = s + 1`) entra sin cambios: su núcleo tiene `a(u) − 1` enteros.
  `r_1` nunca es ficha. Por eso su peso no aparece. Los lugares virtuales y las clases sueltas pesan a lo sumo `δ` y no tienen núcleo.
- Supuesto implícito: `|L| ≥ 2`. Con `|L| ≤ 1` lo que queda es colineal antes de la etapa `k`. No cambia nada de fondo.

### 2.3 Notas de §6.15: relación con RS1

- Lugar: "(SEP) es la hipótesis (H) del Teorema RS1 de otra IA".
  Es cierto para RS1 sin `h`. Pero SEP **no pide la condición (C)** de RS1. La excepción de la regla la reemplaza.
  Control: `15` instancias con (SEP) y sin (C); las `15` dan pila válida (§3.4).
  RS1 admite además un punto `h` de peso cualquiera. SEP no. Ninguno contiene al otro.
- "Contiene al Teorema RS": correcto. Con brechas `≥ g`: `a(r_t) + a(u) ≤ a(r_{s+2}) + g ≤ a(r_{s+1})`, y una clase suelta pesa `≤ g ≤ δ`.

### 2.4 Lema NI (§6.12 bis): sin huecos

- Cadena izquierda: `λ` y `B_{s+1}` crecen con el borde. Da `f_{s+1}(q') ≤ f_s(q_u)`. Correcto.
- Cadena derecha: `B^R_{s+1}` decrece con el borde y `Tot_{s+1} = Tot_s − δ`. Da `f_{s+1}(q') ≥ f_s(q_u^+) − δ`. Correcto.
- Identidad `f_s(q_u^+) = f_s(q_u) + a(X)`: correcta. La masa del lugar `u` en la etapa `s` es `a(u)` más la ficha. Vale para clase suelta (`a(X) = a(u)`) y para lugar virtual (`a(X) = a(r_t)`).
- "(F) implica (NI)": correcto. La segunda desigualdad de (NI) equivale a `B_s(q) − B_{s+1}(q) ≤ δ`.
- "(NI) no es necesaria": confirmado (§3.3).

### 2.5 Teorema SEP (§6.15): sin huecos

- Las clases de la etapa `s` distintas de `D_s` son `ℓ ∩ N_{s+2}` con `ℓ` por `p_s` sin `p_{s+1}`. (SEP) las acota por `δ + 1`.
- Caso excepción: `a(D_s) < a(Y_{s−1}) ≤ δ + 1` fuerza `a(D_s) = δ`. Correcto.
- Caso `D_s` última con `Y_s ≠ ∅`: los tres subcasos dan una última clase de la etapa `s + 1` con peso `≥ a(Y_s)`. Correcto. Con `a(Y_s) = 1` no cambia nada.
- Etapa final: `N_m ∖ p_m` es colineal y `p_m` no está en esa recta (si no, `m − 1` ya serviría). Entonces `Y_{m−1}` tiene a lo sumo un punto y es clase.
- La prueba no usa orden decreciente ni el tamaño de las rectas. Lo confirmé con órdenes al azar y rectas de 4 y 6 puntos.

## 3. Controles

Todos los programas están en esta carpeta. Cada uno toma `[semilla] [cantidad]`. Total de cómputo: menos de 2 minutos.

### 3.1 Lema de núcleos — `revision_s6b_nucleos.py`

- Exhaustivo: toda masa `M ≤ 11`, todo `δ` en `0..M − 1`, toda composición `π` de `M` y `π'` de `M − δ`.
- `2.794.155` pares. El Lema 4 vale en `888.890`. Desacuerdos con el criterio de núcleos: `0`. Desacuerdos con un Lema 4 propio: `0`.
- Reproducir: `python3 revision_s6b_nucleos.py 11` (7 s).

### 3.2 Criterio exacto y Teorema γ — `revision_s6b_gamma.py`, registro `revision_s6b_gamma.log`

- Generador: `k = 4..7`, fusiones de 2 o 3 rectas con pares disjuntos, rectas de `R` sin punto en `L` (0 %, 20 % o 40 %), 0 a 2 puntos libres.
- Pesos de `R`: iguales, múltiplos, grandes (15..120) o chicos (3..14). `γ(R)` por fuerza bruta sobre todas las sumas.
- `a(L) = γ(R)` en el borde con probabilidad 1/2. Si no, al azar en `[|L|, γ]`. Reparto al azar en `L`, a veces concentrado en un punto.
- `r_1` al azar. Resto decreciente con desempates al azar. Todos los `ω` si hay a lo sumo 6 lugares; si no, 25 al azar.
- Resultado (semilla 2): `2.000` instancias, `1.470` en el borde `γ = a(L)`. `324.953` pilas. Fallas del Lema 4: `0`.
  `1.619` ideales completos (masa `≤ 90`): `0` fallas.
- Criterio exacto contra `check_1axis`: `0` desacuerdos en las `324.953` pilas. Fuera de la hipótesis (pesos 1..9, `σ` y `ω` al azar): `5.000` pilas, `228` válidas, `0` desacuerdos.
- Control negativo, `a(L) = γ(R) + 1`: `666` instancias, `99.959` pilas, `324` fallas, en `27` instancias.
  Contraejemplo de menor masa a "para todo `ω`" con `a(L) = γ + 1`:
  - `R = {r1, r2, r3, r4}`, todos de peso 4. `γ = 4`.
  - `L = {u1, u2, u3}` con pesos `1, 2, 2`. `a(L) = 5`.
  - Rectas largas: `L`, `{r1, r4, u1}`, `{r1, r2, u2}`, `{r3, r4, u3}`. Las rectas `r2r3`, `r1r3`, `r2r4` no cortan `L`.
  - `σ = (r4, r3, r1, r2)`. `ω = (v_r2r3, v_r1r3, u1, u2, u3, v_r2r4)`.
  - Etapa 1: pesos `[5, 2, 6, 4]`, cortes `5, 7, 13`. Etapa 2: pesos `[4, 4, 1, 2, 2]`, cortes `4, 8, 9, 11`. `δ = 4`. El corte `8` no tiene pareja en `[8, 12]`.
- Reproducir: `python3 revision_s6b_gamma.py 2 2000` (40 s).

### 3.3 Lema NI — `revision_s6b_ni.py`, registro `revision_s6b_ni.log`

- `20.000` pares (instancia, `ω` al azar), `k = 4..6`. Cuatro regímenes: `L` liviano, `L` pesado, mixto, `R` empatado. `σ` al azar, o `r_1` al azar y resto decreciente.
- Lema 4 en `7.171`. (NI) en `2.096`. `(F)` en `295`.
- (NI) sin Lema 4: `0`. `(F)` sin (NI): `0`.
- Bajo la hipótesis de γ: `452` pares; Lema 4 en los `452`; (NI) en `246`. Entonces (NI) falla en `206` pares con pila válida.
  Ejemplo: `R` de peso 8, `L = {u1..u4, f1}` con pesos `2, 2, 2, 1, 1`; rectas `{r3,r4,u1}`, `{r1,r2,u1}`, `{r1,r3,u2}`, `{r1,r4,u3}`, `{r2,r3,u4}`; `σ = (r2, r3, r1, r4)`; `ω = (u2, u1, v_r2r4, u3, f1, u4)`.
- Reproducir: `python3 revision_s6b_ni.py 3 20000` (2 s).

### 3.4 Teorema SEP y Notas — `revision_s6b_sep.py` y `revision_s6b_sep_extra.py`, registros `.log`

- Geometrías: subconjuntos de `PG(2,2)` (5–7 puntos), `PG(2,3)` (5–9), `PG(2,5)` (6–10, rectas de hasta 6 puntos) y `L ∪ R` propias (`|R| = 3..5`, `L` con 2 a 14 puntos).
- Orden de borrado al azar: no decreciente. Peso de `p_1` y de los puntos después de `p_m`: al azar hasta 40.
- Ventanas `p_m, …, p_2` fijadas de atrás hacia adelante: (SEP) en igualdad con probabilidad 0,7; si no, holgura 1 o 2.
- Resto de las clases en orden al azar.
- Resultado (semilla 2): `4.997` instancias. `4.791` con igualdad en (SEP) en alguna ventana. `2.481` con rectas de 4 o más puntos. `1.059` transiciones con `a(Y_s) = 1`. `984` usos de la excepción.
  Fallas del Lema 4: `0`. `2.230` ideales completos: `0` fallas.
- Control negativo, una ventana 1 por debajo de (SEP): la regla falla en `648` de `4.701`.
- Caso unitario con rectas de a lo sumo 3 puntos: `34` geometrías, todos los órdenes, `64.200` órdenes. (SEP) falla en `0`. La pila falla en `0`.
  Con una recta de 4 puntos `{a,b,c,d}` y un punto `e`: el orden `a, e, b, c, d` viola (SEP). La Nota pide bien "a lo sumo 3 puntos".
- Caso superincreciente: `1.665` instancias. (SEP) falla en `0`. La pila falla en `0`. `872` ideales completos, `0` fallas.
- ¿Hace falta la excepción? Sin ella (siempre `D_s` última): `559` fallas en `2.997`.
  Ejemplo: `L = {f1, f2, u1, u2, u3}`, rectas `{r1,r2,u1}`, `{r1,r3,u2}`, `{r2,r3,u3}`. Orden `u3, u2, f2, r2, r3, r1, f1, u1`. Todos los pesos 1 salvo `a(u3) = 2`.
- SEP sin (C) de RS1 (orden "R primero, decreciente"): `843` instancias con (SEP), `15` sin (C), las `15` con pila válida.
- Reproducir: `python3 revision_s6b_sep.py 2 5000` (25 s) y `python3 revision_s6b_sep_extra.py 5 3000` (15 s; importa el primero y lo corre entero).

## 4. Qué no revisé

- §6.14 (sondeos, censo de familias, Conjetura RLω) y §6.16.
- El paso de "pila anidada en 1 eje" a "Conjetura A literal". Lo tomé como teorema previo. Solo lo controlé caso por caso con `full_check_1axis`.
- El Lema de cobertura y el Lema LD (§6.1). Los usé como dados. El Lema de núcleos los contiene y lo controlé exhaustivo hasta masa 11.
- Las frecuencias de los controles del autor. No leí sus programas.
- Realizabilidad. Mis geometrías `L ∪ R` son espacios lineales cualesquiera; algunas pueden no ser realizables. Las de `PG(2,p)` sí lo son.
- El verificador de otra IA. Lo usé como caja negra; solo confirmé que coincide con mi Lema 4 propio.
