# Revisión independiente de `avances-2026-11-29/algoritmo-t/RESULTADO.md`

Fecha: 29 de noviembre de 2026. Revisor: IA, con código propio (`rt_*.py`).
Leí el código del autor sólo para la construcción del espacio de 758 puntos (docstring de `rayos/hueco_td.py`). No lo usé para decidir.
`RY` abrevia `avances-2026-11-29/rayos/RESULTADO.md`. Rutas relativas a la carpeta base.

## Tabla de veredictos

| Enunciado | Veredicto | Control propio |
|---|---|---|
| Lema 28 (criterio (B″)) | probado salvo un detalle (D1) | prueba leída línea por línea; 0 fallas de T con (B″) en 1,87 millones de datos; 24.354 de ellos fuera de (B′) |
| Teorema 29 ((B″) con $L$ rayo mayor) | probado salvo el mismo detalle (D1) | hipótesis (N1)–(N3) rehechas desde el Lema 5 de `RY` |
| Corolario 30 (pares de 43 y 48 puntos) | probado | espacios reconstruidos; todas las cantidades coinciden; T, pared, pila e ideal verificados contra $h$ para $a=1,2$ |
| Lema 27 (rondas con $u_1<k$) | probado | desigualdad controlada en cada prefijo de cada corrida: 0 violaciones |
| Teorema 1′ (torres virtuales) | probado | ejemplo D7 verificado para $a=1..5$; 11.269 tableros virtuales con ideal igual a $h$ |
| Lema 1′ | probado (detalle D2 de redacción) | 52.213 pares (espacio, $g$): el criterio "si y sólo si" acierta en todos |
| Corolario 31 (758 puntos) | probado; el "salvo detalles" del autor se puede quitar (cuenta a mano abajo) | espacio reconstruido con código propio: todas las cifras coinciden |
| (B″) justo en el modelo numérico | confirmado | ejemplo del texto rehecho a mano; 763 datos exhaustivos con $e=$(B″)$-1$ y T falla |
| Sección 5 (no hay cota universal por este esquema) | confirmado | PG(2,q), $q\le13$: (B″) pide entre 1,19 y 1,56 veces $e$ para $q\ge4$ |

No encontré enunciados falsos ni huecos. No hallé un perfil con (N1)–(N3) y (B″) donde T falle.
No revisé el catálogo hasta 10 puntos ni la tabla de cobertura de las cazas de `pared` (sección 6). Son evidencia y quedan como tal.

## 1. Lema 28 y Teorema 29: lectura de la prueba

Leí la prueba contra los Lemas 6, 7, 8 y 25 y la identidad (I) de `RY`.

- Separación $D=U+W_1+D_2$. Es correcta. Los términos $u_0-u_1$ sólo aparecen en rondas regulares.
  $W_1$ del Lema 25 no incluye el término $u_0-u_1$ de la primera ronda. $U$ sí lo incluye. No hay doble cuenta.
- $U\le|C|$. $u_0-u_1=\min(k,f_p+p)-\min(k,f_p+p-1)$ vale 1 si y sólo si $u_1<k$. Correcto.
- $|C|^2\le\nu_1-1-k[q_1\ge1,\delta=0]$. En una ronda regular el nivel 1 está en el prefijo y paga $u_1$.
  Por el Lema 8 (con (N2) y (N3)) el nivel 1 conserva necesidad positiva en la ronda $t$.
  Si $q_1\ge1$ y $\delta=0$, la primera ronda paga $k$ en el nivel 1 y no está en $C$. Correcto.
- Cota de $D_2+X$. Es la cuenta del Lema 25 de `RY` sin el término $\lfloor k/2\rfloor$ y sin $W_1$.
  Los huecos y reservas de la primera ronda son $h+J-q_1$, con a lo sumo $q_1$ cargos cada uno.
  Las reservas posteriores suman $\binom{q_1}2-\binom p2$. Correcto. Hereda el detalle D3 de la revisión de `RY`.
- "Ninguna fila libre mide $k$". El argumento del Lema 7 usa $z\le J-p$ reservas. Vale: el nivel 1 sigue activo y no salió.
- Cierre. $\binom{m+1}2-\binom p2\le\binom{p+1}2-\binom p2=p\le q_1$. Da demanda ponderada $\le$ (B″)-margen $+1\le1<2$. Correcto.
- Teorema 29. Con $L$ rayo mayor, $h=g_2-1$ y $h+J-q_1+1=g_2+J-q_1$. (N3) con $v_i=\beta_i$: $1\le\beta_i\le\beta_{i-1}$ porque $E_J>0$. Correcto.
- Forma explícita de la primera ronda. Con $g_L\ge J+1$ hay al menos $J+1$ filas de longitud $k$. Entonces $u_i=k$ y $q_1=\#\{i:E_i\ge k\}$. Correcto.

### D1. $\kappa$ no está definido si $\nu_1=k$ (detalle)

Si $q_1\ge1$, $\delta=0$ y $\nu_1=k$, el radicando vale $-1$.
En ese caso $q_1=1$: el nivel 2 tiene $\nu_2<k=u_2$. Tras la primera ronda el nivel 1 tiene necesidad 0.
Por el Lema 8 todas las necesidades son 0 y T termina. Cualquier $\kappa\ge0$ sirve. Arreglo: poner $\kappa=0$ si el radicando es negativo.

### Controles numéricos del Lema 28 (generadores propios)

- `rt_control28.py` (`rt_control28.log`), dos modos, 60 s cada uno: 460.747 datos con (N1)–(N3).
  0 fallas de T con (B″). Entre las fallas, el mayor margen $e-$(B″) es $-1$.
  En cada estado de falla con $q_1\ge1$ controlé cada paso de la prueba: nivel 1 con necesidad, $U\le|C|\le\kappa$, cota de $D_2+X$, ninguna fila libre de longitud $k$, área libre $=\binom{m+1}2+X$. 0 violaciones.
- `rt_exhaustivo28.py` (`rt_exhaustivo28.log`): todos los datos con $k\le8$ y $\nu_1\le2{,}5k+2$, y parte de $k=9$. 882.642 datos.
  267.553 con $q_1\ge1$ y (B″); 31.519 con margen $\le1$. 0 fallas. 763 fallas con $e=$(B″)$-1$.
- `rt_borde28.py` (`rt_borde28.log`): búsqueda dirigida con $e$ chico, 200 s. 24.354 datos con $q_1\ge1$, (B″) y sin (B′).
  15.144 de ellos con margen $\le2$. 0 fallas; cadenas con (C1) y (C2) en todos.
- Ejemplo de ajuste del texto ($k=4$, una fila de longitud $k$, $Z=\{1\}$, $\nu=(4)$), rehecho a mano.
  Filas 4, 3, 2; $e=1$; $u_1=3$, $q_1=1$, $\delta=1$, $W_1=0$, $\kappa=\min(2,\lfloor\sqrt3\rfloor)=1$.
  (B″) pide 2. Queda una fila para la ronda 2, que pide dos. T falla. Correcto.

## 2. Corolario 30: reconstrucción propia

Programa: `rt_duros.py` (biblioteca `rt_lib.py`). Registro: `rt_duros.log`.

- Par de 43. Lo construí en PG(2,8) sobre GF(8) = GF(2)[x]/(x³+x+1).
  Marco: p = (0:0:1), A = (1:0:0), B = (0:1:0), C = (1:1:1). Rectas pA, pB, pC, AB, BC, CA enteras.
  Da 43 puntos. Controlé que las trazas forman un espacio lineal.
- Par de 48. Tomé las rectas del registro `pared/registros/caza_union_52_resisten.json`.
  Completé las rectas de dos puntos. Controlé que es un espacio lineal. Todo lo demás lo calculé yo.
  No controlé que el par de 48 se sumerja en PG(2,8). La conjetura no lo necesita.
- El par de 43 del registro tiene el mismo perfil que mi construcción. Corrí los dos.

| Cantidad | Par 43 (texto) | Par 43 (mío) | Par 48 (texto) | Par 48 (mío) |
|---|---|---|---|---|
| Rayos | 8,8,8,3⁶ | igual | 8⁴,3⁵ | igual |
| Exteriores | 9:3, 6:24, 5:18, 4:18, 3:1 | igual | 9:2, 8:1, 7:12, 6:28, 5:14, 4:7 | igual |
| $E$ | (208,144,81,36,9,6,3) | igual | (248,184,120,63,20,5,2) | igual |
| $k$, $h$, $J$ | 34, 7, 7 | igual | 39, 7, 7 | igual |
| $Z$ | {26,18,10,8,6,4,2} | igual | {3,6,9,12,15,23,31} | igual |
| (N1), (N2), (N3) | sí | sí | sí | sí |
| Área $=2E_1+E_2+\dots+e$ | – | 759 = 759 | – | 954 = 954 |
| $q_1$, $W_1$, $\delta$ | 4, 1, 0 | igual | 4, 0, 0 | igual |
| $\kappa$ | 13 | 13 | 14 | 14 |
| (B″) pide / $e$ | 63 / 64 | 63 / 64 | 63 / 64 | 63 / 64 |
| (B′) pide | 68 | 68 | 69 | 69 |
| T: rondas, desperdicio | 8, 10 | 8, 10 | 9, 16 | 9, 16 |
| Niveles activos por ronda | 7,4,3,2,2,1,1,1 | igual | 7,4,3,3,2,2,1,1,1 | igual |

T propio termina en los dos. Controlé (C1) y (C2) aparte de la asignación de filas.
Armé la pared del Lema 4 con construcción propia y controlé (P1), (P2) y (P3).
Armé la pila del Teorema 1 y su ideal. Para $a=1$ y $a=2$: cerrado, puro de grado $n-3$ y función de Hilbert igual a $h$.
$h$ sale de contar conjuntos generadores con inclusión y exclusión por rectas (`h_dual`).
`rt_test_h.py` lo compara con enumeración directa: 180 casos, 0 discrepancias.
Con torres virtuales $g\in\{1,2,3,5\}$ también termina T y el ideal coincide con $h$ para $a=1$ (`rt_virtual.log`).

## 3. Lema 27

Prueba correcta. Detalle de lectura: "las filas de índice mayor que $p$ miden menos que $f_p$" usa que las longitudes menores que $k$ son distintas y $f_p<k$.
Las filas libres son a lo sumo $(p+1)+(f_p-1)=u_1+1$. Cada ronda regular retira $f_0,\dots,f_q$, con $q\ge1$.
Control: en cada corrida de `rt_control28.py` y en cada prefijo de rondas, $|C|^2\le\sum_C u_1$. 0 violaciones.

## 4. Teorema 1′ y Lema 1′

**Teorema 1′.** Rehice el conteo (C). La masa final es $n-k=a+g$.
Para $\mu\ge a$ el aporte es $\#\{i:g_i>\mu-a\}-[g>\mu-a]$: la multiplicidad de $\mu-a$ en el multiconjunto. Correcto.
Las ventanas sólo usan (P2). (P1) y $j_k\le g-1$ dan $H_k\ge1$. Correcto.

**Lema 1′.** $z_u-z_{u+1}=\#\{i:g_i\ge u+1\}-[g\ge u+1]\ge0$, porque $g\le g_1$. Entonces $z$ no crece.
De ahí $\#\{s:j_s\ge c\}=z_c$, el multiconjunto correcto. La torre baja de a uno si y sólo si los $z_u$ son distintos.
Si $g_2<g<g_1$, se repite el valor $g_1-g$ en $u=g_2,\dots,g$. Con $g\le g_2$ o $g=g_1$ las diferencias son positivas.
Además $j_k=0$ porque $z_1=k-t+1<k$. Área: rehice la cuenta, da $\binom W2-\sum_i\binom{g_i}2$. Correcto.

### D2. Dos enunciados distintos en el Lema 1′ (redacción)

La tabla de estados dice "la torre virtual existe". El lema dice "la torre por capas baja de a uno".
La prueba da las dos cosas. Para $g_2<g<g_1$ el valor $g-1$ falta en el multiconjunto. Ninguna torre que baje de a uno llega a $j_k\le g-1$.
Conviene enunciar las dos afirmaciones.

Control (`rt_virtual.py`, `rt_virtual.log`). Subconjuntos al azar de PG(2,8) con 5 a 13 puntos y sesgo a rectas enteras por $p$.
52.213 pares (espacio, $g$). El criterio del Lema 1′ coincide con la torre por capas en todos.
En los 8.250 sin torre, el valor $g-1$ falta. Área y filas correctas en todos.
T termina en los 43.963 con torre. El ideal coincide con $h$ para $a=1,2$ en todos, 11.269 de ellos con $g$ virtual.
Ejemplo D7 de la revisión de `RY` ($g=1$): ideal igual a $h$ para $a=1,\dots,5$.

## 5. Corolario 31

Programa: `rt_758.py` (`rt_758.log`). Reimplementé la construcción $TD(20,37)$ con $c_1=14$ y $c_2=3$. Controlé que es un espacio lineal.
Perfil: rayos $37^{20}$, $1^{17}$; exteriores 34: 1, 23: 1, 22: 42, 21: 528, 20: 797. $e=1.369$.
$k=720$, $h=36$, $J=32$, $E_1=25.271$, (N1) y (N2) sí. $q_1=18$, $W_1=1$, $\delta=0$, $\kappa=156$. (B″) pide 1.227. (B′) pide 1.432. Coinciden.
T propio termina (93 rondas). Cadenas con (C1) y (C2).

Cuenta a mano de $W_1$. $Z$ son los múltiplos de 19 hasta 684. $g_L=37\ge J+1$, luego $u_i=k$.
Para $i\ge18$: $E_i=(33-i)+(22-i)^++42(21-i)^++528(20-i)^++797(19-i)^+$.
Da $E_{18}=1.998\ge720$, $E_{19}=629$, $E_{20}=57$, $E_{21}=13$, $E_{22}=11$, $E_{23},\dots,E_{32}=10,\dots,1$.
Entonces $q_1=18$. 629 es fila libre. 57 $=3\cdot19$ es hueco: toma 58. Los demás son libres y distintos. $W_1=1$.
Con esto el corolario queda probado a mano, sin depender del programa.

Familia: controlé los cuatro espacios simples con $s=3$ ($g=7,11,13,17$). Cumplen (B″) y T termina.
No controlé los tres espacios dobles de la tabla de `RY` sección 12.

## 6. Sección 5

`rt_planos.py` (`rt_planos.log`). PG(2,q) con $L$ rayo: $q_1=J=q-1$, $W_1=0$.
(B″) pide 8, 19, 33, 71, 95, 122, 186, 264 para $q=3,4,5,7,8,9,11,13$, con $e=q^2$. El cociente sube hacia 1,5. T termina en todos.
La lectura del texto es correcta: el esquema de cargos no da una cota universal. Para $q=3$ (B″) sí vale.

## 7. Programas

Todos en `revision/continuacion/algoritmo-t-29/`. Un hilo, menos de 3 minutos cada uno.

| Programa | Qué hace | Registro |
|---|---|---|
| `rt_lib.py` | PG(2,8), perfil, torre real o virtual, T, (C1)–(C2), primera ronda, (B′), (B″), pared del Lema 4, ideal, $h$ por dos vías | – |
| `rt_test_h.py` | `h_dual` contra enumeración directa | `rt_test_h.log` |
| `rt_duros.py` | Corolario 30 completo | `rt_duros.log` |
| `rt_control28.py` | Lemas 27 y 28 al azar; pasos de la prueba en cada falla | `rt_control28.log` |
| `rt_exhaustivo28.py` | Lema 28 exhaustivo con $k$ chico | `rt_exhaustivo28.log` |
| `rt_borde28.py` | Lema 28: búsqueda dirigida fuera de (B′) | `rt_borde28.log` |
| `rt_virtual.py` | Teorema 1′, Lema 1′, ejemplo D7, pares duros con $g$ virtual | `rt_virtual.log` |
| `rt_758.py` | Corolario 31 y familia simple con $s=3$ | `rt_758.log` |
| `rt_planos.py` | Sección 5 en PG(2,q) | `rt_planos.log` |
