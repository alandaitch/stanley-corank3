# Revisión de INDUCCION.md

11 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [INDUCCION.md](INDUCCION.md) en su versión de 172 líneas. Su SHA-1 empieza con `3e0a1b0f`. Los números de línea remiten a esa versión. Revisé también [segmentos/induccion.py](segmentos/induccion.py), de 407 líneas. Su SHA-1 empieza con `1feec980`. Llamo probado a lo que tiene prueba a mano. Llamo comprobado a lo que sale de un cómputo finito. La §10 cubre la ronda 2: la base por bloques y el Teorema 4 con $m \le 8$.

## 1. Qué leí

- [INDUCCION.md](INDUCCION.md), entera.
- [MEZCLA.md](MEZCLA.md): §1 y §3 a §7.
- [TRES_MAS_UNO.md](TRES_MAS_UNO.md): §1, el Lema 2 y §3.
- [segmentos/induccion.py](segmentos/induccion.py), entero.
- [segmentos/mezcla.py](segmentos/mezcla.py): `grilla`, `verifica_grilla`, `verifica_conteo`, `relajado_q` y `controlar_configuracion`.
- Los registros `segmentos/induccion_*.log`.

Escribí mi verificador desde MEZCLA, §1, y desde INDUCCION, §1. Usé el código del autor solo como caja negra, para cruces. `mezcla.py` cambió durante la revisión: perdió el modo `controla`. Las funciones que usa INDUCCION no cambiaron.

**Cambios durante el cierre.** Al cerrar esta revisión cambiaron INDUCCION.md, `induccion.py` y tres registros del autor. Los cambios aplican arreglos propuestos aquí. Esta revisión remite a las versiones `3e0a1b0f` y `1feec980`. No revisé las versiones nuevas.

## 2. Dictamen

**El Teorema 4 está probado.** Su prueba usa tres resultados de otras notas:

- el marco de MEZCLA, §1: una cuadrícula válida da Stanley;
- el Lema 5 de MEZCLA;
- D′, para $G_T^0$.

Leí la prueba del Lema 5 y no hallé fallas. No revisé el marco ni D′. Otra revisión cubre MEZCLA. Mi control de punta a punta comprueba los dos primeros en cada ideal (§5). Para $G_T^0$ no uso D′: busco un ideal puro propio.

Los Lemas 1, 2 y 3 son correctos. Revisé cada paso a mano. La base es un cómputo finito. La reproduje con un programa propio, sin el código del autor. Mi búsqueda halla cuadrícula para los 175.748 vectores de la base. Mi verificador aprobó además los 175.748 testigos del autor.

No hallé errores graves. Hallé cinco problemas menores (M1 a M5) y nueve observaciones (O1 a O9). Ninguno cambia el dictamen. La ronda 2 extiende el dictamen a $m \le 8$ (§10).

| afirmación | dictamen | base |
|---|---|---|
| Lema 1 (§1) | correcto; ver O3 | probado; 20.000 configuraciones al azar con $2 \le m \le 10$ |
| Lema 2 (§2) | correcto; ver O2 | probado; 280.624 cuadrículas relajadas, todas las de doce tamaños |
| Lema 3 (§3) | correcto | probado; fuerza bruta con $m \in \{2, 7, 8, 9, 10, 12\}$ |
| Teorema 4 (§4) | probado; ver M1 | base reproducida; 162 ideales de punta a punta |
| Tabla de la base (§4) | reproducida | mismas cifras con mi región y mi búsqueda |
| Controles del paso (§4) | reproducidos | mismas cifras; mi verificador aprueba las cuadrículas del autor; ver O4 y O7 |
| Línea 13: "contiene los Teoremas 7 y 8" | inexacta | M2 |
| §5: columnas, `sin_d`, `cono` y ejemplos | reproducidos | M3, O5 y O6 |
| Código y registros | tres detalles | M4, M5 y O9 |
| Estilo | siete frases de más de 15 palabras | O8 |

## 3. Las pruebas

### Lema 1

Probado. Cada cota cuenta incidencias en un espacio lineal.

- (a) Sea $n = 3$. Entonces $Q$ está en la recta $(3,1)$. Una recta $(2,2)$ compartiría con ella dos puntos de $Q$. Es absurdo.
- (b) Una recta $(2,2)$ o $(1,2)$ tiene un solo par de $T$. Dos rectas distintas no comparten pares.
- (c) Por $q \in Q$, las rectas $(2,2)$ y $(1,2)$ son disjuntas en $T$. Cada una usa dos puntos de $T$. Al sumar sobre $q$, una $(2,2)$ cuenta dos veces. Una $(1,2)$ cuenta una vez.
- (d) Las rectas reparten los pares de $Q$.
- (e) Las rectas reparten los pares de $Q \times T$.
- (f) Las rectas por $t$ son disjuntas fuera de $t$. Así $3h_{3,t} + 2c_t + 2h_t + v_t \le n$. Cada recta $(2,2)$ o $(1,2)$ por $t$ tiene otro punto de $T$. Ese punto cambia de recta a recta. Así los $c_t$ y $v_t$ son admisibles para $h_3^{\max}$. Vale $h_{3,t} \le \lfloor (n - 2c_t - v_t)/3 \rfloor$. La suma sobre $t$ da $H_3 \le h_3^{\max}$.

$h_3^{\max}$ es una cota válida. El programa la calcula bien. `induccion.h3max` coincide con una fuerza bruta propia sobre multiconjuntos. Lo comprobé en 7.582 triples $(n, C, V)$, con $m \le 6$ y $n \le 20$.

Comprobé el lema en 20.000 configuraciones al azar. Tienen $2 \le m \le 10$ y $4 \le n \le 30$. Todas caen en la región. Cada cota se alcanza con igualdad en alguna configuración:

| cota | (b) | (c) | (d) | (e) | (f) |
|---|---|---|---|---|---|
| configuraciones con igualdad | 2.185 | 24 | 1.218 | 24 | 111 |

### Lema 2

Probado. Revisé alturas, (R1), (R2), pureza, (R3′), (R4), (R5) y conteo.

- Las celdas viejas conservan altura, vecinos y causa de pureza.
- La vieja columna $j$ pasa a la columna $j + k$ de $n + k$. Así $n - 3$ pasa a $(n + k) - 3$. Los casos borde quedan iguales.
- Las celdas nuevas tienen altura $\ge nw$.
- Cada bloque cumple (R1) y (R2) por dentro y con $G$.
- La fila de abajo del bloque lleva $2w$, $w$ y $0$: cumple (R5).
- El $2w$ de abajo suma una columna a $S$. Su unidad debe faltar en $G_Q^0$. El Teorema 4 lo cubre (O2).

Comprobé el lema en todas las cuadrículas relajadas de doce tamaños. Van de $3 \times 2$ a $8 \times 2$, más $4 \times 3$ a $6 \times 3$, $4 \times 4$, $3 \times 5$ y $3 \times 6$. Son 280.624 cuadrículas. Antepuse los tres bloques a cada una. Las 841.872 cuadrículas nuevas son relajadas. El conteo cambia como dice el lema. La muestra tiene todos los casos borde pedidos:

| tamaño | cuadrículas | $2w$ en $n - 3$ | $w$ abajo en $n - 2$ | (R3′) en $n - 3$ | altura cero con rebaja |
|---|---|---|---|---|---|
| $8 \times 2$ | 92.996 | 14.528 | 53.762 | 22.682 | 73.379 |
| $6 \times 3$ | 113.065 | 21.802 | 73.051 | 32.409 | 86.389 |
| $4 \times 4$ | 12.948 | 2.398 | 8.408 | 3.910 | 10.224 |
| $3 \times 6$ | 17.816 | 4.296 | 12.239 | 4.563 | 14.384 |

El registro `revision_induccion/lema2.log` tiene los doce tamaños.

### Lema 3

Probado. Revisé las seis condiciones y cada desigualdad.

- (a) Vale $n' \ge 2m + 1 \ge 5$. En (i), $H_3 - m \ge 1$. En (ii), $H - m \ge 0$.
- (c) Vale $2C + V \le m(m - 1)$. Con $m$ par, alcanza $n' \ge 2m - 2$. Con $m$ impar, alcanza $n' \ge 2m$.
- (e) En (iii), la carga es $\le 2m^2 + 3m - 2$. La cota nueva es $m(n - 1) \ge 2m^2 + 3m$.
- (d) Vale $3H_3' + C + H' \le$ carga $\le n'm \le \binom{n'}{2}$. La última pide $n' \ge 2m + 1$.
- (f) En (i), los mismos $c_t$ y $v_t$ sirven con $n - 3$. Pues $2c_t + v_t \le 2m - 2 \le n - 3$.
- (f) En (ii) y (iii), hay un reparto con $c_t + v_t \le m - 1$. Cada sumando vale $\ge 1$.

Busqué contraejemplos por fuerza bruta, con mi región y mi $h_3^{\max}$. No hallé ninguno.

| $m$ | rango de $n$ | vectores de la región | reducidos fuera |
|---|---|---|---|
| 2 | $8 \le n \le 300$ | 2.955.036 | 0 |
| 7 | $18 \le n \le 60$ | 49.904.904 | 0 |
| 8 | $20 \le n \le 50$ | 57.621.654 | 0 |
| 9 | $22 \le n \le 44$ | 69.155.667 | 0 |
| 10 | $24 \le n \le 40$ | 81.754.905 | 0 |
| 12 | $28 \le n \le 34$ | 77.593.622 | 0 |

El autor usó $3 \le m \le 6$. Repetí también sus rangos (§7). En todos los rangos, el margen mínimo de (b), (e) y (f) es 0. Así el lema es justo en esas tres condiciones. El margen mínimo de (c) es 1, con $m = 3$. El de (d) es 3, con $m = 2$.

El umbral $n \ge 2m + 4$ es justo con $3 \le m \le 6$. Con $n = 2m + 3$, algún reducido sale de la región. Con $m = 2$ y $n = 7$ no sale ninguno. El registro es `revision_induccion/lema3_cono.log`.

### Teorema 4

Probado, salvo un hueco de cita (M1).

- La inducción es fuerte en $n$. El Lema 3 baja a $n' \ge 2m + 1$. La base cubre $4 \le n \le 2m + 3$.
- El Lema 2 da la cuadrícula del vector original. El bloque coincide con el caso del Lema 3.
- $S$ y $K$ son disjuntos: una celda de abajo no lleva $2w$ y $w$ a la vez.
- $S \subseteq \{0, \dots, n - 3\}$: un $2w$ abajo en la columna $j$ tiene altura $(n - 3 - j)w$.
- $|S| \le H_3$: cada columna de $S$ tiene una celda $2w$.
- $H_3 \le L_3$: cada recta $(3,1)$ da una recta de tres puntos de $Q$. Rectas distintas dan rectas distintas.
- Cada $w$ de abajo que usa (R3′) está en $K$. El Lema 5 pone su unidad en $G_Q^0$.
- Vale (R4) y no se usa (R3″). Así sirve cualquier $G_T^0$ puro con la serie de $T$. Lo da el Lema 2 (3) de TRES_MAS_UNO. MEZCLA lo usa en la prueba del Teorema 7.

No falta ninguna hipótesis. Falta citar el rango de $Q$ y de $T$ (M1).

La base es exacta. La programación dinámica del autor recorre todas las cuadrículas relajadas. Cada testigo pasa `verifica_grilla`. Mi búsqueda propia da el mismo conjunto de vectores con cuadrícula. Coinciden también en doce tamaños fuera de la base. Así la base no depende de un solo programa.

### Lo que tomé de otras notas

- El marco de MEZCLA, §1. No lo revisé. Mi control de punta a punta lo comprueba en cada ideal que arma.
- El Lema 5 de MEZCLA. Leí su prueba: la pureza y el conteo son correctos. Mi verificador lo reimplementa desde la prueba. Controla cada $G_Q^0$ que arma.
- D′. No lo revisé. Para $G_T^0$ busco un ideal puro con la serie de $T$, sin D′.

## 4. Hallazgos

Uso tres grados. Un error (E) es grave: invalida una prueba. Un problema menor (M) es un hueco de cita o una frase inexacta. Una observación (O) es de redacción o de alcance. No hallé ningún error.

### M1. El rango de $Q$ y de $T$ (línea 97)

El Lema 5 de MEZCLA pide $Q$ de rango tres. La prueba no lo dice. Para $m \ge 3$, D′ pide $T$ de rango tres. La prueba lo deja implícito en la cita del Teorema 7. Las dos cosas salen del Lema 2 de MEZCLA. Arreglo: agregar esta frase antes de "El Lema 5 de MEZCLA da $G_Q^0$".

> El Lema 2 de MEZCLA da $\operatorname{rk}(Q) = 3$, y $\operatorname{rk}(T) = 3$ si $m \ge 3$.

### M2. "Contiene los Teoremas 7 y 8" (línea 13)

El Teorema 7 de MEZCLA tiene dos partes. La primera pide $Q$ pavimento. La segunda vale para todo $Q$, en las clases una y eje robusto. El Teorema 4 pide $Q$ pavimento. Así no contiene la segunda parte. MEZCLA, línea 18, ya lo dice bien. Arreglo:

> El Teorema 4 contiene el Teorema 8 de MEZCLA. Contiene también la parte del Teorema 7 con $Q$ pavimento. Da otra prueba del caso $m = 2$.

### M3. El alcance de `sin_d` (línea 136)

La nota dice "$4 \le n \le 7$ con $m \le 5$". La corrida de la §6 no incluye $m = 2$. Corrí $m = 2$ con mi código. No hay vectores sin cuadrícula. Así la conclusión vale. Arreglo: escribir "con $3 \le m \le 5$". Otra opción: agregar `4,2 5,2 6,2 7,2` a la corrida.

### M4. Líneas de la cola en los registros

Tres registros tienen líneas de estado de la cola de cómputo. Son `induccion_base_m6.log`, `induccion_ideal.log` e `induccion_ind_m5.log`. Arreglo: quitarlas.

### M5. El nombre del lema en el código

La función `reducir` de `induccion.py` dice "Lema 6" (línea 203). La nota lo llama Lema 3. Arreglo: cambiar el docstring a "Lema 3".

### Observaciones

- **O1. Marcador.** La línea 15 dice "Revisión. Pendiente."
- **O2. "El bloque no usa unidades" (línea 66).** El $2w$ de abajo de la terna pide que $G_Q^0$ omita su unidad, por (R5). La frase puede leerse al revés. Arreglo:

  > El bloque no usa (R3′). El $2w$ de abajo suma su columna a $S$.

- **O3. La prueba de (a) (línea 36).** La frase es correcta pero muy comprimida. Arreglo:

  > (a) Sea $n = 3$. Entonces $Q$ está en la recta $(3,1)$. Una recta $(2,2)$ compartiría con ella dos puntos. Así $n \ge 4$.

- **O4. La tabla del paso con $m = 6$ (línea 127).** La nota dice "—". El registro `induccion_ind_m6.log` ya tiene 300.069 cuadrículas, con $16 \le n \le 20$. Arreglo: completar la fila y agregar `induccion 6 20` a la §6.
- **O5. El cono no falla solo por (d) (líneas 135 a 137).** Conté qué condición viola cada vector reducido fuera de la región. (e) falla más veces que (d). (f) también falla. Con $m = 5$ falla además (c). A veces $h_3^{\max}$ no está definido. En el cono vale siempre (a). La tabla resume. El registro es `revision_induccion/cono_causas.log`.

  | $m$ | reducidos fuera | viola (c) | viola (d) | viola (e) | viola (f) | $h_3^{\max}$ sin definir |
  |---|---|---|---|---|---|---|
  | 4 | 265 | 0 | 91 | 158 | 72 | 0 |
  | 5 | 1.586 | 175 | 653 | 875 | 351 | 6 |
  | 6 | 5.733 | 0 | 2.733 | 3.170 | 1.142 | 29 |

  Un vector puede violar varias. Arreglo opcional: agregar "Las cotas (e) y (f) también fallan en el cono."
- **O6. El ejemplo del cono (línea 137).** La frase no nombra el reducido. Lo comprobé: $(7, 5, 1, 5, 0, 5)$ viola (c) y no tiene cuadrícula. Mi búsqueda y mi codificación z3 coinciden. El vector original sí tiene cuadrícula. Arreglo:

  > Por ejemplo, $(10, 5, 6, 5, 0, 5)$ pierde una terna. Su reducido $(7, 5, 1, 5, 0, 5)$ viola (c) y no tiene cuadrícula.

- **O7. El alcance del modo `ideal` (línea 120).** `controlar_configuracion` rechaza las rectas con tres puntos de $T$. Así $T$ es uniforme en los 40 casos. Su $G_T^0$ es el símplice de grado $m - 3$. Además los 40 casos tienen $C \le 5$ y $V \le 3$. El control no es parte de la prueba. Mi control de punta a punta cubre más: rectas de tres y cuatro puntos en $T$, $C \le 10$ y $V \le 6$.
- **O8. Estilo.** Siete frases pasan de 15 palabras. Cuento cada fórmula como una palabra. La tabla da un arreglo para cada una.
- **O9. El control de la base.** `verifica_grilla` no usa la programación dinámica. Pero comparte con ella `le0` y `TIP` de `mezcla.py`. En `controla`, la condición "$j$ en `cols2w` y no en `UQ`" es trivial: $S$ y $K$ salen de la misma cuadrícula. El control real son las alturas, (R1) a (R5), (R3′) y el conteo. Mi verificador no comparte código con el autor. Los testigos no se guardan: la base pide correr la programación dinámica. Guardarlos permitiría controlarlos sin ella. Es opcional.

| línea | arreglo de O8 |
|---|---|
| 10 | "**Lema 2 (anteponer).** Ponemos a la izquierda una terna, un par o una columna nula. La cuadrícula sigue relajada (§2)." |
| 36 | Se arregla con O3. |
| 41 | "Cada recta $(2,2)$ o $(1,2)$ por $t$ usa otro punto de $T$. Ese punto cambia de recta a recta." |
| 64 | "El $2w$ de la terna está en la columna $0$. La cuadrícula tiene $n + 3$ columnas." |
| 97 | "Sea $m \ge 3$. Sirve cualquier $G_T^0$ puro con la serie de $T$, como en MEZCLA, Teorema 7." |
| 120 | "El programa arma el ideal 3D con la cuadrícula del Teorema 4. Usa el $G_Q^0$ del Lema 5 y el $G_T^0$ de D′." |
| 120 | "`controlar_ideal` de control_tres_mas_uno.py lo aprobó en los 40 casos. Usó los siete pares $(w, a)$ de MEZCLA." |

## 5. Verificador propio

Está en [revision_induccion/](revision_induccion/). No importa código de `segmentos/`, salvo en los cruces que nombro.

- `nucleo.py` escribe cada rebaja como una forma $\alpha w + \beta a$. Una forma $Aw + Ba$ es $\le 0$ para todo $w \ge a \ge 1$ si y solo si $A \le 0$ y $A + B \le 0$.
- Implementa alturas, (R1) a (R5), (R3) y (R3′) desde MEZCLA, §1.
- Implementa $h_3^{\max}$ dos veces: programación dinámica y fuerza bruta sobre multiconjuntos.
- Implementa la región desde INDUCCION, §1, con un recorrido de una caja.
- Busca cuadrículas relajadas con programación dinámica de derecha a izquierda. El autor va de izquierda a derecha.
- Calcula la serie del dual de la expansión ponderada. Cuenta los conjuntos generadores de cada tamaño con las rectas. No usa la fórmula de `controlar_ideal`.
- Arma el ideal 3D de TRES_MAS_UNO, §1. Controla que sea ideal de orden, puro de grado $M - 3$ y con la serie calculada.
- Reimplementa el Lema 5 de MEZCLA desde su prueba. Busca $G_T^0$ por niveles, sin D′.

`prueba_nucleo.py` prueba el núcleo con la configuración de MEZCLA, §4. Su vector es $(8, 2, 1, 1, 4, 0)$. Uso una cuadrícula relajada hecha a mano. El ideal 3D es correcto con seis pares $(w, a)$. Después quito de $G_Q^0$ la unidad $(1, 4, 0)$, que la cuadrícula usa. El control detecta un maximal de grado bajo.

| corrida | qué controla | resultado |
|---|---|---|
| `prueba_nucleo.py` | el núcleo, con un control negativo | correcto; el negativo falla como debe |
| `h3max_autor.py` | `induccion.h3max` con $m \le 6$ y $n \le 20$ | igual a la fuerza bruta |
| `base.py` | base completa con $2 \le m \le 6$ | ver la tabla de abajo |
| `busquedas.py` | mi búsqueda contra `con_cuadricula`, fuera de la base | iguales en doce tamaños |
| `induccion_propia.py` | inducción entera con mi código | ver la tabla de abajo |
| `paso_autor.py` | cuadrículas de `induccion.construir`, con mi verificador | 1.546.361 cuadrículas, todas aprobadas |
| `lema2.py` | Lema 2 en 280.624 cuadrículas | sin fallas |
| `lema3.py` | Lema 3 con $m \in \{2, 7, 8, 9, 10, 12\}$ | sin fallas |
| `lema3.py` en los rangos del autor | conteos de las tablas de la §4 | iguales |
| `ideales.py lema1` | Lema 1 en 20.000 configuraciones | sin fallas |
| `ideales.py ideal` | punta a punta, con $2 \le m \le 6$ | 162 ideales correctos |
| `comparar_z3.py` | mi búsqueda, `relajado_q` y z3 propio | 375 vectores, sin desacuerdos; 9 `unknown` |
| `seccion5.py` | columnas, `sin_d`, `cono` y ejemplos de la §5 | iguales a la nota |
| `cono_causas.py` | condiciones violadas en el cono | O5 |
| `filas.py` | bloques de filas de la §5 | sin fallas |

**Base.** Para cada $2 \le m \le 6$ y $4 \le n \le 2m + 3$, `base.py` hace seis controles.

1. Mi región es igual a `induccion.region`.
2. Mis dos $h_3^{\max}$ coinciden en todo $(C, V)$.
3. Mi búsqueda halla cuadrícula para cada vector de la región.
4. Mi conjunto de vectores con cuadrícula es igual a `induccion.con_cuadricula`.
5. Mi verificador aprueba el testigo de `induccion.base` para cada vector de la región.
6. Mi verificador aprueba mis propios testigos en una muestra de hasta 300 vectores por $n$.

| $m$ | $n$ | vectores de $R_m(n)$ | con cuadrícula fuera de la región | testigos del autor aprobados |
|---|---|---|---|---|
| 2 | 4 a 7 | 15 | 16 | 15 |
| 3 | 4 a 9 | 476 | 313 | 476 |
| 4 | 4 a 11 | 4.984 | 2.767 | 4.984 |
| 5 | 4 a 13 | 31.048 | 14.783 | 31.048 |
| 6 | 4 a 15 | 139.225 | 60.809 | 139.225 |

La columna del medio cuenta vectores con cuadrícula que violan alguna cota. Muestra que la región no es justa.

**Inducción propia.** `induccion_propia.py` repite el Teorema 4 sin el código del autor. Usa mi búsqueda para la base, mi Lema 3 y mi Lema 2. Mi verificador controla cada cuadrícula final y su conteo.

| $m$ | $n$ | cuadrículas controladas | comparación |
|---|---|---|---|
| 2 | 8 a 40 | 6.303 | el autor no corrió $m = 2$ |
| 3 | 10 a 24 | 15.138 | igual a la tabla de la §4 |
| 4 | 12 a 26 | 109.285 | igual a la tabla de la §4 |
| 5 | 14 a 30 | 655.414 | igual a la tabla de la §4 |
| 6 | 16 a 24, con 1.500 vectores al azar por $n$ | 13.500 | el autor llegó a $n = 20$ |

**El paso del autor.** `paso_autor.py` pide a `induccion.construir` la cuadrícula de cada vector de la región. Mi verificador la controla. Así repito el modo `induccion` del autor con un verificador independiente. Todas pasan. Los conteos por $n$ coinciden con los registros `induccion_ind_m*.log`.

| $m$ | $n$ | cuadrículas del autor aprobadas | comparación |
|---|---|---|---|
| 2 | 8 a 100 | 106.113 | el autor no corrió $m = 2$ |
| 3 | 10 a 60 | 289.692 | hasta $n = 24$ son 15.138, como en la §4 |
| 4 | 12 a 34 | 274.054 | hasta $n = 26$ son 109.285, como en la §4 |
| 5 | 14 a 30 | 655.414 | igual a la tabla de la §4 |
| 6 | 16 a 19 | 221.088 | igual a `induccion_ind_m6.log` hasta $n = 19$ |

Con $m = 6$ corté la corrida después de $n = 19$. La cola la pausó por un trabajo con prioridad. El autor controló $n = 20$ con `controla`. Mi inducción propia cubre $n = 20$ con una muestra.

**Punta a punta.** `ideales.py ideal` arma configuraciones al azar con $Q$ pavimento. Para cada una:

1. controla que el vector esté en la región;
2. toma la cuadrícula de `induccion.construir` y la controla con mi verificador;
3. arma $G_Q^0$ con mi Lema 5 y controla su pureza y su serie;
4. busca $G_T^0$ y controla su pureza y su serie;
5. arma el ideal 3D con ocho pares $(w, a)$ y lo controla.

Los pares son $(1,1)$, $(2,1)$, $(3,1)$, $(4,1)$, $(3,2)$, $(5,3)$, $(3,3)$ y $(4,2)$. Corrí 150 configuraciones con $2 \le m \le 5$ y 12 con $m = 6$. Los 162 ideales son correctos. Hay 81 vectores de la base y 81 del paso inductivo. Tienen $4 \le n \le 21$, $C \le 10$ y $V \le 6$. En 75 configuraciones, $T$ tiene rectas de tres puntos. En 12, tiene rectas de cuatro puntos. El ideal más grande tiene 267.062 monomios. El modo `tipos` repite el sorteo y cuenta esas rectas.

## 6. Comparación con el código del autor

- **La programación dinámica y `mezcla.grilla`.** Codifican las mismas reglas con $U_Q$ libre y $U_T$ falso. Con $U_Q$ libre, una $w$ de abajo en $j \le n - 3$ siempre es pura. Un $2w$ de abajo pide $\neg U_Q[j]$. No hay conflicto: una celda no es $2w$ y $w$ a la vez. Las dos usan los dominios, (R1), (R2) y la pureza por formas. La pureza de la última columna se controla en `testigo` y en `con_cuadricula`.
- **Las cotas de las capas.** La programación dinámica corta en $C \le \binom{m}{2}$ y $C + V \le \binom{m}{2}$. Toda la región cumple (b). Así el corte no pierde vectores de la región.
- **`region` y `en_region`.** Coinciden con (a) a (f), línea a línea. `h3max` recorre $c + v \le m - 1$ y $2c + v \le n$. Mi región da los mismos conjuntos en toda la base.
- **`reducir` y `anteponer`.** Coinciden con los Lemas 3 y 2. Mi inducción propia da los mismos conteos que la tabla de la §4. Mi verificador aprueba las cuadrículas del paso del autor.
- **`controla`.** Usa `verifica_grilla` y `verifica_conteo`, sin la programación dinámica. Ver O9.
- **Los modos.** Reproduje `base 3`, `base 4`, `reduccion 3 60`, `ideal 10`, `cono 4` y `sin_d 4,5 5,6`. Las salidas coinciden con los registros del autor. `reduccion 3 60` da 289.692 vectores. Mi `lema3.py` da la misma cifra.

**Comparación con z3.** `comparar_z3.py` toma vectores de una caja más grande que la región. La mitad de la muestra tiene cuadrícula según mi búsqueda. Del resto, la mitad está junto a un vector con cuadrícula. Cada vector pasa por tres decisiones: mi búsqueda, `mezcla.relajado_q` y mi codificación z3. Mi codificación usa una variable booleana por celda y tipo. Cada z3 tiene un tope de 120 segundos.

Corrí 13 pares $(n, m)$ con $2 \le m \le 6$. La muestra tiene 375 vectores: 184 con cuadrícula y 191 sin ella. Los 184 dieron `sat` en las tres decisiones. De los 191, 182 dieron `unsat` en las tres. En los 9 restantes, `relajado_q` agotó su tope. Mi codificación dio `unsat` en 2 y agotó su tope en 7. No hubo desacuerdos. Cada `sat` de mi codificación pasa mi verificador. Corté la corrida después de $(9, 6)$: con más celdas, z3 agota el tope más seguido.

| $(n, m)$ | caja | con cuadrícula | muestra | acuerdo | `unknown` |
|---|---|---|---|---|---|
| $(5, 2)$ | 12 | 5 | 16 | 16 | 0 |
| $(7, 2)$ | 30 | 15 | 30 | 30 | 0 |
| $(4, 3)$ | 65 | 14 | 29 | 29 | 0 |
| $(7, 3)$ | 358 | 141 | 30 | 30 | 0 |
| $(9, 3)$ | 688 | 298 | 30 | 30 | 0 |
| $(5, 4)$ | 640 | 153 | 30 | 30 | 0 |
| $(8, 4)$ | 2.698 | 939 | 30 | 30 | 0 |
| $(11, 4)$ | 6.268 | 2.472 | 30 | 30 | 0 |
| $(6, 5)$ | 3.665 | 808 | 30 | 30 | 0 |
| $(9, 5)$ | 12.945 | 4.022 | 30 | 30 | 0 |
| $(13, 5)$ | 34.945 | 12.751 | 30 | 24 | 6 |
| $(7, 6)$ | 15.162 | 3.328 | 30 | 30 | 0 |
| $(9, 6)$ | 34.124 | 9.090 | 30 | 27 | 3 |

La caja reúne los vectores con $H_3, C \ge 1$, $C + V \le \binom{m}{2}$ y $2H_3 + 3C + H + V \le nm$. Ningún vector sin cuadrícula de la caja está en la región.

## 7. Cifras de la nota

| lugar | cifra | mi resultado |
|---|---|---|
| tabla de la base | 15, 476, 4.984, 31.048 y 139.225 | iguales, con mi región |
| tabla del paso, reducción | 2.453.682, 8.516.508, 16.824.087 y 20.088.510 | iguales, con mi región |
| tabla del paso, inducción | 15.138, 109.285 y 655.414 | iguales, con mi inducción propia y con `paso_autor.py` |
| `ideal` | 40 configuraciones aprobadas | reproduje las 10 primeras, iguales |
| §5, columnas | 545 con $m = 6$ y 1.281 con $m = 7$ | iguales |
| §5, $(4, 5, 3, 1, 3, 0)$ | viola (d) y no tiene cuadrícula | igual; z3 propio: `unsat` |
| §5, `sin_d` | todo vector sin cuadrícula viola (d) | iguales las 18 líneas del registro; vale también con $m = 2$ |
| §5, `cono` | cuentas por $m$ y $n$ | iguales las 21 líneas del registro |
| §5, $(10, 5, 6, 5, 0, 5)$ | pierde una terna y viola (c) | igual; ver O6 |
| §5, bloques de filas | conservan la validez | comprobado en todas las cuadrículas de seis tamaños |

Los registros del autor coinciden con las tablas de la nota. Las tablas del paso cuentan vectores de la región. Mi `lema3.py` cuenta los mismos vectores en los mismos rangos.

## 8. Reproducción

Desde `revision_induccion/`, con Python 3 y z3. Seis scripts importan código de `segmentos/` para los cruces. Son `h3max_autor.py`, `base.py`, `busquedas.py`, `paso_autor.py`, `comparar_z3.py` e `ideales.py ideal`. `seccion5.py ejemplos` importa `comparar_z3.py` y así carga `mezcla.py`. Pero no usa sus funciones. El resto no usa código del autor.

```
python3 prueba_nucleo.py
python3 h3max_autor.py 6 20
python3 base.py 2 3 4
python3 base.py 5
python3 base.py 6
python3 busquedas.py 8,2 12,2 16,2 24,2 10,3 14,3 18,3 24,3 12,4 16,4 20,4 14,5
python3 induccion_propia.py 2 40
python3 induccion_propia.py 3 24
python3 induccion_propia.py 4 20
python3 induccion_propia.py 4 26
python3 induccion_propia.py 5 30
python3 induccion_propia.py 6 24 1500
python3 paso_autor.py 2 100
python3 paso_autor.py 3 24
python3 paso_autor.py 3 60
python3 paso_autor.py 4 26
python3 paso_autor.py 4 34
python3 paso_autor.py 5 30
python3 paso_autor.py 6 19
python3 lema2.py 3,2 4,2 5,2 6,2 7,2 8,2 4,3 5,3 6,3 4,4 3,5 3,6
python3 lema3.py 2 8 300
python3 lema3.py 7 18 60
python3 lema3.py 8 20 50
python3 lema3.py 9 22 44
python3 lema3.py 10 24 40
python3 lema3.py 12 28 34
python3 lema3.py 3 10 24
python3 lema3.py 4 12 26
python3 lema3.py 5 14 30
python3 lema3.py 3 10 120
python3 lema3.py 4 12 100
python3 lema3.py 5 14 80
python3 lema3.py 6 16 60
python3 lema3.py 3 10 60
python3 lema3.py 2 7 7 cono
python3 lema3.py 3 7 9 cono
python3 lema3.py 4 7 11 cono
python3 lema3.py 5 7 13 cono
python3 lema3.py 6 7 15 cono
python3 ideales.py lema1 11 20000 2 10 30
python3 ideales.py ideal 21 150 8 2 5
python3 ideales.py ideal 31 12 6 6 6
python3 ideales.py tipos 21 150 8 2 5
python3 ideales.py tipos 31 12 6 6 6
python3 comparar_z3.py 5 30 5,2 7,2 4,3 7,3 9,3 5,4 8,4 11,4 6,5 9,5 13,5 7,6 9,6
python3 comparar_z3.py muestra 5 30 5,2 7,2 4,3 7,3 9,3 5,4 8,4 11,4 6,5 9,5 13,5 7,6 9,6
python3 seccion5.py columnas
python3 seccion5.py ejemplos
python3 seccion5.py sin_d 4,2 5,2 6,2 7,2 4,3 5,3 6,3 7,3 4,4 5,4 6,4 7,4 4,5 5,5 6,5 7,5
python3 seccion5.py sin_d 4,6 5,6 6,6 4,7 5,7 6,7
python3 seccion5.py cono 4
python3 seccion5.py cono 5
python3 seccion5.py cono 6
python3 cono_causas.py 4 5 6
python3 filas.py 4,2 5,2 6,2 4,3 5,3 4,4
python3 estilo.py ../INDUCCION.md
```

Casi todas las corridas tardan menos de diez minutos. `base.py 6` y `paso_autor.py 6 19` tardan entre 15 y 25 minutos cada una. `lema3.py 12 28 34` y `comparar_z3.py` tardan cerca de una hora. Conviene correr esas cuatro en segundo plano.

Desde la carpeta de la nota corrí seis modos del autor:

```
python3 segmentos/induccion.py base 3
python3 segmentos/induccion.py base 4
python3 segmentos/induccion.py reduccion 3 60
python3 segmentos/induccion.py ideal 10
python3 segmentos/induccion.py cono 4
python3 segmentos/induccion.py sin_d 4,5 5,6
```

Las salidas están en `revision_induccion/reproduce_*.log`.

## 9. Archivos

Todos están en [revision_induccion/](revision_induccion/).

| archivo | contenido |
|---|---|
| `nucleo.py` | reglas, verificador, $h_3^{\max}$, región, búsqueda, serie, ideal 3D, Lema 5 y $G_T^0$ |
| `prueba_nucleo.py` | prueba del núcleo con la configuración de MEZCLA, §4 |
| `h3max_autor.py` | `induccion.h3max` contra mi fuerza bruta |
| `base.py` | la base del Teorema 4 y los cruces con el autor |
| `busquedas.py` | las dos búsquedas fuera de la base |
| `induccion_propia.py` | la inducción entera con mi código |
| `paso_autor.py` | las cuadrículas del paso del autor, con mi verificador |
| `lema2.py`, `lema3.py` | Lemas 2 y 3 |
| `ideales.py` | Lema 1 al azar, control de punta a punta y conteo de rectas de $T$ |
| `comparar_z3.py` | mi búsqueda contra dos codificaciones z3, en los dos sentidos |
| `seccion5.py`, `cono_causas.py`, `filas.py` | afirmaciones de la §5 |
| `estilo.py` | largo de las frases |
| `prueba_nucleo.log`, `h3max_autor.log` | registros de la prueba del núcleo y de $h_3^{\max}$ |
| `base_m2-4.log`, `base_m5.log`, `base_m6.log`, `busquedas.log` | registros de la base y de las búsquedas |
| `induccion_propia_m2-4.log`, `induccion_propia_m4_n26.log`, `induccion_propia_m5.log`, `induccion_propia_m6.log` | registros de la inducción propia |
| `paso_autor_m2_n100.log`, `paso_autor_m3.log`, `paso_autor_m3_n60.log`, `paso_autor_m4.log`, `paso_autor_m4_n34.log`, `paso_autor_m5-6.log` | registros del paso del autor |
| `lema2.log` | registro del Lema 2 |
| `lema3_nuevos.log`, `lema3_autor.log`, `lema3_m3_n60.log`, `lema3_cono.log` | registros del Lema 3 |
| `lema1_azar.log` | registro del Lema 1 |
| `ideales_m2-5.log`, `ideales_m6.log`, `ideales_tipos.log` | registros de punta a punta |
| `comparar_z3.log`, `comparar_z3_muestra.log` | registros de la comparación con z3 y de su muestra |
| `seccion5_columnas.log`, `seccion5_ejemplos.log`, `seccion5_sin_d_m2-5.log`, `seccion5_resto.log` | registros de la §5 |
| `cono_causas.log`, `filas.log` | registros de la §5 |
| `reproduce_*.log` | salidas de los modos del autor |

## 10. Ronda 2

11 de diciembre de 2026. Revisé la versión de INDUCCION.md con SHA-1 `2dc3ed2a`, de 210 líneas. Los números de línea de esta sección remiten a esa versión. Revisé también [segmentos/bloques.py](segmentos/bloques.py), de 265 líneas. Su SHA-1 empieza con `74f38266`.

### Qué leí

- INDUCCION.md, entera. Lo nuevo de la ronda 2 está en 7, 12, 15, 90 y 94. También en 116 a 137, 151, 152, 158 y 160. En la §6, en 189, 190, 201 a 207 y 210.
- [segmentos/bloques.py](segmentos/bloques.py), entero, y `dominio` de `induccion.py`.
- Los registros `segmentos/bloques_m2.log` a `bloques_m8.log`.
- Los registros `segmentos/induccion_red_m7.log`, `induccion_red_m8.log` e `induccion_sin_d_m2.log`.
- El Teorema A de `continuacion-2026-11-27/informe.md`, para el alcance de D′.
- Las frases nuevas sobre $m \le 8$ en MEZCLA.md, en el índice `RESULTADO.md` y en `PROMPT_SIGUIENTE.md`.

### Dictamen

**El Teorema 4 con $2 \le m \le 8$ está probado.** Usa los mismos tres resultados de otras notas que en la ronda 1. Los Lemas 1, 2 y 3 valen para todo $m$. D′ cubre todo $T$ de rango tres, con cualquier $m$: es el Teorema A del informe. Así solo la base depende de $m$.

**Comprobé la base con $m = 7$ y $m = 8$ sin confiar en el código del autor.** Corrí `bloques.py` y guardé sus testigos fuera del repo. Mi verificador aprobó cada testigo, con su conteo. Mi región tiene 499.527 vectores con $m = 7$ y 1.520.886 con $m = 8$. Cada vector tiene un testigo aprobado. Ningún testigo cae fuera de mi región. Hice lo mismo con $2 \le m \le 6$: mi verificador aprobó los 175.748 testigos por bloques.

**La nota describe bien el método.** La prueba usa solo el control. El argumento de los bloques guía la búsqueda y no entra en la prueba.

En INDUCCION.md no hallé errores ni problemas menores. Hallé cuatro observaciones (O10 a O13). Los arreglos de la ronda 1 están bien aplicados. En otras dos notas hallé dos frases inexactas (M6 y M7).

| afirmación | dictamen | base |
|---|---|---|
| Teorema 4 con $m \le 8$ | probado | Lemas 1 a 3 para todo $m$; base comprobada |
| base por bloques, $m = 7$ y $m = 8$ | comprobada | 2.020.413 testigos aprobados por mi verificador |
| base por bloques, $2 \le m \le 6$ | comprobada | 175.748 testigos aprobados por mi verificador |
| método, líneas 116 a 125 | fiel al programa | lectura de `bloques.py` y de `dominio` |
| tabla de la base por bloques | reproducida | mismas cifras; el tiempo de $m = 7$ incluye una pausa (O10) |
| reducción con $m = 7$ y $m = 8$ | reproducida | mismas cifras con mi `lema3.py` |
| línea 137, anchos hasta 3 | correcta, ambigua | O11 |
| §5, bloques angostos | cierta, con una frase vaga | O12 |
| arreglos de la ronda 1 | aplicados | M1 a M5 y O1 a O8 |
| estilo | dos frases de más de 15 palabras | O13 |
| frases nuevas en otras notas | dos inexactas | M6 y M7 |

### El método

Comparé cada punto de las líneas 116 a 125 con el código.

- Línea 118. Un bloque genérico se arma con $n = 1000$, en las columnas 0 a $k - 1$, con $k \le 4$. `filas_validas` y `bloques_dp` controlan (R1), (R2), alturas y pureza por dentro.
- Línea 119. `filas_validas` pide 0, $a$ o $w$ en la última celda de cada fila. Sin vecina derecha, una $w$ es pura solo abajo, por (R3′). Una $a$ es pura solo sobre un $0$.
- Línea 120. `HOR` admite los cinco tipos a la derecha de 0, $a$ y $w$.
- Línea 121. Con $j \le n - 3$, `dominio` admite los cinco tipos, salvo (R5) abajo. Con $n = 1000$ da lo mismo. La pureza tampoco cambia: (R3′) pide $j \le n - 3$, y eso vale. Una celda de altura cero en $j \le n - 3$ sería un $2w$ abajo en $n - 3$. Si esa columna cae en un bloque genérico, es su última columna. Y esa columna no lleva $2w$.
- Línea 122. El final usa `dominio` con el $n$ real. Su ancho va de 2 a 5.
- Línea 123. La mochila corre sobre las cantidades de $2w$, $w + a$, $a$ y $w$.
- Línea 124. Cada cuadrícula pasa por `induccion.controla`. Si falla, el programa se detiene.
- Línea 125. La DP exacta solo corre si un vector no se descompone. Con $m \le 8$ no corrió.

**La prueba usa solo el control.** La base pide una cuadrícula relajada para cada vector de $R_m(n)$. `bloques.py` recorre `induccion.region` y controla cada cuadrícula. El argumento de los bloques explica por qué la búsqueda encuentra cuadrículas. La prueba no lo usa. Queda un supuesto: que `induccion.region` no omita vectores. Mi control lo cubre con mi propia región.

### Mi control de la base

`bloques_control.py` lee el archivo de testigos de `bloques.py`. Controla cada testigo con `nucleo.verifica`: alturas, (R1) a (R5), (R3′) y conteo. Después enumera $R_m(n)$ con mi región, para $4 \le n \le 2m + 3$. Exige un testigo aprobado para cada vector. No usa código de `segmentos/`.

| $m$ | $n$ | vectores de mi región | con testigo aprobado | testigos rechazados | testigos fuera de mi región |
|---|---|---|---|---|---|
| 2 | 4 a 7 | 15 | 15 | 0 | 0 |
| 3 | 4 a 9 | 476 | 476 | 0 | 0 |
| 4 | 4 a 11 | 4.984 | 4.984 | 0 | 0 |
| 5 | 4 a 13 | 31.048 | 31.048 | 0 | 0 |
| 6 | 4 a 15 | 139.225 | 139.225 | 0 | 0 |
| 7 | 4 a 17 | 499.527 | 499.527 | 0 | 0 |
| 8 | 4 a 19 | 1.520.886 | 1.520.886 | 0 | 0 |

El modo `negativo` daña a propósito un archivo sano de tres maneras. Pone una $w + a$ en la fila de abajo, borra una línea y cambia un conteo. El control detecta los tres daños con $m = 3$, $4$ y $5$.

### Las cifras nuevas

| lugar | cifra | mi resultado |
|---|---|---|
| tabla de bloques, vectores | 15 a 1.520.886 | iguales, con mi región |
| tabla de bloques, finales de ancho 3 o 4 | 0, 5, 20, 71, 136, 410 y 893 | iguales a los registros |
| tabla de bloques, tiempos | menos de 1 s a 4 min | iguales a los registros; ver O10 |
| línea 137, ningún final de ancho 5 | ninguno | igual en mis siete corridas |
| línea 137, anchos hasta 3 | 2, 6 y 31 | iguales, con genéricos y finales de ancho $\le 3$ |
| tabla del paso, reducción con $m = 7$ | 49.904.904 | igual, con mi `lema3.py` |
| tabla del paso, reducción con $m = 8$ | 108.391.534 | igual, con mi `lema3.py` |

**Anchos.** `bloques_anchos.py` importa `bloques.py` y cambia en memoria sus anchos máximos. No cambia el archivo. Cuenta los vectores que no se descomponen.

| genéricos hasta | finales hasta | $m = 5$ | $m = 6$ | $m = 7$ |
|---|---|---|---|---|
| 3 | 3 | 2 | 6 | 31 |
| 4 | 3 | 2 | 2 | 16 |
| 3 | 5 | 0 | 0 | 0 |
| 4 | 5 | 0 | 0 | 0 |

La última fila es la corrida del autor. Con genéricos hasta 3 y finales hasta 5, hacen falta finales de ancho 5. Los usan un vector con $m = 6$ y siete con $m = 7$.

### Hallazgos de la ronda 2

En INDUCCION.md no hallé errores ni problemas menores.

- **O10. El tiempo de $m = 7$ (línea 134).** La tabla dice 4 min. El registro incluye una pausa de la cola: el paso a $n = 13$ tardó 190 s. En mi corrida, ese paso tardó 4 s y el total, 59 s. La corrida limpia de $m = 8$ tardó 197 s. Así la tabla sugiere que $m = 7$ tarda más que $m = 8$. Arreglo: repetir la corrida de $m = 7$ sin pausas y anotar su tiempo.
- **O11. "Con anchos hasta 3" (línea 137).** La cifra vale si los genéricos y el final tienen ancho $\le 3$. Con solo el final acotado quedan 2, 2 y 16 vectores. Arreglo:

  > Con bloques genéricos y finales de ancho $\le 3$, algunos vectores no se descomponían. Eran 2 con $m = 5$, 6 con $m = 6$ y 31 con $m = 7$.

- **O12. "Bastaría probarlo una vez" (línea 160).** La frase sugiere que la observación reduce el problema a una sola prueba. Pero la cantidad de bloques genéricos útiles crece con $m$: 499 con $m = 6$, 782 con $m = 7$ y 1.113 con $m = 8$. Una prueba para todo $m$ pide un argumento uniforme sobre la mochila. Además, el ancho $\le 4$ de los genéricos es una elección del programa, no un dato. Arreglo:

  > Con $m \le 8$, toda la base sale de bloques angostos. Ningún final pasa de ancho 4. Una prueba de esa descomposición para todo $m$ daría la base para todo $m$. Hoy es solo una observación.

- **O13. Estilo.** Dos frases nuevas pasan de 15 palabras. El arreglo de O12 cubre la línea 160. Para la línea 122:

  > La cuadrícula es una fila de bloques genéricos y un bloque final. El final tiene ancho 2 a 5.

La O9 de la ronda 1 pedía guardar los testigos. `bloques.py` ya los guarda con un tercer argumento.

### Frases nuevas en otras notas

Las frases de MEZCLA.md, líneas 18 y 244, son correctas.

- **M6. `RESULTADO.md`, línea 118.** Dice que anteponer ternas, pares o columnas nulas lleva todo $n \ge 2m + 4$ a la base. El sentido está invertido. Quitar bloques lleva el vector a la base. Anteponerlos arma la cuadrícula del vector original. Arreglo:

  > Quitar ternas, pares o columnas nulas lleva todo $n \ge 2m + 4$ a la base $n \le 2m + 3$. Anteponerlos arma la cuadrícula.

- **M7. `PROMPT_SIGUIENTE.md`, línea 18.** Dice que bloques genéricos de ancho $\le 4$ arman toda la base. Omite el bloque final, que usa el dominio exacto. Además, la frase sobre (d) queda corta: en el cono fallan también (c), (e) y (f). Arreglo:

  > En el cono, quitar columnas saca vectores de la región: fallan las cotas (c) a (f). Con $m \le 8$, la base sale de bloques genéricos y un final, todos de ancho $\le 4$.

### Reproducción de la ronda 2

Desde la carpeta de la nota, con $m$ de 2 a 8. Guardá los testigos fuera del repo:

```
python3 segmentos/bloques.py base m testigos_m.gz
```

Desde `revision_induccion/`:

```
python3 bloques_control.py m testigos_m.gz
python3 bloques_control.py negativo 3 testigos_m3.gz
python3 bloques_control.py negativo 4 testigos_m4.gz
python3 bloques_control.py negativo 5 testigos_m5.gz
python3 bloques_anchos.py 3 3 5 6 7
python3 bloques_anchos.py 4 3 5 6 7
python3 bloques_anchos.py 3 5 5 6 7
python3 lema3.py 8 20 60
python3 estilo.py ../INDUCCION.md
```

Los archivos de testigos pesan 18 MB en total. El de $m = 8$ pesa 13 MB. Con $m = 8$, `bloques.py` tarda unos 3 minutos y mi control, otros 3. `lema3.py 8 20 60` tarda menos de 10 minutos. El resto tarda alrededor de un minuto o menos.

### Archivos de la ronda 2

Todos están en [revision_induccion/](revision_induccion/). Los archivos de testigos quedaron fuera del repo.

| archivo | contenido |
|---|---|
| `bloques_control.py` | mi control de los testigos de `bloques.py` |
| `bloques_anchos.py` | vectores sin descomponer con anchos acotados |
| `bloques_control_m2.log` a `bloques_control_m8.log` | registros de mi control |
| `bloques_negativo.log` | los tres daños detectados |
| `bloques_anchos.log` | registro de los anchos |
| `reproduce_bloques_m2.log` a `reproduce_bloques_m8.log` | salidas de `bloques.py` en mis corridas |
| `lema3_m8_n60.log` | Lema 3 con $m = 8$ y $20 \le n \le 60$ |
