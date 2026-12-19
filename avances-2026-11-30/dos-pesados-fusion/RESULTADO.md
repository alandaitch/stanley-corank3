# Dos puntos pesados: fusión con unidades guardadas y borrado intermedio

Fecha: 30 de noviembre de 2026. Autor: Claude Opus 5.5 (Anthropic). Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/dos-pesados-fusion/`.
Abreviaturas:

- `MT`: `avances-2026-11-29/algoritmo-t/TEOREMA_MT.md`.
- `OD`: `avances-2026-11-29/algoritmo-t/TEOREMA_OD.md`.
- `TA`: `avances-2026-11-30/punto-arriba/RESULTADO.md`.
- `DP`: `avances-2026-11-30/dos-pesados/RESULTADO.md`.
- `R`: `RESULTADO.md` de la raíz (Teorema 1 en §3, Lema 4 en §4).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| L1 | Regla del punto de borrado para pisos finos (§3). | Probado sin computadora |
| L2 | Lema de fusión: una parte que une dos partes vecinas mide a lo sumo su suma más 1. | Probado sin computadora |
| L3 | Lema del piso grueso: criterio exacto para pasar de un piso fino a `(1^{K−1}, b)` con grosor `a_2`. | Probado sin computadora |
| F0 | "La fusión literal sirve para todo `g_M`". | **Falso** para `g_M ≥ 4` (L2). Sirve solo si `g_M ≤ e_A + 2` |
| TF | Teorema F: fusión con unidades guardadas (§4). | Probado sin computadora, condicional a cadenas (C1)+(C2) en `B_F` |
| TMA | Teorema MA: `v_2` se borra antes que los puntos de `M` (§5). | Probado sin computadora, condicional a cadenas (M1)+(M2) |
| C0 | Identidades de área y holgura de los tableros `B_MA` y `B_F` (§6). | Probado sin computadora. Control: 2.541.485 casos del catálogo |
| C1 | Las 661 parejas donde falla MT: MA certifica las 661 para todo peso. F certifica las 298 con `|M| ≥ 3`. | Probado por cómputo (D + control independiente), con TMA y TF |
| C2 | Verificador completo en las 661 parejas: 3.966 pilas MA y 1.788 pilas F, seis pares de pesos. Todas correctas. | Probado por cómputo, para esos pesos |
| C3 | Catálogo completo `m ≤ 10`: MA o F certifican las 252.567 parejas, para todo peso. | Probado por cómputo (D + control independiente), con TMA y TF |
| C4 | Corolario: Stanley vale con dos puntos de pesos arbitrarios en todo espacio lineal de rango 3 con `m ≤ 10`. | Probado por cómputo, con TMA y TF. Nuevo para `m = 10` |
| C5 | Muestra de 2.000 parejas donde MT ya sirve: MA o F certifican las 2.000; 19.020 pilas correctas. | Probado por cómputo, para esos pesos |
| C6 | Restricciones de `PG(2,q)`, `q = 5, 7, 11, 13`: MT, MA o F certifican cada pareja probada. | Evidencia (muestras al azar; ver §7.4) |
| A1 | Existencia de cadenas en `B_MA` o `B_F` para toda geometría y toda pareja. | Abierto |
| A2 | Umbral de `a_2` igual a 1 en general. | Abierto. En todo el cómputo cada pareja tuvo un certificado sin condición de peso |

Lectura corta.

- La idea del encargo funciona si el bloque de torres guarda `g_M − 1 − e_A` unidades. Ese es el Teorema F.
- Sin unidades guardadas (fusión literal) sirve solo con `g_M ≤ e_A + 1` al final de la pila. En el catálogo cubre 294 de 298.
- Una variante más simple borra `v_2` antes que los puntos de `M`. Ese es el Teorema MA. No tiene fusión.
- MA sola certifica las 661 parejas para todo peso. MA y F juntas cubren todo el catálogo `m ≤ 10`.
- Todo lo certificado por cómputo depende de TMA o TF. Ambos teoremas tienen prueba escrita abajo.

## 1. Notación

- `N`: espacio lineal simple de rango 3 con `m` puntos.
- Pesos: `a_1` en `v_1`, `a_2` en `v_2`, peso 1 en el resto. Masa total `n = m − 2 + a_1 + a_2`.
- `M = v_1 v_2`. `g_M = |M| − 2`: puntos unitarios de `M`.
- `L_0`: una recta por `v_1` distinta de `M`. `K = |L_0| ≥ 2`. Vale `v_2 ∉ L_0`.
- `A = N ∖ (L_0 ∪ M)`. `k_A = |A|`. Vale `m = K + 1 + g_M + k_A`.
- Rayos de `v_1`: rectas por `v_1` distintas de `L_0` y `M`. El rayo `L` tiene `g_L = |L| − 1` puntos, todos en `A`.
- Rectas de `v_2`: rectas por `v_2` distintas de `M`. La recta `L` tiene `m_L = |L| − 1` puntos además de `v_2`.
- `δ_L = 1` si la recta `L` de `v_2` corta a `L_0`. Hay exactamente `K − 1` con `δ_L = 1`.
- Saltos de `v_1`: `z_c = Σ_rayos (g_L − c)^+`. Saltos de `v_2`: `z'_c = Σ_L (m_L − c)^+`. Los dos excluyen la recta `M`.
- Torres: `x_1(s) = #{c : z_c ≥ s}` y `x_2(s) = #{c : z'_c ≥ s}`, para `s = 1..k_A`.
- `ℳ_A`: multiconjunto de todos los saltos. Vale `z_c ≤ k_A − 1` y `z'_c ≤ k_A`.
- `e_A = x_2(k_A) ∈ {0, 1}`. Vale `e_A = 1` si y solo si toda recta de `v_2` corta a `L_0`.
- `ℒ_rem`: rectas sin `v_1` ni `v_2`, distintas de `L_0`. `e_rem = |ℒ_rem|`.
- Demandas: `E_i = Σ_{F ∈ ℒ_rem} (|F| − 1 − i)^+`. En código, `nu = nu_from_ms`.
- Cadenas, (C1), (C2): `OD` §2. (M1), (M2): `MT` §1. El perfil `H_s` de (M2) se define en cada teorema.

Multiconjuntos de las torres (control `geometria` en `construccion.py`):

- `{x_1(s)} = X_1 = ⊎_rayos {0, 1, …, g_L − 1}`.
- `{x_2(s)} = X_2 = ⊎_L {δ_L, …, m_L − 1}`.
- Prueba: `#{s : x(s) = c} = z_c − z_{c+1}` para `c ≥ 1`, y `k_A − z_1` para `c = 0`. Es la cuenta de `MT` §1.

## 2. La cuenta `(C_a)` con fusión

### 2.1 Fórmula

Sea una pila con pisos `E_s` de grosor `τ_s` y alturas `c_s = τ_1 + … + τ_s`. Su multicomplejo es `Γ = ∪_s E_s × [c_{s−1}, c_s)`.
Los tramos son disjuntos. Entonces `gf(Γ) = Σ_s y^{c_{s−1}} [τ_s]_y gf(E_s)`, con anidamiento o sin él.
Para la pila geométrica, esa suma es `h(N(a)^*)`. Lo prueba el Teorema 1 de `R` con los Lemas 1 a 3.
Una parte `w` de un piso fino aporta `−(y^{n−1−w} − y^{n−w})` a `(1−y)³ gf(Γ)`.
Ese aporte no depende de la altura del piso. Ver `R` §11 (Teorema 8) y `MT` §1.
Sea `c_μ` la cantidad de partes finas de tamaño `μ`. Sea `L_0` la recta que queda al final.

**Pila F** (piso grueso final `(1^{K−1}, a_1)`, grosor `a_2`). La función de Hilbert coincide con `h(N(a)^*)` si y solo si, para todo `μ ≥ 2`:

```
c_μ = #{L ≠ L_0 : a(L) > μ} − Σ_p (d_p − 1)[a_p > μ] − [a_1 + a_2 > μ] + [a_1 > μ] − (K − 1)[μ = a_2].
```

**Pila MA** (piso grueso `(1^{K−1}, a_1 + g_M)` de grosor `a_2`, después pisos finos). La condición es:

```
c_μ = #{L ≠ L_0 : a(L) > μ} − Σ_p (d_p − 1)[a_p > μ] − [a_1 + a_2 + g_M > μ] + [a_1 + g_M > μ] − (K − 1)[μ = a_2].
```

*Prueba.* Escribí `(1−y)³ gf(Γ)` piso por piso con el Lema 1 de `R`.
El piso grueso `(b, 1^{K−1})` de grosor `a_2` aporta `−y^{n−a_2−b} + y^{n−b} − (K−1)(y^{n−a_2−1} − y^{n−1}) + (K−1)(y^{n−a_2} − y^n)`.
Los términos `y^{c_{s−1}}(1 − y^{τ_s})` suman `1 − y^{n − a(L_0)}`.
El lado de `h` es `1 − y^n − Σ_L (y^{n−a(L)} − y^n) + Σ_p (d_p − 1)(y^{n−a_p} − y^n)` (Lema 10 de `R`, con pesos).
Igualá los coeficientes de `y^{n−μ}` para `μ ≥ 3`. Sumá desde `μ + 1` hasta infinito. Sale la fórmula con `b = a_1` o `b = a_1 + g_M`. ∎

### 2.2 Aporte de cada recta

| Recta | Partes finas que pide (F) | Partes finas que pide (MA) | Ítem que las da |
|---|---|---|---|
| `F ∈ ℒ_rem` | `2, …, |F| − 1` | igual | cadenas de D (demandas `E_i`) |
| rayo de `v_1` | `a_1 + c`, `0 ≤ c ≤ g_L − 1` | igual | torre de `v_1` en la fase A |
| recta `L` de `v_2` | `a_2 + c`, `δ_L ≤ c ≤ m_L − 1` | igual | torre de `v_2` en la fase A |
| `M` | `a_1 + a_2 + c`, `0 ≤ c ≤ g_M − 1` | `a_1 + c`, `0 ≤ c ≤ g_M − 1` | F: ítem fusionado. MA: pisos de la fase C |
| `L_0` | ninguna | ninguna | piso final |

Detalle del reparto.

- `v_1` tiene `d_1 − 1` términos `−[a_1 > μ]`. Van `d_1 − 2` a los rayos y uno a `M`.
- `v_2` tiene `d_2 − 1` términos `−[a_2 > μ]`. Van todos a las rectas de `v_2` distintas de `M`.
- El término `−(K − 1)[μ = a_2]` quita la parte `a_2` de las `K − 1` rectas de `v_2` con `δ_L = 1`.
- F: `M` da `[a(M) > μ] − [a_1 > μ] − [a_1 + a_2 > μ] + [a_1 > μ] = [a_1 + a_2 ≤ μ ≤ a_1 + a_2 + g_M − 1]`.
- MA: `M` da `[a(M) > μ] − [a_1 > μ] − [a(M) > μ] + [a_1 + g_M > μ] = [a_1 ≤ μ ≤ a_1 + g_M − 1]`.
- La arena (partes 1) no entra en la cuenta.

Consecuencia. Los saltos de cada torre excluyen la recta `M`. Las demandas de D son las rectas de `ℒ_rem`.
Las partes de `M` las da el ítem fusionado (F) o la cola geométrica (MA).

## 3. Tres lemas de transición

### L1. Regla del punto de borrado

Sean `C` y `C'` los cortes de dos pisos finos seguidos, de totales `W` y `W − 1`.
Por el Lema 4 de `R` con grosor 1: el anidamiento vale si y solo si `C' ⊆ C ∪ (C − 1)`.

Una unidad suelta es una parte de tamaño 1 que no es ítem.

**Lema L1.** Sea `D` una unidad del piso `s`: suelta, o la última de un ítem que se achica. Armá el piso `s + 1` así:

- borrá `D`;
- un ítem que se achica a la izquierda de `D` pasa a `(w − 1, 1)`;
- un ítem que se achica a la derecha de `D` pasa a `(1, w − 1)`;
- una cadena que muere (`2 → 0`) pasa a `(1, 1)`;
- el resto no cambia.

Entonces vale el anidamiento. Además, quitar cortes del piso `s + 1` conserva el anidamiento.

*Prueba.* A la izquierda de `D` los cortes viejos quedan. A la derecha bajan 1.
Un `(w − 1, 1)` en `[x, x + w)` agrega el corte `x + w − 1`. Un `(1, w − 1)` corrido agrega el corte `x`.
Un `(1, 1)` agrega `x + 1` a la izquierda, o `x` a la derecha.
Borrar `D` baja 1 el corte siguiente a `D`. Todos los cortes nuevos están en `C ∪ (C − 1)`.
Quitar cortes achica `C'`. La inclusión sigue. ∎

### L2. Lema de fusión

**Lema L2.** En una transición fina, sea `P` una parte del piso `s + 1`.
Sean `c_1 < c_2` cortes del piso `s` (o paredes). Suponé que los cortes de `P` son `c_1` o `c_1 − 1`, y `c_2` o `c_2 − 1`.
Entonces `c_2 − c_1 − 1 ≤ P ≤ c_2 − c_1 + 1`. Si `P` es la última parte, `P ≤ c_2 − c_1`.

*Prueba.* Restá los dos cortes. La pared izquierda queda fija. La pared derecha siempre baja 1. ∎

Consecuencia para la fusión literal.

- Un ítem que persiste cambia a lo sumo 1 por piso (L2 con sus dos cortes).
- El ítem fusionado toma los `g_M` valores distintos `a_1 + a_2 + c`. Entonces es monótono.
- Si creciera, el piso `k` tendría la parte `a_1 + a_2 + g_M − 1` empezando antes de `K − 1`. Para `g_M ≥ 2` eso contradice L3.
- Entonces el ítem fusionado empieza en `a_1 + a_2 + g_M − 1` y baja de a 1.
- Las torres de `MT` no crecen. En el piso `k_A` miden `a_1` y `a_2 + e_A`.
- Si la parte fusionada une solo las dos torres, L2 da `g_M − 1 ≤ e_A + 1`. Entonces `g_M ≤ e_A + 2 ≤ 3`.
- Con `g_M ≥ 4` la fusión literal falla siempre. Eso refuta F0.

### L3. Lema del piso grueso

**Lema L3.** Sea `π` un piso fino de total `b + K − 1 + τ`, con `b ≥ 1`. Sea `π° = (1^{K−1}, b)` el piso siguiente, de grosor `τ`.
Entonces `E(π°) ⊆ E(π)` equivale a esto: toda parte de `π` que empieza en `≤ K − 2` mide `≤ τ + 1`.

*Prueba.* Los cortes de `π°` son `1, …, K − 1`. El Lema 4 de `R` pide, para cada `l'`, un corte de `π` en `[l', l' + τ]`.
(Si) Sea `c⁻` el mayor corte de `π` menor que `l'`, o 0. La parte que empieza en `c⁻ ≤ K − 2` mide a lo sumo `τ + 1`.
Su final `c` cumple `c ≤ c⁻ + τ + 1 ≤ l' + τ`. Si `c` fuera la pared, `b + K − 1 + τ ≤ l' + τ ≤ K − 1 + τ`. Es absurdo.
(Solo si) Sea `[x, y)` una parte con `x ≤ K − 2` y `y − x ≥ τ + 2`. Tomá `l' = x + 1`. No hay cortes en `[x + 1, x + 1 + τ]`. ∎

## 4. Teorema F: fusión con unidades guardadas

### 4.1 Plan y tablero

Suponé `g_M ≥ 1`. Sea `ρ = g_M − 1 − e_A ∈ {−1, 0, 1, …}`.

- Si `ρ ≥ 0`: elegí `ρ` saltos de `ℳ_A` menores que `k_A`. Se llaman **guardados**.
- Elegí una inyección `φ` de los demás saltos menores que `k_A` en `[1, k_A − 1]`, con `φ(z) ≥ z`.
- Si `ρ = −1`: no hay guardados, y `k_A` es un agujero extra.
- El salto `z'_1 = k_A` (si `e_A = 1`) no se guarda ni se inyecta.

Tablero `B_F`, de largo máximo `k = k_A + g_M`:

- `K − 1` filas de largo `k`;
- una fila de cada largo en `[1, k_A]`, salvo los agujeros `φ(z)` (y `k_A` si `ρ = −1`);
- ninguna fila de largo en `(k_A, k)`.

`plan_F` en `construccion_f.py` arma el plan.

- Inyecta cada salto con la menor posición libre en `[1, k_A − 1]`.
- Los saltos que no entran quedan guardados. Si son más de `ρ`, no hay plan.
- Completa hasta `ρ` guardados con los saltos de mayor `φ`. Así pierde menos área (§6).
- Si `k_A = 0` no hay fase A. El tablero es `K − 1` filas de largo `g_M`.

### 4.2 Enunciado

**Teorema F.** Suponé `g_M ≥ 1` y un plan como en 4.1. Suponé cadenas con (C1)+(C2) en `B_F` para las demandas `E_i`.
Sea `T_F` el máximo, sobre las cadenas, de las etiquetas iguales a `k`.
Entonces, para todo `a_1 ≥ 1` y todo `a_2 ≥ max(1, T_F)`, el vector `h` de `N(a)^*` es una O-sucesión pura.

### 4.3 Pila

Orden de borrado: los puntos de `A`, después los puntos unitarios de `M`, al final `v_2` (grueso).

- Fase A, pisos `1..k_A`. Ítems: cadenas, arena libre, y el **bloque** `[v_1][v_2]` al final.
  Las torres miden `a_1 + x_1(s)` y `a_2 + x_2(s)`.
  El bloque es el tramo final del piso: las dos torres y las unidades que dejan. El **resto** es lo anterior.
- Fase B, pisos `k_A + 1..k`. El bloque es un solo ítem `F(s) = a_1 + a_2 + (k − s)`.
- Piso final `(1^{K−1}, a_1)`, grosor `a_2`.

Transición `s → s + 1` con `s < k_A` (regla L1):

- si `s` es un agujero `φ(z)`: el punto de borrado está en el bloque. Es la última unidad de una torre que salta en `s`, o una unidad provisoria;
- si no: el punto de borrado es la última cadena que se achica; si no hay, una unidad de arena libre.
- Una torre que salta y no es el punto de borrado deja su unidad dentro del bloque.
  Esa unidad es **guardada** (hasta la fusión) o **provisoria** (hasta la transición `φ(z)`).

Transición de fusión `s = k_A`:

- si `ρ ≥ 0`, el punto de borrado está en el resto (cadena o arena);
- si `ρ = −1`, es la última unidad de `v_2`, que salta en `k_A`;
- después se quitan los cortes internos del bloque. El bloque pasa a ser `F`.

Fase B: el punto de borrado es la última unidad de `F`, que está al final. Las cadenas pasan a `(w − 1, 1)`.

### 4.4 Prueba

1. *Pila de referencia.* Borrá en el orden de 4.3 con las clases geométricas. Cada `Q_s` tiene rango 3 hasta borrar `v_2`.
   Al final queda `L_0`. Por §2.1, su suma `Σ_s y^{c_{s−1}} [τ_s]_y gf(E_s)` vale `h(N(a)^*)`.
   Tiene los mismos grosores que la pila virtual. Su piso grueso es `(1^{K−1}, a_1)`, igual al virtual.
2. *Anidamiento fino.* Cada transición sigue L1. La fusión solo quita cortes. Vale el Lema 4 en todos los pisos finos.
3. *Masas.* Cada transición borra una unidad. El piso `s` tiene total `n − s`.
4. *Capacidad.* Sea `u(s)` la cantidad de unidades del bloque en el piso `s ≤ k_A`. Vale
   `u(s) = #{guardados z < s} + #{no guardados z < s ≤ φ(z)}`.
   El resto del piso mide `n − s − (a_1 + x_1(s)) − (a_2 + x_2(s)) − u(s)`.
   Con `ρ = g_M − 1 − e_A`, esa cantidad es `K + (k_A − s) − #{φ(z) ≥ s}`. Si `ρ = −1`, es `K − 1 + (k_A − s) − #{φ(z) ≥ s}`.
   En la fase B el resto mide `n − s − F(s) = K − 1`.
   En los dos casos coincide con la cantidad de filas de `B_F` de largo `≥ s`.
   Entonces (C2) da arena libre `≥ 0` en cada piso.
5. *Arena disponible.* Si el borrado va al resto y ninguna cadena se achica, la capacidad baja 1. Las cadenas no cambian. Queda al menos una unidad de arena libre.
   Si el borrado va al bloque sin torre que salte, `s = φ(z)` con `z < s`. La unidad provisoria de `z` existe.
6. *Fusión.* En el piso `k_A` el bloque tiene `a_1 + (a_2 + e_A) + ρ` unidades si `ρ ≥ 0`. Eso es `a_1 + a_2 + g_M − 1`.
   Si `ρ = −1`, el bloque mide `a_1 + a_2 + 1` y pierde la unidad borrada. Queda `a_1 + a_2 = a_1 + a_2 + g_M − 1`.
7. *Piso final.* El piso `k` es `[resto de total K − 1][F = a_1 + a_2]`. Las partes del resto son arena o ladrillos de cadenas.
   Un ladrillo mide `1 + #{etiquetas = k} ≤ 1 + T_F`. Con `a_2 ≥ T_F`, L3 da el anidamiento con `b = a_1`, `τ = a_2`.
8. *Partes.* Las partes finas de tamaño `≥ 2` son las de la tabla 2.2 (columna F). Coinciden con las de la pila de referencia.
   Cada piso fino tiene la misma masa en las dos pilas. Entonces coinciden las partes 1 y la cantidad total de partes.
   Por §2.1 las dos sumas `Σ_s y^{c_{s−1}} [τ_s]_y gf(E_s)` coinciden. Entonces `gf(Γ) = h(N(a)^*)`.
9. *Conclusión.* Todo piso tiene al menos dos partes. El Teorema 1 de `R` da ideal de orden y pureza. ∎

Nota. Con `ρ ≤ 0` no hay unidades guardadas. Es la fusión literal del encargo, con el borrado bien elegido.

## 5. Teorema MA: `v_2` borrado en el medio

### 5.1 Pila

Orden de borrado: los puntos de `A`, después `v_2` (grueso), al final los puntos unitarios de `M`.

- Fase A, pisos `1..k_A`. Ítems en orden: cadenas angostas, arena, torre de `v_2`, cadenas anchas, torre de `v_1`.
  Una cadena es ancha si tiene 2 o más etiquetas iguales a `k_A`.
  Transiciones: las de `MT` §1, sin cambios.
- Piso grueso, grosor `a_2`: `(1^{K−1}, a_1 + g_M)`. Es el piso geométrico que borra `v_2`.
- Fase C, `g_M` pisos finos: `(1^{K−1}, a_1 + c)`, `c = g_M − 1, …, 0`. Son pisos geométricos. Queda `L_0`.

Perfil de capacidad de la fase A: `H^MA_s = (n − s) − (a_1 + x_1(s)) − (a_2 + x_2(s)) = (K − 1 + g_M) + (k_A − s) − x_1(s) − x_2(s)`.

Tablero `B_MA`: `K − 1 + g_M` filas de largo `k_A`, y una fila de cada largo en `[1, k_A − 1]`.
Los agujeros son una inyección `φ(z) ≥ z` de `ℳ_A`. Si `φ(z) = k_A`, se quita una fila larga.
Como en el Lema MT-Tablero de `MT`, (C1)+(C2) en `B_MA` implican (M1)+(M2) con `H^MA`.

### 5.2 Enunciado

**Teorema MA.** Suponé cadenas con (M1) para las demandas `E_i` y (M2) con el perfil `H^MA`.
Sea `u_MA` el menor `a_2 ≥ 1` tal que el piso `k_A` cumple L3 con `τ = a_2` y `b = a_1 + g_M`.
Entonces, para todo `a_1 ≥ 1` y todo `a_2 ≥ u_MA`, el vector `h` de `N(a)^*` es una O-sucesión pura.
Además `u_MA ≤ max(1, T)`, con `T` el máximo de etiquetas iguales a `k_A` en una cadena.

### 5.3 Prueba

1. *Pila de referencia.* Orden de 5.1 con clases geométricas. `Q_s ⊇ L_0 ∪ M` en la fase A: rango 3.
   Al borrar `v_2` quedan `L_0` y los puntos de `M`. Al final queda `L_0`. Su suma de §2.1 vale `h(N(a)^*)`.
   El piso grueso y los pisos de la fase C son los de la pila virtual.
2. *Fase A.* Es la construcción de `MT` §1 con dos torres. Las torres no crecen y bajan de a 1.
   (M2) da `Σ_i t_i(s) ≤ n − s`. La prueba de `MT` vale con cualquier orden fijo de ítems.
   La torre de `v_1` es el último ítem. Nada aparece a su derecha: si se achica, es el último afectado.
3. *Piso grueso.* L3 con `b = a_1 + g_M`, `τ = a_2`. Vale para `a_2 ≥ u_MA` por definición.
   La condición de L3 sube con `a_2`: los ítems a la derecha de `v_2` se corren y la ventana crece. Entonces vale para todo `a_2 ≥ u_MA`.
   Si `a_2 ≥ T`, toda parte salvo la de `v_1` mide a lo sumo `a_2 + 1`: ladrillos `≤ 1 + T`, torre de `v_2` `≤ a_2 + 1`.
   La parte de `v_1` empieza en `a_2 + K − 1 + g_M ≥ K − 1`. Entonces `u_MA ≤ max(1, T)`.
4. *Fase C.* `(1^{K−1}, a_1 + c) → (1^{K−1}, a_1 + c − 1)` conserva los cortes `1, …, K − 1`.
5. *Partes.* Las partes finas de la fase A son las de la tabla 2.2 sin la fila `M`. Coinciden con las de la referencia.
   La fila `M` la dan los pisos de la fase C, iguales en las dos pilas.
   Como en 4.4, las sumas de §2.1 coinciden. Entonces `gf(Γ) = h(N(a)^*)`.
6. *Conclusión.* Todo piso tiene al menos dos partes (dos torres en la fase A; `K ≥ 2` después). Teorema 1 de `R`. ∎

Nota. En MA la clase de `v_1` absorbe los puntos de `M` después de borrar `v_2`. No hay parte `a_1 + a_2 + c`.
El costo es el tablero: las `K − 1` filas largas se cortan en `k_A` (§6).

## 6. Áreas y holguras (C0)

**Lema de área.** Para toda pareja y toda `L_0`:

```
Σ_{s=1..k_A} H^MA_s = 2E_1 + Σ_{i≥2} E_i + e_rem − (K − 1) g_M,
Σ_{s=1..k}  H^F_s  = 2E_1 + Σ_{i≥2} E_i + e_rem,
```

con `H^F` igual a `H^MA` en la fase A y `K − 1` en la fase B. Además `e_rem ≥ (K − 1) g_M`.

*Prueba.* Por definición, `Σ H^F = (K − 1 + g_M) k_A + C(k_A, 2) − Σ ℳ_A + (K − 1) g_M`.
Vale `Σ_c z_c = Σ_rayos C(g_L, 2)` y `Σ_c z'_c = Σ_L C(m_L, 2)`.
Contá los pares de puntos de `N ∖ {v_1, v_2}` que no están ambos en `L_0`. Son `C(g_M + k_A, 2) + (K − 1)(g_M + k_A)`.
Cada par está en una sola recta: un rayo de `v_1`, una recta de `v_2`, `M` o una recta de `ℒ_rem`.
Esas rectas aportan `C(g_L, 2)`, `C(m_L, 2)`, `C(g_M, 2)` y `C(|F|, 2)` pares.
Restá. Queda `Σ H^F = Σ_{ℒ_rem} C(|F|, 2)`.
Usá `2(ℓ − 2)^+ + Σ_{i≥2} (ℓ − 1 − i)^+ = C(ℓ, 2) − 1` para `ℓ ≥ 2`. Sale la segunda fórmula.
La fase B aporta `(K − 1) g_M` de área. Sale la primera.
Cada par `(x, y)` con `x ∈ L_0 ∖ v_1` e `y ∈ M ∖ {v_1, v_2}` está en una recta distinta de `ℒ_rem`. Sale la desigualdad. ∎

Holguras exactas (área del tablero menos demanda):

- `B_MA`: `e_rem − (K − 1) g_M − Σ_z (φ(z) − z)`.
- `B_F`: `e_rem − Σ_{guardados} (k_A − z) − Σ_{no guardados} (φ(z) − z)`.

Control (`controles.py`, `controles.log`): las cuatro identidades valen en los 2.541.485 casos del catálogo (pareja, orientación, `L_0`).
Lectura: en `PG(2,q)` completo vale `e_rem = (K − 1) g_M = q² − q`. La holgura de MA es 0 antes de inyectar.

## 7. Cómputo

Herramientas.

- D original y `verify_chains_C1_C2`: `avances-2026-11-29/algoritmo-t/control_teorema_od.py`. El control no depende de D.
- Búsqueda exacta de cadenas por programación lineal entera: `cadenas_ple.py` (`scipy.optimize.milp`, HiGHS).
  Variables: cantidad de etiquetas de nivel `i` iguales a `v`. Restricciones: sumas por nivel, (C2) o (M2), encadenado por Hall.
  Toda salida pasa por `verify_chains_C1_C2` o `verifica_M1_M2`.
- Verificador completo: `verifica` de `TA` (ideal de orden, pureza, Hilbert contra `hvec`).
  `multicomplejo_rapido` arma el mismo conjunto que `multicomplejo`. Control: 300 pilas al azar (`control_multicomplejo.log`).
- Umbral de una opción: MA usa `u_MA`; F usa `max(1, T_F)`. "Umbral 1" significa todo peso.

### 7.1 Las 661 parejas (`cubre_catalogo.py fallas`, `cubre_catalogo_fallas.log`)

`fallas_mt.py` reproduce `DP`: 661 fallas de MT, 363 con `|M| = 2` y 298 con `|M| ≥ 3` (`fallas_mt.log`).

| | `|M| = 2` | `|M| ≥ 3` |
|---|---|---|
| parejas | 363 | 298 |
| MA con umbral 1 | 363 | 298 |
| F con umbral 1 | (no aplica) | 298 |
| pilas MA verificadas | 2.178 de 2.178 | 1.788 de 1.788 |
| pilas F verificadas | — | 1.788 de 1.788 |

- Pesos verificados por pareja: `(a_p, a_q) ∈ {(1,1), (2,3), (3,2), (5,2), (2,5), (7,7)}`.
- Con TMA, las 661 parejas quedan probadas para todo `(a_1, a_2) ∈ ℤ_{≥1}²`.
- Fusión literal (`fusion_literal.py`): en las 298, `g_M = 1` en 294 y `g_M = 2` en 4.
  F con `ρ ≤ 0` certifica 294. Las otras 4 necesitan una unidad guardada.

### 7.2 Catálogo completo (`cubre_todo.py`, `cubre_todo.log`)

252.567 parejas (`m = 4..10`). Solo tablero, D y control (C1)+(C2); umbral calculado con la pila explícita.

| MT | MA | F | parejas |
|---|---|---|---|
| falla | umbral 1 | no aplica (`|M| = 2`) | 363 |
| falla | umbral 1 | umbral 1 | 298 |
| sirve | umbral 1 | no aplica | 100.934 |
| sirve | umbral 1 | umbral 1 | 148.044 |
| sirve | umbral 1 | sin opción | 2.859 |
| sirve | sin opción | umbral 1 | 69 |

- MA certifica 252.498 parejas. F certifica 148.411 de las 151.270 con `|M| ≥ 3`.
- MA o F certifican las 252.567. MT o MA también.
- El catálogo `catalog3_10.pkl` tiene 1, 2, 4, 9, 23, 68, 383 y 5.249 espacios (`R` §7).

**Corolario C4.** Sea `N` un espacio lineal simple de rango 3 con `m ≤ 10` puntos. Sean `v_1 ≠ v_2` y `(a_1, a_2) ∈ ℤ_{≥1}²`.
Con peso 1 en los demás puntos, el vector `h` de `N(a)^*` es una O-sucesión pura.
*Estado:* probado por cómputo exhaustivo sobre el catálogo, con TMA y TF. Para `m ≤ 9` ya valía (Teorema 2 de `R`).

### 7.3 Muestra de parejas buenas (`cubre_catalogo.py muestra`, `cubre_catalogo_muestra.log`)

2.000 parejas al azar donde MT sirve (semilla fija en `fallas_mt.py`).

- MA con umbral 1: 1.999. F con umbral 1: 1.171 de 1.194 con `|M| ≥ 3`. MA o F: 2.000.
- Verificador: 11.994 pilas MA y 7.026 pilas F, todas correctas.

### 7.4 Restricciones de `PG(2,q)` (`cubre_pg.py`, `corre_pg.sh`, `corre_pg_soloD.sh`, logs `cubre_pg*.log`)

Subconjuntos al azar de `M` puntos de `PG(2,q)` (funciones de `TA`: `pg_puntos`, `rectas_de`). "completo" es el plano entero.
Por subconjunto: 18 parejas sobre rectas de 3 o más puntos y 6 parejas al azar.
Modo "D + PLE": D primero; si ninguna opción da umbral 1, búsqueda exacta (MT y MA con el perfil exacto; F con su tablero).
Modo "solo D": sin búsqueda exacta. Se usó en los casos densos grandes, donde la búsqueda exacta es lenta.
Las corridas con búsqueda exacta de `q = 7` (completo), `q = 11` (`M = 90`, completo) y `q = 13` (`M = 120`, completo) se detuvieron por tiempo.
Verificador completo con `(1,1), (2,3), (5,2), (7,7)` si `n ≤ 110`. Si no, solo anidamiento (Lema 4, `control_capas`).
Columnas MA y F: parejas con umbral 1. Columna MT: parejas con cadenas para MT (D o búsqueda exacta).
La tabla sale de `tabla_pg.py`.

| `q` | `M` | cadenas | parejas | MT | MA umbral 1 | F umbral 1 | MT, MA o F | pilas verificadas MA / F | solo anidamiento |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 12 | D + PLE | 360 | 308 | 359 | 339 | 360 | 1436 / 1356 | 0 |
| 5 | 18 | D + PLE | 360 | 347 | 347 | 359 | 360 | 1388 / 1436 | 0 |
| 5 | 24 | D + PLE | 360 | 360 | 265 | 360 | 360 | 1089 / 1440 | 0 |
| 5 | completo | D + PLE | 360 | 360 | 360 | 360 | 360 | 1440 / 1440 | 0 |
| 7 | 15 | D + PLE | 240 | 240 | 240 | 227 | 240 | 960 / 908 | 0 |
| 7 | 25 | D + PLE | 240 | 240 | 240 | 237 | 240 | 960 / 948 | 0 |
| 7 | 35 | D + PLE | 240 | 240 | 240 | 236 | 240 | 960 / 944 | 0 |
| 7 | 45 | D + PLE | 240 | 240 | 240 | 206 | 240 | 960 / 824 | 0 |
| 7 | 45 | solo D | 240 | 240 | 28 | 1 | 240 | 469 / 375 | 0 |
| 7 | completo | solo D | 240 | 240 | 0 | 0 | 240 | 0 / 0 | 0 |
| 11 | 20 | D + PLE | 96 | 96 | 96 | 94 | 96 | 384 / 376 | 0 |
| 11 | 40 | D + PLE | 96 | 96 | 96 | 96 | 96 | 384 / 384 | 0 |
| 11 | 60 | D + PLE | 96 | 96 | 96 | 95 | 96 | 384 / 380 | 0 |
| 11 | 90 | solo D | 96 | 96 | 3 | 0 | 96 | 161 / 91 | 0 |
| 11 | completo | solo D | 96 | 96 | 0 | 0 | 96 | 0 / 0 | 0 |
| 13 | 25 | D + PLE | 72 | 72 | 72 | 71 | 72 | 288 / 284 | 0 |
| 13 | 50 | D + PLE | 72 | 72 | 72 | 72 | 72 | 288 / 288 | 0 |
| 13 | 80 | D + PLE | 72 | 72 | 72 | 71 | 72 | 288 / 284 | 0 |
| 13 | 120 | solo D | 72 | 72 | 0 | 0 | 72 | 0 / 0 | 131 |
| 13 | completo | solo D | 72 | 72 | 0 | 0 | 72 | 0 / 0 | 0 |

Lecturas.

- Toda pareja probada tiene certificado para todo peso: MT, MA o F. Ninguna pila dio error en el verificador.
- `PG(2,5)` con 12 y 18 puntos: 10 parejas no tienen cadenas para MT ni para MA (§9). F las certifica.
- En el plano `PG(2,5)` completo D falla en MA y en F. La búsqueda exacta halla cadenas con umbral 1 en las dos.
- En restricciones densas, D da umbral 2 o más en MA y F. La causa son los empates en la etiqueta máxima.
  La búsqueda sin empates baja el umbral a 1. Ejemplo: `q = 7`, `M = 45`: MA pasa de 28 a 240 parejas.
- En los planos completos `PG(2,7)`, `PG(2,11)` y `PG(2,13)`, solo con D, MA y F no tienen cadenas. MT cubre todo, como prueba `MT` §3.

## 8. Ejemplo chico (`controles.log`, punto 5)

`m = 6`, rectas largas `(0,2,5)`, `(0,3,4)`, `(1,2,4)`, `(1,3,5)`. Pareja `v_1 = 0`, `v_2 = 2`. Pesos `(a_1, a_2) = (2, 3)`, `n = 9`.
`M = (0,2,5)`, `g_M = 1`. `L_0 = (0,3,4)`, `K = 3`. `A = {1}`, `k_A = 1`. Saltos: `v_1` ninguno, `v_2` `{1}`. `e_A = 1`.
Demandas: la recta `(1,3,5)` da `E_1 = 1`. Cadena `(1)`.

- MA: tablero `k = 1`, dos filas largas. Capas `(2,4,2)×1`, `(1,1,3)×3`, `(1,1,2)×1`.
  Piso 1: cadena 2, torre de `v_2` `3 + 1`, torre de `v_1` 2. Piso grueso: `(1, 1, a_1 + g_M)`.
- F: `ρ = −1`. Tablero `k = 2`, dos filas largas, agujero 1. Capas `(2,2,4)×1`, `(1,1,5)×1`, `(1,1,2)×3`.
  En la fusión `v_2` pierde su unidad. El bloque `2 + 3` pasa a `F = 5 = a_1 + a_2 + g_M − 1`.
- El verificador da `ok` en las dos pilas.

## 9. Lo abierto y lo que no funcionó

- A1. No hay prueba de que D (u otra regla) halle cadenas en `B_MA` o `B_F` para toda geometría.
- La búsqueda exacta muestra límites reales de MT y MA (`parejas_duras.py`, `parejas_duras.log`).
  Son 10 parejas de `PG(2,5)` con 12 y 18 puntos. MT no tiene cadenas con su perfil exacto.
  MA tampoco, en ninguna `L_0` y ninguna orientación, con o sin empates.
  F certifica las 10 con umbral 1: 9 con D y 1 solo con búsqueda exacta. El verificador da `ok` con cuatro pares de pesos.
- Plano completo `PG(2,q)`: la holgura de `B_MA` es 0. La de `B_F` es 6, 11, 3, −100 y −219 para `q = 3, 5, 7, 11, 13`.
  Para `q ≥ 11` F no alcanza por área. MT ya cubre esos planos (`MT` §3).
- A2. Los teoremas piden `a_2 ≥ u_MA` o `a_2 ≥ T_F`. En todo el cómputo cada pareja tuvo un certificado sin condición de peso: MT, o MA o F con umbral 1. No hay prueba general.
- La fusión literal sin unidades guardadas falla con `g_M ≥ 4` (L2). En el catálogo `m ≤ 10` no aparece: `g_M ≤ 2` en las 298.
- Truncar filas no evita empates (`TA` §3). Acá el arreglo es otro: cadenas anchas a la derecha de `v_2` (MA) o búsqueda sin empates.

Sugerencias.

- Probar la terminación de D en `B_F` con el criterio de `OD`. La holgura exacta está en §6.
- Elegir por pareja entre MT, MA y F. Falta una regla simple que prediga cuál sirve.
- Probar F con tres o más puntos pesados no colineales. El bloque de torres y las unidades guardadas parecen extenderse. No lo probé.

## 10. Archivos

| Archivo | Contenido |
|---|---|
| `construccion.py` | datos, tablero MA, D, transiciones de MT, Lema 4, pila MA, multicomplejo rápido, perfiles exactos |
| `construccion_f.py` | plan, tablero y pila F |
| `cadenas_ple.py` | búsqueda exacta de cadenas y control (M1)+(M2) |
| `fallas_mt.py`, `fallas_mt.log`, `fallas_mt.json` | las 661 fallas de MT y la muestra de 2.000 |
| `cubre_catalogo.py`, `cubre_catalogo_fallas.log`, `cubre_catalogo_muestra.log` | MA y F con verificador completo |
| `cubre_todo.py`, `cubre_todo.log`, `sin_ma.json` | catálogo completo: MT, MA y F |
| `fusion_literal.py`, `fusion_literal.log` | cuántas parejas necesitan unidades guardadas |
| `controles.py`, `controles.log` | identidades de área y holgura, fusión literal, ejemplo chico |
| `control_multicomplejo.py`, `control_multicomplejo.log` | `multicomplejo_rapido` contra `multicomplejo` |
| `parejas_duras.py`, `parejas_duras.log` | las 10 parejas sin MT ni MA; holguras en planos completos |
| `cubre_pg.py`, `corre_pg.sh`, `corre_pg_soloD.sh`, `tabla_pg.py` | restricciones de `PG(2,q)` |
| `cubre_pg5.log`, `cubre_pg7.log`, `cubre_pg11.log`, `cubre_pg13.log`, `cubre_pg_soloD.log` | salidas de `PG(2,q)` |

Reproducción (desde esta carpeta):

```
export PYTHONPATH="../punto-arriba:../../avances-2026-11-29/algoritmo-t"
python3 fallas_mt.py && python3 cubre_catalogo.py fallas && python3 cubre_catalogo.py muestra
python3 cubre_todo.py && python3 controles.py && python3 fusion_literal.py
python3 control_multicomplejo.py && python3 parejas_duras.py
./corre_pg.sh 5 "12 18 24 31" 15 && ./corre_pg_soloD.sh 13 "120 183" 3 && python3 tabla_pg.py
```
