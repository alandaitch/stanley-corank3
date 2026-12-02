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
| W3XZ | Teoremas W3-X y W3-Z (§3): pelado de `12` en `z`, `11` en `x` y `u ∈ P11` en `y`, más pila de `P11 \ {u}` en `x` (o `z`); `a(11), a(12)` se cancelan idénticamente. | **Probado sin computadora.** Verificado por 30 ideales de orden 3D explícitos y hojas reales del árbol |
| EV51 | Muestra sistemática de 51 órbitas (`1` de cada `200`, más 10 de `sample10.txt`): 51/51 certificadas, 0 fallas, 47.055 hojas, 3.233.532 desigualdades, `0` errores en dos verificadores independientes, 408 ideales 3D explícitos y 23/23 pruebas negativas. | **Completado y verificado** (§5) |
| P13S | Teorema P13-Stanley: la conjetura de Stanley vale para `PG(2,3)` con cualquier vector de pesos `a ∈ Z_{≥1}^{13}`. Corolario `PG(2,3)`: vale en corrango 3 si la simplificación de `M*` está incluida en `PG(2,3)` con clases paralelas arbitrarias. | **Corrida completa en marcha** (`correr_p13_w2.sh`, 8 partes intercaladas en sesión independiente). Proyección: ~1,1 a 2,5 horas |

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

## 3. Teoremas W3-X y W3-Z (tres puntos pelados, `a(11), a(12)` libres)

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

## 4. Implementación y verificadores independientes

- `generar_orbitas_w2.py`: genera los `10.080` representantes canónicos (`$W/w2/orbitas_10080.txt`) y verifica `|PGL(3,3)| = 5.616` y `|G_{0,10}| = 36`.
- `arbol_w2xyz.cpp`: constructor de árboles 11D con doble descripción en `unsigned __int128` (profundidad hasta `115`), `i128` en el punto interior `p`, Lema EC y las cinco familias de hojas (`"y"`, `"x"`, `"z"`, `"wx"`, `"wz"`). Parámetros por defecto: `LIMHOJA=25000`, `LIMPUNTO=50000`, `HOJAS=60000`, `CORTE=1`, `EC=1`.
- `verificar_w2.py`: verificador exacto independiente en fracciones exactas (`--arboles` y `--lista`). Comprueba geometría de `PG(2,3)`, validez de la pila, todas las paredes de los 5 modos, multiplicadores de Farkas, selecciones del Lema EC y cobertura canónica de los 10.080 representantes.
- `control_coordinador_w2.py`: segundo verificador exacto escrito desde cero, sin compartir código con `verificar_w2.py` ni `arbol_w2xyz.cpp`. Construye `PGL(3,3)` explícitamente desde matrices invertibles `3×3` sobre `F_3`.
- `control_ideales_w2.py`: baja por el árbol con pesos enteros concretos (incluidos `a(11), a(12)` arbitrarios), construye explícitamente el conjunto 3D `Γ ⊂ N^3` y comprueba ideal de orden, pureza de grado `n − 3` e igualdad exacta con `h(PG(2,3)(a)*)`.
- `negativos_w2.py`: 23 clases de corrupción puntual (incluidas corrupciones específicas de `"x"`, `"wx"`, `"wz"` y Lema EC) y exige rechazo de ambos verificadores independientes.
- `correr_p13_w2.sh`: corre las 10.080 órbitas en 8 partes intercaladas por `cola.py`, verifica cada parte con ambos verificadores, corre ambos `--lista`, `control_ideales_w2.py`, `negativos_w2.py` y guarda los SHA-256 en `$W/w2/p13_huellas.txt`.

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

## 6. Corrida completa en curso

- Lanzada el 1 de diciembre de 2026 a las 21:43 en sesión independiente del sistema:
  `bash $R/avances-2026-11-30/pg23/w2/correr_p13_w2.sh $W`.
- Salidas en `$W/w2`: `p13_0.jsonl` … `p13_7.jsonl`, `p13_*.log`, `p13_*.ver`, `p13_*.coord`, `p13_lista_a.txt`, `p13_lista_coord.txt`, `p13_ideales.txt`, `p13_negativos.txt`, `p13_huellas.txt` y marca final `p13_listo.txt`.
- Criterio para declarar **Teorema P13-Stanley** y **Corolario PG(2,3)** probados por cómputo:
  1. `errores 0` en las 8 partes de `verificar_w2.py` y `control_coordinador_w2.py`, con cuentas idénticas y `10.080` árboles totales (si alguna órbita extrema superara `HOJAS`, cerrarla aparte y sumarla a la lista).
  2. `completo True` (`10.080` representantes canónicos distintos, `362.880` órdenes cubiertos) en ambos `--lista`.
  3. `control_ideales_w2.py` y `negativos_w2.py` con `0` fallas, y huellas SHA-256 copiadas a `pg23/w2/huellas.txt`.
