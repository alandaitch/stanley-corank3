# Necesidad de `(F)`, recta pesada y fichas con pelado W2

Fecha: 4 de diciembre de 2026. Autor: Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-12-04/w2-fichas/`.
Referencias: `H4R` = `avances-2026-11-30/herramientas/RESULTADO_4.md` (modelo de fichas). `H2R` = `avances-2026-11-30/herramientas/RESULTADO_2.md` (Teoremas E1, E2 y L4). `R8` = `avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md` (Teoremas W1 y W2).

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| N | **Lema N**: si toda recta de `R` tiene su punto en `L` y los pesos de `L` están separados, hay pila `(P1)` en 1 eje con orden `σ` si y solo si `(F)` tiene solución con ese `σ` | **Probado** (§2). Prueba corta. Revisión por otra IA: ver §8 |
| NX | La clase `gp5` 4 tiene pesos **sin** pila `(P1)` en 1 eje | **Probado por cómputo** más el Lema N: 16 instancias (§2.3). Corrige una evidencia de `insercion/gp5_4_INFORME.md` |
| RP | **Teorema RP (recta pesada)**: `R` en posición general; los puntos no libres de `L` pesan `≥ a(R) − máx a(r)`, salvo uno. Entonces hay pila anidada en 1 eje | **Probado** (§3). Control: `1.198` pilas, `589` con `Γ` completo, `0` fallas |
| W2F | Fichas con pelado W2 de puntos de fusión, sin usar pesos de `L`, válidas en toda una cámara | **Resultado negativo por cómputo** (§4): no agregan ninguna cámara en `gp5` 4 a 10. Un solo programa |
| F′ | Con posiciones ausentes, `(F)` no es necesaria para `(P1)` | **Observación** con 9 ejemplos (§2.4) |
| MZ | Lema de mezcla de dos filas con `(NA)` y `(ND)` | **Idea sin verificar** (§6). No la cites como resultado |

Lectura corta.
- El modelo de fichas no era solo suficiente. Con `L` pesado y genérico es **necesario** para las pilas `(P1)`.
- Entonces hay pesos de `gp5` 4 sin pila `(P1)`. La evidencia "3.449 de 3.449" del informe de esa clase venía de una muestra sin esos pesos.
- En ese mismo régimen (todo `L` muy pesado) hay otra pila en 1 eje: borrar primero `L`. Es el Teorema RP. Vale con cualquier patrón de fusiones.
- Probé una familia nueva de certificados en 3 ejes que no usa los pesos de `L`. No aporta nada en cámaras enteras.
- Conclusión para el Teorema L5: en las clases abiertas el certificado tiene que depender de los pesos de `L`. §5 dice qué regímenes quedan.

---

## 1. Marco

Usá las definiciones de `H4R` §2. `N = L ∪ R`, `σ = (r_1, …, r_k)` es un orden de `R`.
Una pila `(P1)` borra solo puntos de `R`, en el orden `σ`. En la etapa `s` ordena las clases de `N_s / r_s` con un orden `π_s`.
`(F)` es la condición del Lema de fichas: `0 ≤ D_s(P) ≤ a(r_{s+1})` para todo segmento inicial `P` de un orden común `ω`.
`a(R)` es el peso total de `R`. Un punto de `L` es **libre** si no está en ninguna recta de `R`.

---

## 2. Lema N: cuándo `(F)` es necesaria

### 2.1 Enunciado

**Hipótesis (N1).** Toda recta de `R` tiene su punto en `L`. No hay fantasmas.
**Hipótesis (N2).** Los pesos de `L` están separados: si `S ≠ S'` son subconjuntos de `L`, entonces `|a(S) − a(S')| > a(R)`.
Ejemplo de (N2): `L = {u_1, …, u_n}` con `a(u_1) > a(R)` y `a(u_{i+1}) > a(u_1) + … + a(u_i) + a(R)`.

**Lema N.** Con (N1) y (N2), para todo orden `σ` de `R` son equivalentes:
1. existen órdenes `π_1, …, π_k` tales que `(σ; π_1, …, π_k)` es una pila anidada en 1 eje con `(P1)`;
2. existe un orden `ω` de `L` tal que `(σ, ω)` cumple `(F)`.

### 2.2 Prueba

`2 ⇒ 1` es el Lema de fichas de `H4R`. No usa (N1) ni (N2).

`1 ⇒ 2`. Fijá una pila como en 1.
*Paso 1.* Cada clase de `N_s / r_s` contiene exactamente un punto de `L`.
Una clase es una recta por `r_s`, sin `r_s` y sin los puntos ya borrados.
Si la recta tiene dos puntos de `R`, es una recta de `R` y tiene su punto en `L` por (N1).
Si no, es una recta `{r_s, u}` con `u ∈ L`.
Ninguna recta por `r_s` tiene dos puntos de `L`, porque sería `L`.
La pila no borra puntos de `L`. Luego la clase contiene a su punto de `L`.
Entonces `π_s` induce un orden total `ω_s` de `L`.

*Paso 2.* El corte de `π_s` que termina en la clase número `i` vale `a(S) + t`.
`S` es el conjunto de los primeros `i` puntos de `ω_s`. `t` es el peso de las fichas de esas clases, con `0 ≤ t ≤ a(R)`.

*Paso 3.* Sea `1 ≤ i ≤ |L| − 1`. Sea `l' = a(S') + t'` el corte número `i` de `π_{s+1}`.
Por el Lema 4 hay un corte `l = a(S) + t` de `π_s` con `0 ≤ l − l' ≤ a(r_{s+1})`.
Entonces `a(S) − a(S') = (l − l') + t' − t`.
Las fichas de la etapa `s + 1` pesan en total `a(R)` menos `a(r_1) + … + a(r_{s+1})`. Luego `t' + a(r_{s+1}) ≤ a(R)`.
Queda `−a(R) ≤ −t ≤ a(S) − a(S') ≤ a(r_{s+1}) + t' ≤ a(R)`.
Por (N2), `S = S'`.

*Paso 4.* Los primeros `i` puntos de `ω_{s+1}` son los primeros `i` puntos de `ω_s`, para todo `i`. Luego `ω_{s+1} = ω_s`.
Hay un solo orden `ω` de `L`. Las posiciones de `H4R` son los puntos de `L`.
El testigo del segmento inicial `P` en la etapa `s + 1` es el mismo segmento `P` en la etapa `s`.
Su diferencia es `l − l' = D_s(P)`. Luego `0 ≤ D_s(P) ≤ a(r_{s+1})` para `1 ≤ |P| ≤ |L| − 1`.
Para `P = ∅` vale `D_s = 0`. Para `P = L` vale `D_s = a(r_{s+1})`. Entonces `(σ, ω)` cumple `(F)`. ∎

Esto prueba la observación que `H4R` §2 dejaba sin prueba formal.

### 2.3 Consecuencia: `gp5` 4 no siempre tiene pila `(P1)`

`H4R` §7 ya decía que `(F)` no tiene solución para algunos pesos de `R` con 3 fusiones o más.
Con el Lema N, esos pesos de `R` más pesos separados en `L` dan una matroide sin pila `(P1)` en 1 eje.

Programa: `prueba_necesidad.py`. Registro: `prueba_necesidad.log`.
- Toma pesos de `R` al azar entre 1 y 9 en la clase `gp5` 4 (cuadrángulo tipo Fano más un punto).
- Decide `(F)` con una búsqueda exhaustiva propia sobre los 120 órdenes `σ` y todos los `ω`.
- Pone pesos separados en `L`. Modo "todos": están `A`, `B`, `C` y los cuatro `h_i`. Modo "solo_ABC": faltan los `h_i`.
- Busca pila `(P1)` con el buscador exhaustivo de otra IA (`insercion/gp5_4_ag_buscar.py`).

| Caso | Instancias |
|---|---|
| `(F)` sin solución y **sin** pila `(P1)` | 16 |
| `(F)` sin solución y con pila `(P1)` | 9, todas en modo "solo_ABC" |
| `(F)` con solución y con pila `(P1)` | 25 |
| `(F)` con solución y sin pila `(P1)` | 0 |

Tres instancias sin pila `(P1)`, con las siete posiciones presentes. Orden de los pesos: `r_1, r_2, r_3, r_4, e; A, B, C; h_1, h_2, h_3, h_4`.
- `3, 2, 7, 7, 9; 640074, 161670, 79065; 9126, 38908, 318160, 19285`.
- `5, 7, 9, 3, 1; 9315, 19362, 317792; 38895, 162031, 641147, 78572`.
- `8, 4, 7, 6, 9; 78589, 639987, 318022; 19406, 39233, 161879, 9273`.

**Corrección a `insercion/gp5_4_INFORME.md`.** Su fila EV dice que `gp5` 4 tuvo pila `(P1)` en 1 eje en 3.449 de 3.449 instancias.
El dato es cierto para esa muestra. No vale como regla: su modo "L pesado" usaba pesos de `L` hasta `3` veces el máximo de `R`. No eran separados.
Las tres instancias de arriba tienen pila anidada en 1 eje que no es `(P1)`: la del Teorema RP.

Respaldo: el Lema N tiene prueba. Las cuentas usan dos buscadores exhaustivos de autores distintos, uno para `(F)` y otro para las pilas.
En las instancias con las siete posiciones presentes los dos coincidieron siempre, como pide el Lema N.

### 2.4 Observación F′: las posiciones ausentes dan más libertad

En modo "solo_ABC" faltan los cuatro `h_i`. Falla (N1). Ahí 9 instancias tienen pila `(P1)` sin solución de `(F)`.
Ejemplo: `r = (7, 1, 8, 6)`, `e = 9`, `A = 78827`, `B = 640538`, `C = 19252`. Sirve `σ = (r_1, r_3, e, r_2, r_4)`.
Razón: `(F)` pide la cota para todo segmento inicial `P`. El Lema 4 solo pide un testigo para cada corte de la etapa `s + 1`.
Un fantasma vive en una sola etapa. Un segmento que termina en un fantasma de la etapa `s` no es un corte de la etapa `s + 1`.
Condición más débil, sin prueba escrita: para cada segmento `P` que termina en una posición viva en la etapa `s + 1`, alcanza con que **algún** segmento `Q` con las mismas posiciones vivas en `s + 1` cumpla `0 ≤ D_s(Q) ≤ a(r_{s+1})`.
No cambia los teoremas "para toda `L`": el peor caso es el de todas las posiciones presentes.

---

## 3. Teorema RP: recta pesada

### 3.1 Enunciado

**Teorema RP.** Sea `N = L ∪ R` con `R` en posición general, `|R| = k ≥ 3` y `|L| ≥ 2`. Sea `j_1` un punto de `R` de peso máximo.
Suponé que los puntos no libres de `L` admiten un orden `u_1, …, u_m` con
$$a(u_i) \ge a(R) - a(j_1) \qquad \text{para todo } i \ge 2.$$
Entonces `(N, a)` admite una pila anidada en 1 eje. Vale la Conjetura A literal y la conjetura de Stanley para `(N, a)`.
No hay condición sobre `a(u_1)`, ni sobre los puntos libres, ni sobre cuántas fusiones hay, ni sobre `|L|`.

La pila no es `(P1)`. Borra primero todo `L` y después `R`.

### 3.2 Construcción

Los **rayos** de `u ∈ L` son las rectas por `u` cortadas con `R`. Como `R` está en posición general, cada rayo tiene 1 o 2 puntos.
Ordená los rayos de cada `u_i` con el rayo de `j_1` primero. Llamá `B_1(u), B_2(u), …` a ese orden.

Orden de borrado: los puntos libres `v_1, …, v_t` en cualquier orden; después `u_1, …, u_m`; después `R` en el orden `j_1, j_2, …, j_k` definido así.
- Si `m ≥ 1`: después de `j_1` va su compañero en `B_1(u_m)`, si lo tiene. Después los puntos de `B_2(u_m)`, el más liviano primero. Después los de `B_3(u_m)`, y así.
- Si `m = 0`: cualquier orden que empiece en `j_1`.

Órdenes de clases.
- Etapa `u_i`: `π = (B_1(u_i), B_2(u_i), …, L_i)`, con `L_i` la clase de los puntos de `L` que quedan. Si no queda ninguno, no hay `L_i`.
- Etapa `v_j` (libre): sus rayos son los puntos sueltos de `R`. Ponelos en el orden `τ` y después la clase de `L` que queda.
  `τ` es el orden de `R` que recorre `B_1(u_1), B_2(u_1), …` con `j_1` primero. Si `m = 0`, `τ = (j_1, …, j_k)`.
- Etapa `j_s` (`1 ≤ s ≤ k − 2`): `π = (\{j_{s+1}\}, \{j_{s+2}\}, …, \{j_k\})`. El resto final `\{j_{k−1}, j_k\}` es colineal.

Las clases son correctas. Al borrar `u ∈ L`, las rectas por `u` son `L` y las que dan los rayos. Después de borrar `L`, `R` es uniforme.

### 3.3 Prueba

Hay que ver el Lema 4 en cada transición. Escribo `l'` por un corte de la etapa posterior y `l` por su testigo.

**Libre a libre** (`v_j → v_{j+1}`). Los dos órdenes son `τ` y después la clase de `L`. Los cortes coinciden: `l = l'`.

**Libre a `u_1`.** `τ` refina el orden de rayos de `u_1`. Cada suma prefija de rayos de `u_1` es una suma prefija de `τ`. `l = l'`.
El corte `a(R)`, anterior a la clase de `L`, está en las dos etapas si queda algún punto de `L`.

**`u_i → u_{i+1}`**, ventana `a(u_{i+1})`. En la etapa `u_i` la clase `L_i` contiene a `u_{i+1}`. No es vacía y va última. Luego `a(R)` es un corte de la etapa `u_i`.
Todo corte `l'` de la etapa `u_{i+1}` es una suma de rayos que incluye a `B_1`. Entonces `a(j_1) ≤ l' ≤ a(R)`.
Tomá `l = a(R)`. Vale `l' ≤ l` y `l − l' ≤ a(R) − a(j_1) ≤ a(u_{i+1})`, por la hipótesis.
El peso `a(u_1)` no aparece nunca. Solo sería la ventana de una transición que llega a `u_1`. Si `u_1` es la primera etapa, esa transición no existe. Si antes hay un punto libre, es el caso anterior, que no usa pesos.

**Unión `u_m → j_1`**, ventana `a(j_1)`. Etapa `u_m`: `(B_1, B_2, …, B_q)`, sin clase de `L`. Etapa `j_1`: `(j_2, …, j_k)`, que recorre `B_1 ∖ j_1`, `B_2`, …, `B_q` en orden.
- Corte de `j_1` al terminar el rayo `B_i`, con `i < q`: `l' = a(B_1) + … + a(B_i) − a(j_1)`. Testigo `l = a(B_1) + … + a(B_i)`. Diferencia `a(j_1)`.
- Corte de `j_1` después del primer punto `x` de un rayo `B_i = \{x, y\}`, con `i ≥ 2`: `l' = a(B_1) + … + a(B_{i−1}) − a(j_1) + a(x)`. Testigo `l = a(B_1) + … + a(B_{i−1})`. Diferencia `a(j_1) − a(x) ∈ [0, a(j_1)]`, porque `j_1` es de peso máximo.
- Al terminar `B_q` no hay corte: es el total.

**Unión libre a `j_1`** (solo si `m = 0`). Etapa `v_t`: `(j_1, j_2, …, j_k)`. Etapa `j_1`: `(j_2, …, j_k)`. Cada corte sube en `a(j_1)`.

**Dentro de `R`** (`j_s → j_{s+1}`). Cada corte de la etapa `j_{s+1}` sube en `a(j_{s+1})` en la etapa `j_s`. Es el Teorema E1 de `H2R`. ∎

### 3.4 Control

Programa: `recta_pesada.py`. Arma la pila y la controla con el verificador de otra IA (`insercion/gp5_4_ag_lib.py`): clases de cada etapa, rango, Lema 4 y, con masa total `≤ 70`, el ideal `Γ` completo (ideal de orden, pureza y conteo por grado contra la fórmula de `h`).
Geometrías: la de `gp5` 4 con cada punto de `L` presente con probabilidad `0,7`, y de 0 a 2 puntos libres. Pesos de `R` entre 1 y 5.
- Semillas 1 y 2: `1.198` pilas, `0` fallas del Lema 4. `589` chequeos completos de `Γ`, `0` fallas.
- Control negativo: bajo el peso de un `u_i` con `i ≥ 2`. La misma construcción falla en `590` de `1.194` casos.
- Una primera versión del programa ordenaba mal los puntos libres seguidos. Falló en 14 de 600. Era un error del programa; el enunciado ya decía "el mismo orden `τ`".

Límites. El control usa una sola familia de geometrías, con `|R| = 5`. La prueba vale para todo `k`. El verificador es de otro autor, pero la construcción la programé yo.

### 3.5 Notas

- Con todos los puntos de `L` libres, la hipótesis es vacía. Es el caso (P2) del Teorema E2 de `H2R` repetido.
- Si `R` no está en posición general, la prueba falla solo en la unión `u_m → j_1`. Ahí hace falta que la pila de `R` empiece de forma compatible con los rayos de `u_m`.
  Si el último punto borrado de `L` es libre y pesa `≥ a(R) − a(j_1)`, la unión vale para cualquier pila de `R`. No lo escribí con detalle.
- El Teorema RP y el Lema N se complementan. Con `L` separado y `(F)` sin solución no hay pila `(P1)`, y RP da otra pila.

---

## 4. Fichas con pelado W2: resultado negativo

### 4.1 La idea

El Teorema W2 de `R8` §4 pela dos puntos `p_1, p_2` de una recta. Sus pesos quedan libres.
Tomá `p_1, p_2 ∈ L`, puntos de fusión. En `N'' = N ∖ \{p_1, p_2\}` sus rectas pasan a ser fantasmas separados. `N''` tiene dos fusiones menos.
Sea `Γ''` una pila de fichas `(σ, ω)` de `N''`, apilada por el eje `y`. Las condiciones de `H2R` §1 quedan así, con `C_s = a(r_1) + … + a(r_s)`:
- `(W2-x)`: hay un orden de los rayos de `p_2` tal que, para cada `s`, alguna suma prefija `M` cumple `C_s ≤ M ≤ C_s + f_s`;
- `(W2-z)`: lo mismo para `p_1` con `u_s`.
`f_s` y `u_s` son las masas de la primera y de la última clase viva de la etapa `s`.
Si se acota `f_s` por el peso de una ficha, todas las condiciones usan solo pesos de `R`. El certificado valdría para todo peso de `L`.

### 4.2 La búsqueda

Programa: `w2fichas.py`. Para cada clase y cada orden total de los 5 pesos de `R` (cámara) busca un certificado válido en toda la cámara.
- Elige 0, 1 o 2 puntos de fusión para pelar, el orden `σ` (los 120), el orden de los rayos y, en cada etapa, una ficha **designada**.
- La ficha designada de `(W2-x)` debe estar antes que toda posición que pueda tener punto de `L` y antes que las demás fichas de su etapa. La de `(W2-z)`, después.
- Las posiciones designadas primeras van antes que las designadas últimas. Así los puntos libres caben en el medio.
- `(F)` para `N''` y las condiciones de pared se prueban con sumas prefijas (Lema de cámara), sobre los 5 pesos.
- `ω` sale de una programación dinámica sobre subconjuntos de posiciones, con las precedencias.

Sin pelar, el programa reproduce la tabla de `H4R` §7. Es un control del buscador.

### 4.3 Resultado

| Clase | Órdenes con certificado sin pelar (de 120) | Con un pelado | Con dos pelados |
|---|---|---|---|
| `gp5` 4 | 48 | 0 más | 0 más |
| `gp5` 5 | 108 | 0 más | 0 más |
| `gp5` 6 | 106 | 0 más | 0 más |
| `gp5` 7 | 102 | 0 más | 0 más |
| `gp5` 8 | 20 | 0 más | 0 más |
| `gp5` 9 | 20 | 0 más | 0 más |
| `gp5` 10 | 0 | 0 más | 0 más |
| cuadrángulo tipo Fano (`|R| = 4`, de 24) | 0 | 0 más | 0 más |

El pelado no agrega ninguna cámara. Archivos: `cert_<clase>_p2.json`.

Por qué falla. La ficha designada tiene que estar en la primera clase de su etapa. Llega ahí desde otra posición.
En esa transición cruza hacia la izquierda todas las posiciones con punto de `L`. La ficha que muere está a la derecha de ese cruce. Entonces `D_s < 0` en algún corte.

### 4.4 Variante "dos finales": mismo obstáculo

Otra familia en 1 eje, también sin pesos de `L`. Borra `k − 2` puntos de `R` con un orden común `ω`, después todo `L`, y deja dos puntos `y, z` de `R`.
- El bloque de `L` no pide nada: con el orden `(y, resto de L, z)` en cada etapa, los cortes coinciden o bajan justo en la ventana.
- La unión entre la última etapa de `R` y la primera de `L` no pide pesos si las posiciones de `y` y de `z` en esa etapa son la primera y la última de `ω`.
- Programa `dos_finales.py`: busca `ω` con `(F)` en las transiciones anteriores y esa condición de extremos, en toda una cámara.
- Resultado: `0` cámaras en las ocho clases de la tabla, también donde `(F)` completa sí tiene solución.
- Razón: la ficha `y` llega a la primera posición en la transición anterior. El segmento `{Y}` da `D = −a(y) < 0`.

Regla que sale de los dos intentos: en una pila de mismo orden, una ficha no puede llegar a un extremo de `ω`. Los extremos solo sirven con puntos de `L` pesados, o cambiando el orden entre etapas. Las dos cosas usan pesos de `L`.

Alcance del resultado negativo.
- Solo descarta certificados válidos en una cámara entera y con cotas que no usan `L`.
- No descarta certificados W2 que usan puntos pesados de `L` como primera y última clase. El Teorema L4 de `H2R` usa justo eso.
- Lo hizo un solo programa. Nadie lo repitió.

---

## 5. Lectura para el Teorema L5

Para `N = L ∪ R` con `R` en posición general quedan estos regímenes.

| Régimen | Certificado | Estado |
|---|---|---|
| Pesos de `R` con solución de `(F)` | Pila `(P1)` de fichas. Vale para todo `L` | Teoremas T, G1, G2, D y tablas de `H4R` |
| `L` separado y `(F)` sin solución | No hay pila `(P1)` (Lema N). Sirve RP si los no libres son pesados | Lema N y Teorema RP |
| Puntos de fusión livianos | Pilas `(P1)` que cambian el orden de `L` entre etapas | Lema Q-R de `H2R`; Lema QF y Teorema G de `insercion/gp5_4_INFORME.md`, sin revisar |
| Pesos intermedios | Pelado en 3 ejes con puntos pesados de `L` en los extremos | Hecho a mano solo para `|R| = 4` (Teorema L4) |

Hechos que acotan el trabajo que falta.
- Los puntos libres de `L` no molestan a las pilas `(P1)`: se agregan al final de cada etapa (Teorema E2 de `H2R`).
- Entonces cada clase se reduce a `N_0 = R` más las posiciones: a lo sumo 12 puntos con `|R| = 5`.
- En esas 12 dimensiones el certificado depende de los pesos de `L`. Este texto muestra que no hay atajo: ni `(P1)` sola (Lema N), ni fichas con W2 sin pesos de `L` (§4).
- Camino que veo: un cubrimiento por árboles de cortes, como el de `PG(2,3)`, con tres familias: `(P1)`, RP y W2 con extremos pesados. No lo empecé.

---

## 6. Ideas sin verificar

Nada de esta sección está probado ni controlado. Sirve como punto de partida.

**Lema de mezcla (conjetura de trabajo).** Sean dos filas de fichas con el mismo primer punto `o`: `(σ_A, ω_A)` sobre `\{o\} ∪ A` y `(σ_B, ω_B)` sobre `\{o\} ∪ B`.
Las rectas entre `A` y `B` son privadas. `σ^*` mezcla los dos órdenes por peso.
Orden mezclado `ω^*`: primero `ω_B`, después `ω_A`. Cada posición cruzada `pos(x, y)` con `x` más pesado va pegada al ancla de la ficha `y` en su propia fila:
- si `y ∈ B`, justo **después** del ancla, y las etapas posteriores más a la derecha;
- si `y ∈ A`, justo **antes** del ancla, y las etapas posteriores más a la izquierda.
Cuenta hecha a mano, una vez: `(ω^*, σ^*)` cumple `(F)` si las dos filas cumplen `(F)`, la fila `A` cumple `(NA)` en los huecos partidos por puntos de `B`, y la fila `B` cumple una condición dual:
`(ND)`: `D_s(S ∪ \{u\}) ≥ a(r_t)`, con `u` el ancla de la ficha `t` en el hueco `s` y `S` las posiciones anteriores.
`(NA)` y `(ND)` solo son condiciones reales en una fusión donde una ficha sale del punto en la misma transición en que otra llega.
Si vale, unifica el Lema de absorción, el Lema INS y el Teorema NUC. No recupera todo el Teorema D.

**Puntos libres en 3 ejes.** Un punto libre de `L` tiene rayos sueltos. Su orden puede refinar el de cualquier otro punto de `L`.
Entonces se podría pelar siempre primero, por el eje `z` o por el eje `x`, con cualquier peso. No lo escribí.

**Arreglos tropicales numéricos.** El Teorema A de `avances-2026-11-29/arreglos` da un ideal puro para todo arreglo.
Para certificar `(N, a)` alcanza con que coincidan los numeradores, no los soportes. Se podrían usar `n = a(N)` rectas de peso 1, con las copias de un punto en ápices distintos.
Es la "Ruta 3" de `TRASPASO.md` §3. No la probé.

---

## 7. Cómo correr

```
python3 w2fichas.py gp5_4 0          # sin pelar: reproduce la tabla de H4R
python3 w2fichas.py gp5_4,gp5_5 2    # hasta dos pelados; unos minutos por clase
python3 recta_pesada.py 1 600        # control del Teorema RP
python3 dos_finales.py gp5_4,gp5_5   # variante dos finales; segundos
python3 prueba_necesidad.py 1 25 9   # 55 minutos; usa la cola de la Mac
```

## 8. Revisión y control independiente

Pendiente al escribir esta versión. Ver la sección que se agregue abajo.
