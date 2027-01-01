# Auditoría del Teorema P13-Stanley

Fecha: 3 de diciembre de 2026.
Auditoría hecha por una IA. Ningún humano revisó este texto.

Documento auditado: `pg23/w2/RESULTADO.md` (secciones 1, 2, 3, 4 y 7).
Programas leídos: `verificar_w2.py`, `control_coordinador_w2.py`.
Programa propio: `pg23/w2/auditoria_p13.py`. Salida: `pg23/w2/auditoria_p13.log`.
No leí `control_ideales_w2.py`. No lo usé.

## 0. Veredicto global

- No encontré ningún error matemático en las pruebas.
- No encontré ninguna condición de los teoremas que `verificar_w2.py` deje sin comprobar.
- El control numérico propio dio 464 de 464 conjuntos Γ correctos.
- Hay detalles de redacción y una afirmación exagerada: los dos verificadores no son independientes.
- No volví a correr los verificadores sobre los 29 archivos. Esa parte sigue siendo un supuesto de confianza.

| Tarea | Ítem | Veredicto |
|---|---|---|
| A | Proposición de reducción (§1) | correcto salvo detalles de redacción |
| A | Reducción a 10.080 órdenes y empates | correcto |
| A | W2-Y (§2.1) | correcto salvo detalles de redacción |
| A | W2-X y W2-Z (§2.2) | correcto salvo detalles de redacción |
| A | W3-X y W3-Z (§3.1) | correcto salvo detalles de redacción |
| A | W2-3E (§3.2) | correcto salvo detalles de redacción |
| B | `verificar_w2.py`, modos y, x, z, wx, wz, g3 | correcto |
| B | Cobertura del árbol y aritmética exacta | correcto |
| B | Modo `--lista` | correcto salvo detalles |
| B | Independencia de `control_coordinador_w2.py` | hueco (de método, no de corrección) |
| C | Control numérico propio | correcto: 464/464, 0 fallas |

## 1. Tarea A: revisión matemática

### 1.1 Proposición de reducción a `P11`

Revisé cada paso.

- `|PGL(3,3)| = 5.616 = 13 · 12 · 36`. La acción es 2-transitiva. El estabilizador de un par ordenado tiene orden 36.
- Un elemento de `G_{0,10}` fija la recta `L_{12}` como conjunto. Por eso preserva `{1..9}` y permuta `{11, 12}`.
- Un elemento que fija `{1..9}` punto a punto fija un cuadrángulo. Entonces es la identidad.
- La acción sobre los `9!` órdenes de `{1..9}` es libre. Hay `362.880 / 36 = 10.080` órbitas.
- Un elemento que cambia `11` por `12` no afecta la prueba. Los árboles valen para todo `a(11), a(12) ≥ 1`.

Empates: el árbol de cada orden cubre el cono cerrado `λ ≥ 0`.
Con `λ_k = a(o_k) − a(o_{k+1})` y `λ_10 = a(o_10)`, el cono es `a(o_0) ≥ … ≥ a(o_10) ≥ 0`.
Con pesos empatados, cualquier orden compatible sirve. Ese orden cae en el cono cerrado de su representante canónico.
Elegí los dos puntos más pesados con cualquier desempate. El orden queda cubierto igual.

Detalles de redacción:
1. Falta decir que `G_{0,10}` preserva `{1..9}`. La prueba lo usa sin decirlo.
2. Falta decir que `G_{0,10}` puede cambiar `11` por `12`, y que eso no importa.
3. El ítem 1 pide `b(10) ≥ b(11), b(12)`. Los árboles no lo necesitan. Conviene aclararlo.

### 1.2 W2-Y (§2.1)

Rehice la prueba con el Teorema 1′ de `R` desplegado: losas de 12 (eje `z`), de 11 (eje `x`) y de la pila (eje `y`).

- Disjunción: `z < a12` para `E_12`; `z ≥ a12, x < a11` para `E_11`; `x ≥ a11, z ≥ a12` para la pila.
- Pared de `[0,a11) × E_11` en `z = a12`: cabe en el rectángulo `r = 3` de `E_12`. Usa `A_1 ∪ A_2 ∪ A_3 = B_1 ∪ B_2 ∪ B_3 = {1..9}`. No depende de `a11, a12`.
- Pared `x' = 0` de la etapa `s`: rectángulo `(a(C_{s+1}), a(Q_{s+1} \ F_s))` en `E_11`. Es necesaria y suficiente, porque la esquina está en la cara.
- Pared `z' = 0`: rectángulo `(a(C_{s+1}), a(Q_{s+1} \ G_s))` en `E_12`, en coordenadas `x' = x − a11`.
- Pureza: cada esquina tiene grado `a(P11) − 3 + a11 + a12 = n − 3`.
- Función de Hilbert: borrado-contracción en 12, en 11 y en la pila (Lemas 1, 2 y 3 de `R`).

Detalle de redacción: el texto dice "primer racimo en `x`". Debería decir "cortes con `L` en `x` y `U` en `z`".

### 1.3 W2-X y W2-Z (§2.2)

- `E_12` en `(x, y)` con `L` en `x` y `{11} ∪ K0` primero. En `x' = x − a11` los cortes son `(K0 ∪ B_1 … B_{r−1}, resto)`.
- `E_11` en `(y, z)` con `L` en `z` y `K0` primero. Su pared en `z = a12` mide `a({1..9})` en `y`. Cabe en el rectángulo `r = 1` de `E_12`.
- La pila va por `x'`. Solo la etapa 0 toca `x' = 0`. Por eso basta comprobar los cortes de la etapa 0 contra `E_11`.
- La pared `z' = 0` de cada etapa mide `a(Q_{s+1} \ F_s)` en `y`, porque `L` va en `z`.
- La cara `y = 0` no tiene nada debajo.
- W2-Z es la imagen de W2-X por el cambio `11 ↔ 12`, `x ↔ z`, `A ↔ B`. Las dos construcciones son ideales con la misma serie.

Detalle de redacción: §2.2 no dice qué eje lleva `L` en las etapas de la pila salvo la etapa 0. Hay que decir "`z` en `L`, `y` en `U`" para todas.

### 1.4 W3-X y W3-Z (§3.1)

- `u` en `P11` siempre tiene 4 clases en `P11`. Lo comprobé para los 11 puntos.
- Bloque `E_u × [0, a_u)`: pared `z = a12` cabe en `E_12` si `({u}, N''' \ C_4)` cabe en `B_ord`. Pared `x = a11` cabe en `E_11` si `({u}, N''' \ C_1)` cabe en `A_ord`.
- Pila de `N'''` por `x'`, corrida `a_u` en `y`, con `L` en `y'`. Las tres paredes del texto son correctas.
- Pureza: `a_u + a(C_{s+1}) − 1 + a(Q_{s+1}) − 2 = a(P11) − 3`.
- W3-Z: imagen por `11 ↔ 12`, `x ↔ z`, `A ↔ B`. El eje `y` de `u` queda fijo.

Detalle de redacción: §3.1 cita "Lema C / Lema EC" para paredes que no son transiciones de pila. El argumento de Farkas vale igual para cualquier unión de rectángulos anclados. Conviene decirlo.

### 1.5 W2-3E (§3.2)

Rehice la prueba del ideal por inducción sobre las etapas.

- Hipótesis: `U_{s−1}` = bloques más losas `0..s−1` es cerrado hacia abajo.
- La última losa en el eje `ax` tiene su capa superior en `ax = a(C_ax) − 1`. Sus esquinas están en `U_{s−1}`. Entonces todo el rectángulo anclado de `w_ax` está en `U_{s−1}`.
- La cara mínima en `ax` de la losa `s` cae en `w_ax` (condición 3).
- La cara mínima en `a1` cae en `w_{a1}`, que vive en el plano `(a2, ax)` (condición 1).
- La cara mínima en `a2` cae en `w_{a2}`, que vive en el plano `(ax, a1)` (condición 2).
- `w_y = None` solo mientras `C_y = ∅`. Entonces la cara está en `y = 0`.
- Disjunción: una losa posterior tiene coordenada `ax_s` mayor o igual al techo de la losa `s`.
- Pureza y Hilbert: igual que el Teorema 1′ de `R`.

Detalles de redacción:
1. El ítem 3 de la prueba no explica por qué el rectángulo anclado entero está en el conjunto. Falta la inducción de arriba.
2. El texto usa `w = ∅` para "sin restricción". Un conjunto vacío de rectángulos significa lo contrario. El verificador usa `None`. Conviene escribir "`w_y` indefinida".
3. El ítem 1 escribe `[a(j_s)]_y` aunque el eje varía. Solo importa el grado.
4. El ítem 1 cita el Teorema W1. La pila en ejes variables es el Teorema 1′ de `R`.

### 1.6 Casos borde

- `K0` nunca es vacío: `|K0| = 2`.
- Las clases vacías no aparecen: `clases_en` las excluye.
- Los cortes son propios: `r = 1..d−1`, con `d ≥ 2`.
- Las desigualdades son no estrictas. Eso basta para contener rectángulos semiabiertos.
- Ninguna condición contiene `a11` ni `a12`. Lo confirmé en el código de los dos verificadores.

## 2. Tarea B: fidelidad de los verificadores

### 2.1 Comprobaciones comunes de `verificar_w2.py`

- Celda: `{λ ≥ 0 : h_i · λ ≥ 0}`. Coordenadas `λ` por `vector_c` (líneas 84-89).
- Farkas: `revisar_comb` (101-124) exige `μ ≥ 0` y residuo con coeficientes `≥ 0`. Eso prueba `f ≥ 0` en toda la celda. Aritmética con `Fraction` y enteros.
- Testigo fijo (132-137): `a(L2) ≤ a(L1_w)` y `a(U2) ≤ a(U1_w)`.
- Lema EC (138-151): `2^r` selecciones, `λ ≥ 0` no nulo, Farkas por selección. Rehíce la prueba: si ningún rectángulo contiene al nuevo, la selección de formas negativas da una combinación negativa. Contradicción. Es correcto.
- Cobertura (387-401): cada nodo interno agrega `+h` en `mayor` y `−h` en `menor`. Las dos celdas cubren la celda madre. No hay hueco. `h = 0` es inofensivo.
- Geometría: rectas por producto escalar (47-63). `L12 = {0,10,11,12}`. Mi programa recalculó las rectas por spans y dio la misma lista.

### 2.2 Tabla de fidelidad

| Modo | Condición del teorema | Dónde la comprueba `verificar_w2.py` | Estado |
|---|---|---|---|
| todos | `B_ord`, `A_ord` permutaciones de `B_OTHER`, `A_OTHER` | 178-183 | sí |
| y, x, z | pila de `P11`: centro en `Q`, `Q` no colineal, clases = rectas por el centro, resto colineal | 265-276 | sí |
| y, x, z, wx, wz | anidamiento `E_{s+1} ⊆ E_s` | 278-298 | sí |
| y | pared `x' = 0`: `(C_{s+1}, Q_{s+1} \ F_s)` en cortes de `A_ord`, `K0` último | 305-320 | sí |
| y | pared `z' = 0`: `(C_{s+1}, Q_{s+1} \ G_s)` en cortes de `B_ord` | 310-321 | sí |
| y | pared de `E_11` dentro de `E_12` | no se comprueba | identidad, no hace falta |
| x | etapa 0 en `(K0, K0∪A_1, K0∪A_1∪A_2)` | 326-340 | sí |
| x | pared `z' = 0`: `(C_{s+1}, Q_{s+1} \ F_s)` en `(K0, K0∪B_1, K0∪B_1∪B_2)` | 341-347 | sí |
| z | lo mismo con `A ↔ B` | 324-347 | sí |
| wx, wz | `u ∈ P11`, 4 clases de rectas por `u` | 254-261 | sí |
| wx, wz | pila de `P11 \ {u}` con resto colineal | 265-276 | sí |
| wx | `({u}, N''' \ C_4)` en `B_ord`; `({u}, N''' \ C_1)` en `A_ord` | 363-364 | sí |
| wx | etapa 0: `({u} ∪ L_k, U_k)` en `A_ord` | 372-375 | sí |
| wx | `(C_{s+1}, Q_{s+1} \ F_s)` en `E_u`; `({u} ∪ (Q_{s+1} \ G_s), C_{s+1})` en `B_ord` | 376-383 | sí |
| wz | lo mismo con `A ↔ B` | 350-383 | sí |
| g3 | paredes iniciales `w_x`, `w_y = None`, `w_z` | 193-202 | sí |
| g3 | centro en `Q`, `Q` no colineal, clases = rectas | 213-224 | sí |
| g3 | condiciones 1, 2 y 3 con `C` actualizado | 225-248 | sí |
| g3 | `w_ax ← (C_{a1} ∪ L_r, C_{a2} ∪ U_r)` | 237-249 | sí |
| g3 | resto final colineal | 250-251 | sí |

No encontré ninguna condición omitida ni comprobada en forma más débil.
Las comprobaciones de paredes son rectángulos anclados enteros. Eso es equivalente a la condición, no más débil.

### 2.3 Modo `--lista`

- Calcula `Aut(PG(2,3))` por vuelta atrás: 5.616 elementos.
- Comprueba que el par `(0,10)` va a los 156 pares ordenados.
- Comprueba `|G_{0,10}| = 36`, órbitas de tamaño 36, representante mínimo y 10.080 representantes distintos.

Detalles:
1. Las comprobaciones usan `assert`. Con `python3 -O` desaparecen. Hay que reemplazarlas por excepciones.
2. `--lista` solo lee `orden`. No sabe si el árbol de esa línea pasó `--arboles`. La garantía exige correr los dos modos sobre los mismos archivos. Las huellas SHA-256 cubren eso solo si alguien las compara.

### 2.4 Independencia de `control_coordinador_w2.py`

Es una reescritura línea por línea de `verificar_w2.py`, no una implementación independiente.

- Tiene las mismas funciones con otros nombres: `forma_conjunto` = `vector_c`, `chequear_corte_ventana` = `revisar_corte`, `cortes_de_clases` = `cortes`.
- Arma la geometría con el mismo método (producto escalar en `F_3^3`).
- Traduce cada teorema a las mismas comprobaciones, en el mismo orden, con las mismas convenciones (`F = cl[0]`, `G = cl[-1]`, `K0` primero o último).
- La única parte distinta es `PGL(3,3)` por matrices en `--lista`.

Consecuencia: un error al traducir un teorema a comprobaciones aparecería en los dos.
Las "cuentas idénticas bit a bit" solo prueban que los dos recorren el mismo archivo igual.
La identidad `2 × fijos + selecciones = desigualdades` es una tautología de los dos contadores. No es un control.

Mi control C ataca justo ese modo común: construye Γ sin mirar paredes. No encontró ninguna discrepancia.

Detalle: el docstring de `verificar_w2.py` (líneas 1-31) no menciona el modo `g3`. El código sí lo verifica.

## 3. Tarea C: control numérico propio

### 3.1 Método

- Geometría: rectas como spans de pares de puntos. Comprobé 13 puntos, 13 rectas de 4 puntos, 4 rectas por punto, una recta por par de puntos, un punto por par de rectas y un cuadrángulo.
- Hojas: recorrido del árbol con las formas del camino. Bajé por el árbol 9.964 vectores chicos de `P11` (orden no creciente, suma `≤ 37`).
- Pesos: si una hoja no recibe vectores chicos, busco un punto interior entero (perceptrón) y lo escalo hacia abajo. `a(11)` y `a(12)` al azar entre 1 y 4.
- Γ: pila en 3 ejes de los 13 puntos, según mi lectura de §2 y §3. Comprobé que las clases de cada etapa son las rectas por el centro.
- Controles: losas disjuntas, ideal de orden, todo maximal de grado `n − 3`, conteo por grado igual a la fórmula del enunciado.
- Control extra 1: el vector h por Tutte, `T(1,x)(x−1)^3 = Σ_{S no colineal} Π (x^{a_p} − 1)`, sobre los `2^13` soportes. Coincidió con la fórmula en todos los vectores.
- Control extra 2: `|Γ|` igual al número de bases (ternas no colineales ponderadas).
- Control negativo: vectores del cono raíz que violan alguna desigualdad del camino.
- Una hoja cuenta como completa si se construyeron 2 conjuntos Γ con `n ≤ 140`.

### 3.2 Cuentas

Fuentes: `test_010_g3.jsonl` (1 árbol, orden `0 10 1 2 3 4 5 6 7 8 9`, 5.713 hojas) y las primeras 24 líneas de `p13_4.jsonl`.

| Modo | Hojas completas | Hojas vistas | Vectores | OK | Fallas | Hojas con respaldo | Vectores omitidos (`n > 140`) | `n` mín. | `n` máx. | Vectores chicos (`n ≤ 45`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| y | 36 | 38 | 73 | 73 | 0 | 10 | 3 | 19 | 115 | 56 |
| x | 36 | 51 | 80 | 80 | 0 | 34 | 22 | 16 | 138 | 34 |
| z | 36 | 43 | 78 | 78 | 0 | 23 | 8 | 17 | 134 | 40 |
| g3 | 36 | 41 | 76 | 76 | 0 | 16 | 6 | 17 | 140 | 50 |
| wx | 36 | 77 | 82 | 82 | 0 | 46 | 72 | 17 | 133 | 62 |
| wz | 35 | 41 | 75 | 75 | 0 | 9 | 7 | 14 | 123 | 64 |
| **Total** | **215** | **291** | **464** | **464** | **0** | 138 | 118 | 14 | 140 | 306 |

- Fallas geométricas: 0.
- Control negativo: 60 vectores fuera de la celda. Γ dejó de ser ideal en 45. El control discrimina.
- CPU: 41,4 s en un núcleo.

### 3.3 Límites del control

- Solo hay 41 hojas `wz` en las 24 líneas leídas. Quedaron 35 completas.
- Las celdas finas dan pesos grandes. Omití 118 vectores con `n > 140`. Eso sesga la muestra hacia celdas anchas, sobre todo en `wx`.
- Las hojas auditadas vienen de 4 órdenes de 10.080. No es una verificación de los 27 millones de hojas.

## 4. Problemas por gravedad

1. **Independencia exagerada (hueco de método).** `control_coordinador_w2.py` copia la estructura de `verificar_w2.py`. Corrección: borrar "independiente" del §4 y del §7.3 de `RESULTADO.md`. Mejor: escribir un segundo verificador por semántica. Por ejemplo, uno que use el Teorema 1′ con las paredes de Γ calculadas desde las losas, no desde las fórmulas de cada modo.
2. **Corrida total no repetida.** Los números del §7 vienen de la sesión que cerró. Nadie los reprodujo. Corrección: volver a correr los dos verificadores y `--lista` sobre los 29 archivos y comparar las huellas de `huellas.txt`.
3. **`assert` en `--lista`.** Con `-O` el control no hace nada. Corrección: usar `raise`.
4. **Prueba de W2-3E incompleta en la redacción.** Falta la inducción que justifica los rectángulos anclados. Corrección: agregar el argumento del §1.5.
5. **Redacción de §1.** Falta que `G_{0,10}` preserva `{1..9}` y que puede cambiar `11` por `12`.
6. **Notación `w = ∅`.** Cambiar por "indefinida".
7. **Orientación de las escaleras.** §2.1 y §2.2 deben decir qué eje lleva `L` en cada etapa.
8. **Docstring de `verificar_w2.py` sin `g3`.** Actualizarlo.
9. **Tautología de control.** La identidad `2 × fijos + selecciones = desigualdades` no prueba nada. Quitarla del §7.1 o aclararlo.
