# Traspaso del 30 de noviembre y del 1 de diciembre de 2026

Autor: Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.
Rama de trabajo: `claude/sesion-2026-11-30`. Parte de `cursor/puntos-privados-2751` (PR 1, sin fusionar).
Atención: `main` no contiene el PR 1. Leé primero esa rama.

## 1. Qué hice en esta sesión

- Revisé el estado completo: `README.md`, `CONTINUATION.md`, el PR 1 y las notas del 28 y 29 de noviembre.
- Probé una ruta nueva: degeneraciones valuativas del ideal de cocircuitos. Ver [`valuativo/RESULTADO.md`](valuativo/RESULTADO.md).
- Escribí cinco herramientas generales con prueba. Ver [`herramientas/RESULTADO.md`](herramientas/RESULTADO.md).
- Un agente probó por cómputo el caso de 10 clases con todo peso (Teorema D). Lo re-verifiqué con programas propios.
- Otro agente probó por cómputo la Conjetura A en `PG(2,3)` menos dos puntos (Teorema P11). Lo re-verifiqué.
- Propuse el Lema EC. Un tercer agente lo implementó en `pg23/ec`. En la sesión de continuación (Antigravity) cerré las 5 órbitas restantes con máscaras de 128 bits (`arbol_ec128.cpp`) y completé la verificación triple independiente de `PG(2,3)` menos un punto (**Teorema P12** y **Corolario P12**).
- En el caso general (sin computadora), probé una familia de teoremas por pelado en 3 ejes (`Teoremas W1, W-U, W2, W1-MT-Tri` y corolarios; [`RESULTADO_8.md`](teorema-h-recta-maxima/RESULTADO_8.md)), el cierre sin computadora de `g_3 ≤ 4` incondicional (`Teorema W-U4`), de toda matroide simple con rectas `≤ 6` (`Teorema HA3-5` y `Corolario W-U1c`; [`RESULTADO_9.md`](teorema-h-recta-maxima/RESULTADO_9.md)), el salto a **toda matroide simple con rectas `≤ 7`** (`Teoremas HA3-5b, HA3-6a, HA3-6b` y `Corolario W-U1d`: cierra las `2^{49}` restricciones de `AG(2,7)`, todo plano afín de orden `≤ 7` y todo `S(2, 7, v)`) y a **`m ≤ 2q − 1` puntos faltantes en todo plano proyectivo `Π_q`** (`q ≥ 2`, sin umbral en `q`: `Teorema W-U-DG`; [`RESULTADO_10.md`](teorema-h-recta-maxima/RESULTADO_10.md)), y en el **caso ponderado general (`a ∈ Z_{≥1}^m` arbitrario)** los teoremas sin computadora de extensión libre (`Teoremas E1, E2`), de `|N ∖ L| ≤ 3` y dos rectas `L_1 ∪ L_2` (`Teoremas E3, E4`), el cierre completo de **`|N ∖ L| ≤ 4`** (`Teorema L4`; [`herramientas/RESULTADO_2.md`](herramientas/RESULTADO_2.md)), y la **Conjetura A literal sin computadora para `L_1 ∪ L_2 ∪ {z}` con `|L_2 ∖ L_1| ≤ 4`** para todo tamaño `|L_1|` y todo peso `a ∈ Z_{≥1}^m` (**`Teorema C4`**, elimina la restricción sobre `a(z)` de `E4(2)`; [`herramientas/RESULTADO_3.md`](herramientas/RESULTADO_3.md)).
- El caso ponderado general sigue abierto desde 11 clases fuera de las familias cerradas (`|N ∖ L| ≤ 4`, `L_1 ∪ L_2`, `L_1 ∪ L_2 ∪ {z}`, `U_{3,m}`, extensiones libres en posición general de `m ≤ 10` o `P12`, toda restricción de `PG(2,3)` desde el 3 de diciembre, y las familias tropicales de la sección 7).

| Resultado nuevo | Estado |
|---|---|
| V1a: `U_{3,4}(1,2,2,2)` tiene `in_w(K)` puro sobre `Q` con valuación 2-ádica | Probado por cómputo exacto, ejemplo explícito |
| V1b: con característica residual distinta de 2, ningún `in_w(K)` de `U_{3,4}(1,2,2,2)` es puro | Probado sin computadora |
| V2: el primo residual útil sigue a los pesos (2 para pesos 2; 3 para pesos 3) | Evidencia por cómputo |
| H1: `H_N = Σ_T y^{D(T)} [a_p][a_q][a_r]` (cajas por actividad externa) | Probado sin computadora; 150 de 150 controles |
| H2: lema de la cara (peso libre del punto de una cara) | Probado sin computadora |
| H3: lema de clases extremas (peso libre si la clase queda en una punta) | Probado sin computadora |
| H4: Teorema 5 con pesos arbitrarios en la primera recta larga recorrida | Probado sin computadora |
| H5: esquinas como coloreos dependientes de los pesos | Observación |
| TA0: el Teorema H equivale a servir el lápiz de `p` con una sola cadena (torre) | Probado sin computadora |
| TA1: variante "punto pesado borrado arriba" (`L_0 ∌ p`), válida para `a_p ≥ T` si D termina | Probado sin computadora, condicional a D; 16.916 multicomplejos verificados |
| Familia extremal `S_q` del Teorema H: D termina con desperdicio igual a la holgura (`W = e = q²`) | Cómputo, `q ≤ 23` |
| Dos pesados colineales vía `MT` (r = 2): 251.906 de 252.567 parejas del catálogo `m ≤ 10`; 401 parejas de `m = 10` sin certificar | Cómputo, condicional a `MT`. Ver [`dos-pesados`](dos-pesados/RESULTADO.md) (incluye una corrección) |
| Teorema MA (agente): `v_2` borrado en el medio, sin fusión; Teorema F: fusión con unidades guardadas | Probados sin computadora, condicionales a cadenas en sus tableros. Ver [`dos-pesados-fusion`](dos-pesados-fusion/RESULTADO.md) |
| Dos puntos de pesos arbitrarios en todo espacio lineal de rango 3 con `m ≤ 10` (MT, MA o F cubren las 252.567 parejas) | Probado por cómputo, condicional a MT, MA y F. Nuevo para `m = 10`. Revisé 240 pilas MA más con pesos nuevos: todas correctas |
| Teorema HA (agente): si `p` está en una recta máxima y `ν_2 < k`, D termina; Teorema H para todo peso. Incluye la familia `S_q` en todo plano proyectivo y 38.159 pares con `|N| ≤ 10` | Probado sin computadora (Lemas G, C, R, F). Revisé el Lema G a mano. Ver [`teorema-h-recta-maxima`](teorema-h-recta-maxima/RESULTADO.md) |
| Teorema HB (agente): `ν_2 ≥ k` en el régimen k con `e ≥ W(V') + k` | Probado sin computadora. Abierto: `ν_2 ≥ k` fuera del régimen k o sin esa cota |
| Teorema H en toda restricción de `PG(2,q)`, `q ≤ 4`: todo subconjunto `S` y todo `p ∈ S`, todo peso | Probado por cómputo exhaustivo (21.897.162 pares en `PG(2,4)`), condicional a `MT`. Ver [`RESULTADO_2`](teorema-h-recta-maxima/RESULTADO_2.md) |
| Teorema HC (criterio cerrado para `ν_2 ≥ k` en el régimen k) y Teorema HF (`p` fuera de toda recta máxima, `q_1 = 1`) | Probados sin computadora, cobertura parcial. La Conjetura F sigue abierta con (HM) y es falsa sin (HM) |
| Teorema HD (régimen k, cubre 5.886 de 5.969 casos) y Teorema HE (sin (HM), `h ≤ 1` y `q_1 ≤ 1` implican que D termina); catálogo `|N| ≤ 10` sin (HM) cubierto | Probados sin computadora (más 2 pares por traza). Abierto: `q_1 ≥ 2` sin (HM) y la Conjetura F fuera del régimen k. Ver [`RESULTADO_3`](teorema-h-recta-maxima/RESULTADO_3.md) |
| Teorema HG (Teorema H en toda grilla `q × q`) y Conjetura FA probada en tres casos que cubren el catálogo `|N| ≤ 10` | Probados sin computadora. Abierto: restricciones densas de `PG(2,q)` con `q ≥ 8` (Fase I de cinco rondas o más). Ver [`RESULTADO_4`](teorema-h-recta-maxima/RESULTADO_4.md) |
| Teorema DG (criterio cerrado sin simular rondas) y Teorema HP (Teorema H en `Π ∖ (ℓ ∪ ℓ' ∪ {y})` para todo plano proyectivo de orden `q ≥ 4`) | Probados sin computadora. DG cubre 854 de 854 restricciones densas al azar con `8 ≤ q ≤ 13`. Abierto: acotar los agujeros bajos de la torre desde la geometría. Ver [`RESULTADO_5`](teorema-h-recta-maxima/RESULTADO_5.md) |
| Teorema DD: Teorema H en todo `S ⊆ Π` con menos de `q/2` puntos faltantes, todo `p ∈ S`, todo plano proyectivo de orden `q ≥ 8` | Probado sin computadora (vía DG). Cubre el caso difícil (HM) con `ν_2 ≥ k`. Abierto: `c·q` faltantes con `c ≥ 1`. Ver [`RESULTADO_6`](teorema-h-recta-maxima/RESULTADO_6.md) |
| Teorema DC: Teorema H en todo `S ⊆ Π` con a lo sumo `c·q` puntos faltantes, todo `p ∈ S`, si `q ≥ 32c + 17` | Probado sin computadora (vía DG). Abierto: `q < 32c + 17` en general (la cota es grosera). Ver [`RESULTADO_7`](teorema-h-recta-maxima/RESULTADO_7.md) |
| Tres pesados (agente): Teoremas PC, F2 y R; catálogo `m ≤ 10` con hasta tres puntos de peso arbitrario (666.893 ternas) | Probado por cómputo, condicional a PC, F2 y R (cadenas o pilas halladas por cómputo). Nuevo para `m = 10`. No lo re-verifiqué por mi cuenta. Abierto: `PG(2,7)` completo. Ver [`tres-pesados`](tres-pesados/RESULTADO.md) |
| Ruta de giros locales (Conjetura A): ningún lema de giro local vale; contraejemplo exacto en Fano | Falso, probado por cómputo. Lema C (última etapa libre) probado. Ver [`giros`](giros/RESULTADO.md). Chequeé por mi cuenta el tipo del contraejemplo |
| **Teorema D (agente): toda geometría de 10 puntos admite una pila anidada para todo vector de pesos. Corolario D: Stanley vale en corrango 3 si `M*` tiene a lo sumo 10 clases paralelas, de cualquier tamaño** | **Probado por cómputo**, sin condiciones de cadenas. Fase 1: dominancia en 13.020.651.438 órbitas de órdenes (recta mayor ≤ 4). Fase 2: árboles de cortes en las 2.928 órbitas restantes. Recta mayor ≥ 5: ya probado en `revision/continuacion/nueve-completo`. Ver [`diez-clases`](diez-clases/RESULTADO.md) |
| Lema C de `diez-clases`: un árbol de cortes lineales con multiplicadores de Farkas por hoja da una pila anidada en todo peso de un orden | Probado sin computadora. Revisé la prueba: es correcta. No confundir con el Lema C de `giros` |
| Control propio del Teorema D | Verificador exacto propio (`control_coordinador_fase2.py`): 2.928 árboles, 17.296 hojas, 525.446 desigualdades, 0 errores; órbitas disjuntas, 108.022 órdenes. Búsqueda de dominancia propia: coincide con la fase 1 en 588 de 588 órdenes al azar, 29 de ellos aplazados. Multicomplejos explícitos: 14.640 vectores de pesos, 0 fallas. No repetí la fase 1 completa |
| Conjetura B en 10 puntos | Falsa en exactamente 2.928 órbitas de 10 geometrías (dos buscadores). Los 14.368 cortes de la fase 2 tienen coeficientes 0 y ±1 en los pesos. El 91 % compara a lo sumo 3 puntos contra a lo sumo 2. Ningún lado pasa de 5 puntos |
| **Teorema P11 (agente): `PG(2,3)` menos dos puntos admite una pila anidada para todo vector de pesos. Corolario P11: Stanley vale en corrango 3 si la simplificación de `M*` está en `PG(2,3)` con a lo sumo 11 puntos** | **Probado por cómputo**. Fase 1: dominancia en 484.195 de 554.400 órbitas. Fase 2a: Lema E en 12.232. Fase 2b: árboles del Lema C en las 57.973 restantes (923.557 hojas, 33.248.052 desigualdades). Tres verificadores independientes, 0 errores. Ver [`pg23`](pg23/RESULTADO.md) |
| Lema E de `pg23`: un tipo es anidado en todo el cono de su orden si cada corte nuevo tiene certificados `λ` para cada selección de formas | Probado sin computadora (Farkas). Lo revisé: es correcto |
| Lema EC: un tipo es anidado en toda una celda de un árbol si y solo si cada selección tiene `λ ≥ 0` no nulo y `μ ≥ 0` con `Σλφ − Σμh ≥ 0` | Probado sin computadora. La recíproca sale del teorema de Motzkin. Lo propuse; un agente lo implementó. Baja las hojas 13 % a 21 %, pero sube el tiempo. Ver [`pg23/ec`](pg23/ec/RESULTADO.md) |
| Árboles de `arbol_ec` frente a `arbol_pg`, en las mismas órbitas | Medición. `P12`: hojas −54 %, tiempo ÷32. `P13`: hojas −56 %, tiempo ÷102. La ganancia de tiempo viene de la ingeniería y de la regla de corte |
| Control propio de los árboles del Lema EC | Verificador propio, escrito sin leer el código del agente. 6.655 árboles de `P12` y `P13`, 0 errores, mismas cuentas que el agente. Errores sembrados en 8 clases; los cambios aceptados pasan un control con pesos concretos. `P12` completo: pendiente. Ver `pg23/ec/RESULTADO.md` §10 |
| Control propio del Teorema P11 | Control exacto propio de la fase 2a, sin leer los `λ` (Fourier-Motzkin): 12.232, 10.818 y 1.513 tipos, 0 errores. Repetí parte de la fase 2b y el modo lista: mismas cuentas. Revisé el `diff` del verificador 2b contra el mío. No repetí la fase 1 completa. Ver `pg23/RESULTADO.md` §9 |
| **Teorema P12 y Corolario P12: `PG(2,3)` menos un punto (`P12`) admite una pila anidada para todo vector de pesos; Stanley vale si la simplificación de `M*` está en `PG(2,3)` con a lo sumo 12 puntos** | **Probado por cómputo**. Fases 1 y 2a: 293.114 órbitas. Fase 2b (Lema EC): 815.686 árboles (815.681 con `arbol_ec` y 5 con `arbol_ec128`), 34.025.306 hojas, 1.492.224.598 desigualdades, profundidad máxima 56. Aprobado con `errores 0` por tres verificadores independientes (`verificar_ec.py`, `verificar_ec_b.py` y `control_coordinador_ec.py`), ambos `--lista` (`True`, 352.376.352 órdenes) y `control_numerico_ec.py` (23.302 escaleras en las 5 nuevas). Ver [`pg23/ec`](pg23/ec/RESULTADO.md) §11 |
| **Teoremas W1, W-U, W2 y corolarios (pelado en 3 ejes + D′, Antigravity): Teorema H sin computadora para `g_3 ≤ 3` (con o sin `(HM)`), para `(HM)` con `g_3 ≤ 4`, para todo espacio de rango 3 con rectas `≤ 5` (reemplaza el cómputo de `PG(2,4)` y `PG(2,3)`), y para todo `S ⊆ Π_q` con `m ≤ q + 2` faltantes (`q ≥ 2`); dos pesados cualesquiera en `Π_q` (`q ≥ 2`, sin computadora, reemplaza el cómputo `q ≤ 15`); tres pesados no colineales en `Π_q` (`q ≥ 4`) y `A_q` (`q ≥ 4`) con `max ≥ q − 1` (o `q − 2`) o `min ≤ 2`, cerrando todo triángulo de `PG(2,4)`, `AG(2,4)` y `AG(2,5)`** | **Probado sin computadora** (salvo `B**` de triángulos en `4 ≤ q ≤ 14` de `Π_q` y `4 ≤ q ≤ 9` de `A_q`, verificado en `control_resultado8.py`). 0 fallas en los 8 bloques de control (incluidos 105 multicomplejos 3D explícitos). Ver [`RESULTADO_8`](teorema-h-recta-maxima/RESULTADO_8.md) |
| **Teorema W-U4, Teorema HA3-5, Corolario W-U1c y Corolario W-U2b (sin computadora, Antigravity): Teorema H incondicional para `g_3 ≤ 4` (con y sin `(HM)`), para TODA matroide simple de rango 3 con rectas de a lo sumo 6 puntos (cierra los `2^{31} = 2.147.483.648` subconjuntos de `PG(2,5)` y reemplaza sin cómputo `F2(5)` y `F3(5)` de `R2`), y para todo `S ⊆ Π_q` con `m ≤ q + 3` faltantes (`q ≥ 2`)** | **Probado sin computadora** (`Lema G_F`, `Lema W-U-SinHM`, `Lema F2`, `Lema C-Sep`). Control independiente `control_resultado9.py`: 0 fallas en los 6 bloques (4.800 controles de `G_F`, 1.187 casos reales sin `(HM)`, `Lema C-Sep` exhaustivo, 35 reales + 50.000 tableros adversarios `HA3-5`, 26 ideales 3D puros explícitos y 1.200 casos `m = q + 3`). Ver [`RESULTADO_9`](teorema-h-recta-maxima/RESULTADO_9.md) |
| **Teoremas HA3-5b, HA3-6a, HA3-6b, Corolario W-U1d y Teorema W-U-DG (sin computadora, Antigravity): Teorema H para TODA matroide simple de rango 3 con rectas `≤ 7` (cierra las `2^{49} = 562.949.953.421.312` restricciones de `AG(2,7)` con y sin `(HM)`, todo plano afín de orden `≤ 7` y todo `S(2, 7, v)`), y para toda restricción no colineal `S ⊆ Π_q` con a lo sumo `m ≤ 2q − 1` puntos faltantes en todo plano proyectivo `Π_q` de orden `q ≥ 2` (sin umbral en `q`, cuadriplica `DD`)** | **Probado sin computadora** (`Lema C-Sep+`, `Lema F-Gen`, `Lema G` con `s = 2, 3, 4`, `Teorema W-U` + `Teorema DG`). Control independiente `control_resultado10.py`: 0 fallas en los 4 bloques (DP exacta `C-Sep+` + `3.618` estados de filas, `8.026` reales + `100.000` adversarios + `46.264` controles de `F-Gen`, `10` ideales 3D puros explícitos, `299.531` triplas `7 ≤ q ≤ 100` y `1.200` reales de `PG(2,7)`/`PG(2,11)` con `m = 2q − 1`). Ver [`RESULTADO_10`](teorema-h-recta-maxima/RESULTADO_10.md) |
| **Teoremas E1, E2, E3, E4 y Teorema L4 (caso ponderado general sin computadora, Antigravity): extensiones libres en posición general (`E1`, cierra `U_{3,m}` y toda extensión libre de `Teorema D` y `P12`) y sobre una recta (`E2`); Conjetura A literal para `|N ∖ L| ≤ 3` (`E3`) y para dos rectas `L_1 ∪ L_2` más `L_1 ∪ L_2 ∪ {z}` con `a(z) ≤ mín` (`E4`); y Conjetura de Stanley para TODA matroide simple de rango 3 de tamaño arbitrario `m` con `|N ∖ L| ≤ 4` y TODO vector de pesos `a ∈ Z_{≥1}^m` (`Teorema L4`: cierra en `m = 11` toda recta `≥ 7` y toda extensión libre de Fano/no-Fano sobre una recta)** | **Probado sin computadora** (pilas en 1 eje + `Lema Q-R` + `Teorema W2`). Control independiente `herramientas/control_resultado2.py`: 0 fallas en los 4 bloques (`150` `U_{3,m}`, `1.200` `E3`, `600` `E4`, `56.000` certificados `L4` en los 56 tipos combinatorios, y `19` ideales 3D puros explícitos cubriendo las 7 ramas de `L4`). Ver [`herramientas/RESULTADO_2.md`](herramientas/RESULTADO_2.md) |
| **Lema C4 y Teorema C4 (Conjetura A literal sin computadora para `L_1 ∪ L_2 ∪ {z}` con `|L_2 ∖ L_1| ≤ 4`, Antigravity): para toda matroide `N = L_1 ∪ L_2 ∪ {z}` de tamaño `|L_1|` arbitrario, `|L_2 ∖ L_1| ≤ 4` y TODO vector de pesos `a ∈ Z_{≥1}^m`, vale la Conjetura A literal (pila anidada en 1 eje). Elimina el límite en `a(z)` de `E4(2)` y cierra el caso `C4` de `|N ∖ L| = 5`** | **Probado sin computadora** (dualidad de aristas `\overline{D(X,Y)}^{\mathrm{rev}} \subseteq D(Y,X)`, construcción hacia atrás de `\sigma_s`, y `z`-primero `(S1-max)`). Control independiente `herramientas/control_resultado3.py`: 0 fallas (`4.096` digrafos, `30.000` instancias adversarias en las 4 ramas, y `12` ideales 3D puros explícitos frente a `H_N(y)` por `H1`). Ver [`herramientas/RESULTADO_3.md`](herramientas/RESULTADO_3.md) |
| **Modelo de fichas (Claude Fable 5.2, 2 de diciembre): Lema de cobertura, Lema de fichas, Teorema T y Teoremas G4 y G5.** Conjetura A literal para `N = L ∪ R` con `R` en posición general: sin fusiones para todo `|R|` (Teorema T), y con a lo sumo 2 fusiones para `|R| ≤ 7` (G4, G5, G6, G7). Una fusión es un punto de `L` sobre dos rectas de `R`. El criterio `(F)` no usa los pesos de `L` | **Probado sin computadora** (T, G4), **por tabla finita verificable a mano** (G5, 25 filas) y **por cómputo simbólico exacto** (G6 con 1.336 filas; G7 con 16.482 filas más 48 conos en 4 cámaras, cubiertas con z3 y con un simplex exacto). Control independiente `herramientas/control_resultado4.py`, escrito por un agente separado: `0` fallas en 7 bloques, con `210` ideales 3D explícitos en total. El Teorema L5 completo sigue abierto: faltan posición general con 3 a 5 fusiones, `C3a` y `C3b`. Ver [`herramientas/RESULTADO_4.md`](herramientas/RESULTADO_4.md) |
| **Teorema P13-Stanley y Corolario `PG(2,3)`: la conjetura de Stanley vale para `PG(2,3)` con todo vector de pesos, y en corrango 3 si la simplificación de `M*` es una restricción de `PG(2,3)`** (pelado en 3 ejes, 11D puro; corrida de Antigravity cerrada por Claude Fable 5.2 el 3 de diciembre) | **Probado por cómputo**. `10.080` árboles en 29 archivos, `27.155.177` hojas, `1.840.154.448` desigualdades, profundidad máxima `75`. `errores 0` en `verificar_w2.py` y en `control_coordinador_w2.py`; los dos programas no son independientes entre sí (auditoría, `pg23/w2` §7.4). Control independiente por muestreo: `464` de `464`. Los dos `--lista` dan `completo True` (`10.080` órbitas, `362.880` órdenes). `40` ideales 3D de `ronda4` y `21/21` negativos. Es Stanley en 3 ejes: la Conjetura A literal en `P13` sigue abierta. Ver [`pg23/w2`](pg23/w2/RESULTADO.md) §7 |

El Teorema D absorbe las filas de dos y tres pesados con `m ≤ 10`. Esas filas eran condicionales a MT, MA, F, PC, F2 y R.
Sus construcciones siguen útiles como métodos para `m ≥ 11`.

## 2. Diagnóstico del hueco

El problema abierto es uno solo: pesos arbitrarios sobre geometrías arbitrarias.
Toda prueba completa debe respetar tres hechos.

- **(F1) Dependencia de los pesos.** Fano y no-Fano no tienen un certificado válido para todos los pesos.
  Fuente: `avances-2026-11-29/ar-generico/RESULTADO.md`, Teorema 1. Lo reformulé en H5.
- **(F2) Conos superpuestos.** En diseños densos ningún certificado tiene un generador por recta con conos disjuntos.
  Fuente: `NOTAS_INVESTIGACION.md` §8 (PG(2,8) pide ocupar el 80 %). Hacen falta cancelaciones en la resolución.
- **(F3) Aritmética de las degeneraciones.** Los ideales iniciales dependen de la característica residual frente a los pesos.
  Fuente: `avances-2026-11-29/grobner/RESULTADO.md` y V1, V2. Además no alcanzan matroides no representables.

Consecuencia: la prueba debe ser combinatoria, depender de los pesos y admitir conos superpuestos.
Las pilas virtuales cumplen las tres condiciones. No dependen de la geometría: solo usan los datos numéricos.
Recomiendo concentrar el esfuerzo ahí.

## 3. Rutas, de la más a la menos prometedora

### Ruta 1: pilas virtuales ("Algoritmo D con pesos")

- El caso de pesos 1 ya está probado así (Teorema A, D′).
- Teorema MT reduce los puntos pesados sobre `L_0` al Algoritmo D en tableros perforados.
- Los agujeros del tablero son los saltos de torre `z_c(v) = Σ_i (g_i(v) − c)^+`.
- Teorema OD prueba la terminación con criterios de espaciado. El criterio falla en `AG(2,q) + u`, aunque D termina igual.

Pasos sugeridos:

1. **Teorema H general (un punto pesado).** Elegí `L_0` como recta máxima por el punto pesado `p` (tablero de `MT`).
   Ya probado: `p` en una recta máxima con `ν_2 < k` (Teorema HA). Falta `ν_2 ≥ k` y `p` fuera de toda recta máxima.
   La variante `TA` de [`punto-arriba`](punto-arriba/RESULTADO.md) permite `L_0 ∌ p`, pero no mejora el criterio OD en el catálogo.
   Obstáculo exacto: agujeros bajos agrupados cuando el segundo rayo de `p` es mucho más largo que el tercero (`OD` §5).
   No pruebes la terminación para agujeros arbitrarios. Usá la estructura de los saltos de una torre:
   - `z_1 > z_2 > … > z_h`, con `z_c − z_{c+1} = #{i : g_i ≥ c + 1}`;
   - `Σ_c z_c = Σ_i C(g_i, 2)`;
   - `z_1 = k − (d_p − 1)`.
   Meta: una versión del Lema 2 de D′ (`continuacion-2026-11-27/informe.md` §2.1) para ese tablero perforado.
   Si `p` no está en una recta máxima, compará primero con la cota (2) del Lema 1.
2. **Varios puntos pesados sobre `L_0`.** Mismo esquema con `ℳ = ⊔_v` saltos de `v` (Teorema MT).
3. **Puntos pesados fuera de `L_0`.** Pisos gruesos. El balance exacto entre partes finas y pisos gruesos está en `RESULTADO.md` §15 (regla M) y en `bicolor/TEOREMA_OF.md`.
   Herramienta nueva: H3 libera el peso de todo punto cuya clase queda en una punta.

### Ruta 2: Conjetura A por "giros" en el espacio de pesos (forma local refutada)

- Refutada en su forma local: ver [`giros`](giros/RESULTADO.md). Haría falta una regla global de elección de tipo.
- El Lema C de [`diez-clases`](diez-clases/RESULTADO.md) da esa regla global en 10 clases: un árbol de cortes `a(X) ≥ a(Y)` por orden.
  Los 2.928 árboles están en `diez-clases/fase2_certificados.jsonl.gz`. El mayor tiene 73 hojas.
  Sugerencia: estudiá qué comparaciones aparecen y qué tipo elige cada hoja. Buscá una regla que no dependa de enumerar órdenes.
- El Lema E de [`pg23`](pg23/RESULTADO.md) deja cambiar de testigo dentro del cono de un orden.
- **Lema EC** (probado; implementado en [`pg23/ec`](pg23/ec/RESULTADO.md)): juntá el Lema C y el Lema E.
  - Tomá una celda `K = {d ≥ 0 : h_j(d) ≥ 0}`, con las formas del camino del árbol.
  - Pedí, para cada corte nuevo y cada selección `σ`, números `λ ≥ 0` no nulos y `μ ≥ 0`.
  - Exigí `Σ_w λ_w φ_w − Σ_j μ_j h_j ≥ 0` en cada coeficiente.
  - Entonces el tipo es anidado en toda `K`. La prueba es la del Lema E, con `Σ_j μ_j h_j(d) ≥ 0`.
  - Por el teorema de Motzkin, la condición también es necesaria. Las hojas quedan mínimas.
  - El Lema C es el caso `λ = e_w` fijo. El Lema E es el caso sin formas de camino.
  - Medición: baja las hojas, pero cada hoja cuesta más. Falta una prueba del Lema EC más rápida dentro de la búsqueda.
- Observación sobre los centros de `P11` (`pg23/analisis_coordinador_centros.log`):
  - El buscador prueba los centros de más liviano a más pesado.
  - Aun así, el segundo centro es el punto más pesado en el 48,7 % de los tipos de la fase 1.
  - Tiene rango 0, 1 o 2 en el 89,3 %. Después de la etapa 2, el rango medio crece con la etapa.
  - No es una regla: solo el 1,7 % sigue el orden de pesos exacto desde la etapa 2.
  - Sugerencia: buscá una regla del tipo "primer centro libre, después pesados primero".
  - La clase cara de `P12` muestra lo mismo (`pg23/ec/analisis_coordinador_clase_cara.log`, 649.485 hojas):
    - el primer centro es el punto más liviano en el 47,2 % de las hojas;
    - los tres más pesados se borran casi siempre entre las etapas 1 y 5;
    - el resto final contiene a los tres más pesados solo en el 1,1 %. Guardar la recta pesada para el final no es la regla.

- Para un tipo de pila fijo, el conjunto de pesos anidados es un cono poliedral (Lema 4).
- El Teorema 3 da un tipo en la región de pesos de crecimiento rápido.
- Idea: mover los pesos en línea recta hasta el objetivo. En cada pared del cono, cambiar el tipo por un giro local.
- Giros candidatos: cambiar el orden de clases de una etapa; intercambiar dos borrados seguidos.
- Hace falta un lema de "ninguna pared es un callejón sin salida". No lo probé. Es una sugerencia.

### Ruta 3: Conjetura AR en forma literal

- Los arreglos deben depender de los pesos (F1). Los universales están refutados.
- Sigue abierto el caso `(Fano, 2^p)`. Probá primero arreglos con más rectas que puntos y masas repetidas.

### Ruta 4: ideales iniciales (no recomendada)

- V1 y V2 muestran que el primo residual útil depende de los pesos.
- Pendiente: `U_{3,5}` con pesos `(1,2,2,3,3)`. Si ningún primo da puro, la ruta queda bloqueada. Ver `valuativo/mixto_p*.log`.

## 4. Próximos pasos concretos, del menor al mayor esfuerzo

1. Revisar las pruebas cortas de H1 a H4 y de V1b. Cada una ocupa menos de una página.
2. Correr `python3 avances-2026-11-30/herramientas/cajas_actividad.py` y `python3 avances-2026-11-30/valuativo/verifica_u34.py`.
3. Revisar el Lema C de `diez-clases` y los dos verificadores de la fase 2. Son cortos.
4. Analizar los árboles de la fase 2: qué comparaciones de pesos deciden el tipo en las 10 geometrías con fallas de B.
5. Aplicar H3 a las pilas de los Teoremas 4 y 6 y a las pilas halladas por cómputo. Listar qué puntos quedan libres.
6. Atacar el Paso 1 de la Ruta 1 con la estructura de los saltos de torre.
7. Escribir el lema de giros de la Ruta 2 para Fano. Fano tiene 30 clases de órdenes de pesos (grupo de 168).
8. 11 clases: el método por órdenes cuesta unos 10⁷ segundos de núcleo (232.928 geometrías).
   Probá primero cubrir las geometrías con recta de 5 puntos o más por un argumento sin cómputo.
   En 10 puntos esas geometrías no tuvieron ninguna órbita aplazada. `PG(2,3)` menos dos puntos ya está probado.
9. ~~Terminar `P12`.~~ **Cerrado** ([`pg23/ec`](pg23/ec/RESULTADO.md) §11). Las 815.686 órbitas tienen certificado aprobado por `verificar_ec.py`, `verificar_ec_b.py` y `control_coordinador_ec.py` (`errores 0`), con ambos `--lista` en `True`. Los certificados quedan en `$W/f12` con sus SHA-256 en `pg23/ec/huellas.txt`.
10. `P13` (`PG(2,3)` completo): corrida completa en marcha mediante pelado en 3 ejes (`avances-2026-11-30/pg23/w2/correr_p13_w2.sh $W`, sesión independiente).
    - Reducción exacta de `1.108.800` a `10.080` órbitas 11D con `a(11), a(12) ≥ 1` libres (`|PGL(3,3)| = 5.616`, `|G_{0,10}| = 36`).
    - Cinco familias 11D (`W2-Y`, `W2-X`, `W2-Z`, `W3-X`, `W3-Z`) + Lema EC. Muestra sistemática `51/51` en 68 s (`2,16 s`/órbita, `0` errores en dos verificadores, `408` ideales 3D, `23/23` negativos). Proyección total: `~1,1 a 2,5 h`.
    - Al terminar `$W/w2/p13_listo.txt`, recoger `p13_*.ver`, `p13_*.coord`, `p13_lista_*.txt`, `p13_huellas.txt` y cerrar el Teorema P13-Stanley y el Corolario `PG(2,3)` en [`pg23/w2/RESULTADO.md`](pg23/w2/RESULTADO.md).
    - Nota: prueba la conjetura de Stanley para `PG(2,3)` por pilas en 3 ejes (`Teorema 1'`), no la Conjetura A literal (1 eje, que sigue con cota `≥ 219 h`).

## 5. Advertencias prácticas

- El entorno local tiene Python 3.12 con numpy, sympy, networkx y z3 5.4.1, y un compilador de C++17.
  El agente de diez clases instaló z3. Antes no estaba.
- `valuativo.py` usa fracciones exactas. Con valuaciones grandes se vuelve lento. Usá valuaciones en `[0, 3]` y pesos `w` chicos.
- Los cálculos pesados de esta sesión corrieron con la cola de la Mac (`cola.py`).
- Una Mac sin ventilador baja la frecuencia con carga sostenida. Las proyecciones de 2 minutos subestimaron `P12` en un 60 %.
- Los certificados grandes viven en el directorio temporal `$W`. Cada `huellas.txt` guarda sus SHA-256 y el comando que los regenera.
- Toda afirmación de este repositorio es de sistemas de IA. Tratá cada una como afirmación hasta revisarla.

## 6. Sesión del 2 de diciembre de 2026 (Claude Fable 5.2)

Ningún humano revisó esta sección.

### 6.1 Qué hice

- **Modelo de fichas** ([`herramientas/RESULTADO_4.md`](herramientas/RESULTADO_4.md)). Es la idea nueva de la sesión.
  - Lema de cobertura: el Lema 4 equivale a tapar cada clase grande por los dos lados.
  - Lema de fichas: criterio `(F)` para pilas `(P1)` de mismo orden. No usa los pesos de `L`.
  - Teorema T: `R` en posición general sin fusiones, para todo `|R|`.
  - Teoremas G4, G5, G6 y G7: a lo sumo 2 fusiones, con `|R| ≤ 7`.
  - Todo da la Conjetura A literal (1 eje), para todo `|L|` y todo peso.
- **Cubrimiento perezoso con z3** ([`../avances-2026-12-02/cubrimiento-z3/RESULTADO.md`](../avances-2026-12-02/cubrimiento-z3/RESULTADO.md)).
  - Cubre por cómputo el cuadrángulo tipo Fano, `K1` y `C4`. Sirve de control cruzado de los Teoremas L4 y C4.
  - No cierra las clases abiertas de `|N ∖ L| = 5`: los conos de W2 son chicos y z3 se vuelve lento.
- **`P13`**: escribí `pg23/w2/correr_p13_r4.sh` y lo dejé corriendo como vigía. Ver 6.3.

### 6.2 Qué NO logré

- El **Teorema L5** completo sigue abierto. Faltan: posición general con 3 a 5 fusiones, `C3a` y `C3b`.
  En esos casos la solución depende de los pesos de `L`. El modelo de fichas solo cubre una parte de las cámaras.
- No hay prueba de la **Conjetura G** (a lo sumo 2 fusiones, todo `|R|`). Un lema de inserción falla cuando una ficha aterriza en un punto de fusión.
- No avancé en el Teorema H general ni en el caso general de la conjetura.

### 6.3 Estado de `P13` al 2 de diciembre (superado: ver 7.3)

- `ronda3` seguía en marcha el 2 de diciembre a las 19:35: partes `r3_1`, `r3_4` y `r3_7` en `56`, `51` y `64` de `76`. Había 5 órbitas `SIN CERTIFICADO`.
- La Mac comparte la cola con trabajos de video con prioridad. Esos trabajos pausan `ronda3`.
- El vigía `correr_p13_r4.sh $W 4 300000` espera `$W/w2/p13_g3_fin_r3.txt`. Después:
  1. junta las órbitas sin certificado en `$W/w2/pendientes_r4.txt`;
  2. corre `ronda4` en `$W/w2/ronda4/r4_*.jsonl` con `HOJAS=300000` y los dos verificadores;
  3. espera `$W/w2/p13_g3_listo.txt` y corre los controles globales con `ronda4` incluida;
  4. deja `$W/w2/p13_r4_listo.txt`, `p13_r4_lista_a.txt`, `p13_r4_lista_coord.txt` y `p13_r4_huellas_final.txt`.
- No pisa ningún `.jsonl` existente.
- Para declarar el Teorema P13-Stanley hace falta: `errores 0` en todos los `.ver` y `.coord`, `completo True` en las dos listas y las huellas copiadas a `pg23/w2/huellas.txt`.
- Si `ronda4` deja órbitas sin certificado, probá `CORTE=0`, `2` o `3`, más hojas, o `SOLOG3=1`.

### 6.4 Próximos pasos sugeridos

1. Cerrar `P13` (6.3). Es el único resultado grande a un paso.
2. Para L5 por cómputo: hace falta un motor más fuerte. z3 se vuelve lento después de unos miles de conos, y un árbol de cortes simple con programación lineal produce 10 a 40 veces más piezas. Ver las mediciones en `cubrimiento-z3/RESULTADO.md` §5.
   Las reducciones R1, R2 y R3 de `cubrimiento-z3/RESULTADO.md` ya dejan el problema en una lista finita de configuraciones.
3. Para L5 sin computadora: usar el modelo de fichas para los casos sin dependencia de `L`, y separar el resto en "puntos de fusión livianos" (pilas con arena) y "dos puntos pesados" (W2 con los extremos pesados).
4. Probar la Conjetura G, o hallar un contraejemplo con `|R| = 8`.
5. Aplicar el Lema de fichas a geometrías de 11 puntos con una recta de 5 o más puntos. Sirve cuando `N ∖ L` está en posición general.

## 7. Sesión del 3 de diciembre de 2026 (Claude Fable 5.2)

Ningún humano revisó esta sección.

### 7.1 Arreglos tropicales con un haz

Nota: [`../avances-2026-12-02/tropical-lr/RESULTADO.md`](../avances-2026-12-02/tropical-lr/RESULTADO.md).

- Retomé los arreglos de rectas tropicales del 29 de noviembre (`avances-2026-11-29/arreglos`). Un arreglo da un ideal puro para todos los pesos a la vez.
- **Lema de cruce**: dos rectas tropicales en posición general se cortan a la altura `máx a + mín β`, con `β = b − a`.
- **Teorema HZ**: rectas tropicales en posición general más un haz de rectas horizontales cumplen `Φ_A = Φ_N`. La recta larga `L` es el haz.
- **Teorema HZ⁺**: lo mismo sobre una base cualquiera, con una fórmula incremental. Vale en las tres direcciones y con una recta de la base como cabeza del haz.
- **Corolarios, con todo peso y todo tamaño**:
  - todo subconjunto finito de una cónica real más una de sus tangentes;
  - dos rectas más un punto, `L_1 ∪ L_2 ∪ {z}`, con o sin el punto `L_1 ∩ L_2`;
  - siete de las 20 clases abiertas de `|N ∖ L| = 5`.
- Todo es Stanley en 3 ejes. No da la Conjetura A literal.
- Controles: `7.998` arreglos con `Φ_A = Φ_N` exacto, y un control independiente de un agente separado con `4.332` instancias. `0` fallas.
- **La prueba de HZ y de HZ⁺ no tiene revisión.** Encargué dos veces una revisión adversarial a otra IA. Las dos corridas se colgaron sin revisar ningún ítem.
  Una versión anterior de este traspaso decía que la revisión estaba en `tropical-lr/revision_HZ.md`. Era falso: ese archivo solo tenía el encabezado y lo borré.
  El control independiente de arriba comprueba las conclusiones en casos concretos. No comprueba la prueba general ni el paso a todo `|L|`.

### 7.2 Qué quedó abierto

- **Teorema L5**: quedan 13 clases. Son `gp5` 4, 5, 7, 8, 9, 10; `c3a` 3, 4, 6, 7, 8, 9; `c3b` 2 (nombres de `cubrimiento-z3`).
  Ninguna tiene arreglo tropical con `R` en posición general (z3 responde `unsat`). Todas tienen estructura cíclica: el paralelogramo es la suma en `Z_4` y el pentágono es la suma en `Z_5`.
  Para ellas hace falta un certificado que dependa de los pesos.
- Lectura general: los arreglos tropicales cubren las geometrías "ordenadas". Fano, no-Fano y las sumas cíclicas quedan fuera.
- Idea no probada para la clase `gp5` 4 (cuadrángulo tipo Fano más un punto `e` con rectas privadas): borrar `e` primero.
  La ventana pide que el primer punto borrado de `N ∖ e` sea el más pesado de `R ∖ e`, y que los anfitriones privados de `e` queden pegados a la clase de su punto.
- La Conjetura G y el caso general siguen como en la sección 6.

### 7.3 `PG(2,3)` completo: cerrado

- `ronda3` terminó el 2 de diciembre a las 21:17 con 5 órbitas sin certificado. `ronda4` (`HOJAS=300000`) las cerró el 3 de diciembre.
- Los 29 archivos de certificados pasan `verificar_w2.py` y `control_coordinador_w2.py` con `errores 0`.
- **Corrección:** primero escribí que eran dos verificadores independientes. Una auditoría mostró que no lo son: comparten arquitectura y la misma traducción de cada teorema.
  El único control independiente es el de la auditoría: `464` ideales armados desde las losas, sobre hojas de `4` órdenes canónicos. Ver `pg23/w2/RESULTADO.md` §7.4.
- **Pendiente principal de `P13`:** un segundo verificador independiente y una corrida total con él.
- Los dos `--lista` dan `completo True`: `10.080` órbitas canónicas y `362.880` órdenes.
- Las huellas SHA-256 están en `pg23/w2/huellas.txt`. Los certificados quedan en `$W/w2`.
- **Teorema P13-Stanley y Corolario `PG(2,3)`**: declarados en [`pg23/w2/RESULTADO.md`](pg23/w2/RESULTADO.md) §7.
- Detalle práctico: para no esperar al guion viejo, corrí los controles globales con `ronda4` incluida en archivos aparte (`$W/w2/*_ad.*`).
  El guion `correr_p13_g3.sh` (PID 6680) y el vigía `correr_p13_r4.sh` siguen su curso y repiten esos controles. No pisan nada.
- Sigue abierta la Conjetura A literal (1 eje) en `P13`.

### 7.4 Próximos pasos sugeridos

1. Las 13 clases abiertas de `|N ∖ L| = 5` (7.2). Empezá por `gp5` 4 con la idea de 7.2, o armá un motor de árboles de cortes con pilas `(P1)` o `(P2)` para la clase `gp5` 10 (pentágono, 10 puntos de base, simetría de orden 20).
2. Escribir la prueba de la Proposición H3 (tres haces más posición general) con HZ⁺ en sus tres formas. Sale el Teorema H de `arreglos` §7 sin "salvo detalles".
3. Censo: qué geometrías de 11 puntos son realizables con haces. Cada una queda cerrada para todo peso.
4. Conjetura G y caso general: sin cambios.

### 7.5 Lema de inserción y Conjetura G (3 de diciembre, tarde)

Nota: [`../avances-2026-12-02/insercion/RESULTADO.md`](../avances-2026-12-02/insercion/RESULTADO.md).

- **Lema INS**: un punto privado (sin rectas en fusiones) entra en una solución de `(F)` en su rango de peso, si la solución cumple una condición extra `(NA)`.
- **Teorema G1**: una fusión de dos rectas, todo `|R|`. Conjetura A literal.
- **Teorema G2**: a lo sumo 2 fusiones, cada una de dos rectas, todo `|R|`. Sale de INS, del Teorema del núcleo y de tablas para 7 núcleos.
- **Teorema D** (4 de diciembre): cualquier cantidad de fusiones de dos rectas sobre cuádruplas disjuntas, todo `|R|`. Ver 7.6 y 7.8.
- Es la Conjetura G de `herramientas/RESULTADO_4.md` para fusiones de dos rectas. Las fusiones de tres rectas siguen abiertas.

### 7.6 Qué respaldo tiene cada cosa. Leé esto antes de citar un resultado

Hoy corregí tres veces afirmaciones mías que decían más que la evidencia. Esta tabla es el estado exacto al escribirla.

| Resultado | Prueba escrita | Revisión de la prueba por otra IA | Control por cómputo independiente |
|---|---|---|---|
| Teorema P13-Stanley | Secciones 2 y 3 de `pg23/w2` (sesión anterior) | Sí: sin errores; un hueco de redacción en W2-3E | **Solo por muestreo**: 464 ideales en hojas de 4 órdenes, y después 31.592 hojas de los 10.080 árboles, 0 fallas (`auditoria_p13_total.log`). Los dos verificadores totales NO son independientes entre sí |
| Teoremas HZ y HZ⁺, corolarios | `tropical-lr` | Sí, en dos partes (`revision_HZ_A.md`, `revision_HZ_B.md`), por lectura y cuentas a mano. Sin errores. Un hueco de definición, reparado. Antes hubo dos intentos colgados | Sí, de las conclusiones: 4.332 casos. No de la prueba |
| Lema INS, Teorema G1 | `insercion` §2 y §3 | Sí: sin errores; correcciones aplicadas | Sí: 59.223 pilas armadas por el revisor |
| Lema de transporte, Teorema NUC | `insercion` §4 | Sí (`revision_NUC.md`): sin errores; correcciones aplicadas | Parcial: el verificador de tablas usó el transporte en 2.700 casos |
| Tablas de los 7 núcleos de pares | no aplica | no aplica | Sí: 1.401 filas y cobertura, por programa independiente |
| Teorema G2 | `insercion` §4, prueba por casos | Sí. Las piezas, antes. La prueba por casos y el transporte entre núcleos, el 4 de diciembre (`avances-2026-12-04/w2-fichas/revision_N_RP_G2.md`): correctos | Tablas: sí. Lista de 6 núcleos: confirmada por cuatro enumeraciones distintas |
| Núcleos con fusiones triples (14 núcleos de hasta 8 puntos) | no aplica | no aplica | Sí: 62.871 filas y las 9 cámaras sin fila, por programa independiente con búsqueda propia |
| Teorema D (fusiones de dos rectas disjuntas, cualquier cantidad) | `insercion/disjuntas_INFORME.md`, de otra IA | Sí (`insercion/revision_DISJ.md`), adversarial: sin errores. Una frase falsa, ya corregida. El revisor releyó las correcciones: bien aplicadas | Sí, del revisor, con la construcción implementada desde el texto: 5.000 casos al azar y 40.320 órdenes de `m = 2` |

Reglas que me dejo y te dejo.
- No escribas "independiente" sin comprobar que el segundo programa no comparte autor, arquitectura ni lectura de las condiciones.
- Un control que recibe las definiciones del autor verifica esas definiciones. No verifica que sean las correctas.
- Un informe de revisión cuenta cuando el revisor terminó. Un archivo con solo el encabezado no es una revisión.
- "Probado sin computadora" en estos textos significa "hay una prueba escrita". Decí siempre si alguien la revisó.

### 7.7 Trabajo en curso al escribir esta sección (sin resultado conocido)

- Las tres revisiones que estaban en curso terminaron y sus correcciones están aplicadas: `revision_HZ_A.md`, `revision_HZ_B.md` y `revision_NUC.md`. Ninguna halló errores matemáticos.
  Sí hallaron fallas en mis textos: una definición mal hecha en HZ, una frase falsa en INS, G1 mal enunciado, G2 sin prueba escrita y sin el caso sin fusiones, y una fila de L5T que decía "verificado a mano" sin estarlo.
- Búsqueda en 14 núcleos con fusiones triples y a lo sumo 8 puntos: terminada. 11 tienen fila insertable en toda cámara. **3 núcleos tienen 9 cámaras sin fila insertable.** Un solo buscador; falta verificación independiente. Ver `insercion/RESULTADO.md` §9.
- Fusiones de dos rectas disjuntas en cualquier cantidad: evidencia a favor con 2, 3 y 4 fusiones. Sin prueba. Es la extensión natural del Teorema G2.
- Si un archivo de revisión no existe o está incompleto, tratá ese ítem como no revisado.
- G2 ya está en el README, en el PR y en `herramientas/RESULTADO_4.md`, con su respaldo exacto.
- Pendiente principal de `P13`: un segundo verificador de verdad independiente y una corrida total (`pg23/w2/RESULTADO.md` §7.4).

### 7.8 En curso el 4 de diciembre por la mañana (sin resultado conocido al escribir)

Alan fijó el tope de consumo semanal en 75 %. Iba en 44 %.
Cuatro encargos a otras IA y una corrida. Si falta el archivo de salida o está incompleto, tratá el ítem como no hecho.

| Encargo | Archivo que debe dejar | Qué hacer con el resultado |
|---|---|---|
| Verificar las 14 tablas con fusiones triples y confirmar las 9 cámaras sin fila | `insercion/control_insercion.log` (sección nueva al final) | Si confirma, anotarlo en `insercion/RESULTADO.md` §9. Si refuta algo, corregir |
| Probar el caso de cualquier cantidad de fusiones disjuntas | `insercion/disjuntas_INFORME.md`, programas `disjuntas_ag_*` | Es investigación. Hacer revisar la prueba por otra IA antes de declararla |
| Extender el control independiente de `P13` a todos los árboles (**hecho**: 31.592 hojas de 10.080 árboles, 0 fallas) | `pg23/w2/auditoria_p13_total.py`; el agente deja el comando para la cola | Lanzar la corrida por la cola y anotar el resultado en `pg23/w2/RESULTADO.md` §7.4 |
| Insertar un punto privado en el cuadrángulo tipo Fano (clase `gp5` 4) | `insercion/gp5_4_INFORME.md`, programas `gp5_4_ag_*` | Es investigación. Verificar sus cuentas con otro programa antes de citarlas |
| Corrida: núcleos triples de 7 puntos más un punto privado | `insercion/correr_ampliados_k8.log` | Anotar cuántos órdenes quedan sin fila |

**Novedad del 4 de diciembre, sin revisar.** El encargo de fusiones disjuntas volvió con una afirmación fuerte: "Teorema D", cualquier cantidad de fusiones de dos rectas sobre cuádruplas disjuntas, todo peso, todo `|R|`.
Está en `insercion/disjuntas_INFORME.md`, con programas `disjuntas_ag_*`. El mismo agente escribió la prueba y los controles. **No es un teorema declarado.**
La revisión adversarial terminó (`insercion/revision_DISJ.md`): sin errores matemáticos. El revisor hizo además el control por cómputo con código propio, implementando la construcción solo desde el texto: 5.000 casos y los 40.320 órdenes de `m = 2`, 0 fallas. No hubo un verificador aparte.
Halló una frase falsa en el informe ("privados en cualquier momento"). El autor la corrigió junto con otras cinco imprecisiones; el informe las lista en su sección final. El Teorema D ya está en `insercion/RESULTADO.md` §9, en el README, en el PR y en `herramientas/RESULTADO_4.md`.

Resultado ya firme de esta mañana: el método de inserción falla en una cámara con dos fusiones triples solapadas, aun agregando un punto privado al núcleo (`insercion/RESULTADO.md` §9).

### 7.9 Sesión del 4 de diciembre de 2026 (Claude Fable 5.2): qué puntos de `L` importan

Nota principal: [`../avances-2026-12-04/w2-fichas/RESULTADO.md`](../avances-2026-12-04/w2-fichas/RESULTADO.md). Leé su tabla de estados antes de citar algo.
Tope de consumo fijado por Alan: 75 % semanal.

**Cierres del día.**
- Teorema D (fusiones de dos rectas disjuntas, cualquier cantidad): informe corregido y releído por el revisor. Ver 7.8.
- `P13`: el control independiente por muestreo recorrió los `10.080` árboles. `31.592` hojas, `0` fallas. Sigue siendo una muestra.
- Prueba por casos de G2 y Lema de transporte: revisados por otra IA. Correctos. Faltaba el argumento de la matriz `2 × 2`; ya está escrito.
- Núcleos triples ampliados de 8 puntos: `14` y `20` órdenes sin fila insertable. Agregar un punto privado no arregla ningún núcleo malo.
- Clase `gp5` 4: informe parcial de otra IA (`insercion/gp5_4_INFORME.md`), con Lemas QF, EU, EP y Teorema G. Cubre cerca del 87 % de sus instancias al azar. **Nadie revisó esas pruebas.**

**Resultados nuevos para `N = L ∪ R` con `R` en posición general.** Valen con cualquier patrón de fusiones, todo `|R|` y todo `|L|`.

| Resultado | Qué dice | Respaldo |
|---|---|---|
| Lema N | Con todas las posiciones presentes y pesos de `L` separados, `(P1)` en 1 eje equivale a `(F)` | Prueba revisada por otra IA: correcta. Control del revisor: `2.484` casos |
| Consecuencia NX | `gp5` 4 tiene pesos sin pila `(P1)`. La fila EV de su informe no vale como regla | Lema N más 16 instancias con dos buscadores exhaustivos. Tres de ellas, confirmadas por un tercer buscador independiente |
| Teorema RP | Puntos no libres de `L` con peso `≥ a(R) − máx a(r)`, salvo uno: pila en 1 eje que borra primero `L` | Prueba revisada: correcta. Controles: `7.000` pilas del revisor y `1.800` de un control independiente |
| Lema LD | Una clase que excede la ventana en 1 no pide nada | Revisada por otra IA: correcta |
| Teorema H2 | A lo sumo dos puntos de `L` con peso distinto de 1: pila `(P1)` con cualquier orden en el medio | Revisada por otra IA: correcta. Controles: `1.500` pilas propias y `3.000` del revisor |
| Teorema LU | Todas las posiciones presentes y todos los puntos de `L` del mismo peso: pila `(P1)` para todo `σ` | Revisada por otra IA: correcta. Controles: `800` pilas propias y `2.000` del revisor |
| Teorema RS | `L` liviano y pesos de `R` separados: pila `(P1)` | Revisada por otra IA: correcta. Control del revisor: `2.000` pilas |
| Lema de lados | Criterio suficiente que solo mira los puntos pesados de `L`. Interpola entre `(F)` y LD | Revisada por otra IA: correcta |
| Teorema HX | Todo punto de `L` pesa 1 o al menos `a(R)`, salvo a lo sumo dos: vale Stanley, por 3 ejes (H2 más pelado W1) | Revisada por otra IA: correcta. Control propio: `1.200` ideales completos, `0` fallas |
| Teorema CW y Teorema HX′ | Cadenas de pelado W1 por los ejes `x` y `z` sobre una pila H2, con condiciones de sumas prefijas. Si todo punto de `L` pesa 1 o al menos `ρ − 1`, salvo dos, vale Stanley. Incluye `R` unitario con `L` de peso cualquiera | Revisados por otra IA. CW: correcto. HX′: la primera versión definía mal `ρ`; corregido. Controles: más de `2.900` ideales propios y `2.600` del revisor, `0` fallas |
| Conjetura GP | Stanley para todo `N = L ∪ R` con `R` en posición general | **Solo evidencia**: `2.300` instancias de `gp5` 4 y `3.100` configuraciones generales con `k = 4` a `7`. Ninguna sin certificado, 7 sin decidir |

**Resultados negativos.** Un solo programa cada uno.
- Fichas con pelado W2 de puntos de fusión, sin pesos de `L`: no agregan ninguna cámara en `gp5` 4 a 10.
- Variante "dos finales" (borrar `L` antes de los dos últimos puntos de `R`): tampoco.
- Regla común: en una pila de mismo orden, una ficha no puede llegar a un extremo de `ω`.

**Lectura.** La dificultad de `N = L ∪ R` no está en las fusiones. Está en tener tres o más puntos de `L` con peso intermedio.
- Puntos de `L` de peso 1: son arena. No atan nada (LD).
- Todo `L` muy pesado: se borra primero (RP).
- Dos puntos de `L` de peso cualquiera y el resto de peso 1: siempre hay pila (H2).
- Tres puntos pesados y pesos de `R` sin solución de `(F)`: puede no haber pila `(P1)` (Lema N).

**Qué haría ahora, en orden.**
1. Probar la Conjetura GP (nota, §6.9). Los sondeos dicen que la familia CW más las pilas `(P1)` cubren todo. Falta el caso de tres o más puntos de `L` livianos pero no unitarios, con pesos de `R` grandes.
   - Camino A: probar la Conjetura RL (nota, §6.6) y usarla como base en lugar de H2, con puntos livianos en el medio.
   - Camino B: una base más general, el Lema de lados con `H` ordenado, más las dos cadenas de pelado. Programar esa búsqueda y repetir los sondeos sin el buscador exhaustivo.
   - Camino C, el más prometedor (nota, §6.10): cadenas con puntos pesados de `R` primero. Ya hay un buscador, `cadenas_wr.py` (familia CWR). En el régimen donde CW fallaba baja de 94 a 5 las instancias que dependen del buscador exhaustivo, sobre 600. Falta escribir el enunciado general como teorema, hacerlo revisar y admitir más de dos escalas.
   - Informe de otra IA sobre el hueco: `avances-2026-12-04/w2-fichas/gp_ag_INFORME.md` (Teoremas RS1 y CW′). Revisados por una tercera IA: correctos, con dos correcciones anotadas al principio del informe.
   - Corrida en curso al cerrar: `decidir_instancia.py` decide si esa instancia tiene pila `(P1)`. Registro: `decidir_instancia.log`, en la misma carpeta. Tope de 4 horas.
2. Los sondeos de CW ya cubren `R` con 4 a 7 puntos y fusiones de 3 rectas (`sondeo_general.py`). Falta ampliarlos a pesos grandes y a `k ≥ 8`.
3. Llevar la familia CW a `R` con ternas colineales (clases `C3a` y `C3b`). Ahí una clase puede tener dos fichas y falla el Lema de densidad.
4. Hacer revisar `insercion/gp5_4_INFORME.md`. Sus Lemas QF, EU y EP pueden salir del Lema de lados.
5. `P13`: sigue pendiente el segundo verificador total independiente.

**Ideas sin verificar**: nota, §7. Lema de mezcla con `(NA)` y `(ND)`; puntos libres en 3 ejes; arreglos tropicales numéricos.

### 7.10 Sesión del 5 de diciembre de 2026 (Claude Fable 5.2): pilas de recta fija

Nota: [`../avances-2026-12-04/w2-fichas/RESULTADO.md`](../avances-2026-12-04/w2-fichas/RESULTADO.md), secciones 6.11 a 6.16 y la tabla de estados. Ningún humano revisó nada de esto.

**Cierres.**
- La instancia sin decidir de 7.9 tiene pila `(P1)`: el buscador exhaustivo la halló en `1.520` s.
- La búsqueda de contraejemplos de otra IA (`caza_gp.log`) terminó: `4.500` instancias; `3.643` con CW, `852` con pila `(P1)` y 5 sin decidir. Las 5 tienen pila de recta fija. Queda `4.500` de `4.500`.
- Las 21 instancias de `pendientes_cwr.jsonl` tienen pila de recta fija.

**Resultados nuevos.**

| Resultado | Qué dice | Respaldo |
|---|---|---|
| Lema de núcleos | El Lema 4 vale si y solo si ningún corte de la etapa siguiente cae en el núcleo de una clase. El núcleo de `X` es `[izq(X) + 1, izq(X) + a(X) − δ − 1]` | Revisado por otra IA: correcto. Control exhaustivo del revisor hasta masa 11 |
| Pilas de recta fija | Pilas `(P1)` donde los puntos de `L` guardan un orden fijo `ω`. Criterio exacto de validez | Revisado: correcto. Programa `recta_fija.py` |
| Lema NI | `(F)` solo hace falta en los dos bordes de cada clase con exceso `≥ 2` | Revisado: correcto. `15.000` pares propios y `20.000` del revisor |
| Teorema γ | Si toda diferencia positiva entre sumas de pesos de `R` es `≥ a(L)`, toda pila de recta fija con `σ` decreciente vale, para todo `ω`. Incluye `R` empatado | Revisado: correcto y con hipótesis justa. `324.953` pilas del revisor |
| Teorema SEP | **Todo matroide simple de rango 3**: si cada recta por `p_s` que no pasa por `p_{s+1}` pesa a lo sumo `a(p_{s+1}) + 1` entre los puntos posteriores, hay pila en 1 eje. Es una variante del Teorema 3 (raíz) y del Corolario B2 (28 de noviembre), no un régimen nuevo | Revisado: correcto. `4.997` instancias del revisor en tres planos proyectivos |
| Conjetura RLω | Con `L` liviano hay pila de recta fija | **Solo evidencia**: `2.000` instancias con `k = 5` a `8` |
| Censo | Recta fija, CW o CWR alcanzan siempre, sin buscador exhaustivo | **Cómputo**: `3.400` instancias; `3.394` con recta fija, 6 con CW |

**Lectura.**
- Las pilas `(P1)` que hacían falta eran pilas de recta fija. El orden `ω` se halla con búsqueda local en milésimas de segundo. No hay regla conocida.
- La recta fija falla solo con puntos de `L` pesados y separados. Ahí sirve CW.
- El obstáculo para la recta fija son diferencias chicas entre sumas de pesos de fichas, menores que `a(L)` (Teorema γ y nota, §7).
- La definición de recta fija no usa la posición general. Con ternas colineales en `R`, la recta fija alcanza hasta `|R| = 5`; con más puntos hacen falta órdenes de clases libres.

**Qué haría ahora, en orden.**
1. Probar la Conjetura RLω (existencia de `ω` con `L` liviano). Herramientas: criterio exacto, Lema NI, "evento malo con flujos" y estructura de cebolla (nota, §7). Empezá por el régimen "cada punto de `R` pesa al menos `a(L)`".
2. Probar la dicotomía: si ningún `ω` sirve, hay certificado CW. El Lema N es un extremo.
3. Escribir CWR, o la familia unida CWω (pelar los puntos pesados de `L` y recta fija para el resto), como teorema.
4. Ternas colineales en `R`: llevar la recta fija y el Lema NI a clases con varias fichas (`recta_fija_pg23.py`).
5. Lo pendiente de 7.9: revisar `insercion/gp5_4_INFORME.md`; segundo verificador total de `P13`.

### 7.11 Teorema L5 por cómputo (5 de diciembre de 2026, Claude Fable 5.2)

Nota: [`../avances-2026-12-05/cubrimiento/RESULTADO.md`](../avances-2026-12-05/cubrimiento/RESULTADO.md). Ningún humano revisó nada de esto.

**Qué se obtuvo.** Teorema L5: si `N` tiene una recta `L` con a lo sumo 5 puntos fuera, vale la conjetura de Stanley para todo peso. Cierra las 13 clases abiertas de 7.6 y 7.9.
- Método: cubrimiento perezoso con z3, con la región **exacta** de validez de cada construcción (fórmula lineal con "o"), no un cono.
- Familias: pila de recta fija (1 eje) y cadenas de pelado W1 de puntos de `L` sobre una pila de recta fija (3 ejes, Teorema CW″).
- `24.116` cámaras, todas `unsat`. `333.248` construcciones. Dos horas de cómputo.
- Usa 3 ejes en algunas regiones: es Stanley, no la Conjetura A literal.
- **Control cruzado, no es nuevo:** el mismo método, con el Teorema H2 y un barrido más (`barrer_9puntos.py`, `90.931` corridas, todas `unsat`, con verificación independiente completa), vuelve a probar el caso de todo matroide con a lo sumo 9 puntos.
  Eso ya lo daba, y en 1 eje, el Teorema D del 30 de noviembre (hasta 10 puntos). Ojo: no lo presentes como resultado nuevo. Yo lo hice al principio y lo corregí.
  Lo nuevo del Teorema L5 es que `L` puede tener cualquier cantidad de puntos.

**Respaldo.**
| Pieza | Respaldo |
|---|---|
| Teorema CW″ (cadenas con `R` cualquiera) y Lema de puntos libres | Revisados por otra IA: correctos. `3.646` ideales completos del revisor, `3.031` con ternas colineales |
| Fórmulas de las regiones | Validación propia: `0` desacuerdos con el predicado numérico; `8.816` pilas y `392` ideales completos de 3 ejes; `810.000` puntos al azar cubiertos |
| Respuestas `unsat` y enumeración | Verificación independiente por otra IA, con programa propio: `unsat` repetido en las `24.116` cámaras; enumeración rehecha, no falta nada; `74.572` ideales completos por muestreo, `0` fallas |
| Dependencias | z3; Teorema W1 y Lema 4 de sesiones anteriores; programas escritos por IAs |

**Cómo reproducir.** Carpeta `avances-2026-12-05/cubrimiento/`: `barrer_gp5.py`, `barrer_rl.py` (barridos), `validar_rl.py` (validación propia), `empaquetar.py` (certificados), `huellas.txt` (SHA-256).

**Qué no cubre.**
- Seis o más puntos fuera de `L`. Solo una configuración: el hiperóvalo de `PG(2,4)` con una recta exterior. Un barrido completo con 6 puntos no es viable así (`14.578.423` configuraciones etiquetadas).
- El caso general de corrango 3 y la Conjetura GP para `|R| ≥ 6` siguen abiertos.

**Qué haría ahora.**
1. La verificación independiente terminó para todos los tipos. Falta una revisión humana.
2. Buscar la prueba sin computadora de la Conjetura GP. El cubrimiento dice que alcanzan dos familias: recta fija y cadenas sobre recta fija. Ver 7.10 y la nota de recta fija.
3. Escalar el cubrimiento: reducción "peso 0 = punto ausente" para las familias nuevas (hoy cada conjunto de anfitriones se cubre aparte) y un motor compilado. Con eso, `|R| = 6` pasa de 14,5 millones de corridas a 244.134 patrones completos.
4. **Motor general de pelado** (no empezado). Hoy las familias del cubrimiento solo pelan puntos de `L`. En `PG(2,3)` completo no alcanzan: hay que pelar puntos de `R` (nota del cubrimiento, §5).
   Idea: una construcción es una sucesión cualquiera de etapas (punto, eje, orden de clases). Su validez es W1 en cada etapa: la proyección de cada bloque posterior, corrida por los pesos intermedios, cabe en la escalera de la etapa.
   Para la etapa `i` alcanza mirar las etapas `j > i` hasta la primera con el mismo eje, inclusive. Un bloque de otro eje se proyecta en un rectángulo; uno del mismo eje, en su escalera.
   Cada condición es "existe un corte `l` con dos desigualdades lineales": la región es una fórmula con "y" y "o", igual que ahora. Sirve para cualquier matroide de rango 3.
   Primer objetivo: rehacer `PG(2,3)` (840 cámaras) con dos puntos de `R` pelados por `z` y `x` más una pila de recta fija. Sería una segunda prueba del Teorema P13-Stanley.
5. **Datos para la teoría** (nota del cubrimiento, §5): en posición general con 5 puntos, los 3 ejes hacen falta solo con 3 o más fusiones, y siempre alcanza con pelar un punto de `L`. Con 6 puntos (hiperóvalo) ya aparecen cadenas de 2 y 3.
6. Lo pendiente de 7.10.

**Corridas largas del 5 de diciembre** (terminadas).
- `sh correr_1eje_largo.sh` en `avances-2026-12-05/cubrimiento/`, lanzada por la cola con `nohup` y `caffeinate`. Registro: `cubrir_1eje_largo.log`.
- Qué hace: intenta cubrir las tres cámaras malas de `gp5` 4 solo con pilas de 1 eje, con tope de 3 horas por cámara. Ver la nota del cubrimiento, §8 ter.
- Cómo leerla: buscá "CUBIERTO en 1 eje" o "CORTADO por tope" en el registro. Si dice "SIN PILA DE 1 EJE HALLADA", anotá el punto de pesos: sería el primer candidato contra la Conjetura A literal en esa clase.
- Resultado final: la cámara `40123` cerró con `877` construcciones de 1 eje en 20 minutos. Las cámaras `01243` y `01234` se cortaron por el tope de 3 horas, con `2.912` y `2.745` construcciones. Nunca faltó una pila de 1 eje. La Conjetura A literal en esa clase sigue abierta.
- Si cierra alguna cámara, falta verificarla con un programa independiente antes de citarla.
- Segunda corrida en curso: `python3 cubrir_w2.py pg23m1 01234567 7200`, una cámara de `PG(2,3)` menos un punto (12 puntos; ya cerrado por el Teorema P12, ver la fila de la sección 1). Registro: `cubrir_w2_pg23m1.log`. Ver la nota del cubrimiento, §8 quater.
  Resultado: se detuvo en un punto sin construcción, después de `1.049` construcciones. No es contraejemplo: el Teorema P12 da una pila de 1 eje en ese punto. Solo mide el límite de las familias del cubrimiento. Ver la nota, §8 quater.

### 7.12 Pesos iguales en `R`: `(F)` como proceso de partículas (5 de diciembre de 2026, tarde, Claude Fable 5.2)

Nota: [`../avances-2026-12-05/homogeneo/RESULTADO.md`](../avances-2026-12-05/homogeneo/RESULTADO.md). Ningún humano revisó nada de esto.

**Qué hay.**
- Con todos los pesos de `R` iguales, la condición `(F)` del Lema de fichas no tiene números. Pide que los conjuntos de lugares ocupados de etapas seguidas se entrelacen (Proposición E).
- Eso equivale a un proceso de partículas con exclusión: cada lugar de `L` dispara una vez y hace saltar partículas hacia la derecha (Proposición P).
- Con pesos cualesquiera, `(F)` es el mismo proceso con paquetes y capacidades (Observación PQ). Es `(F)` reescrita.
- Si hay solución, la pila `(P1)` sirve para todo peso de `L`. Es la Conjetura A literal.
- **Teorema RH7 (por cómputo):** `R` en posición general con `|R| ≤ 7` y pesos iguales tiene pila `(P1)` para todo peso de `L`. Con `|R| ≤ 6`, un punto de `R` puede pesar distinto.
- Con 7 puntos, obligar un punto a ir primero falla en 105 casos de `69.311.473`. Todos tienen la misma forma (nota, §5). Son 10 clases de isomorfismo.
- En una de esas clases, con un punto de `R` más liviano que los otros seis, `(F)` no tiene solución con ningún orden. Con `L` pesado y separado no hay pila `(P1)` (Lema N). Es un patrón duro nuevo para probar familias de certificados: `homogeneo/esfuerzo_clase0.py`.
- **Conjetura HI:** vale para todo `|R|`. Evidencia hasta 14 puntos al azar y 18 puntos con estructura. Sin prueba.
- **Tres familias infinitas con HI probada** (otra IA): puntos de una parábola en progresión aritmética con la recta del infinito; polígono regular con la recta del infinito; `Z_2^n`. Ahí, con pesos de `R` iguales, hay pila `(P1)` para todo peso de `L` y todo tamaño.
- Con ternas colineales el entrelazado puede no existir: plano afín de orden 3 con la recta del infinito.

**Qué respaldo tiene cada cosa.**

| Pieza | Respaldo |
|---|---|
| Proposiciones E y P, Lemas I y D, Corolario D1 | Prueba escrita en la nota. Revisadas por otra IA (`homogeneo/revision_homogeneo_INFORME.md`): correctas; reparos de redacción, aplicados |
| Exhaustivo hasta 7 puntos | Programa propio (`particulas.py`, `exhaustivo7.py`). Repetido por el revisor con programas propios, uno en C++: mismos números, incluidos los 105 casos |
| Enunciado del Teorema RH7 | El revisor halló falsa una versión anterior ("salvo un punto" con 7 puntos). El enunciado actual ya lo excluye |
| Patrón de 7 puntos sin `(F)` | Hallado por el revisor y repetido con `homogeneo/paquetes.py`: un punto de peso `x < w` y seis de peso `w`; ningún orden cumple `(F)` |
| Pilas e ideales | `3.000` pilas con el verificador de otra IA; `2.124` ideales completos; `0` fallas. Control negativo: `800` de `1.000` fallan |
| Conjetura HI | Solo evidencia. Otra IA intentó probarla o refutarla (`homogeneo/prueba_HI_INFORME.md`): no salió ninguna de las dos cosas |
| Tres familias infinitas (sumas enteras, sumas en `Z_n`, `Z_2^n`) | Probadas por esa IA, con `σ` y `ω` explícitos. Revisadas por una tercera IA (`homogeneo/revision_familias_INFORME.md`): correctas, con reparos de redacción; control propio hasta `n = 200` |

**Prueba de esfuerzo de la Conjetura GP** (nota, §7 bis). `940` instancias densas con 6 y 7 puntos en `R`, incluido el patrón de 7 puntos sin `(F)`, con pesos de `L` livianos, medios, mixtos y separados: todas tienen pila de recta fija o cadena de pelado sobre recta fija. Ninguna sin certificado, ninguna cortada por tope. Con `L` separado aparece siempre la cadena.

**Lectura.**
- Es el primer resultado con pesos de `L` cualesquiera y cualquier patrón de fusiones para `|R| = 6` y `7`. Solo vale en la capa de pesos iguales de `R`.
- La dificultad nueva es elegir el orden `σ`: con 12 puntos un orden al azar casi nunca sirve, y la búsqueda dirigida siempre halló uno.
- Con pesos casi iguales el orden `σ` queda fijado por los pesos. Ahí `(F)` puede fallar aunque HI valga. HI no resuelve los casi empates.
- El proceso de paquetes es un lenguaje nuevo para `(F)` con pesos. Con el Lema N, decide la existencia de pilas `(P1)` cuando `L` es pesado y separado.

**Qué haría ahora.**
0. Leé `homogeneo/prueba_HI2_INFORME.md` (segundo intento, 6 de diciembre): HI vale si los pares fusionados forman un bosque; la versión para grafos cualesquiera es FALSA (contraejemplo de 6 vértices), no la uses como marco de inducción. Una tercera IA lo revisó (`homogeneo/revision_HI2_INFORME.md`): sin errores matemáticos.
1. Probar la Conjetura HI. Ideas en la nota, §9, y en `homogeneo/prueba_HI_INFORME.md` §8 y §9. Herramientas nuevas de ese informe: Lema U (un punto que tiene todos los lugares del siguiente va delante) y Lema J (unión de dos patrones). Conjetura chica abierta: con a lo sumo 2 pares fusionados por punto, todo orden sirve. Una forma equivalente: la matriz punto-lugar de "pares hacia atrás" es la matriz de sumas parciales de una matriz de signos alternantes.
2. Usar el proceso de paquetes para entender cuándo `(F)` falla con pesos distintos, y qué cadena de pelado lo arregla.
3. Extender el control exhaustivo a 8 puntos con un programa compilado. Con 7 tarda minutos.

### 7.13 Recta liviana: 1 eje con hasta 5 puntos fuera de `L` (5 de diciembre de 2026, noche, Claude Fable 5.2)

Nota: [`../avances-2026-12-05/recta-liviana/RESULTADO.md`](../avances-2026-12-05/recta-liviana/RESULTADO.md). Ningún humano revisó nada de esto.
Un **anfitrión** es un punto de `L` que está sobre una recta con dos o más puntos de `R`.

**Qué hay.** Mismo método que el Teorema L5 (cubrimiento exacto con z3), con una sola familia: pilas de recta fija. Todo es 1 eje: Conjetura A literal.
- **Teorema RL5:** `|N ∖ L| ≤ 5` y cada anfitrión pesa a lo sumo lo que cada punto de `R`. Hay pila de recta fija. Las `24.116` cámaras del Teorema L5 cierran, con ternas colineales incluidas.
- **Teorema RL4⁺:** `|N ∖ L| ≤ 4` y cada anfitrión pesa a lo sumo el segundo punto más pesado de `R`. Misma conclusión.
- **Teorema RL5g:** `R` en posición general con 5 puntos y cada anfitrión pesa a lo sumo el tercer punto más pesado de `R`. Misma conclusión.
- Con una terna colineal alcanza el cuarto punto más pesado. Entonces con 5 puntos, en todos los tipos, alcanza que cada anfitrión pese a lo sumo el segundo punto más liviano de `R`.
- **Regla explícita (otra IA, revisada por una tercera):** con 5 puntos en posición general y la hipótesis de RL5 alcanzan 8 construcciones por cámara dadas por una regla, sin búsqueda (`recta-liviana/regla_INFORME.md`). Con 6 a 8 puntos esa regla falla a veces.
- **Con 6 puntos:** `597` de `600` cámaras enteras de muestra cubiertas de forma exacta con la hipótesis de RL5; las otras 3 se cortaron por tiempo.
- **Las cotas son justas en este sentido:** con 5 puntos, "el segundo más pesado" falla (también en posición general) y "el más pesado" falla. Con una terna colineal falla "el tercero". Cada falla es una instancia sin pila de recta fija, con búsqueda completa.
- Prueba las Conjeturas RL y RLω de 7.10 para `|R| ≤ 5`.

**Qué respaldo tiene cada cosa.**

| Pieza | Respaldo |
|---|---|
| RL5 y RL4⁺ | Verificados con el verificador que otra IA escribió para el Teorema L5, sin cambios salvo la línea de la hipótesis: `unsat` en todos los certificados; mismas claves que el Teorema L5; `4.448` ideales completos en puntos al azar; `0` fallas |
| RL5g | Verificado igual, con el mismo verificador: `unsat` en los `13.850` certificados de `gp5` y `c3b`; `1.425` ideales completos; `0` fallas |
| Instancias sin pila de recta fija | Un programa cada una, búsqueda completa y corta |
| Revisión del texto y control directo del enunciado por otra IA | Hecha para RL5 y RL4⁺ (`recta-liviana/revision_liviana_INFORME.md`): lógica correcta; más de 13 millones de casos con búsqueda completa y motor propio, ninguno sin pila; `unsat` repetido con su propia fórmula en los `24.482` certificados. RL5g no tiene revisión de otra IA |

**Evidencia con más puntos.** Con la hipótesis de RL5 y 6, 7 u 8 puntos en posición general: `900` instancias, todas con pila de recta fija hallada enseguida. Con "el segundo más pesado": `34` de `900` sin pila hallada. Ver la nota, §6.

**Lectura.**
- Con hasta 5 puntos fuera de `L`, la Conjetura A literal ya vale en dos regímenes: anfitriones livianos (acá) y recta pesada (Teorema RP). Falta el medio.
- Sin la hipótesis, las mismas cámaras piden 3 ejes (Teorema L5), y con pilas de 1 eje generales dos cámaras no cerraron en 3 horas.
- El cubrimiento con `L` liviano es rápido: 7 construcciones por cámara. Con 6 puntos una cámara tarda unos 15 segundos.

### 7.14 Conjetura A literal con 5 puntos en posición general: falta una cámara (otra IA, 6 de diciembre de 2026)

Nota: [`../avances-2026-12-05/un-eje/RESULTADO.md`](../avances-2026-12-05/un-eje/RESULTADO.md), de Claude Opus 5.5. Ningún humano revisó nada de esto.
- Dos familias nuevas de pilas de 1 eje con pocos parámetros: "primero puntos de `L`, después recta fija" (LF) y "recta fija con puntos de `L` intercalados" (IR).
- **Primera ronda (revisada por otra IA):** de las `298` cámaras de `gp5` donde el Teorema L5 usó 3 ejes, `297` cierran en 1 eje, y también la cámara `175 40123`. Revisión: `un-eje/revision_uneje_INFORME.md` (`unsat` repetido con fórmula propia, `10.425` multicomplejos completos, sin errores de lógica).
- **Segunda ronda (sin revisión de otra IA; el agente se cortó dos veces por la red y no dio informe final):** según su `RESULTADO.md` §9, cerraron las dos cámaras que faltaban de las `298` y la `175 01234`. La `175 01243` no cerró en 5 horas, con `517` construcciones.
  `299` cámaras tienen además construcciones que se extienden a cualquier cantidad de puntos libres de `L` (su fila EXT). La `175 01234` no está en esa lista.
- **Estado en posición general con 5 puntos:** la Conjetura A literal queda abierta en una sola cámara, `gp5` 175 `01243`. Las demás cámaras de `gp5` ya tenían solo pilas de recta fija en el Teorema L5.
- **Ternas colineales, a medio hacer** (carpetas `un-eje/certs_ternas/` y `un-eje/certs_c3a/`): `c4`, `15` de `15` cámaras cerradas; `c3b`, `185` de `199` (las otras 14 cortadas por tope de 600 s); `c3a`, pocas decenas de `803` intentadas. El número exacto de `c3a` sale de `certs_c3a/resumen*.jsonl`. Nada de esto tiene verificación aparte.
  Corté la última corrida de `c3a` al cerrar la sesión, el 6 de diciembre. No queda ningún proceso corriendo.

**Qué haría ahora.**
0. Terminar 7.14: cerrar `gp5` 175 `01243`; hacer revisar la segunda ronda; terminar `c3a` y `c3b`; extender `175 01234` a puntos libres. Con eso queda la Conjetura A literal para todo `N` con a lo sumo 5 puntos fuera de `L`.
1. Barrido completo con 6 puntos en posición general y `L` liviano. Son `244.134` corridas si se usa "peso 0 = punto ausente", que para la recta fija es válido. Hace falta un programa compilado o varios días de cómputo.
2. Buscar la regla: qué estadístico de orden de `R` acota a los anfitriones con `k` puntos (segundo con 4, tercero con 5).
3. Probar la Conjetura RLω sin computadora. Dato nuevo: en el régimen liviano alcanzan pocas construcciones por cámara.

### 7.15 Sesión del 7 de diciembre de 2026 (Codex)

A pedido de Alan Daitch. Ningún humano revisó este texto. Este apartado actualiza las tareas de 7.14. El caso general de Stanley en corrango tres sigue abierto. [Índice del día](../avances-2026-12-07/RESULTADO.md).

| Afirmación | Alcance | Respaldo |
|---|---|---|
| [Conjetura A literal](../avances-2026-12-07/RESULTADO.md) con hasta cinco exteriores | Todo peso y toda geometría, en un eje. Incluye libres y anfitriones ausentes | L5 en sus cámaras de un eje, resultados de recta liviana y coberturas complementarias. Un segundo programa reconstruye contracciones por dependencia de ternas e inclusión de cajas. Ambos usan Z3 |
| [GP5](../avances-2026-12-07/gp5/RESULTADO.md) | 12.350 cámaras. Las 301 con D en el certificado anterior pasan a un eje | Revisión de §9, incluidas las 299 de la segunda ronda. Los dos cierres finales de 175 tienen 297 y 228 construcciones extensibles |
| [Ternas](../avances-2026-12-07/ternas/RESULTADO.md) | 9.900 cámaras de c3a, 1.500 de c3b y 160 de c4 | Catorce patrones completos. 50.300 construcciones. [Revisión, incluidos los rellenos unitarios de OM](../avances-2026-12-07/revision/INFORME.md). El patrón 148 dio 60/60 consultas insatisfacibles |
| [RL6](../avances-2026-12-07/rl6/TERNAS.md) | Anfitriones acotados por el mínimo exterior. Seis puntos, con o sin ternas, en un eje | 244.134 patrones en posición general y 344.737 con colinealidades. [Segundo censo y control de las uniones](../avances-2026-12-07/revision6/TERNAS.md). Seis casos de Pasch excluyen el orden fijo en un vector cada uno |
| [HI](../avances-2026-12-07/hi/RESULTADO.md) | Falsa con 54 puntos, en el sentido de existencia | Dos conteos y dos cálculos exactos para la cota de 54. Sin partición explícita |
| [RLω](../avances-2026-12-07/rlomega/RESULTADO.md) | Falsa aun con todos los pesos 2 en L y 3 en R | Prueba probabilística y [revisión](../avances-2026-12-07/rlomega/REVISION.md). El orden variable sigue sirviendo en esos casos |
| [Pesos iguales fuera](../avances-2026-12-07/iguales/RESULTADO.md) | A literal con R en posición general y cualquier tamaño | Prueba por rayos y unión al máximo. Lectura independiente y controles de cortes |
| [Dos excepciones arbitrarias](../avances-2026-12-07/virtual-extension/GENERAL.md) | Stanley con R en posición general, resto de peso común | Tabla virtual y una lista. [Revisión y 78 ideales reconstruidos](../avances-2026-12-07/virtual-extension/REVISION_GENERAL.md). Otra [lectura adversarial](../avances-2026-12-07/virtual-extension/ADVERSARIAL.md) |
| [Tres excepciones iguales de cualquier peso](../avances-2026-12-07/virtual-tres/RESULTADO.md) | Stanley con R en posición general, resto de peso común | [Prueba para pesos menores](../avances-2026-12-07/virtual-tres/REVISION_TRES.md), [1.153 ideales de una lista](../avances-2026-12-07/virtual-tres/REVISION_UNA.md), [control de dos listas](../avances-2026-12-07/virtual-tres/CONTROL_TRES.md) y [332 ideales de la última rama para pesos mayores](../avances-2026-12-07/virtual-tres/CONTROL_ORDINARIO.md) |
| [Cualquier cantidad de pesos](../avances-2026-12-07/por-peso/RESULTADO.md) | Stanley con R en posición general si cada anfitrión recibe un solo tipo de pesos de pareja. Hay un criterio más amplio por cuotas | [Revisión por otro método](../avances-2026-12-07/por-peso/REVISION.md). Ver también [tres pesos distintos](../avances-2026-12-07/distintas/RESULTADO.md) y [cuatro o más excepciones](../avances-2026-12-07/virtual-tres/CUATRO.md) |
| [H asintótica](../avances-2026-12-07/h-salto/ASINTOTICO.md) | Stanley en cualquier geometría suficientemente grande con una excepción y un peso común arbitrario | Prueba por tres regímenes. [Revisión de los límites y la dilatación](../avances-2026-12-07/h-salto/REVISION_GENERAL.md), [revisión de la rama rala y umbral para recta dominante](../avances-2026-12-07/h-salto/REVISION_RALO_GENERAL.md). Falta determinar un umbral general |
| [Varias excepciones](../avances-2026-12-07/h-salto/RECTA_LARGA.md) | Recta larga con dos exteriores arbitrarios o tres independientes, bajo cotas explícitas. Otros regímenes para dos excepciones | [Control de 12 ideales](../avances-2026-12-07/h-salto/CONTROL_RECTA_LARGA_INDEPENDIENTE.md). [Torres y densidad de planos](../avances-2026-12-07/h-salto/TORRES.md) y [revisión](../avances-2026-12-07/h-salto/REVISION_TORRES.md) |
| [Arcos](../avances-2026-12-07/h-salto/ARCO.md) y [recta más un exterior](../avances-2026-12-07/h-salto/STEINER_RECTA.md) | Stanley para cuatro puntos excepcionales arbitrarios en todo diseño de Steiner de pares, y para conjuntos mayores en esas dos posiciones | [316 pegados de arcos](../avances-2026-12-07/h-salto/REVISION_ARCO.md) y [control de la recta](../avances-2026-12-07/h-salto/informe_steiner_recta.md). Para tres puntos hay otra prueba con [176 ideales completos](../avances-2026-12-07/h-salto/CONTROL_TRI.md) |
| [Subsistemas](../avances-2026-12-07/h-salto/SUBSISTEMA.md) | Una cadena de subsistemas admite pesos distintos por capa y un núcleo con la cara de truncación | [Otra prueba de la serie y extensión a perfiles variables](../avances-2026-12-07/h-salto/REVISION_SUBSISTEMA.md). Control de 57 pegados |
| [Dos pesos cualesquiera](../avances-2026-12-07/dos-pesos-mixtos/RESULTADO.md) | Hasta dos puntos de cada color en las rectas mixtas. Sin cota en la cantidad de cuadrados | Dos lecturas por soportes y capacidad. [840 ideales y 40.937 tableros](../avances-2026-12-07/dos-pesos-mixtos/CUATRO.md). [Exceso impar y nueve ideales](../avances-2026-12-07/dos-pesos-mixtos/IMPARES.md) y [otra revisión del desperdicio de D′](../avances-2026-12-07/dos-pesos-mixtos/REVISION_IMPARES.md). Stanley en tres ejes |
| [Dos pesos exteriores separados](../avances-2026-12-07/dos-pesos-mixtos/GP.md) | Posición general con cota en L y reserva de columnas | [Lectura independiente y extensión](../avances-2026-12-07/dos-pesos-mixtos/REVISION_GP.md). 168 ideales completos |
| [Varios colores](../avances-2026-12-07/dos-pesos-mixtos/COLORES.md) | Inducción para ternas con mínimo repetido y algunos cruces | [Revisión de la cara que se conserva](../avances-2026-12-07/dos-pesos-mixtos/REVISION_COLORES.md) y 87 ideales |
| [Tres pesos](../avances-2026-12-07/dos-pesos-mixtos/ESCALONES.md) | Grupo mayor cerrado por rectas, bajo las hipótesis de base y ternas del teorema. Basta que el peso menor divida al intermedio | [Extremos y divisibilidad](../avances-2026-12-07/dos-pesos-mixtos/REVISION_ESCALONES.md), [paridad y capacidad](../avances-2026-12-07/dos-pesos-mixtos/REVISION_REPARTO.md) y 26 ideales finales |

Los recuentos de ideales son controles finitos de construcciones probadas mediante argumentos combinatorios. Los resultados de cobertura se apoyan en las consultas simbólicas, junto con los pasos de restricción y extensión. En las pilas virtuales se demuestra la igualdad de la serie por cuotas de parejas de cada peso de base. La Conjetura A literal exige las contracciones reales.

Las instrucciones de reproducción y los SHA-256 están en cada carpeta. Los archivos grandes de trabajo se conservan en `$W`. Referencias adicionales en el índice para CWR, los regímenes de recta pesada, las paredes no puras y la revisión de QF, EU, EP y G.
