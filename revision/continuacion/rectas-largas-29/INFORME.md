# Revisión: rectas largas (29-11) y AR por inducción (29-11)

Revisor: IA independiente, sin revisión humana. Fecha: 29 de noviembre de 2026.
Notas revisadas, sin editar:
- A: `avances-2026-11-29/rectas-largas/RESULTADO.md`.
- B: `avances-2026-11-29/ar-induccion/RESULTADO.md`.
Programas y registros: esta carpeta. Rutas relativas a esta carpeta.

## Veredictos

| Nota | Enunciado | Veredicto |
|---|---|---|
| A | Teorema B (criterio exacto; basta `a ∈ {1,2}^m`) | **probado**, condicional al Teorema A |
| A | Lema R (`c_{A∖q}(S) = c_A(S) + c_A(S ∪ q)`) | **probado salvo detalles**: el enunciado vale; la prueba escrita tiene una frase falsa; doy el arreglo en §A.2 |
| A | Corolario R (la clase realizable es cerrada por restricción) | **probado**, condicional al Teorema A y al Lema R |
| A | Corolario C (estrellas, ejes limpios, resto genérico) | **falso tal como está escrito**: contraejemplo de 5 rectas (§A.3). Vale con (C3) reforzada |
| A | F(a,b) | **probado salvo detalles**, condicional al Teorema A. El hueco de C no la afecta |
| A | F(c) | **hueco**: (C3) para todo `k_1, k_2, g` no está escrita; evidencia en 54 casos |
| A | "Fano, `8_51` y `8_54` no se realizan" | **probado salvo detalles**: condicional a la Proposición 4.2 de `general` (no revisada aquí) |
| A | Control: 30 realizaciones guardadas | **confirmado**: 120 de 120 comparaciones de Hilbert y 30 de 30 criterios de celdas |
| B | E2, lema de ejes | **probado** (leer "existe un eje libre `β`") |
| B | E3, corolario | **probado** (no necesita E2) |
| B | Teorema I | **hueco**: el invariante (Gen) no se conserva. Falla en una región abierta de parámetros, no en medida cero (§B.3) |
| B | Teorema I contra Teorema F | la clase de I contiene estrictamente los bosques de ternas; F está probado e I no |
| B | Control: 100 instancias del Teorema I | 100 de 100 con `N_A = N` y Hilbert correcto; 42 no son bosques. Con 400 rechazos por (Gen) y 2 instancias abortadas |

## Método

- `geo.py`: biblioteca propia. No reutiliza código de las notas.
- Vértices: ápices más cruces de rayos de direcciones distintas, para todo par. Aritmética exacta con `Fraction`.
- Tipo estricto: `s(v)_i = a({p : T_p(v) = {i}})` con sectores abiertos. `I_A = ⟨x^{s(v)}⟩`. Hilbert de `Γ_A` por conteo de monomios.
- `c_A(S)`: vértices con `P(v) = S` menos tramos entre vértices consecutivos con `P(e) = S`.
- `h` del dual por conteo de bases con actividad externa (`h_dual`).
- Control cruzado de `h`: fórmula de conjuntos generadores, `T_M(1,y) = (y−1)^{−3} Σ_S Π_{p∈S}(y^{a_p} − 1)` (`h_dual_span`). Coinciden en los 120 casos.

## A. Rectas largas

### A.0 Control de las 30 realizaciones

`control_realizaciones.py`, registro `control_realizaciones.log`.
- Muestra al azar: 30 de las 42 realizaciones guardadas (semilla 29).
- Pesos: todos uno y 3 vectores al azar en `{1,2,3}^m`.
- Resultado: Hilbert de `Γ_A` = `h` del dual en 120 de 120. Criterio de celdas en 30 de 30.
- Control negativo (`negativo.py`): 72 perturbaciones de un ápice.
  Criterio y Hilbert fallan juntos en 54. Pasan juntos en 17.
  En 1 caso falla el criterio y pasa Hilbert con un vector de pesos. Eso no contradice el Teorema B.
  Ningún caso pasa el criterio y falla Hilbert.

### A.1 Teorema B

Leí la prueba línea por línea. Es correcta, dado el Teorema A para todos los pesos.
- Los dos numeradores son multilineales en `z_p = y^{a_p}`. Los `c_A(S)` no dependen de los pesos.
- 2 ⇒ 3: un polinomio multilineal sobre `Q(y)` que se anula en `{y, y²}^m` es nulo. Correcto.
- 3 ⇒ 1, singletes: `L_p ∩ X` es el ápice más tres segmentos.
  Razón: si `c_p − t e_j ∈ K_j`, también `c_p − t' e_j ∈ K_j` para `t' < t`, porque `S̄_j + C̄_j ⊆ S̄_j`.
  Entonces la suma `Σ_{S∋p} c_A(S)` vale 1. Del lado de `N` también vale 1.
- Término `∅`: los dos numeradores se anulan en `y = 1`. Correcto.

### A.2 Lema R

El enunciado vale. Control: 10445 de 10445 identidades en 400 arreglos degenerados al azar (`controles_b.py`).
La prueba escrita tiene una frase falsa.
- Frase: "desaparecen los vértices `v` con `|P(v) ∖ q| ≤ 1` que no son ápices".
- Contraejemplo a la frase: ápices `r = (0,0)`, `s = (0,1)`, `q = (2,−3)`, `t = (−3,2)`.
  `r` y `s` comparten el rayo sur desde `(0,0)`. `L_q` lo cruza en `(0,−3)`, con `P = {q, r, s}`.
  Al borrar `q`, ese vértice desaparece aunque `|P ∖ q| = 2`. La identidad vale igual: `1 = 0 + 1`.
- Arreglo de la prueba. Fijá `S ∌ q` con `|S| ≥ 2`. Sea `I_S = ∩_{p∈S} L_p` en `A ∖ q`. Es un punto o un rayo cerrado.
  Las celdas de `A` con `P ∖ q = S` subdividen las celdas de `A ∖ q` con `P = S`.
  Los puntos nuevos son los extremos de `L_q ∩ I_S`.
  Un punto nuevo dentro de un tramo acotado suma un vértice y una arista. Un punto nuevo en la cola no acotada suma un vértice y una arista acotada.
  En los dos casos `vértices − aristas` no cambia. Eso da la identidad.

### A.3 Corolario C: contraejemplo

Arreglo (`controles_b.py`): `0 = (0,1)`, `1 = (−1,−1)`, `2 = (1,0)`, `3 = (1,5)`, `4 = (−1,−2)`. `N`: bloque `{0,1,2}` y 5 puntos.
- (C1): estrella de centro `(0,0)`, direcciones norte, suroeste y este. `P((0,0)) = {0,1,2}`.
- (C2): cada grupo tiene un solo ápice. El conjunto con dos rectas de la estrella es sólo el centro.
- (C3): los vértices que no son centro ni ápice de estrella están en dos rectas: `(−1,−2)`, `(0,−1)`, `(1,1)`, `(1,2)`.
  Los pares `{2,3}`, `{2,4}`, `{1,4}` comparten rayos sin vértices: no comparten aristas acotadas.
- Pero el ápice de estrella `(1,0)` tiene `P = {2,3,4}`. La excepción de (C3) lo deja pasar.
- Resultado: `c_A({2,3,4}) = 1` y `c_A({3,4}) = 0`. Hilbert con pesos uno: `(1,3,4)`. El `h` del dual es `(1,3,5)`.
- El paso que falla: "Por (C3) hay un solo vértice con `P = {p, q}`".
- Arreglo: (C3') fuera de los centros, todo vértice está en a lo sumo dos rectas, salvo los ápices de estrella con `P(v) ⊆ B`.
  Con (C3') la prueba escrita funciona.
- Detalle de redacción: (C3) dice "exactamente dos rectas". Un ápice de un punto genérico está en una sola recta. Debe decir "a lo sumo dos".

### A.4 Familias

- F(b): cumple (C3'). Ningún genérico pasa por un ápice de la estrella. Recalculé `(k, g) = (10,1), (11,2), (12,3), (8,6)`: universales.
- F(c): recalculé `(k_1,k_2,g) = (3,3,0), (4,5,2), (7,3,1), (3,7,2), (7,7,3), (6,6,4)`: universales (`familia_c.py`).
  La (C3) general sigue sin prueba. Veredicto: hueco en ese paso.

### A.5 Fano, `8_51`, `8_54`

- Comprobé que borrar el punto 0 de `8_51` y de `8_54` da el plano de Fano (`controles_b.log`).
- Cadena: Fano no tiene realización universal (Fa de `arreglos/RESULTADO.md`, condicional a la Proposición 4.2). El Corolario R da las otras dos.
- La dependencia "realización universal da tipo universal sin PG" ya figura en Fa, revisado antes.
- Veredicto: probado salvo detalles. El detalle es la Proposición 4.2.

## B. AR por inducción

### B.1 Lema de ejes (E2)

La prueba es correcta.
- Necesidad: mismo eje en `x` da un segmento común. Ápice en `x` da una semirrecta común. Un ápice en `x − R_{>0} e_β` da `c_L − c_r ∝ e_β`.
- Suficiencia: con `d = c_r − x`, la falla de PG para todo `T` exige `d ∈ R e_β`. Eso es (1), (2) o (3).
- Redacción: si las rectas por `x` usan uno o ningún eje, hay varios ejes libres. La condición (3) debe decir "para algún eje libre `β`".

### B.2 Corolario (E3)

Correcto. No necesita el lema. Dos rectas transversales por `x` no tienen ápice en `x` y usan ejes distintos. Luego pasan a lo sumo 3.

### B.3 Teorema I: el detalle de §3.4 no se cierra como propone el autor

El autor propone: la falla de (Gen) en los vértices nuevos es una condición lineal que no se sigue de las incidencias. Eso es falso en general.

Contraejemplo al invariante (`diag_gen.py`, `diag_gen2.py`, `caso10_forzado.py`).
- Orden: `0, 1, 2` libres; `3` completa `{1,2,3}`; `4` completa `{0,3,4}`; `5` completa `{1,4,5}`; `6` libre; `7` completa `{2,5,7}`; `8` completa `{0,2,8}`.
- En una región abierta de los parámetros libres pasa esto. `x = L_0 ∩ L_2` está en el rayo noreste de `L_0` y en el rayo sur de `L_2`. El eje libre es el horizontal.
- `L_8` contiene la semirrecta oeste desde `x`. Corta el rayo sur de `L_1` en `y = (c_{1,x}, x_y)`. `y` no depende de `T`.
- El semieje libre de `y` es la diagonal noreste. Contiene el vértice `z = L_3 ∩ L_7`.
- Identidad forzada por las incidencias: `c_{2,y} − c_{1,y} = (c_{5,y} − c_{5,x}) − (c_{0,y} − c_{0,x})`. Usa sólo las concurrencias de los pasos 3, 4, 5 y 7.
- Agregá `9` que completa `{1,8,9}`. El orden sigue en la clase `𝒞`. El paso por el cruce `L_1 ∩ L_8` pone el rayo noreste de `L_9` sobre `z`.
  Resultado: concurrencia `{3,7,9}`, que no es recta de `N`.
- Cómputo: en 40 realizaciones al azar de los primeros 9 puntos (racionales genéricos), 3 dan concurrencia `{3,7,9}` para todos los `T` probados. Las otras 37 andan para todo `T`.

Consecuencias.
- La perturbación dentro del tipo combinatorio no sirve: la condición es idénticamente nula en ese tipo.
- Hace falta elegir antes los parámetros para evitar ciertos tipos. Eso es una genericidad global, no local. No está escrita.
- El enunciado parece cierto. `caso10.py`: con (Gen) exigida y reintentos, 8 de 12 corridas realizan los 10 puntos con Hilbert correcto. 4 abortan.
- Veredicto: hueco en el paso "(Gen) se conserva", §3.2–§3.4. El resto del paso por un cruce es correcto, dado (Gen) en `x`.

### B.4 Comparación con el Teorema F

- Bosque ⇒ clase `𝒞`. Ordená las ternas `T_1, …, T_k`. Agregá los puntos nuevos de cada terna. Sólo el último completa una recta.
  Una terna posterior tiene a lo sumo un punto anterior. Luego no completa nada antes de tiempo.
- `𝒞` no está contenida en los bosques. Ejemplo: `{a,b,x}`, `{b,c,y}`, `{c,a,z}` en el orden `a, b, c, x, y, z`. Es un ciclo de Berge.
- `M(K_4)` no está en `𝒞`: el último punto completa dos rectas.
- Conclusión: el Teorema I contendría estrictamente al Teorema F. Pero F está probado e I tiene un hueco. F además da roles arbitrarios.
- La prueba de F usa parámetros sobre un árbol, con la propiedad (M). Con ciclos de ternas esa propiedad falla. El contraejemplo de B.3 lo muestra.

### B.5 Control de 100 instancias

`teorema_i.py`, registro `teorema_i.log`.
- Generador: 5 a 9 puntos; cada punto nuevo es libre o completa un par `{p,q}` todavía no cubierto.
- Construcción del autor con racionales genéricos. Exige PG y (Gen) en cada paso. Reintenta el paso si falla.
- Resultado: 100 de 100 con `N_A = N`, PG, criterio de celdas y Hilbert correcto (pesos en `{1,2}`). 42 instancias no son bosques.
- 400 reintentos por (Gen) y 2 instancias abortadas tras 200 reintentos de un paso. Se reemplazaron por otras. Eso sesga la muestra.
- Las fallas de (Gen) no son de medida cero: confirman B.3.

## Archivos

`geo.py`, `control_realizaciones.py`, `negativo.py`, `controles_b.py`, `familia_c.py`, `teorema_i.py`, `diag_gen.py`, `diag_gen2.py`, `caso10.py`, `caso10_forzado.py` y sus `.log`.
