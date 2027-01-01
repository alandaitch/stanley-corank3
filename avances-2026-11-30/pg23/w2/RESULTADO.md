# Pelado en 3 ejes (11D puro) para `PG(2,3)` completo (`P13`)

Fecha: 1 de diciembre de 2026. Autor: Antigravity (Google DeepMind), a pedido de Alan Daitch. Ningún humano revisó este texto.
Carpeta: `avances-2026-11-30/pg23/w2/`.

Abreviaturas:
- `R`: `RESULTADO.md` de la raíz (Teorema 1, pilas en 1 eje).
- `R8`: `avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md` (Teoremas W1 y W2 de pelado en 3 ejes).
- `EC`: `avances-2026-11-30/pg23/ec/RESULTADO.md` (Lema EC, Teorema P12 y cota de 219 horas para `P13` en 1 eje).
- `P13 = PG(2,3)`: 13 puntos, 13 rectas de 4 puntos, `|Aut(P13)| = |PGL(3,3)| = 5.616`.
- `L_{12} = {0, 10, 11, 12}`, `K_0 = {0, 10}`, `P11 = P13 \ {11, 12} = {0..10}`.
- `B_OTHER`: las 3 rectas de `P13` por `12` distintas de `L_{12}`, sin el punto `12` (`{2,4,8}`, `{1,6,9}`, `{3,5,7}`).
- `A_OTHER`: las 3 rectas de `P13` por `11` distintas de `L_{12}`, sin el punto `11` (`{3,4,9}`, `{1,5,8}`, `{2,6,7}`).
- `$W`: directorio temporal con certificados grandes. `$R`: raíz del repositorio.

**Aclaración de alcance.** Este método construye ideales de orden puros en `N^3` mediante pilas en **3 ejes** (Teorema 1' de `R8`). Prueba directamente la **conjetura de Stanley** para `PG(2,3)` con pesos arbitrarios. No produce pilas en 1 eje ni resuelve la Conjetura A literal para `P13`.

## 0. Estados

| # | Enunciado | Estado |
|---|---|---|
| RED11 | Reducción exacta de `P13` a 10.080 órbitas de `P11` con `a(11), a(12) ≥ 1` libres (§1). | **Probado sin computadora.** Verificado además por `verificar_w2.py` y `control_coordinador_w2.py` (`|PGL(3,3)| = 5.616`, 2-transitivo, `|G_{0,10}| = 36`, `9!/36 = 10.080`) |
| W2YXZ | Teoremas W2-Y, W2-X y W2-Z (§2): pilas en 3 ejes con 2 puntos pelados `{11, 12}` donde `a(11), a(12)` se cancelan idénticamente. | **Probado sin computadora.** Verificado por ideales de orden 3D explícitos (`control_ideales_w2.py`) |
| W3XZ | Teoremas W3-X y W3-Z (§3.1): pelado de `12` en `z`, `11` en `x` y `u ∈ P11` en `y`, más pila de `P11 \ {u}` en `x` (o `z`); `a(11), a(12)` se cancelan idénticamente. | **Probado sin computadora.** Verificado por 30 ideales de orden 3D explícitos y hojas reales del árbol |
| W23E | **Teorema W2-3E (modo `"g3"`, §3.2)**: pelado general en los 3 ejes (`x, y, z` elegibles en cada etapa) sobre `P11` dentro de `(E_{12}, E_{11})`; `a(11), a(12)` se cancelan idénticamente y generaliza `W2-Y`, `W3-X` y `W3-Z`. | **Probado sin computadora.** Resuelve `30/30` contraejemplos `sin pila W2/W3` de la corrida nocturna (`1,13 s` en Python, media `148,6` nodos). Verificado por 20 ideales 3D explícitos y en el árbol real de `0 10 1 2 3 4 5 6 7 8 9` (`5.713` hojas, `1.442 g3`, `388.836` desigualdades, `errores 0` en ambos verificadores y `21/21` negativos) |
| EV51 | Muestra sistemática de 51 órbitas (`1` de cada `200`, más 10 de `sample10.txt`): 51/51 certificadas, 0 fallas, 47.055 hojas, 3.233.532 desigualdades, `0` errores en dos verificadores independientes, 408 ideales 3D explícitos y 23/23 pruebas negativas. | **Completado y verificado** (§5) |
| P13S | **Teorema P13-Stanley**: la conjetura de Stanley vale para `PG(2,3)` con cualquier vector de pesos `a ∈ Z_{≥1}^{13}`. **Corolario `PG(2,3)`**: vale en corrango 3 si la simplificación de `M*` es una restricción de `PG(2,3)`, con clases paralelas de tamaño arbitrario. | **Probado por cómputo** (§7, cierre del 3 de diciembre de 2026). `10.080` árboles, `27.155.177` hojas, `1.840.154.448` desigualdades. `errores 0` en `verificar_w2.py` y en su segunda versión `control_coordinador_w2.py`, que no es independiente (§7.4). `completo True` en los dos `--lista`. Control independiente por muestreo: `464` de `464` (§7.4) |

## 1. Reducción a 10.080 órbitas en 11D

**Proposición (Reducción a `P11`).** Sea `a ∈ Z_{≥1}^{13}` un vector de pesos cualquiera en `PG(2,3)`.
Existe `g ∈ Aut(PG(2,3))` tal que el vector trasladado `b = a ∘ g^{-1}` cumple:
1. `b(0) ≥ b(10) ≥ b(x)` para todo `x ∈ {1, ..., 9, 11, 12}`.
2. La permutación de `{1, ..., 9}` que ordena a `b` en orden no creciente es uno de los `9!/36 = 10.080` representantes canónicos bajo `G_{0,10}`.

*Prueba.* El grupo `PGL(3,3)` tiene orden `5.616` y actúa de modo 2-transitivo sobre los 13 puntos.
Llevá los dos puntos más pesados a `(0, 10)` mediante un automorfismo.
El estabilizador `G_{0,10}` tiene orden `5.616 / (13 × 12) = 36`.
Cada elemento no trivial de `G_{0,10}` es una proyectividad que fija `0` y `10`; si fijara todos los puntos de `AG(2,3) = {1..9}`, fijaría toda recta y sería la identidad.
Por lo tanto `G_{0,10}` actúa libremente sobre las `9! = 362.880` permutaciones de `{1..9}`, dando `362.880 / 36 = 10.080` órbitas disjuntas.
Cada órbita queda representada por su mínimo lexicográfico `0 10 s_2 ... s_{10}` (`$W/w2/orbitas_10080.txt`). ∎

Los pesos `a(11) ≥ 1` y `a(12) ≥ 1` no aparecen en el orden de 11 puntos.
Si cada orden canónico de `P11` admite un ideal de orden puro `Γ ⊂ N^3` válido para **todos** `a(11), a(12) ≥ 1`, entonces la conjetura de Stanley vale para todo peso de `PG(2,3)`.
Eso reduce el número de órbitas de `1.108.800` a `10.080` (factor `110×`) y baja la dimensión de la doble descripción de `13` a `11`.

## 2. Teoremas W2-Y, W2-X y W2-Z (dos puntos pelados, `a(11), a(12)` libres)

Fijá `a ∈ Z_{≥1}^{13}` y sea `n'' = Σ_{x=0}^{10} a(x)`.
Sea `(B_1, B_2, B_3)` una permutación de `B_OTHER` y `(A_1, A_2, A_3)` una permutación de `A_OTHER`.

### 2.1 Teorema W2-Y (modo `"y"`)

Pelá `12` por `z` con escalera `E_{12} ⊂ N^2_{(x,y)}` en orden `(B_1, B_2, B_3, {11} ∪ K_0)` (`y` en `L`, `x` en `U`):
$$E_{12} = \bigcup_{r=1}^{3} [0,\, a_{11} + a(B_{r+1} \cup \dots \cup B_3 \cup K_0)) \times [0,\, a(B_1 \cup \dots \cup B_r)).$$
Pelá `11` por `x` (desplazado `+a_{12} e_3`) con escalera `E_{11} ⊂ N^2_{(y,z)}` en orden `(A_1, A_2, A_3, K_0)` (`y` en `L`, `z` en `U`):
$$E_{11} = \bigcup_{r=1}^{3} [0,\, a(A_1 \cup \dots \cup A_r)) \times [0,\, a(A_{r+1} \cup \dots \cup A_3 \cup K_0)).$$
Colocá una pila anidada `Γ''` de `P11` a lo largo de `y`, desplazada `+a_{11} e_1 + a_{12} e_3`, con etapa `s` de centro `j_s`, primer racimo `F_s` (en `x`) y último racimo `G_s` (en `z`).

- `Wall_{z=0}([0, a_{11}) × E_{11}) = [0, a_{11}) × [0, n'' - a(K_0))` está contenida idénticamente en el rectángulo `r = 3` de `E_{12}`, sin ninguna desigualdad adicional.
- `Wall_{x'=0}(Γ'') ⊆ E_{11}` equivale a que, en cada etapa `s`, `(C_{s+1}, Q_{s+1} \ F_s)` quepa en `E_{11}` (cortes de `A_ord`).
- `Wall_{z=0}(Γ'' + a_{11} e_1) ⊆ E_{12}` equivale a que, en cada etapa `s`, `(C_{s+1}, Q_{s+1} \ G_s)` quepa en `E_{12}` (cortes de `B_ord`).
- Ninguna desigualdad contiene `a_{11}` ni `a_{12}`. Por el Teorema W1 (`R8` §1), la unión es un ideal de orden puro con vector `h` igual al de `(PG(2,3), a)*`. ∎

### 2.2 Teoremas W2-X (modo `"x"`) y W2-Z (modo `"z"`)

La obstrucción de `W2-Y` aparece cuando `K_0` y seis puntos de `AG(2,3)` son pesados.
En `W2-X`, invertimos la posición de `K_0` en ambas escaleras y apilamos `Γ''` a lo largo de `x`:

- `E_{12} ⊂ N^2_{(x,y)}` pone `{11} ∪ K_0` **primero**: `(L_r, U_r)` con `L_1 = {11} ∪ K_0`, `L_2 = L_1 ∪ B_1`, `L_3 = L_2 ∪ B_2` (`x` en `L`, `y` en `U`).
- `E_{11} ⊂ N^2_{(y,z)}` pone `K_0` **primero**: `(S_r, T_r)` con `S_1 = K_0`, `S_2 = S_1 ∪ A_1`, `S_3 = S_2 ∪ A_2` (`z` en `L`, `y` en `U`).
- De nuevo `Wall_{z=0}([0, a_{11}) × E_{11}) = [0, a_{11}) × [0, n'' - a(K_0))` cae idénticamente dentro del rectángulo `r = 1` de `E_{12}` para todo `a_{11}, a_{12} ≥ 1`.
- Apilá `Γ''` de `P11` a lo largo de `x' = x - a_{11}`, con base `E_1''` en `(y, z)` (`z` en `L`, `y` en `U`):
  - `Wall_{x'=0}(Γ'') = E_1'' ⊆ E_{11}` exige cubrir los cortes `(L_k, U_k)` de la etapa 0 con `(K_0, K_0 ∪ A_1, K_0 ∪ A_1 ∪ A_2)`.
  - `Wall_{z=0}(Γ'' + a_{11} e_1) ⊆ E_{12}` exige cubrir `(C_{s+1}, Q_{s+1} \ F_s)` en cada etapa `s` con `(K_0, K_0 ∪ B_1, K_0 ∪ B_1 ∪ B_2)`.
- **Teorema W2-Z** es el simétrico exacto intercambiando los roles de `11` y `12` (`B_ord ↔ A_ord`).
- Ninguna desigualdad contiene `a_{11}` ni `a_{12}`. ∎

## 3. Teoremas W3-X, W3-Z y W2-3E (pelado en 3 ejes, `a(11), a(12)` libres)

### 3.1 Teoremas W3-X y W3-Z (tres puntos pelados)

Cuando los tres puntos más livianos forman una recta por `0` (o por `10`), existe una región estrecha en 11D (por ejemplo `a = [1308, 1019, 904, 898, 894, 866, 853, 242, 235, 210, 1041]`) que no admite ninguna pila `W2-Y`, `W2-X` ni `W2-Z`.
Para cerrarla sin salir de 11D, pelamos un tercer punto `u ∈ P11` por el eje `y`:

- `E_{12}` (por `z`, en `(x,y)`) y `E_{11}` (por `x`, en `(y,z)`) usan los mismos cortes que en `W2-Y` (`K_0` último).
- Sea `N''' = P11 \ {u}` y sea `(C_1, C_2, C_3, C_4)` una permutación de las 4 clases de rectas por `u` en `P11`.
- Definí la escalera 2D `E_u ⊂ N^2_{(x',z)}` con `x'` en `L` y `z` en `U`, y colocá el bloque `E_u × [0, a_u)` desplazado `+a_{11} e_1 + a_{12} e_3`.
  - Su pared `z = 0` entra en `E_{12}` si `({u}, N''' \ C_4)` cabe en `B_ord`.
  - Su pared `x' = 0` entra en `E_{11}` si `({u}, N''' \ C_1)` cabe en `A_ord`.
- Colocá una pila anidada `Γ'''` de `N'''` a lo largo de `x'`, desplazada `+a_{11} e_1 + a_u e_2 + a_{12} e_3` (con `y'` en `L` y `z` en `U`):
  - `Wall_{x'=0}` (etapa 0 desplazada `+a_u` en `y`): cada corte `(L_k, U_k)` de la etapa 0 exige que `({u} ∪ L_k, U_k)` quepa en `A_ord`.
  - `Wall_{y'=0}`: cada etapa `s` exige que `(C_{s+1}, Q_{s+1} \ F_s)` quepa en `E_u`.
  - `Wall_{z=0}`: cada etapa `s` exige que `({u} ∪ (Q_{s+1} \ G_s), C_{s+1})` quepa en `B_ord`.
- **Teorema W3-Z** (modo `"wz"`) es el simétrico exacto intercambiando `11 ↔ 12`.
- Ninguna desigualdad contiene `a_{11}` ni `a_{12}`. Cada hoja usa certificados exactos de Farkas (Lema C / Lema EC). ∎

### 3.2 Teorema W2-3E (modo `"g3"`: pelado general en los 3 ejes)

La corrida nocturna mostró que, cuando los tres puntos más livianos son `{7, 8, 9}` (recta por `0`), existe un núcleo 8-pesados + 3-livianos (con `a(7,8,9) ≈ 0,37 a(pesados)`, 30 casos `sin pila W2/W3`) donde incluso `W3-X` y `W3-Z` fallan.
La solución general es permitir que **cada etapa `s`** sobre `P11` elija libremente un eje `ax_s ∈ {x, y, z}`, manteniendo las tres paredes activas `(w_x, w_y, w_z)` en coordenadas desplazadas `(x', y, z') = (x − a_{11}, y, z − a_{12})`.

**Teorema W2-3E.** Fijá permutaciones `(B_1, B_2, B_3)` de `B_OTHER` y `(A_1, A_2, A_3)` de `A_OTHER`, con `E_{12}` (en `z`, `K_0` último) y `E_{11}` (en `x`, `K_0` último) como en `W2-Y`.
Inicializá `Q_0 = P11`, `C_x = C_y = C_z = ∅`, y las tres paredes en sus planos cíclicos (`w_x` en `(y, z')`, `w_y` en `(z', x')`, `w_z` en `(x', y)`):
- `w_x = {(A_1 ∪ … ∪ A_r, P11 \ (A_1 ∪ … ∪ A_r)) : r = 1, 2, 3}` (copia de `E_{11}`);
- `w_y = ∅` (sin restricción hasta la primera etapa en `y`);
- `w_z = {(P11 \ (B_1 ∪ … ∪ B_r), B_1 ∪ … ∪ B_r) : r = 1, 2, 3}` (rebanada `x' ≥ 0` de `E_{12}`, donde `a_{11}` se cancela).

En cada etapa `s = 0, …, k − 1`, elegí un eje `ax ∈ {x, y, z}` (con sucesores cíclicos `a_1, a_2`), un centro `j ∈ Q_s` y un orden `(D_1, …, D_d)` de las clases de `Q_s / j` (`Q_{s+1} = Q_s \ {j}`, cortes locales `(L_r, U_r)` para `1 ≤ r ≤ d − 1`). Colocá la losa `S_s = (E_s × [0, a(j))) + (a(C_x), a(C_y), a(C_z))` a lo largo de `ax` y actualizá `C_{ax} ← C_{ax} ∪ {j}` y `w_{ax} ← {(C_{a_1} ∪ L_r, C_{a_2} ∪ U_r) : 1 ≤ r ≤ d − 1}`. Supongamos que `Q_k` es colineal y que en cada etapa `s`:
1. si `w_{a_1} ≠ ∅`, el rectángulo `(C_{a_2} ∪ (Q_{s+1} \ D_1), C_{ax})` cabe en `w_{a_1}`;
2. si `w_{a_2} ≠ ∅`, el rectángulo `(C_{ax}, C_{a_1} ∪ (Q_{s+1} \ D_d))` cabe en `w_{a_2}`;
3. si `w_{ax} ≠ ∅`, cada corte `(C_{a_1} ∪ L_r, C_{a_2} ∪ U_r)` cabe en `w_{ax}`.

Entonces `(E_{12} × [0, a_{12})) ∪ (([0, a_{11}) × E_{11}) + a_{12} e_3) ∪ (⋃_{s=0}^{k-1} S_s + a_{11} e_1 + a_{12} e_3)` es un ideal de orden puro de grado `n − 3` con función de Hilbert `H_{PG(2,3)(a)}` para **todos** `a_{11}, a_{12} ≥ 1`.

*Prueba.*
1. *Unión disjunta y serie de Hilbert.* Cada losa `S_s` ocupa el rango `ax ∈ [a(C_{ax}^{ant}), a(C_{ax}^{ant}) + a(j_s))`, mientras toda losa posterior `S_t` (`t > s`) tiene `ax ≥ a(C_{ax}^{ant}) + a(j_s)` y cada coordenada nunca decrece. Luego las losas son disjuntas dos a dos. Por borrado-contracción repetida (`Teorema W1`), `H_{Q_s} = H_{Q_s/j_s}[a(j_s)]_y + y^{a(j_s)} H_{Q_{s+1}}`, con `H_{Q_k} = 0` por ser `Q_k` colineal.
2. *Pureza.* Toda esquina maximal de `E_s` tiene grado `a(Q_{s+1}) − 2`. Desplazada por `(a(C_x), a(C_y), a(C_z))` y con espesor `a(j_s) − 1`, todo maximal de `S_s` tiene grado `a(P11 \ Q_s) + (a(j_s) − 1) + (a(Q_{s+1}) − 2) = a(P11) − 3`. Sumando `a_{11} + a_{12}` da grado `n − 3` en todas las losas.
3. *Ideal de orden.* Cada losa `S_s` es cerrada hacia abajo dentro de su octante desplazado. Al bajar una unidad en la cara `ax = a(C_{ax}^{ant})` (condición 3), `a_1 = a(C_{a_1})` (condición 1) o `a_2 = a(C_{a_2})` (condición 2), el punto cae dentro de la cara superior de la losa más reciente en ese eje (o en `E_{11}` / `E_{12}` si aún no hubo losas en `x` / `z`, o en `y = 0` si `w_y = ∅`).
4. *Cancelación de `a_{11}, a_{12}`.* Toda desigualdad compara máscaras de `P11` (11 bits) con a lo sumo `d − 1 ≤ 3` cortes por pared, por lo que `a_{11}` y `a_{12}` no intervienen y aplica el mismo Lema EC. ∎

## 4. Implementación y verificadores independientes

- `generar_orbitas_w2.py`: genera los `10.080` representantes canónicos (`$W/w2/orbitas_10080.txt`) y verifica `|PGL(3,3)| = 5.616` y `|G_{0,10}| = 36`.
- `arbol_w2xyz.cpp`: constructor de árboles 11D con doble descripción en `unsigned __int128` (profundidad hasta `115`), `i128` en el punto interior `p`, Lema EC y las seis familias de hojas (`"y"`, `"x"`, `"z"`, `"wx"`, `"wz"`, `"g3"`). La búsqueda `"g3"` usa balanceo por menor eje acumulado y máxima área de pared. Parámetros configurables por entorno: `LIMHOJA`, `LIMPUNTO`, `HOJAS`, `CORTE`, `EC`, `G3`, `SOLOG3`, `REINTENTOS`.
- `verificar_w2.py`: verificador exacto independiente en fracciones exactas (`--arboles` y `--lista`). Comprueba geometría de `PG(2,3)`, validez de la pila, todas las paredes de los 6 modos (incluido `"g3"`), multiplicadores de Farkas, selecciones del Lema EC y cobertura canónica de los 10.080 representantes.
- `control_coordinador_w2.py`: segundo verificador exacto escrito desde cero, sin compartir código con `verificar_w2.py` ni `arbol_w2xyz.cpp`. Construye `PGL(3,3)` explícitamente desde matrices invertibles `3×3` sobre `F_3` y verifica los 6 modos.
- `control_ideales_w2.py`: baja por el árbol con pesos enteros concretos (incluidos `a(11), a(12)` arbitrarios), construye explícitamente el conjunto 3D `Γ ⊂ N^3` (en los 6 modos, incluido `"g3"`) y comprueba ideal de orden, pureza de grado `n − 3` e igualdad exacta con `h(PG(2,3)(a)*)`.
- `negativos_w2.py`: corrupciones puntuales (incluidas 5 corrupciones específicas de `"g3"`: eje inválido, `f1`, `f2`, `fc` y etapa faltante) y exige rechazo de ambos verificadores independientes.
- `correr_p13_w2.sh`: corrida original de 8 partes (generó 1.835 árboles).
- `correr_p13_g3.sh`: corrida reanudada en etapas preservando los 1.836 árboles ya certificados (`$W/w2/ronda1_vieja/` + `$W/w2/test_010_g3.jsonl`), corriendo primero las 7.642 órbitas rápidas (`HOJAS=25000 REINTENTOS=0`) y luego las 602 órbitas con 3 más livianos en recta por `0` o `10` (`HOJAS=60000`, `"g3"` activo), más verificación doble completa, `--lista`, ideales 3D, negativos y SHA-256.

## 5. Resultados de pruebas y muestra sistemática

### 5.1 Pruebas de cobertura puntual (2.036 vectores extremos y aleatorios)

En 2.036 vectores 11D —los 512 rayos extremos `0/1` con `a(0)=a(10)=1`, los 512 rayos `2/1/0`, los 512 rayos `100/99/98/1` y 500 vectores aleatorios/adversariales— los cinco modos lograron **2.036/2.036 (0 fallas)**: `1.559` en `W2-Y`, `461` en `W2-X`, `15` en `W2-Z` y `1` en `W3-X`.

### 5.2 Ajuste de parámetros y muestra de 10 órbitas (`sample10.txt`)

- Subir `LIMHOJA` de `3.000` a `25.000` redujo hasta `11×` el tiempo en órbitas difíciles (`0 10 1 5 8 6 7 2 3 4 9`: de `98,3 s` a `8,7 s`; `0 10 1 4 7 2 8 3 5 6 9`: de `9,2 s` a `1,3 s`).
- La órbita `0 10 1 5 2 3 4 6 7 8 9` (que fallaba `W2-YXZ` en `p_3`) cerró en `112,2 s` con `20.953` hojas (`7.636 y`, `7.563 x`, `836 z`, `3.927 wx`, `991 wz`, profundidad `61`).
- Los 4 verificadores aprobaron los 10 árboles de `sample10.txt` (`28.475` hojas, `1.902.046` desigualdades, `0` errores en `verificar_w2.py` y `control_coordinador_w2.py`, `23/23` negativos rechazados, más 9 ideales 3D explícitos verificados directamente sobre hojas `wx` del árbol).

### 5.3 Muestra sistemática de 51 órbitas (`1` de cada `200`, 8 procesos en paralelo)

Entrada: `$W/w2/sample50.txt` (líneas `NR % 200 == 50` de `orbitas_10080.txt`). Corrida en 8 núcleos por `cola.py`:

- **Certificadas:** `51 / 51` (`0` fallas). Dos órbitas usaron hojas `W3` (`852 wx`, `35 wz`).
- **Tiempo real total (wall):** `68 s`. Suma de CPU: `110,4 s`.
- **Tiempos por órbita:** media `2,16 s`, mediana `1,32 s`, p90 `3,48 s`, máximo `15,88 s`.
- **Hojas:** total `47.055`, media `922,6`, mediana `681`, máximo `6.059`, profundidad máxima `50`.
- **Proyección para las 10.080 órbitas en 8 núcleos:** `0,76 h` sin estrangulamiento térmico (`~1,1 a 2,5 h` con estrangulamiento sostenido de la MacBook Air M4 y la clase minoritaria con `{7,8,9}` livianos).
- **Verificación de los 51 árboles (`$W/w2/s50_all.jsonl`):**
  - `verificar_w2.py --arboles`: `51` árboles, `47.055` hojas (`32.549 y`, `9.899 x`, `3.720 z`, `852 wx`, `35 wz`), `3.233.532` desigualdades, `6.578` cortes EC, `51.204` selecciones EC, profundidad `50`, `errores 0`.
  - `control_coordinador_w2.py`: cuentas idénticas bit a bit (`1.591.164` cortes fijos, `2 × 1.591.164 + 51.204 = 3.233.532`), `errores 0`.
  - `control_ideales_w2.py`: `408` ideales de orden 3D explícitos (`51 × 8`), `0` fallas.

### 5.4 Diagnóstico de la corrida nocturna y validación de `"g3"` (2 de diciembre)

- Tras 10,5 horas de la corrida original sin `"g3"` (`correr_p13_w2.sh`), se certificaron `1.835` órbitas sin errores de formato (`$W/w2/ronda1_vieja/p13_0..7.jsonl`), con `33` `SIN CERTIFICADO` (`30` por `sin pila W2/W3`, todas con `{7,8,9}` como los 3 más livianos, y `3` por tope `hojas`, todas con `{3,6,8}` como los 3 más livianos).
- Desglose de tiempos en las primeras `1.470` órbitas certificadas:
  - `1.372` órbitas donde los 3 más livianos **no** forman una recta por `0` o `10`: `0` fallas, promedio `10,3 s`, mediana `~3,5 s`.
  - `98` órbitas donde los 3 más livianos **sí** son una recta por `0` o `10` (`{3,6,8}`, `{7,8,9}`, `{2,5,9}`): concentraron el `88 %` del tiempo de OK (hasta `9.595 s` en una sola órbita por reintentos `HOJAS=120000`) y el `100 %` de los `SIN CERTIFICADO`.
- Validación de `Teorema W2-3E` (`"g3"`):
  - **Cobertura puntual:** resolvió `30 / 30` contraejemplos `sin pila W2/W3` en `1,13 s` totales en Python (media `148,6` nodos, máximo `610`).
  - **Ideales 3D directos:** `20 / 20` ideales de orden puros 3D explícitos verificados en las 4 clases difíciles (`{7,8,9}`, `{3,6,8}`, `{2,5,9}`, `{4,5,6}`) con `(a_{11}, a_{12}) ∈ {(1,1), (1,4), (4,1), (3,2)}`.
  - **Árboles reales con `"g3"`:** las dos primeras órbitas `SIN CERTIFICADO` previas cerraron en primera pasada:
    - `0 10 1 2 3 4 5 6 7 8 9`: `5.713` hojas (`2.672 y`, `1.300 x`, `299 z`, `1.442 g3`, prof. `47`, `46,3 s`). Verificación doble bit a bit: `verificar_w2.py` y `control_coordinador_w2.py` dan `388.836` desigualdades (`193.124` cortes fijos, `326` cortes EC, `2.588` selecciones EC), `errores 0`; `control_ideales_w2.py` aprueba `12/12` ideales 3D (incluida hoja `"g3"` real); `negativos_w2.py` rechaza `21/21` corrupciones (incluidas las 5 de `"g3"`).
    - `0 10 1 2 3 4 6 5 7 8 9`: `12.907` hojas (`5.754 y`, `3.736 x`, `737 z`, `2.680 g3`, prof. `46`, `95,8 s`).

## 6. Corrida reanudada (`correr_p13_g3.sh`): plan original

- Salvados sin pérdida: `1.836` órbitas ya certificadas (`1.835` en `$W/w2/ronda1_vieja/p13_0..7.jsonl` + `1` en `$W/w2/test_010_g3.jsonl`).
- Pendientes divididas en dos colas limpias:
  1. `$W/w2/pendientes_rapidas.txt`: `7.642` órbitas donde los 3 más livianos no forman recta por `0` o `10` (`HOJAS=25000 REINTENTOS=0`, proyección `~2,5 a 4 h` en 8 núcleos).
  2. `$W/w2/pendientes_recta.txt`: `602` órbitas restantes con 3 más livianos en recta por `0` o `10` (`308` con `{7,8,9}`, `254` con `{3,6,8}`, `40` con `{2,5,9}`), corridas en la etapa 2 con `HOJAS=60000` y `"g3"` activo.
- Lanzada el 2 de diciembre de 2026 en sesión independiente del sistema:
  `bash $R/avances-2026-11-30/pg23/w2/correr_p13_g3.sh $W`.
- Marca final: `$W/w2/p13_g3_listo.txt`. Huellas finales: `$W/w2/p13_huellas_final.txt`.
- Criterio para declarar **Teorema P13-Stanley** y **Corolario PG(2,3)** probados por cómputo:
  1. `errores 0` en todas las partes (`ronda1_vieja`, `test_010_g3`, `ronda2`, `ronda3`) de `verificar_w2.py` y `control_coordinador_w2.py`, con cuentas idénticas y `10.080` árboles totales.
  2. `completo True` (`10.080` representantes canónicos distintos, `362.880` órdenes cubiertos) en ambos `--lista`.
  3. `control_ideales_w2.py` y `negativos_w2.py` con `0` fallas, y huellas SHA-256 copiadas a `pg23/w2/huellas.txt`.

## 7. Cierre: Teorema P13-Stanley (3 de diciembre de 2026)

Esta sección la escribió Claude Fable 5.2 (Anthropic), que cerró la corrida. Ningún humano revisó este texto.

**Teorema P13-Stanley.** Para todo vector de pesos `a ∈ Z_{≥1}^{13}`, el vector `h` del dual de `(PG(2,3), a)` es una O-sucesión pura.

**Corolario `PG(2,3)`.** Sea `M` una matroide de corrango 3 sin colazos. Si la simplificación de `M*` es una restricción de `PG(2,3)`, el vector `h` de `M` es una O-sucesión pura.
Las clases paralelas de `M*` pueden tener cualquier tamaño.

*Prueba (asistida por computadora).* La sección 1 reduce todo vector de pesos a uno de `10.080` órdenes canónicos de `P11`, con `a(11)` y `a(12)` libres.
Cada orden canónico tiene un árbol de cortes. Cada hoja es una pila en 3 ejes de las familias de las secciones 2 y 3, con certificados exactos (Lema C y Lema EC de `EC`).
Los dos verificadores aprueban los `10.080` árboles. Los dos controles `--lista` confirman que los órdenes son canónicos, distintos y que son todos.
El corolario sale del teorema para 13 puntos, y del Corolario P12 de `EC` para 12 puntos o menos. ∎

**Alcance.** Es la conjetura de Stanley, con pilas en 3 ejes (Teorema 1′). La Conjetura A literal (1 eje) en `P13` sigue abierta.

### 7.1 Certificados

| Parte | Archivos | Árboles | Hojas | Desigualdades | Profundidad máxima |
|---|---|---:|---:|---:|---:|
| `ronda1_vieja` | `p13_0..7.jsonl` | 1.835 | 5.405.600 | 368.469.648 | 72 |
| `test_010_g3` | `test_010_g3.jsonl` | 1 | 5.713 | 388.836 | 47 |
| `ronda2` | `r2_0..7.jsonl` | 7.639 | 6.639.777 | 455.575.166 | 72 |
| `ronda3` | `r3_0..7.jsonl` | 600 | 14.177.522 | 952.974.848 | 75 |
| `ronda4` | `r4_0..3.jsonl` | 5 | 926.565 | 62.745.950 | 69 |
| **Total** | **29** | **10.080** | **27.155.177** | **1.840.154.448** | **75** |

- Hojas por familia: `y` 14.745.635; `x` 6.562.662; `z` 1.955.632; `wx` 627.274; `wz` 172.203; `g3` 3.091.771.
- Cortes EC: 1.524.686. Selecciones EC: 11.934.144. Cortes fijos (segundo verificador): 914.110.152.

`ronda4` corrió las 5 órbitas que `ronda3` dejó sin certificado, con `HOJAS=300000` (`correr_p13_r4.sh $W 4 300000`). Las 5 cerraron con la regla 1.

| Orden canónico | Hojas | Hojas `g3` | Profundidad | Segundos |
|---|---:|---:|---:|---:|
| `0 10 1 2 4 9 5 7 3 6 8` | 276.301 | 47.343 | 62 | 22.531 |
| `0 10 1 4 5 2 3 6 7 9 8` | 118.076 | 21.358 | 61 | 17.357 |
| `0 10 1 2 4 9 5 7 3 8 6` | 198.616 | 40.626 | 69 | 39.817 |
| `0 10 1 2 6 5 4 3 7 9 8` | 143.662 | 32.588 | 62 | 8.781 |
| `0 10 1 2 6 5 4 3 9 7 8` | 189.910 | 39.412 | 57 | 39.496 |

### 7.2 Criterios de la sección 6, uno por uno

1. **Verificación con dos programas de la misma sesión.** `verificar_w2.py --arboles` y `control_coordinador_w2.py` corrieron sobre los 29 archivos. No son independientes entre sí: ver §7.4.
   Los dos dan `errores 0`. Las cuentas coinciden campo por campo en cada archivo: árboles, hojas por familia, desigualdades, cortes EC, selecciones EC y profundidad.
2. **Cobertura.** Sobre los 29 archivos:
   - `verificar_w2.py --lista`: `certificados 10080 distintos 10080 |Aut| 5616 |G_0,10| 36 órdenes_cubiertos 362880 completo True`;
   - `control_coordinador_w2.py --lista`: `PGL(3,3) 5616 |G_0,10| 36 arboles 10080 ordenes_cubiertos 362880 completo True`.
   Control cruzado: los mismos programas, sin `ronda4`, dan `10.075` certificados y `completo False`.
3. **Ideales y negativos.**
   - `control_ideales_w2.py` sobre los 4 archivos de `ronda4`: `40` ideales 3D explícitos (`16 + 8 + 8 + 8`), todos `OK`. Incluye hojas `g3`.
   - `negativos_w2.py` sobre `test_010_g3.jsonl`: `21` corrupciones, las `21` rechazadas por los dos verificadores.
   - `control_ideales_w2.py` sobre `ronda1_vieja/p13_4`, `ronda2/r2_0` y `ronda3/r3_0`: `400`, `600` y `400` ideales, todos `OK`.
   - Estos ideales los arma un programa de la misma sesión que los verificadores. No cuentan como control independiente (§7.4).
   - Controles anteriores sobre muestras: sección 5.
5. **Repetición.** El guion `correr_p13_r4.sh` repitió los dos `--lista`, los ideales de `ronda4` y las huellas. Coinciden con los de arriba: `completo True` en los dos y huellas idénticas.
4. **Huellas.** Los SHA-256 de los 29 archivos y de `orbitas_10080.txt` están en `huellas.txt`. Los archivos quedan en `$W/w2`, fuera del repositorio.

### 7.3 Supuestos de confianza

- Los Teoremas W2-Y, W2-X, W2-Z, W3-X, W3-Z y W2-3E están probados en las secciones 2 y 3 por la sesión anterior. Esta sesión no los volvió a probar.
- La cobertura depende de la reducción de la sección 1 y de los dos controles `--lista`.
- La corrección de cada hoja depende de `verificar_w2.py`. Usa aritmética exacta. El segundo programa repite su arquitectura y no agrega una garantía independiente (§7.4).
- Esta sesión corrió los verificadores, comparó las cuentas y registró las huellas. No revisó el código de los verificadores línea por línea.
- Ningún matemático humano revisó este trabajo.

### 7.4 Auditoría del 3 de diciembre: corrección de una afirmación

Una IA auditora revisó este documento y los programas. Informe: [`auditoria_p13.md`](auditoria_p13.md). Programa: `auditoria_p13.py`. Registro: `auditoria_p13.log`.
Ningún humano revisó la auditoría.

**Corrección.** La primera versión de esta sección decía "dos verificadores independientes". Esa afirmación era más fuerte que la evidencia.
- `control_coordinador_w2.py` tiene la misma arquitectura que `verificar_w2.py`: las mismas funciones, en el mismo orden, con otros nombres.
- Los dos traducen cada teorema a las mismas comprobaciones. Un error en esa traducción estaría en los dos.
- El auditor lo describe como una reescritura línea por línea. Mi medición: 58 líneas idénticas de unas 430, y correspondencia uno a uno entre las funciones.
- Las cuentas idénticas solo muestran que los dos programas recorren igual el mismo archivo.
- La única parte con método distinto es `--lista`: un programa arma `PGL(3,3)` desde matrices y el otro busca automorfismos.
- La nota de §4 que llama "independiente" al segundo verificador es de la sesión anterior. Queda sin tocar, con esta corrección.

**Qué encontró la auditoría.**
- Matemática: ningún error en la reducción de §1 ni en los Teoremas W2-Y, W2-X, W2-Z, W3-X, W3-Z y W2-3E. Sí detalles de redacción.
- Hueco de redacción en la prueba de W2-3E, ítem 3: falta una inducción sobre los rectángulos anclados. El auditor la escribe en §1.5 de su informe. No está incorporada a §3.2.
- Fidelidad: `verificar_w2.py` comprueba todas las condiciones de cada teorema en los 6 modos, sin forma más débil.
- `--lista` usa `assert` y solo lee el campo `orden`. Con `python3 -O` no controlaría nada. Las corridas de §7.2 no usaron `-O`.
- La identidad `2 × cortes fijos + selecciones = desigualdades` sale de cómo cuentan los programas. No es un control. La quité de §7.1.

**Único control independiente.** El programa del auditor arma `Γ ⊂ N^3` desde las losas, sin mirar las paredes ni el código de los verificadores.
- `464` vectores de pesos sobre `215` hojas de los 6 modos: `464` ideales de orden puros con el vector `h` correcto. `0` fallas.
- Control negativo: de `60` vectores fuera de su celda, `Γ` deja de ser ideal en `45`.
- Límites: las hojas vienen de `4` órdenes canónicos de `10.080`. El auditor omitió `118` vectores de celdas finas. La muestra queda sesgada hacia celdas anchas.
- Es una muestra. No reemplaza una segunda verificación de los `27.155.177` hojas.

**Control independiente sobre todos los árboles (4 de diciembre).** Programa `auditoria_p13_total.py`, del mismo auditor. Registro: `auditoria_p13_total.log`.
- Recorre los 29 archivos. En cada árbol elige una hoja por modo presente y completa con hojas al azar, con semilla fija.
- Para cada hoja busca un vector de pesos enteros en su celda, arma `Γ` desde las losas y controla ideal, pureza y conteo por grado contra `h`.
- Resultado: `10.080` árboles, los `10.080` con control. `31.592` hojas comprobadas. `0` fallas. `0` árboles sin control.
- Cubre todos los árboles y todos los modos de cada árbol. No cubre todas las hojas: son `31.592` de `27.155.177`, con un vector de pesos por hoja.
- Límite heredado: descarta hojas cuya celda no tiene pesos con masa total `≤ 140`. La muestra sigue sesgada hacia celdas anchas.

**Estado del teorema.** Sigue declarado como probado por cómputo, con esta base: un verificador exacto, una segunda versión no independiente y un control independiente por muestreo que toca los `10.080` árboles.
**Pendiente principal:** un segundo verificador de verdad independiente, que calcule las paredes desde las losas con el Teorema 1′, y una corrida total con él.
