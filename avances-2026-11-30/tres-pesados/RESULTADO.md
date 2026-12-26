# Tres puntos pesados: torres, colas geométricas, fusión y pilas reales

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/tres-pesados/`.
Abreviaturas:

- `R`: `RESULTADO.md` de la raíz. Teorema 1 en §3, Lema 4 en §4. Teorema 2 en §7, Teorema 8 en §11.
- `MT`: `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md` (Teorema MT, §1).
- `TA`: `avances-2026-11-30/punto-arriba/RESULTADO.md`.
- `DF`: `avances-2026-11-30/dos-pesados-fusion/RESULTADO.md` (Lema L1, Teorema F, Teorema MA, Corolario C4).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| S | Lema S: la serie de una pila depende de los grosores, de los pisos gruesos y de las partes finas `≥ 2`. | Probado sin computadora (§2.1) |
| V | Lema V: ventana del Lema 4 para todo peso de una región, leída en los coeficientes. | Probado sin computadora (§3.4) |
| PC | Teorema PC: fase A virtual (torres, cadenas, arena) y cola geométrica. | Probado sin computadora. Cada caso pide cadenas (M1)+(M2) y controles finitos |
| DIS | Diseños MT3, MA3, M0 (colineales) y MTA, P1, TA3 (no colineales) como casos de PC. | Probado sin computadora (§4) |
| F2 | Teorema F2: dos torres en `L_0`, fusión de un lado (Teorema F de `DF`) y cola MA. | Probado sin computadora. Pide cadenas, un plan del bloque y controles finitos |
| TR | Teorema R: pila real con ventanas válidas en toda una región de pesos. | Probado sin computadora (Teorema 1 y Lema 4 de `R`) |
| U | Umbral `a_w ≥ 2` en algunos certificados PC (`w`: primer pesado de la cola). Es real. | Probado por cómputo: 201 de 201 umbrales de muestra fallan con `a_w = 1` |
| C1 | Catálogo `m ≤ 10`: las 666.893 ternas tienen certificado para todo peso. 664.854 por PC o F2; 2.039 por R. | Probado por cómputo, con los Teoremas PC, F2 y R |
| C2 | Corolario: Stanley vale para `N(a)` con a lo sumo tres puntos de peso arbitrario, si `N` tiene `m ≤ 10` puntos. | Probado por cómputo. Nuevo para `m = 10` |
| C3 | Verificador completo: 58.059 pilas (`m ≤ 8`, todas las ternas), 119.757 (muestras `m = 9, 10`), 24.468 (resto R). | Probado por cómputo, para esos pesos. Ninguna falla |
| CS | Control independiente de las ventanas simbólicas: 3.888 certificados, Lema 4 numérico en la grilla `[1, 9]^3`. | Evidencia (control del código). Ninguna falla |
| PG3 | `PG(2,3)` con tres pesados cualesquiera, pesos arbitrarios. | Probado por cómputo: las 286 ternas, una por una (R) |
| PG5 | `PG(2,5)` con tres pesados cualesquiera, pesos arbitrarios. | Probado por cómputo: R en un representante por órbita de `PGL(3,5)`; revisión independiente de las dos pilas |
| PG7 | `PG(2,7)` completo. PC y F2 fallan con D en las 10 ternas probadas, colineales incluidas. La búsqueda R de un representante colineal no terminó en 45 minutos. | Abierto |
| PG | Restricciones de `PG(2,q)`: toda terna probada tiene certificado en `q = 3, 5`, en `q = 11` con `M ≤ 60` y en `q = 13` con `M ≤ 50`. En `q = 7` con `M ≥ 25` y en planos completos de orden 7, 11, 13 faltan triángulos. | Evidencia (§8.5) |
| A1 | Cadenas o pilas R para familias infinitas (todo `q`, toda geometría). | Abierto |
| A2 | En 1.171 ternas de `m = 9, 10` toda opción PC o F2 falla antes de la cola (capacidad del piso 1, demandas, (P2)). | Probado por cómputo (§10) |
| A3 | Torres que crecen (absorben arena) para evitar A2 en familias infinitas. | Abierto |
| A4 | Triángulos en planos completos de orden `q ≥ 7`. PC y F2 fallan en los 4 probados de `PG(2,7)`, `PG(2,11)` y `PG(2,13)`. | Abierto |

Lectura corta.

- El marco PC une tres ideas. MT pone torres en `L_0`. MA borra pesados en el medio. TA los borra arriba.
- La cola es geométrica. Sus ventanas y la unión se controlan con formas lineales en los pesos.
- F2 agrega la fusión del Teorema F. Resuelve triángulos con los tres lados largos.
- PC y F2 certifican para todo peso el 99,69 % de las ternas de `m = 10`.
- El resto (2.039 ternas) lo certifica una pila real con ventanas simbólicas (Teorema R).
- Ningún certificado del catálogo usa el Corolario C4 de `DF` ni umbrales. Todos valen para todo `a ∈ ℤ_{≥1}^3`.
- Para `m ≤ 9` el resultado ya valía (Teorema 2 de `R`). Para `m = 10` es nuevo.
- `PG(2,3)` y `PG(2,5)` quedan cerrados con tres pesados cualesquiera. Los triángulos en planos completos de orden 7 o más siguen abiertos.

## 1. Notación

- `N`: espacio lineal simple de rango 3 con `m` puntos. "Recta" incluye las rectas de 2 puntos.
- `H = {v_1, v_2, v_3}`: puntos pesados, con pesos `a_1, a_2, a_3 ≥ 1`. Los demás puntos son unitarios (peso 1).
- `n = m − 3 + a_1 + a_2 + a_3`: masa total. `a(S)`: masa de un conjunto `S`.
- Lado `M_ij`: recta por `v_i` y `v_j`. `U_ij`: sus puntos unitarios. `g_ij = |U_ij|`.
- Terna colineal: los tres pesados en una recta `M`. `U_M`: unitarios de `M`. `g_M = |U_M|`.
- `L_0`: recta final de la pila. `u_0`: unitarios de `L_0`.
- Pila: pisos `(π_s, τ_s)`. `π_s` es una composición; `τ_s` es el grosor. Piso fino: `τ = 1`. Piso grueso: borra un pesado `v`, `τ = a_v`.
- Ventana (Lema 4 de `R`). `E(π') ⊆ E(π)` equivale a esto: cada corte `l'` de `π'` tiene un corte `l` de `π` con `l' ≤ l ≤ l' + τ'`.
- Región de pesos `Λ(lo) = {a : a_h ≥ lo_h}`. "Umbral `t` en `w`": `lo_w = t` y `lo_h = 1` en los otros.
- Cadenas, (M1), (M2): `MT` §1. Lema L1 (punto de borrado): `DF` §3.

## 2. La cuenta de partes `(C_a)` recta por recta

### 2.1 Lema S

Sea una pila con pisos `(π_s, τ_s)` y alturas `c_s = τ_1 + … + τ_s`. Su multicomplejo es `Γ = ∪_s E(π_s) × [c_{s−1}, c_s)`.

**Lema S.** Valen dos hechos.

1. `gf(Γ) = Σ_s y^{c_{s−1}} [τ_s]_y gf(E(π_s))`.
2. Sea un piso fino de total `W`. Las celdas de grado `d ≤ W − 2` de `E(π)` son `(d + 1) − Σ_{w ∈ π} (w − (W − 1 − d))^+`.

Consecuencia. Tomá dos pilas con los mismos grosores y los mismos pisos gruesos (como multiconjuntos).
Suponé que sus pisos finos tienen, en total, el mismo multiconjunto de partes `≥ 2`. Entonces sus series coinciden.

*Prueba.* (1) Los tramos son disjuntos.
(2) Sea `λ = W − 1 − d`. La celda `(u, v)` de grado `d` está en `E(π)` si un corte cumple `v + 1 ≤ l ≤ v + λ`. Vale la recíproca.
Las ventanas `[v + 1, v + λ]` sin cortes caben dentro de una parte. Una parte `w` contiene `(w − λ)^+` de ellas.
Para la consecuencia: un piso fino a altura `c` tiene `W = n − c − 1`. En grado total `D = d + c` el término de la parte `w` es `(w − (n − 2 − D))^+`.
Ese término no depende del piso. Vale 0 para `D < c`, porque `w ≤ W − 1`. Las partes 1 aportan 0.
El término `(d + 1)` depende solo de las alturas. ∎

Es la cuenta de `DF` §2.1 y de `R` §11. Usa el Lema 1 de `R`.

### 2.2 Partes de una recta en la pila de referencia

Una pila de referencia borra los puntos en un orden. Usa las clases geométricas (`R` §2).
Un piso fino borra un unitario `x` del conjunto vivo `S`. Sus partes son `a(F ∩ S) − 1` para cada recta `F ∋ x` con `F ∩ S ⊋ {x}`.

**Lema P.** Sea `F` una recta. Sea `D_F` un conjunto de unitarios de `F`. La referencia los borra en pisos finos, antes que los otros puntos de `F`.
Entonces esos borrados aportan a `F` las partes `a(F ∖ D_F) + c`, con `0 ≤ c < |D_F|`. El orden interno no importa.

*Prueba.* El `j`-ésimo borrado de `D_F` ve `F ∩ S ∖ {x} = (F ∖ D_F) ∪ (|D_F| − j` puntos de `D_F)`. ∎

### 2.3 Tabla general del Teorema PC

En el Teorema PC la referencia borra primero `A = N ∖ B`. Ningún punto de `A` está en un lado. Cada recta por un punto de `A` tiene a lo sumo un pesado.
`δ_F = |F ∩ B| − 1` para una recta `F` por un pesado `v`.

| Recta `F` (con `F ∩ A ≠ ∅`) | Partes finas que pide (Lema P con `D_F = F ∩ A`) | Ítem que las da |
|---|---|---|
| sin pesados | `|F ∩ B| + c`, `0 ≤ c < |F ∩ A|`; las `≥ 2` | cadenas (demandas `E_i`) |
| por un pesado `v` | `a_v + δ_F + c`, `0 ≤ c < |F ∩ A|` | torre de `v` |
| `F ⊆ B` (sin puntos en `A`) | las de la cola geométrica | pisos de la cola |
| `L_0` | ninguna | queda al final |

Demandas: `E_i = #{partes ≥ i + 1 de las rectas sin pesados}`. Torre de `v`: `X_v = ⊎_F {δ_F, …, δ_F + |F ∩ A| − 1}`.

Fórmula `(C_a)` del Teorema PC. Sea `c_μ` la cantidad de partes `μ ≥ 2` en los pisos de la fase A. La serie coincide si y solo si, para todo `μ ≥ 2`:

```
c_μ = Σ_{F : F ∩ A ≠ ∅} [ a(F ∩ B) ≤ μ ≤ a(F ∩ B) + |F ∩ A| − 1 ].
```

La cola no entra: sus pisos son los de la referencia. Con un pesado `v` en `F` vale `a(F ∩ B) = a_v + δ_F`.
Así las rectas por `v` dan `[a_v + δ_F ≤ μ ≤ a_v + δ_F + |F ∩ A| − 1]`. Es la forma de `DF` §2.2.
En MT3, MA3, M0 y en MTA con un lado de cola vacío vale `|F ∩ B| ≤ 2`. Ahí las rectas sin pesados piden `2, …, |F| − 1`, como en `MT`.
En los otros casos el código usa el multiconjunto exacto de partes.

### 2.4 Tablas por diseño

`MT3` (`L_0 = M`, `B = M`):

| Recta | Partes finas | Ítem |
|---|---|---|
| sin pesados, `F ≠ M` | `2, …, |F| − 1` | cadenas |
| rayo `F ≠ M` de `v_i` | `a_i + c`, `0 ≤ c ≤ |F| − 2` | torre de `v_i` |
| `M` | ninguna | queda al final |

`MA3` (`v_i ∈ L_0 ≠ M`, `B = L_0 ∪ M`; cola: `v_j`, `v_k` gruesos y `U_M` finos):

| Recta | Partes finas | Ítem |
|---|---|---|
| sin pesados que toca `A` | `2, …, |F| − 1` | cadenas |
| rayo `F ∉ {L_0, M}` de `v_i` | `a_i + c`, `0 ≤ c ≤ |F| − 2` | torre de `v_i` |
| recta `F ≠ M` de `v_j` (o `v_k`) | `a_j + c`, `δ_F ≤ c ≤ |F| − 2`, `δ_F = |F ∩ L_0|` | torre de `v_j` (o `v_k`) |
| `M` | `a_i + c`, `0 ≤ c < g_M` (fase C); gruesos `a_i + a_k + g_M`, `a_i + g_M` | cola |
| `L_0` | ninguna | queda al final |

`M0` (`L_0 ∩ H = ∅`, `B = L_0 ∪ M`): igual que MA3, con tres torres de rectas `F ≠ M` y `δ_F = |F ∩ L_0|`.
La cola borra los tres pesados y `U_M ∖ L_0`.

`MTA` (`L_0 = M_ij`, `v_k ∉ L_0`, `B = L_0 ∪ M_ik ∪ M_jk`):

| Recta | Partes finas | Ítem |
|---|---|---|
| sin pesados que toca `A` | `2, …, |F| − 1` (vale `|F ∩ B| ≤ 2` si `U_ik` o `U_jk` es vacío) | cadenas |
| rayo `F ∉ {L_0, M_ik}` de `v_i` | `a_i + δ_F + c`, `δ_F = |F ∩ U_jk|` | torre de `v_i` |
| rayo `F ∉ {L_0, M_jk}` de `v_j` | `a_j + δ_F + c`, `δ_F = |F ∩ U_ik|` | torre de `v_j` |
| recta `F ∉ {M_ik, M_jk}` de `v_k` | `a_k + δ_F + c`, `δ_F = |F ∩ L_0|` | torre de `v_k` |
| `M_ik`, `M_jk` y rectas dentro de `B` | geométricas | cola |
| `L_0` | ninguna | queda al final |

`P1` (`L_0 ∋ v_i` solo, `B = L_0 ∪ M_ij ∪ M_ik ∪ M_jk`) y `TA3` (`L_0 ∩ H = ∅`, mismo `B`): misma tabla general.
Ahí `δ_F` puede valer 2. El control (P2) de §3.1 lo detecta.

`F2` (§5; `L_0 = M_ij`, fusión del lado `M_ik`, cola `v_k` y `U_jk`):

| Recta | Partes finas | Ítem |
|---|---|---|
| sin pesados que toca `A ∪ U_ik` | `2, …, |F| − 1` | cadenas |
| rayo `F ∉ {L_0, M_jk}` de `v_j` | `a_j + c`, `0 ≤ c ≤ |F| − 2` | torre de `v_j` (fases A y B) |
| rayo `F ∉ {L_0, M_ik}` de `v_i` | `a_i + c`, `δ_F ≤ c ≤ |F| − 2`, `δ_F = |F ∩ U_jk|` | torre de `v_i` (fase A) |
| idem, `c = 0` si `δ_F = 1` | `a_i` | fase C (geométrica) |
| recta `F ∉ {M_ik, M_jk}` de `v_k` | `a_k + c`, `δ_F ≤ c ≤ |F| − 2`, `δ_F = |F ∩ L_0|` | torre de `v_k` (fase A) |
| `M_ik` | `a_i + a_k + c`, `0 ≤ c < g_ik` | ítem fusionado `F` (fase B) |
| `M_jk` | grueso `a_j + g_jk`; finos `a_j + c`, `0 ≤ c < g_jk` | cola |
| `L_0` | ninguna | queda al final |

Fórmula `(C_a)` de F2. Cuenta las partes `μ ≥ 2` de las fases A y B. Usa `B_c = L_0 ∪ M_jk`:

```
c_μ = Σ_{F ≠ M_ik, F ∩ (A ∪ U_ik) ≠ ∅} [ a(F ∩ B_c) ≤ μ ≤ a(F ∩ B_c) + |F ∩ (A ∪ U_ik)| − 1 ] + [ a_i + a_k ≤ μ ≤ a_i + a_k + g_ik − 1 ].
```

El último término es `M_ik`: la referencia borra `U_ik` con `v_i` y `v_k` vivos.

Detalle del reparto en F2. `v_i` tiene `d_i − 1` rayos fuera de `L_0`. Uno es `M_ik` (fusión). Los otros van a la torre o a la fase C.
`v_k` no tiene partes `a_k + c` de `M_ik` ni de `M_jk`: `M_ik` va fusionado y `M_jk` se borra después de `v_k`.

## 3. Teorema PC

### 3.1 Datos y condiciones

Datos: `L_0` y `B ⊆ N` con `L_0 ∪ H ⊆ B` y con todos los lados dentro de `B`. Sea `A = N ∖ B` y `k_A = |A|`.

- Torres: `X_v` como en §2.3. `x_v(1) ≥ … ≥ x_v(k_A)`: `X_v` ordenado de mayor a menor.
- Demandas `E_i` de §2.3.
- Perfil: `H_s = m − 3 − s − Σ_v x_v(s)`, para `1 ≤ s ≤ k_A`. No depende de los pesos.
- Cola: un orden `q_1, …, q_t` de `B ∖ L_0`. En cada piso, un orden `π°_r` de las clases geométricas.
- Fase A: un orden fijo de ítems (torres, cadenas, arena). Una regla de punto de borrado (Lema L1).
- Región `Λ = Λ(lo)`.

Condiciones:

- (P2) `x_v(s) − x_v(s + 1) ∈ {0, 1}` para cada `v` y cada `s`.
- (M1)+(M2) de `MT` §1 para una familia de cadenas. Usan las demandas `E_i` y el perfil `H_s`.
- (T) Cada piso de la cola tiene dos clases o más. Pisos de cola seguidos cumplen la ventana para todo `a ∈ Λ`.
- (J) Si `k_A ≥ 1` y `t ≥ 1`: el piso `k_A` y `π°_1` cumplen la ventana para todo `a ∈ Λ`.

### 3.2 Enunciado

**Teorema PC.** Valgan los datos y las condiciones de 3.1. Entonces, para todo `a ∈ Λ`, el vector `h` de `N(a)^*` es una O-sucesión pura.

### 3.3 Prueba

1. *Referencia.* Borrá `A` en cualquier orden y después `q_1, …, q_t`. Cada piso tiene rango 3: `S` contiene a `L_0` y a un punto fuera.
   La parte de función generatriz del Teorema 1 de `R` no usa el anidamiento. Da `Σ_s y^{c_{s−1}} [τ_s]_y gf(E_s) = h(N(a)^*)`.
2. *Fase A.* El piso `s` tiene las torres `a_v + x_v(s)` y las cadenas vivas. Tiene además `H_s − T_rem(s)` unidades de arena.
   (M2) da arena `≥ 0`. El total es `n − s`.
3. *Transiciones de la fase A.* Las torres bajan a lo sumo 1 por (P2). Una cadena baja a lo sumo 1 o muere de 2 a 0.
   Elegí el punto de borrado `D` como en el Lema L1 de `DF`. Si ningún ítem baja, la arena cumple `arena(s) = arena(s + 1) + 1 ≥ 1`.
   El Lema L1 da la ventana con grosor 1. No usa los pesos.
4. *Unión y cola.* (J) y (T) dan la ventana. El Lema 4 de `R` da `E(π_{s+1}) ⊆ E(π_s)` en cada paso.
5. *Dos partes por piso.* La fase A tiene las tres torres. La cola cumple (T).
6. *Serie.* Los grosores coinciden con la referencia. Los pisos de la cola son los de la referencia.
   Las partes finas `≥ 2` coinciden por la tabla 2.3: la torre de `v` da `a_v + x` para cada `x ∈ X_v`; las cadenas dan las demandas por (M1).
   Por (M1), las cadenas tienen `E_{μ−1}` partes `≥ μ`. Entonces tienen `E_{μ−1} − E_μ` partes iguales a `μ`.
   El Lema S da `gf(Γ) = h(N(a)^*)`.
7. *Ideal y pureza.* Sirve la prueba del Teorema 1 de `R`. Pide anidamiento, dos partes por piso y masas `n − c_s`. ∎

### 3.4 Lema V y los controles finitos

Un corte es una suma de partes. Cada parte es una forma lineal en los pesos:
torre `a_v + x`; ítem fusionado `a_i + a_k + c`; clase geométrica `a(C)`; ladrillo y arena: constantes.

**Lema V.** Sea `f(a) = c_0 + Σ_h c_h a_h`. Entonces `f ≥ 0` en `Λ(lo)` si y solo si `c_h ≥ 0` para todo `h` y `f(lo) ≥ 0`.
En el cono `a_x ≥ a_y ≥ a_z ≥ 1` la condición es `c_x ≥ 0`, `c_x + c_y ≥ 0`, `c_x + c_y + c_z ≥ 0` y `f(1, 1, 1) ≥ 0`.

*Prueba.* Si `c_h < 0`, hacé crecer `a_h`. Si no, `f` es monótona y su mínimo está en `lo`.
En el cono, escribí `a_z = 1 + t_3`, `a_y = a_z + t_2`, `a_x = a_y + t_1` con `t ≥ 0`. ∎

Para cada corte `l'`, el código busca un corte `l` con `l − l' ≥ 0` y `τ − (l − l') ≥ 0`.
Pide las dos desigualdades en toda la región (`ventana_simbolica` en `tres.py`).
Un solo testigo por corte basta. Es una condición suficiente.

## 4. Diseños

Todos los diseños de esta sección son casos del Teorema PC. `B` contiene a `L_0` y a los tres lados (o a `M`).
Entonces ningún punto de `A` está en un lado. La tabla 2.3 vale sin cambios.

| Diseño | Terna | `L_0` | Cola (bloques en algún orden) | Antecedente |
|---|---|---|---|---|
| MT3 | colineal | `M` | vacía | `MT` con `r = 3` |
| MA3 | colineal | pasa por `v_i`, distinta de `M` | `v_j`, `v_k` (gruesos), `U_M` | `MA` de `DF` |
| M0 | colineal | no pasa por pesados | los tres pesados, `U_M ∖ L_0` | `TA` |
| MTA | no colineal | un lado `M_ij` | `v_k`, `U_ik`, `U_jk` | `MT` + `TA` o `MA` |
| P1 | no colineal | pasa solo por `v_i` | `v_j`, `v_k`, unitarios de los lados | `MA` |
| TA3 | no colineal | no pasa por pesados | los tres pesados, unitarios de los lados | `TA` |

Los tres casos geométricos del encargo.

- Tres colineales: MT3, MA3 o M0. MT3 usa tres torres. MA3 pone uno en `L_0` y dos en el medio. M0 pone los tres en la cola.
- Dos en una recta y el tercero fuera: `L_0` es esa recta. MTA si a lo sumo un lado de `v_k` tiene unitarios. F2 si los dos tienen.
- Tres no colineales con lados de 2 puntos o más: MTA o F2 con `L_0` en un lado; P1 o TA3 con `L_0` fuera de los lados.
- En MTA la cola depende de `g_ik` y `g_jk`. Con `g_ik = g_jk = 0` borra solo `v_k` (como TA).
  Con un solo lado largo borra `v_k` y después ese lado (como MA).

Elección de la cola y del orden de clases (código `disenos.py`).

- La cola es una permutación de bloques: cada pesado fuera de `L_0`, y los unitarios de cada lado fuera de `L_0`.
- Las clases de la cola se ordenan por un orden global de `B`. El orden pone juntos los grupos de clases pesadas del primer piso de la cola.
- El código prueba las permutaciones de esos grupos. También prueba la posición del bloque de singletes de `L_0`.
- Orden de ítems de la fase A, de izquierda a derecha: torres de los grupos izquierdos; el resto; torres de los grupos derechos.
  El resto es: torre de `w`, cadenas angostas, arena y cadenas anchas.
  `w` es el primer pesado de la cola. Una cadena es ancha si tiene dos etiquetas o más iguales a `k_A`.
- Regla de borrado (Lema L1). Si bajan torres de grupo, `D` es la última unidad de la más derecha.
  Si no, borra la arena más a la derecha desde la primera torre de grupo. Si no hay, sigue la regla de `MT` §1.
  Toda elección vale por el Lema L1. La regla solo busca una unión mejor.
- Cadenas: D original sobre las filas del mayor perfil no creciente bajo `H_s`. Si falla, búsqueda exacta (PLE, `cadenas_ple.py` de `DF`).
  Toda familia pasa por `verifica_M1_M2` con el perfil exacto.
- (T) y (J) se controlan con el Lema V. El umbral es el menor `t ≤ 12` en `w` que los cumple.

Ejemplos de cola. En MTA con `U_jk = ∅`, el primer piso de la cola borra `v_k` con grosor `a_k`.
Sus clases son `{v_i} ∪ U_ik`, `{v_j}` y los singletes de `L_0`. Después la cola borra `U_ik` con pisos `(1^{u_0}, a_i + c, a_j)`.
En MA3 los pisos de la cola son `(1^{K−1}, a_i + a_k + g_M)`, `(1^{K−1}, a_i + g_M)` y `(1^{K−1}, a_i + c)`. Es la cola de `DF` §5.

Por qué MTA no alcanza con `U_ik` y `U_jk` no vacíos.

- Si la cola borra `v_k` primero, la clase `{v_j} ∪ U_jk` se parte después en pisos finos. La ventana 1 no lo permite si `g_jk ≥ 2`.
- Otra cola borra antes un lado. Entonces hay rectas sin pesados con tres puntos en `B`. Sus partes en la fase A empiezan en 3.
  Una cadena siempre da una parte 2. Entonces las demandas no son de cadenas (`E_1 = E_2` en el ejemplo de §10).
- La salida es fusionar un lado en la fase virtual. Es el Teorema F2.

## 5. Teorema F2

### 5.1 Datos

Terna no colineal. `L_0 = M_ij`. `v_k ∉ L_0`. Lado fusionado `M_ik` con `g_ik ≥ 1`. Lado de cola `M_jk`.

- Conjunto de cola `B_c = L_0 ∪ M_jk` (contiene a `v_k`). `A = N ∖ (B_c ∪ U_ik)`. Pisos virtuales `1, …, k`, con `k = k_A + g_ik`.
- Orden de referencia: `A`, después `U_ik` (fase B), después `v_k` (grueso), después `U_jk` (finos).
- Torre de `v_j` en los `k` pisos: `X_j = ⊎ {0, …, |F| − 2}` sobre los rayos `F ∉ {L_0, M_jk}` de `v_j`.
- Torres de `v_i` y `v_k` en los `k_A` pisos: `X_i`, `X_k` de §2.3 con `B = B_c ∪ U_ik`.
- `e_i = x_i(k_A)`, `e_k = x_k(k_A)`, `ρ = g_ik − 1 − e_i − e_k`.
- Saltos del bloque: `σ(s) = [x_i(s) > x_i(s + 1)] + [x_k(s) > x_k(s + 1)]`, para `1 ≤ s < k_A`.
- Plan: un conjunto `Bo ⊆ {1, …, k_A − 1}` y un bit `d_f`. Unidades de bloque: `u(1) = 0` y `u(s + 1) = u(s) + σ(s) − [s ∈ Bo]`.
  Pide `σ(s) + u(s) ≥ 1` si `s ∈ Bo`. Pide `u(k_A) = ρ + d_f`. Si `d_f = 1` pide `e_i + e_k + u(k_A) ≥ 1`.
- Capacidad: `C(s) = m − 3 − s − x_j(s) − x_i(s) − x_k(s) − u(s)` si `s ≤ k_A`; `C(s) = m − 3 − k − x_j(s)` si `s > k_A`.
- Demandas: rectas sin pesados que tocan `A ∪ U_ik`, con `|F ∩ B_c| ≤ 2`. Piden `2, …, |F| − 1`.

### 5.2 Enunciado

**Teorema F2.** Suponé (P2) para las tres torres y un plan del bloque. Suponé cadenas con (M1) y con (M2) para el perfil `C`.
Suponé (T) para la cola `v_k, U_jk` en una región `Λ`. Suponé (J) entre el piso `k` y el piso grueso de `v_k`.
Entonces, para todo `a ∈ Λ`, el vector `h` de `N(a)^*` es una O-sucesión pura.

### 5.3 Pila

- Fase A (pisos `1..k_A`): ítems de afuera (cadenas, arena, torre de `v_j`) en orden fijo; al final el bloque `[v_i][v_k]`.
- Borrado en la transición `s`. Si `s ∈ Bo`, va en el bloque: una torre del bloque que baja, o una unidad de bloque.
  Si no, afuera: la cadena o la torre de `v_j` que baja más a la derecha; si no hay, arena de afuera.
- Sea una torre del bloque que baja y no es `D`. Deja su unidad en el bloque (Lema L1). Es una unidad de bloque.
- Fusión en la transición `k_A → k_A + 1`: las torres del bloque bajan a `a_i` y `a_k`. Si `d_f = 1`, `D` está en el bloque.
  Después se quitan los cortes internos del tramo final (torres y unidades de bloque). Queda `F = a_i + a_k + g_ik − 1`.
- Fase B (pisos `k_A + 1..k`): `F(s) = a_i + a_k + (k − s)`. `D` es la última unidad de `F`. Los ítems de afuera siguen el Lema L1.
- Cola: piso grueso de `v_k` (grosor `a_k`) con clases `{v_i}`, `{v_j} ∪ U_jk` y singletes de `L_0`; después `U_jk` con `(…, a_j + c, …)`.

### 5.4 Prueba

1. *Referencia.* El orden de 5.1 mantiene rango 3 hasta `L_0`. Su serie es `h(N(a)^*)` (Teorema 1 de `R`).
2. *Masas.* Cada transición borra una unidad. El piso `s` tiene total `n − s`.
3. *Unidades de bloque.* Las deja una torre del bloque. Quedan junto a esas torres o a otras unidades de bloque. Forman un tramo final contiguo.
   Su cantidad en el piso `s` es `u(s)`: cada salto agrega una; cada `s ∈ Bo` borra una.
4. *Capacidad.* Afuera del bloque quedan `n − s − (a_j + x_j(s)) − (bloque)` unidades. Esa cantidad es `C(s)`.
   (M2) da arena libre `≥ 0`. Si `D` va afuera y nada de afuera baja, `C(s + 1) = C(s) − 1`. Entonces hay arena libre en el piso `s`.
5. *Fusión.* El tramo final mide `a_i + a_k + e_i + e_k + u(k_A) − d_f = a_i + a_k + g_ik − 1`. Quitar cortes conserva la ventana.
6. *Ventanas.* Lema L1 en cada transición fina. (J) y (T) en la cola. Lema 4 de `R`.
7. *Partes.* Vale la tabla F2 de §2.4. Torres, ítem fusionado y cadenas dan las partes finas de las fases A y B.
   La cola es la de la referencia. El Lema S da la serie.
8. *Dos partes por piso.* La torre de `v_j` y el bloque (o `F`). La cola cumple (T). Teorema 1 de `R` para ideal y pureza. ∎

Plan del código (`plan_F2`): borrado codicioso en el bloque con un tope. Guarda las últimas `ρ + d_f` unidades.
Elige `d_f = 0` si `ρ ≥ 0` alcanza; si no, `d_f = 1`. Si `ρ + d_f < 0` o faltan saltos, no hay plan.
El caso `ρ = −2` (`g_ik = 1`, `e_i = e_k = 1`) no tiene plan: dos unidades sobran y la fusión borra una sola.

## 6. Teorema R: pilas reales con ventanas simbólicas

**Teorema R.** Sea una pila de `N` (`R` §2): un orden de borrado de `N ∖ L_0` y un orden de clases por piso.
Suponé esto: cada corte de cada piso tiene un testigo en el piso anterior. El testigo cumple la ventana como formas lineales en toda la región `Λ`.
Entonces, para todo `a ∈ Λ`, el vector `h` de `N(a)^*` es una O-sucesión pura.

*Prueba.* El Lema V da la ventana numérica para cada `a ∈ Λ`. El Lema 4 de `R` da el anidamiento. El Teorema 1 de `R` termina. ∎

Búsqueda (`pila_real.py`): profundidad sobre el próximo punto borrado. En cada piso se buscan órdenes de clases.
Cada prefijo de un orden necesita un testigo en el piso anterior. Se poda al primer prefijo sin testigo.
Pasada 1: un orden del primer piso, 50 órdenes por piso, 200.000 nodos. Pasada 2: 200 órdenes del primer piso, 400 por piso, un millón de nodos.
Es una búsqueda exacta: si halla la pila, el certificado vale. Si no la halla, no prueba nada.

Relación con `R` §7. El Teorema 2 de `R` usó pilas reales con dominancia. Cubrió `m ≤ 9` con todos los pesos.
Acá la región fija en 1 los pesos de los otros puntos. Es una región menor. Admite más pilas.

## 7. Umbrales

Los Teoremas PC y F2 valen en la región de la unión (J). La unión puede pedir `a_w ≥ t`, con `w` el primer pesado de la cola.

Mecanismo.

- El primer piso de la cola empieza con `u` singletes de `L_0`. Sus cortes son `1, …, u`.
- Cada corte `l'` pide un corte del piso `k_A` en `[l', l' + a_w]`.
- Si el resto es corto, solo la torre de `w` cubre esos cortes. El resto son cadenas y arena. El fin de la torre está en `a_w + e_w`.
- Entonces hace falta `a_w + e_w ≥ u`, salvo que otras partes cubran el hueco.
- Sea un ladrillo ancho: una cadena con `T` etiquetas iguales a `k_A`. Si empieza antes de `u`, pide `a_w ≥ T`.

Ejemplo (`umbrales.log`). `m = 7`, espacio 6 del catálogo: rectas largas `(0,5,6)`, `(1,4,6)`, `(2,3,6)`, `(3,4,5)`. `H = {0, 1, 2}`.
TA3 con `L_0 = (3, 4, 5)` y cola `0, 1, 2`. `k_A = 1`. El piso fino es `[a_0 + 1][a_1 + 1][a_2 + 1]`.
El piso grueso de `0` es `[1][1][1][a_1][a_2]`. El corte `3` pide `a_0 + 1 ≥ 3` o `a_1 ≤ 1`.
Con `a = (1, 2, 1)` el Lema 4 falla. Con `a_0 ≥ 2` vale. Umbral 2 en `w = 0`.

Valores observados (`umbrales.log`, 1.500 ternas al azar, hasta 40 certificados por terna):

| Diseño | umbral 1 | umbral 2 |
|---|---|---|
| MT3 | 296 | 0 |
| MA3 | 6.256 | 8 |
| M0 | 168 | 112 |
| MTA | 45.364 | 0 |
| P1 | 6.692 | 30 |
| TA3 | 507 | 51 |
| F2 | 4 | 0 |

- Ningún certificado de la muestra del catálogo pidió umbral 3 o más.
- En `PG(2,13)` con 80 puntos, F2 dio umbrales 2, 3 y 4 (§8.5). Pasó en 12 ternas. La fusión también puede pedir umbral.
- Los 201 umbrales 2 son reales: con `a_w = 1` el Lema 4 falla en algún peso de la grilla `[1, 6]^3`.
- MT3 no tiene umbral: no tiene cola.
- En el catálogo, toda terna tiene un certificado de umbral 1. Los umbrales no limitan el resultado C1.
- Con `a_w = 1` la terna tiene a lo sumo dos pesados. Entonces un umbral 2 también se cubre con C4 de `DF`. No hizo falta.

## 8. Cómputo

### 8.1 Catálogo completo (`cubre_catalogo.py`, `cubre_resto.py`)

Para cada terna: el mejor certificado PC o F2 (cadenas de D; si no hay umbral 1, también PLE). Después, para el resto, la pila R.
Orden de prueba: MT3, MTA, F2, MA3, P1, M0, TA3. La columna de diseño cuenta el primero con umbral 1. No mide cuál sirve.

| `m` | ternas | PC o F2 con umbral 1 | mejor PC o F2 con umbral 2 | sin PC ni F2 | R en el resto | sin certificado |
|---|---|---|---|---|---|---|
| 4 | 8 | 8 | 0 | 0 | — | 0 |
| 5 | 40 | 40 | 0 | 0 | — | 0 |
| 6 | 180 | 180 | 0 | 0 | — | 0 |
| 7 | 805 | 803 | 2 | 0 | 2 | 0 |
| 8 | 3.808 | 3.799 | 9 | 0 | 9 | 0 |
| 9 | 32.172 | 32.115 | 31 | 26 | 57 | 0 |
| 10 | 629.880 | 627.909 | 151 | 1.820 | 1.971 | 0 |
| total | 666.893 | 664.854 | 193 | 1.846 | 2.039 | 0 |

Primer diseño con umbral 1 en `m = 10` (cadenas de D o sin cadenas): MTA 516.188; MT3 51.769; P1 45.016; MA3 7.473; F2 4.600; TA3 2.655; M0 208.
En `m = 9`: MTA 23.916; P1 4.372; MT3 2.669; MA3 796; TA3 190; F2 152; M0 20.
La búsqueda exacta de cadenas (PLE, sin empates) no mejoró ningún mejor certificado.
La pila R halla las 2.039 en la pasada 1. Una versión previa tenía una memoria de estados sin `L_0`; ahí 41 pedían la pasada 2.

**Corolario C2.** Sea `N` un espacio lineal simple de rango 3 con `m ≤ 10` puntos. Sean `v_1, v_2, v_3` puntos distintos.
Los demás puntos pesan 1. Para todo `(a_1, a_2, a_3) ∈ ℤ_{≥1}^3`, el vector `h` de `N(a)^*` es una O-sucesión pura.
*Estado:* probado por cómputo exhaustivo sobre el catálogo, con los Teoremas PC, F2 y R.
Vale también con uno o dos pesados (tomá `a_v = 1`). No usa C4 de `DF`. Para `m ≤ 9` ya valía por el Teorema 2 de `R`.

Forma en matroides. Sea `M` una matroide de corrango 3 sin colazos. Suponé que `M*` tiene a lo sumo 10 clases paralelas.
Suponé además que a lo sumo tres clases tienen tamaño 2 o más. Entonces el vector `h` de `M` es una O-sucesión pura.
El número de elementos de `M` es arbitrario.

### 8.2 Cobertura de cada diseño por separado (`por_diseno.py`, `por_diseno.log`)

Cada diseño solo, con cadenas de D (o sin cadenas) y umbral 1. Una terna cuenta en cada diseño que la certifica.

| `m` | colineales | MT3 | MA3 | M0 | PC (algún diseño) |
|---|---|---|---|---|---|
| 4 | 1 | 1 | 1 | 0 | 1 |
| 5 | 7 | 7 | 7 | 5 | 7 |
| 6 | 31 | 27 | 31 | 26 | 31 |
| 7 | 125 | 108 | 123 | 112 | 123 |
| 8 | 500 | 393 | 489 | 475 | 491 |
| 9 | 3.510 | 2.669 | 3.465 | 3.332 | 3.485 |
| 10 | 59.584 | 51.769 | 59.233 | 56.857 | 59.450 |

| `m` | no colineales | MTA | P1 | TA3 | F2 | PC o F2 |
|---|---|---|---|---|---|---|
| 4 | 7 | 7 | 7 | 0 | 0 | 7 |
| 5 | 33 | 33 | 33 | 20 | 10 | 33 |
| 6 | 149 | 148 | 149 | 131 | 71 | 149 |
| 7 | 680 | 607 | 679 | 650 | 302 | 680 |
| 8 | 3.308 | 2.694 | 3.296 | 3.233 | 1.744 | 3.308 |
| 9 | 28.662 | 23.916 | 28.402 | 27.784 | 19.793 | 28.630 |
| 10 | 570.296 | 516.188 | 564.908 | 551.631 | 473.426 | 568.459 |

Lecturas.

- En `m = 10`, MA3 solo certifica el 99,4 % de las colineales. MT3 solo, el 86,9 %.
- En `m = 10`, P1 solo certifica el 99,1 % de las no colineales. MTA, el 90,5 %. F2, el 83,0 %.
- Borrar pesados en el medio (MA3, P1) rinde más que ponerlos en `L_0` (MT3, MTA).
  Las torres en `L_0` empiezan anchas y saturan los primeros pisos (§10, A2).
- Pila R sola, muestra al azar con semilla fija. Halla pila en 500 de 500 ternas de `m = 8`.
  También en 1.000 de 1.000 de `m = 9` y en 3.000 de 3.000 de `m = 10`.
  No la corrí sobre todo el catálogo. Por eso C1 usa PC y F2 primero.

### 8.3 Verificador completo

Usa `verifica` de `TA`: ideal de orden, pureza y Hilbert contra `hvec`. Usa el multicomplejo rápido de `DF`.
Doce vectores de pesos: `(1,1,1)`, `(2,2,2)`, `(2,3,5)`, `(5,3,2)`, `(1,1,7)`, `(7,1,1)`, `(1,7,1)`, `(9,2,1)`, `(13,1,4)`, `(4,13,1)`, `(2,11,23)`, `(30,1,2)`.

| Conjunto | Ternas | Pilas correctas | Fallas | Archivo |
|---|---|---|---|---|
| `m ≤ 8`, todas las ternas, mejor PC o F2 | 4.841 | 58.059 | 0 | `verifica_catalogo_m4_8.log` |
| `m = 9`, muestra, mejor PC o F2 | 4.000 | 47.931 | 0 | `verifica_catalogo_m9.log` |
| `m = 10`, muestra, mejor PC o F2 | 6.000 | 71.826 | 0 | `verifica_catalogo_m10.log` |
| resto (2.039 ternas), pila R | 2.039 | 24.468 | 0 | `cubre_resto.log` |

Las pilas con peso bajo el umbral no se cuentan (33, 9 y 6 casos). Esas ternas tienen pila R.
Control del verificador (`control_verificador.py`, `control_verificador.log`, las 805 ternas de `m = 7`, pesos `(2, 3, 5)`):
el sabotaje de peso pasa 0 de 805 veces. Mover una unidad pasa 53 de 473 veces; permutar el último piso fino pasa 237 de 753.
Esos dos sabotajes a veces dan otra pila válida (mismo multiconjunto y ventanas). El verificador rechaza el resto.

### 8.4 Control de las ventanas simbólicas (`control_simbolico.py`, `control_simbolico.log`)

Para 3.888 certificados al azar (PC, F2 y R): pila numérica en cada peso de la grilla `[1, 9]^3` dentro de la región.
Control del Lema 4 numérico, sin formas lineales. Ninguna falla. Además, 23.292 pilas pasaron el verificador completo.

| Diseño | certificados (grilla correcta) | pilas verificadas |
|---|---|---|
| MTA | 1.941 | 11.646 |
| R | 843 | 5.058 |
| F2 | 498 | 2.988 |
| P1 | 303 | 1.794 |
| MT3 | 146 | 876 |
| MA3 | 139 | 832 |
| TA3 | 12 | 68 |
| M0 | 6 | 30 |

### 8.5 Restricciones de `PG(2,q)` (`cubre_pg.py`, `corre_pg.sh`, `cubre_pg_q*.log`)

Ternas por subconjunto:

- hasta 4 colineales, en rectas de 4 puntos o más;
- hasta 4 triángulos con los tres lados de 3 puntos o más;
- 2 ternas al azar.

Certificado: PC o F2 con D. Si no hay umbral 1, búsqueda exacta de cadenas (si `M ≤ 60`). Si sigue sin umbral 1, pila R (si `M` no pasa el tope).
Topes de R: 40 puntos en `q = 3, 5`; 30 en `q = 7` con 50.000 nodos; ninguno en `q = 7` con `M ≥ 45` ni en `q = 11, 13`.
Verificador completo con cuatro pesos si `n ≤ 120` (150 en `PG(2,5)` completo). Si no, solo Lema 4 numérico.
Cada celda tiene cuatro números, en este orden: PC o F2 con umbral 1; PC o F2 con umbral 2 o más; R; sin certificado.
La tabla sale de `tabla_pg.py`.

| `q` | `M` | subconj. | colineales | triángulos largos | al azar | verificador | solo Lema 4 |
|---|---|---|---|---|---|---|---|
| 3 | completo | 1 | 0 · 0 · 4 · 0 | 0 · 0 · 4 · 0 | 0 · 0 · 2 · 0 | 40 | 0 |
| 3 | 10 | 30 | 15 · 0 · 100 · 0 | 106 · 0 · 14 · 0 | 41 · 0 · 19 · 0 | 1180 | 0 |
| 5 | 12 | 30 | 107 · 0 · 4 · 0 | 96 · 0 · 24 · 0 | 53 · 0 · 7 · 0 | 1164 | 0 |
| 5 | 18 | 30 | 76 · 0 · 44 · 0 | 28 · 0 · 92 · 0 | 20 · 0 · 40 · 0 | 1200 | 0 |
| 5 | 24 | 15 | 15 · 0 · 45 · 0 | 0 · 0 · 58 · 2 | 1 · 0 · 29 · 0 | 592 | 0 |
| 5 | completo | 1 | 0 · 0 · 4 · 0 | 0 · 0 · 4 · 0 | 0 · 0 · 2 · 0 | 40 | 0 |
| 7 | 15 | 10 | 37 · 0 · 3 · 0 | 34 · 0 · 6 · 0 | 18 · 0 · 2 · 0 | 400 | 0 |
| 7 | 25 | 10 | 39 · 0 · 1 · 0 | 22 · 0 · 15 · 3 | 15 · 0 · 5 · 0 | 388 | 0 |
| 7 | 35 | 10 | 37 · 0 · 0 · 3 | 15 · 0 · 0 · 25 | 13 · 0 · 0 · 7 | 260 | 0 |
| 7 | 45 | 6 | 24 · 0 · 0 · 0 | 5 · 0 · 0 · 19 | 1 · 0 · 0 · 11 | 120 | 0 |
| 7 | completo | 1 | 0 · 0 · 0 · 4 | 0 · 0 · 0 · 4 | 0 · 0 · 0 · 2 | 0 | 0 |
| 11 | 20 | 4 | 16 · 0 · 0 · 0 | 16 · 0 · 0 · 0 | 8 · 0 · 0 · 0 | 160 | 0 |
| 11 | 40 | 4 | 16 · 0 · 0 · 0 | 16 · 0 · 0 · 0 | 8 · 0 · 0 · 0 | 160 | 0 |
| 11 | 60 | 4 | 16 · 0 · 0 · 0 | 16 · 0 · 0 · 0 | 8 · 0 · 0 · 0 | 160 | 0 |
| 11 | completo | 1 | 4 · 0 · 0 · 0 | 0 · 0 · 0 · 4 | 0 · 0 · 0 · 2 | 0 | 16 |
| 13 | 25 | 3 | 12 · 0 · 0 · 0 | 12 · 0 · 0 · 0 | 6 · 0 · 0 · 0 | 120 | 0 |
| 13 | 50 | 3 | 12 · 0 · 0 · 0 | 12 · 0 · 0 · 0 | 6 · 0 · 0 · 0 | 120 | 0 |
| 13 | 80 | 3 | 12 · 0 · 0 · 0 | 1 · 8 · 0 · 3 | 1 · 4 · 0 · 1 | 76 | 0 |
| 13 | completo | 1 | 4 · 0 · 0 · 0 | 0 · 0 · 0 · 4 | 0 · 0 · 0 · 2 | 0 | 16 |

Lecturas.

- Ninguna pila falló el verificador ni el Lema 4 numérico.
- `q = 3, 5`: toda terna probada tiene certificado para todo peso. Las 2 sin certificado de `M = 24` tienen pila R en la segunda pasada (`pg_reintento.log`).
- `q = 7` con `M ≥ 25`: PC y F2 fallan en muchos triángulos largos. R no se intentó con `M > 30`.
  Reintento con la segunda pasada de R en `M = 35` (`pg_reintento_q7.log`): R halla pila en 1 terna (966 s). En otra no la halla (382 s). Corté el reintento por tiempo.
- `q = 11` con `M ≤ 60` y `q = 13` con `M ≤ 50`: toda terna probada tiene certificado de umbral 1.
- `q = 13`, `M = 80`: F2 da umbrales 2, 3 y 4 en 12 ternas. Es la única corrida con umbrales de F2.
- Planos completos `q = 11, 13`: las colineales salen por MT3. Los triángulos no tienen certificado PC ni F2. R no se intentó.
- Plano completo `q = 7`: ni las colineales salen por PC con D. Ver la fila PG7.

Planos completos con todas las ternas:

- `PG(2,2)` (Fano): las 35 ternas por MA3 o MTA (`planos_todas_q2.log`). Ya valía por el Teorema Fano-Relax (`avances-2026-11-29/pilas-reales/TEOREMA_CONOS.md`).
- `PG(2,3)`: las 286 ternas por R, 1.144 pilas verificadas (`planos_todas_q3.log`).
- `PG(2,5)`: un representante por órbita de `PGL(3,5)` (colineal y triángulo), los dos por R (`planos_orbitas_q5.log`).
  Las dos pilas están en `planos_orbitas_q5.txt`. `revisa_pilas_guardadas.py` las revisa sin el código de búsqueda.
  `PGL(3,q)` es transitivo sobre ternas colineales y sobre triángulos. Un certificado para todo peso se transporta por una colineación.

## 9. Ejemplos (`ejemplos.log`, pesos `(2, 3, 5)`)

Cada ejemplo da las capas `(composición, grosor)` y el resultado del verificador. Todos dan `ok`.

- MT3. `m = 6`, espacio 4, rectas largas `(0,1,5)`, `(2,3,4)`. `H = {0, 1, 5}` en `M = L_0 = (0,1,5)`. Cadena `(1)`.
  Capas `([2,2,3,5],1)`, `([1,2,3,5],1)`, `([2,3,5],1)`. La última es `L_0` con sus tres pesados.
- MA3. Mismo espacio y terna. `L_0 = (0, 2)`. Cola `1, 5`.
  Capas `([3,2,2,5],1)`, `([3,1,2,5],1)`, `([1,7],3)`, `([1,2],5)`. El piso grueso de `v = 1` es `(1, a_0 + a_5)`.
- MTA. `m = 6`, espacio 1, recta larga `(3,4,5)`. `H = {0, 1, 2}`. `L_0 = (0, 1)`, cola `2`.
  Capas `([5,2,2,3],1)`, `([5,1,2,3],1)`, `([5,2,3],1)`, `([2,3],5)`. La torre de `v_2` va primero y mide `a_2 + 0`.
- P1. Mismo espacio y terna. `L_0 = (0, 3)`, cola `1, 2`.
  Capas `([3,2,2,5],1)`, `([3,1,2,5],1)`, `([1,2,5],3)`, `([1,2],5)`.
- F2. Mismo espacio. `H = {0, 3, 4}`. `L_0 = (0, 3)`, lado fusionado `(3,4,5)`, cola `4`.
  Capas `([1,1,2,3,5],1)`, `([1,2,3,5],1)`, `([2,8],1)`, `([2,3],5)`. El `8` es `F = a_3 + a_4 + 0`.
- TA3. `m = 7`, espacio 1, recta larga `(4,5,6)`. `H = {0, 1, 2}`. `L_0 = (3, 4)`, cola `0, 1, 2`.
  Capas `([2,2,1,3,5],1)`, `([2,1,1,3,5],1)`, `([1,1,3,5],2)`, `([1,1,5],3)`, `([1,1],5)`.
- M0. `m = 7`, espacio 5, rectas largas `(1,2,6)`, `(3,4,5)`. `H = {1, 2, 6}` colineal. `L_0 = (0, 3)`, cola `1, 2, 6`.
  Capas `([2,2,1,3,5],1)`, `([2,1,1,3,5],1)`, `([1,1,8],2)`, `([1,1,5],3)`, `([1,1],5)`.
- R. `m = 10`, espacio 5238 (cinco rectas de 4 puntos). `H = {0, 2, 8}`. `L_0 = (0,2,7,9)`.
  Capas `([3,1,2,1,9],1)`, `([3,2,1,1,8],1)`, `([4,1,1,1,3],5)`, `([3,2,1,3],1)`, `([2,2,1,3],1)`, `([2,1,1,3],1)`.
  Ningún diseño PC ni F2 certifica esta terna.

## 10. Lo abierto y lo que no funcionó

- A1. No hay prueba de que existan cadenas (o pilas R) para familias infinitas. Los Teoremas PC y F2 son condicionales a las cadenas.
- A2. Obstrucción de capacidad. Las torres son monótonas: empiezan en su máximo. En el piso 1 suman `Σ_v max X_v`.
  Una cadena vive desde el piso 1 y mide 2 o más. Si `H_1 ≤ 1` y hay demanda, ninguna cadena cabe.
  Ejemplo: `m = 9`, espacio 372, terna colineal `{1, 3, 6}` en una recta de 3 puntos. Cada pesado tiene un rayo de 4 puntos y tres de 2.
  `X_v = {2, 1, 0, 0, 0, 0}` para los tres. MT3 da `H_1 = 9 − 3 − 1 − 6 = −1`. Con saltos de 1, el 2 va primero.
  Ejemplo: `m = 10`, espacio 4300, `H = {0, 2, 4}`, lados de 3 puntos. Los diseños dan `H_1 = 1` con `E_1 = 2` o 3.
  Diagnóstico de las 1.846 ternas sin PC ni F2 (`diagnostico_resto.log`). Cuenta opciones de diseño y `L_0`:
  "piso 1" 22.918; "no aplica" 18.842; "D y búsqueda sin empates fallan" 4.342; "demandas que no son de cadenas" 1.288; "cola o unión" 750; "capacidad negativa" 298.
  En 1.171 ternas todas las opciones fallan antes de la cola. En las otras 675, alguna opción llega a D o a la cola. Ahí falla.
  La pila R cubre las 1.846.
- Sugerencia para A2: torres que crecen absorbiendo arena vecina (quitar un corte conserva la ventana). Así el máximo de la torre puede ir al medio. No lo probé.
- Demandas que no son de cadenas. Sea MTA con dos lados de cola. Una recta sin pesados puede tener tres puntos en `B`.
  Ejemplo: `m = 10`, espacio 5099, `H = {5, 6, 9}`, lados de 4 puntos. La demanda es `E_1 = E_2 = 1`. F2 lo resuelve.
- F2 sin plan cuando `ρ = −2`. Se puede intercambiar `i` y `j`. El código prueba las seis asignaciones.
- La pila R es una búsqueda finita. No da familias infinitas. Sirve para cerrar casos concretos.
- Planos: `PG(2,3)` y `PG(2,5)` quedan cerrados (PG3, PG5). `PG(2,7)` sigue abierto: la búsqueda R no terminó en 45 minutos.
- Restricciones densas de `PG(2,7)` y planos completos de orden 11 y 13: faltan triángulos (A4). R no se intentó ahí.

## 11. Archivos

| Archivo | Contenido |
|---|---|
| `tres.py` | geometría, formas lineales, Lema V, datos de la fase A, D sobre filas, fase A con etiquetas, cola, verificación |
| `disenos.py` | diseños PC (MT3, MA3, M0, MTA, P1, TA3), colas, órdenes, umbral de la unión, certificado por terna |
| `fusion.py` | diseño F2: datos, plan del bloque, perfil `C`, pisos con fusión, certificado |
| `pila_real.py` | Teorema R: búsqueda de pilas reales con ventanas simbólicas (cajas y conos) |
| `cubre_catalogo.py`, `cubre_catalogo_4_8.log`, `cubre_catalogo_9_10.log`, `cubre_catalogo_resto_*.json` | catálogo completo con PC y F2 |
| `cubre_resto.py`, `cubre_resto.log`, `cubre_resto_sin_R.json` | pilas R para el resto y verificador; lista vacía de ternas sin R |
| `verifica_catalogo.py`, `verifica_catalogo_m*.log` | verificador completo en el catálogo |
| `control_simbolico.py`, `control_simbolico.log` | control numérico de las ventanas simbólicas |
| `umbrales.py`, `umbrales.log` | umbrales por diseño y ejemplo explícito |
| `por_diseno.py`, `por_diseno.log` | cobertura de cada diseño por separado; muestra de R sola |
| `cubre_pg.py`, `corre_pg.sh`, `cubre_pg_q*.log` | restricciones de `PG(2,q)` y planos completos (muestras) |
| `pg_reintento.py`, `pg_reintento.log`, `pg_reintento_q7.log` | ternas sin certificado de `cubre_pg.py`, con la segunda pasada de R |
| `tabla_pg.py` | tabla de §8.5 a partir de los registros |
| `planos_todas.py`, `planos_todas_q2.log`, `planos_todas_q3.log` | todas las ternas de `PG(2,2)` y `PG(2,3)` |
| `planos_orbitas.py`, `planos_orbitas_q5.log`, `planos_orbitas_q5.txt`, `planos_orbitas_q7.log` | un representante por órbita en `PG(2,q)`; pilas R de `q = 5`; `q = 7` cortado sin resultado |
| `revisa_pilas_guardadas.py`, `revisa_pilas_guardadas.log` | revisión independiente de las pilas guardadas |
| `diagnostico_resto.py`, `diagnostico_resto.log` | por qué fallan PC y F2 en las 1.846 ternas del resto |
| `control_verificador.py`, `control_verificador.log` | sabotajes: el verificador los rechaza |
| `ejemplos.py`, `ejemplos.log` | un ejemplo por diseño |

Reproducción (desde esta carpeta; usa `../../catalog3_10.pkl` y el código de `TA`, `DF` y `algoritmo-t`):

```
python3 cubre_catalogo.py 4 8 8 && python3 cubre_catalogo.py 9 10 8
python3 cubre_resto.py cubre_catalogo_resto_4_8.json cubre_catalogo_resto_9_10.json
python3 verifica_catalogo.py todas 4 8 && python3 verifica_catalogo.py muestra 9 4000 && python3 verifica_catalogo.py muestra 10 6000
python3 control_simbolico.py && python3 umbrales.py && python3 por_diseno.py && python3 ejemplos.py
python3 diagnostico_resto.py && python3 control_verificador.py
./corre_pg.sh && python3 pg_reintento.py 5 18 30 5 && python3 pg_reintento.py 5 24 15 5
python3 planos_todas.py 2 && python3 planos_todas.py 3
python3 planos_orbitas.py 5 && python3 planos_orbitas.py 7 3000000 && python3 revisa_pilas_guardadas.py 5
```

Los guiones `cubre_catalogo.py` y `cubre_pg.py` tienen el mismo nombre que dos guiones de `DF`.
Corrélos desde esta carpeta. No los importes desde otro guion de esta carpeta.
