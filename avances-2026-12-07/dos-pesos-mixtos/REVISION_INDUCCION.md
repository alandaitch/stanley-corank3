# Revisión de INDUCCION.md

11 y 12 de diciembre de 2026. Instancia revisora independiente: Claude Opus 5.5. Ningún humano revisó este texto.

Revisé [INDUCCION.md](INDUCCION.md) en su versión de 172 líneas. Su SHA-1 empieza con `3e0a1b0f`. Los números de línea remiten a esa versión. Revisé también [segmentos/induccion.py](segmentos/induccion.py), de 407 líneas. Su SHA-1 empieza con `1feec980`. Llamo probado a lo que tiene prueba a mano. Llamo comprobado a lo que sale de un cómputo finito. La §10 cubre la ronda 2: la base por bloques y el Teorema 4 con $m \le 8$. La §11 cubre la ronda 3: el Lema 5 y el Teorema 4 con $m \le 9$. La §12 cubre la ronda 4: el Lema 6 y el Teorema 4 con $m \le 10$. La §13 cubre la ronda 5: el Lema 7, el eje partido y el Teorema 4 con $m \le 11$. La §14 cubre la ronda 6: el Lema 8 y el Teorema 4 con $m \le 12$. La §15 cubre la ronda 7: la nota CONO.md. La §16 revisa el resguardo de los testigos.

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

## 11. Ronda 3

11 de diciembre de 2026. Revisé la versión de INDUCCION.md con SHA-1 `ca6b3ba4`, de 279 líneas. Los números de línea de esta sección remiten a esa versión. Revisé también tres programas de `segmentos/`:

| archivo | líneas | SHA-1 |
|---|---|---|
| [segmentos/bloques.py](segmentos/bloques.py) | 280 | `b1c13469` |
| [segmentos/intentos.py](segmentos/intentos.py) | 220 | `bdda263b` |
| [segmentos/realizable_mezcla.py](segmentos/realizable_mezcla.py) | 89 | `9561ed0b` |

### Qué leí

- INDUCCION.md, entera. Lo nuevo está en 7, 12, 13 y 15. En la §4, en 91, 93, 95, 96 y 98 a 151. También en 170, 179, 180, 182, 187 a 193, 195 y 211. En la §5, en 217, 219 y 220. En la §6, en 253, 271 y 274 a 276.
- [segmentos/bloques.py](segmentos/bloques.py), entero.
- Los modos `anchos` y `z3` de [segmentos/intentos.py](segmentos/intentos.py).
- [segmentos/realizable_mezcla.py](segmentos/realizable_mezcla.py). Lo leí después de mis cómputos del Lema 5.
- Los registros `segmentos/bloques_m2.log` a `bloques_m9.log`.
- Los registros `segmentos/induccion_red_m9.log`, `intentos_anchos_m9.log` e `intentos_z3_m9.log`.
- Las frases nuevas de MEZCLA.md, del índice `RESULTADO.md` y de `PROMPT_SIGUIENTE.md`.

### Dictamen

**El Lema 5 está probado.** Su prueba a mano es correcta. Rehíce cada cuenta. No hallé casos olvidados ni hipótesis mal usadas. Tres pasos son breves (O14). Algunos símbolos chocan con otros usos de la nota (O15).

**Mi cómputo propio confirma el Lema 5.** Solo dos multiconjuntos de grados en $T$ alcanzan $h_3 = 7$: los casos A y B. Una búsqueda exhaustiva propia, sin SAT, cubre los dos casos. No halla ninguna configuración. En el caso B usa como filtro los grados en $Q$ del paso 2. Una codificación z3 propia da unsat en las tres opciones del caso A. En el caso B terminó una opción de siete, también con unsat. Ningún programa usa código de `segmentos/`.

**La base de $m = 9$ está comprobada.** Mi verificador aprobó los 4.082.116 testigos, con su conteo. Mi región tiene 4.082.117 vectores con $4 \le n \le 21$. Cada vector distinto de $v_5$ tiene un testigo aprobado. $v_5$ está en mi $R_9(10)$ y no tiene testigo.

**El Teorema 4 con $2 \le m \le 9$ está probado.** Excluir $v_5$ no rompe la inducción. El paso baja a $n - k \ge 2m + 1$. Con $m = 9$, eso da $n - k \ge 19$, y $v_5$ tiene $n = 10$. Con $m \ne 9$, $v_5$ no está en $R_m(n)$. Mi control del Lema 3 con $m = 9$ recorrió $22 \le n \le 60$. Los 212.484.634 vectores reducidos quedan en la región.

En INDUCCION.md no hallé errores. Hallé dos problemas menores, M8 y M9. M8 aparece también en `RESULTADO.md`. Hallé ocho observaciones, O14 a O21.

| afirmación | dictamen | base |
|---|---|---|
| Lema 5 | probado | prueba a mano revisada; búsqueda exhaustiva propia; z3 propio en parte |
| Teorema 4 con $m \le 9$ | probado | Lemas 1 a 3 y 5; base comprobada |
| base de $m = 9$ | comprobada | 4.082.116 testigos aprobados por mi verificador |
| reducción con $m = 9$ | reproducida | 212.484.634 vectores con mi `lema3.py` |
| $v_5$ sin cuadrícula relajada | confirmado | mi codificación z3 de cuadrículas: unsat |
| $v_5$ con cuadrícula por (R3″) | confirmado | mi control de la cuadrícula del autor |
| cifras nuevas | iguales a los registros | tabla de abajo |
| modos `anchos` y `z3` | reproducidos | mismas salidas que los registros, salvo tiempos |
| línea 15, "ya tiene un vector no realizable" | inexacta | M8 |
| línea 201, "el $G_Q^0$ del Lema 5" | ambigua | M9 |
| estilo | dos frases de 16 palabras | O19 |

### El Lema 5 a mano

Seguí la prueba línea por línea. Anoto lo que comprobé en cada paso.

- *Cotas, línea 102.* Las cinco cuentas son exactas. Falta (a), que es inmediata. Mi programa da $h_3^{\max}(10, 9, 17, 0) = 7$ de dos modos.
- *Paso 1.* Los nueve sumandos $10 - 2c_t - 3h_t$ suman $90 - 68 - 21 = 1$. El sumando es congruente con $1 + c_t$ módulo 3. Con $c_t \le 5$, los ocho nulos tienen $c_t \in \{2, 5\}$. El otro tiene $c_t \in \{0, 3\}$. La suma da $3k = 18 - c$. Así $k = 6$ con $c = 0$, y $k = 5$ con $c = 3$. Los $h_t$ salen del sumando.
- *Paso 2.* Con $2d + e = 9$ y $d + 2e \le 9$ quedan $(3,3)$ y $(4,1)$. Con $2d + e = 8$ quedan $(4,0)$ y $(3,2)$. Las sumas dan seis $(3,3)$ y tres $(4,1)$, o cinco y cuatro. Los cuatro valores de $\ell_q$ son correctos.
- *Paso 2, último punto.* Los pares no libres dentro de $P \cup \{q^*\}$ tienen $4 + 2 = 6$ extremos. Son tres pares. Dos tocan a $q^*$. Así queda uno dentro de $P$.
- *Paso 3.* Cada punto lleno toca cada $q$ por una recta $(2,2)$. Las tres rectas $(2,2)$ de un punto de $S$ tienen seis puntos de $T$. Así son los seis de $F$. Ese es el sentido de "Tocan $F$". El resto del paso es correcto.
- *Paso 4, conteo.* Valen $2\alpha + \gamma = 30$ y $2\beta + \gamma = 12$. Una recta con $k$ puntos en $S$ tiene $\binom{3-k}{2}$ pares $(3,1)$ dentro de $P \cup \{q^*\}$. Así $\beta = t_1 + 3t_0$. La nota usa esta identidad sin decirlo.
- *Caso $\beta = 1$.* Toda recta $(3,1)$ corta a $A$ y a $B$. Así cada una de esas dos rectas es la única de su punto de $T$. Las dos pasarían por $x$, y $x$ tiene una sola. La nota resume este cierre en "Absurdo".
- *Caso $\beta = 0$.* Revisé sus diez pasos. Son correctos.

**Lo que la prueba no usa.** No usa el rango 3 ni que $Q$ sea pavimento. Vale para todo espacio lineal con $n = 10$, $m = 9$ y esas cantidades de rectas. Mis dos programas tratan ese mismo enunciado.

### Mi cómputo del Lema 5

**Grados.** `lema5_propio.py grados` recorre los multiconjuntos de nueve pares $(c_t, h_t)$. Cada par cumple $2c + 3h \le 10$: hay 14 pares posibles. Dos multiconjuntos suman $(34, 7)$: los casos A y B. Un recorrido con poda y otro por fuerza bruta coinciden. En $Q$, dos multiconjuntos de pares $(d_q, e_q)$ suman $(34, 21)$. Son los dos del paso 2.

**Codificación z3.** `lema5_propio.py sat` tiene una variable por recta $(3,1)$ candidata y otra por recta $(2,2)$ candidata. Cada par de puntos queda en una sola recta elegida o libre. Los totales son $H_3 = 7$ y $C = 17$. Cada caso fija los grados de $T$. Uso el motor `QF_FD` de z3.

**Simetría.** El punto 0 de $T$ es lleno en los dos casos. Reetiqueto $T$ dentro de cada clase de grados. Así los compañeros del punto 0 son los primeros de cada clase. Reetiqueto $Q$: las rectas del punto 0 usan $\{0,1\}, \dots, \{8,9\}$. Quedan tres opciones en el caso A y siete en el caso B.

| caso | opción | compañeros del punto 0 | resultado | tiempo |
|---|---|---|---|---|
| A | 0 | 1, 2, 3, 6, 7 | unsat | 40 s |
| A | 1 | 1, 2, 3, 4, 6 | unsat | 295 s |
| A | 2 | 1, 2, 3, 4, 5 | unsat | 1.396 s |
| B | 0 | 1, 5, 6, 7, 8 | unsat | 771 s |
| B | 1 | 1, 2, 5, 6, 8 | sin terminar | corté a los 59 min |
| B | 2 a 6 | ver `lema5_sat_B.log` | no corrieron | — |

**Búsqueda exhaustiva.** `lema5_busqueda.py` no usa SAT. Primero reparte las ternas entre los puntos de $T$ con $h_t > 0$. Fija las ternas del primero. Toma las del segundo salvo simetría de $Q$. Después busca los pares con retroceso. Cada par de $Q$ queda en cero o en dos puntos de $T$. Dos puntos de $T$ comparten a lo sumo un par.

**Filtro.** La opción `filtro` salta sistemas de ternas imposibles. Cada $q$ cumple $2d_q + e_q \le 9$ y $d_q + 2e_q \le 9$. Con las sumas 34 y 21, solo dos multiconjuntos de $e_q$ son posibles. `perfiles_e` los halla por fuerza bruta. Un sistema con otro perfil no se completa. `filtro_control` prueba el filtro con 100 estructuras al azar. El filtro acepta el perfil de cada una.

| caso | sistemas de ternas | con perfil posible | se completan con pares | tiempo |
|---|---|---|---|---|
| A, sin filtro | 256 | no se mira | 0 | 54 s |
| A, con filtro | 256 | 0 | 0 | menos de 1 s |
| B, con filtro | 26.816 | 16 | 0 | 1 s |

Sin filtro, el caso B no terminó. Lo repartí en cinco trozos con `caso B trozo i 5`. Corté los trozos a los 12 minutos. El trozo 4 recorrió 8.000 sistemas y completó 1.600. Ninguno se completó con pares. Los otros trozos no llegaron a 2.000 sistemas. Así el caso B descansa en el filtro. El filtro es una condición necesaria.

**Controles positivos.** Una codificación que da unsat por error pasaría inadvertida. Por eso corrí estos controles.

- `lema5_propio.py control 5 12 600` arma doce estructuras al azar, con $n = 10$ y $m = 9$. Seis tienen un punto lleno. La codificación da sat con grados fijos y sin ellos. Con punto lleno, cada opción del punto 0 da sat. El verificador aparte aprueba cada solución. Las cargas van de 57 a 74. La de $v_5$ es 89.
- `lema5_busqueda.py control 1 5` toma las ternas de cinco estructuras al azar. La búsqueda halla sus pares, y el verificador los aprueba. Con `control 1 6`, corté el sexto caso a los cinco minutos. El retroceso tardaba. No dio ningún resultado.
- `lema5_busqueda.py cruce` decide cuatro patrones con las $h_t$ de A o de B. Los dos programas dan sat en los cuatro. El patrón $(5, 5, 5, 5, 4, 4, 2, 2, 0)$ tiene una recta $(2,2)$ menos que el caso A.
- `lema5_propio.py vecinos 600` corre la codificación sin grados fijos con vecinos de $v_5$. Con $(10, 9, 6, 17, 0, 0)$ y $(10, 9, 7, 16, 0, 0)$ da unknown a los 600 s. Corté los otros tres. Sin grados fijos, z3 es lento. El cruce sí halla una estructura con vector $(10, 9, 7, 16, 0, 0)$.
- En el caso A, los dos programas dan unsat. En el caso B, la opción 0 de z3 también da unsat.

**$v_5$ y las cuadrículas.** `v5_rejilla.py relajada` usa mi codificación z3 de la ronda 1. No halla cuadrícula relajada para $v_5$: da unsat en 30 s. Con (R3″) libre en la columna 9, halla una en menos de 1 s. Mi verificador la aprueba. Usa (R3″) en las filas 2 a 5. Como control, la misma codificación halla cuadrícula relajada para dos vecinos de $v_5$. Son $(10, 9, 8, 16, 1, 0)$ y $(10, 9, 6, 18, 0, 0)$. `nucleo.verifica` aprueba las dos.

**Comparación con `realizable_mezcla.py`.** Lo leí después de mis cómputos. Tiene una variable por recta de cada tipo y un `AtMost` por par de puntos. Fija solo los grados $(2,2)$ en $T$. En los casos A y B, esos grados fijan también los $h_t$. Su simetría del punto lleno es como la mía, sin las clases de grados. Al cerrar esta ronda no había registros suyos en el repo. La nota no los cita.

### Mi control de la base de $m = 9$

`bloques_control.py` acepta ahora vectores excluidos. No les pide testigo. Informa si están en mi región y si tienen testigo.

| $m$ | $n$ | vectores de mi región | con testigo aprobado | excluidos sin testigo | testigos rechazados | testigos fuera de mi región |
|---|---|---|---|---|---|---|
| 9 | 4 a 21 | 4.082.117 | 4.082.116 | 1, $v_5$ | 0 | 0 |

Los conteos por $n$ coinciden con `segmentos/bloques_m9.log`. El archivo de testigos vino con el pedido de la ronda. Su SHA-1 empieza con `710e46d9`. No lo copié al repo. No corrí `bloques.py base 9`: mi control no depende de cómo se armaron los testigos.

### El paso inductivo

- La inducción prueba que todo vector de $R_m(n)$ distinto de $v_5$ tiene cuadrícula relajada. La base cubre $n \le 2m + 3$, salvo $v_5$. El paso usa solo vectores con $n - k \ge 2m + 1$. Con $m = 9$ son vectores con $n \ge 19$. Así nunca pide la cuadrícula de $v_5$.
- La configuración no tiene vector $v_5$, por el Lema 5. Así la cuadrícula existe siempre que hace falta.
- `lema3.py 9 22 60` aplica mi regla del Lema 3 a cada vector de $R_9(n)$, con $22 \le n \le 60$. Son 212.484.634 vectores. Ningún reducido sale de mi región. Los márgenes mínimos son 0 en (b), (e) y (f). Son 4 en (c) y 7 en (d).
- `induccion_testigos.py` recorre $R_9(n)$ con $22 \le n \le 30$: 13.497.924 vectores. Baja cada uno con mi regla del Lema 3 hasta la base. Cada cadena queda en mi región y termina con $19 \le n \le 21$. Ninguna pasa por $v_5$. Cada vector final tiene testigo.
- En 20.000 vectores por cada $n$, el programa arma la cuadrícula entera. Pone los bloques del Lema 2 a la izquierda del testigo. Mi verificador aprobó las 180.000 cuadrículas y los 164.870 testigos usados.

### Las cifras nuevas

| lugar | cifra | mi resultado |
|---|---|---|
| línea 102, cotas de $v_5$ | 17, 34, 38, 89 y 7 | iguales |
| tabla de bloques, $m = 9$ | 4.082.117 vectores y 4.082.116 con cuadrícula | iguales, con mi región y mi verificador |
| tabla de bloques, finales de ancho $\ge 3$ con $m = 9$ | 1.320 | 1.320 en el registro |
| tabla de bloques, tiempos | menos de 1 s a 18 min | iguales a los registros |
| línea 193, finales de ancho 5 | ninguno con $m \le 8$; cuatro con $m = 9$ | iguales a los registros |
| línea 195, sin descomponer | ocho: seis con $n = 10$, uno con $n = 12$ y uno con $n = 13$ | iguales a los registros y a mi corrida de `anchos` |
| línea 195, cuadrículas de z3 | siete | iguales al registro; mi verificador las aprueba |
| línea 211, reducción con $m = 9$ | 212.484.634 | igual, con mi `lema3.py` |
| línea 219, genéricos 5 y finales 6 | quedan cuatro, uno es $v_5$ | igual al registro y a mi corrida de `anchos` |
| línea 219, genéricos útiles | 499, 782, 1.113 y 1.594 | 1.594 en el registro; los otros, en la ronda 2 |
| líneas 151 y 220, $v_5$ y z3 | sin cuadrícula relajada; con (R3″), sí | iguales con mi corrida de `z3` y con mi codificación |

**La cuadrícula del autor con (R3″).** `v5_rejilla.py autor` lee la cuadrícula de `intentos_z3_m9.log`. Mi verificador la aprueba con (R3″) en las filas 0 a 6. Sin (R3″), la celda $(9, 0)$ no es pura.

**Los modos del autor.** Corrí `intentos.py anchos` con anchos 4 y 5, y con 5 y 6. Corrí `intentos.py z3` con $v_5$. Las salidas son iguales a los registros, salvo los tiempos.

### Hallazgos de la ronda 3

En INDUCCION.md no hallé errores.

- **M8. "La región ya tiene un vector no realizable" (línea 15).** La frase sugiere que con $m \le 8$ la región no tenía vectores no realizables. Es falso. Con $m = 2$, siete de los quince vectores de la base no son realizables. Lo da `region_m2.py`. Un ejemplo a mano es $(5, 2, 2, 1, 0, 0)$. Sus dos rectas $(3,1)$ comparten a lo sumo un punto de $Q$. Así cubren $Q$. La recta $(2,2)$ pasa por los dos puntos de $T$. Sea $q$ uno de sus puntos de $Q$. Una recta $(3,1)$ pasa por $q$. La recta $(2,2)$ comparte con ella $q$ y su punto de $T$. Dos rectas distintas no comparten dos puntos. Lo nuevo con $m = 9$ es otra cosa: un vector de la región sin cuadrícula relajada. Arreglo:

  > Con $m = 9$, la región ya tiene un vector sin cuadrícula relajada (§5).

  `RESULTADO.md`, línea 118, dice: "Con $m = 9$, la región deja de ser justa". La frase es ambigua. La §5 de esta revisión usa "justa" en otro sentido. Arreglo:

  > Con $m = 9$, un vector de la región no tiene cuadrícula relajada.

- **M9. "El $G_Q^0$ del Lema 5" (línea 201).** La nota tiene ahora su propio Lema 5, sobre $v_5$. La frase remite al Lema 5 de MEZCLA. Las líneas 98 y 228 ya dicen "de MEZCLA". Arreglo:

  > Usa el $G_Q^0$ del Lema 5 de MEZCLA y el $G_T^0$ de D′.

- **O14. Pasos breves del Lema 5.** Tres pasos piden una frase más.
  - Línea 123, "Tocan $F$". Arreglo:

    > Cada punto lleno toca $q$ por una recta $(2,2)$. Así esas tres rectas pasan por los seis puntos de $F$.

  - Línea 134, "$t_1 + 3t_0 = \beta$". Arreglo, al final de la línea 132:

    > Una recta con $k$ puntos en $S$ tiene $\binom{3-k}{2}$ pares $(3,1)$ en $P \cup \{q^*\}$. Así $\beta = t_1 + 3t_0$.

  - Línea 138, desde "Así las rectas de $A$" hasta "Absurdo". Arreglo:

    > Así cada una es la única recta $(3,1)$ de su punto de $T$. Las dos pasan por $x$, y $x$ tiene una sola. Absurdo.

- **O15. Símbolos repetidos en el Lema 5.**
  - $h_t$ cuenta rectas $(2,1)$ en el Lema 1, línea 54. En el Lema 5 cuenta rectas $(3,1)$, línea 106. El Lema 1 las llama $h_{3,t}$.
  - $S$ es un conjunto de columnas en el Teorema 4, línea 98. En el Lema 5 es un conjunto de puntos, línea 118.
  - $k$ cuenta puntos llenos en la línea 106. En la línea 132 cuenta puntos en $S$.
  - $v$ es un punto de $T$ en la línea 121. En el resto de la nota es un vector.
  - $A$ y $B$ nombran los casos. En las líneas 135 y 140 nombran ternas.

  Arreglo: usá $h_{3,t}$, como en el Lema 1. Llamá $u_1$ y $u_2$ a los puntos con $c = 2$. Llamá $X$ e $Y$ a las ternas del paso 4. Usá otra letra para $S$, por ejemplo $Q_3$.

- **O16. "Par $(2,2)$" (línea 148).** La línea 132 define "par $(3,1)$". "Par $(2,2)$" no está definido. Arreglo:

  > El par $q^* s^\circ$ no es libre ni $(3,1)$. Así es el único par de $q^*$ con $S$ en una recta $(2,2)$.

- **O17. Dos frases sobre $v_5$.**
  - Línea 96: "No es $v_5$, pues $v_5$ tiene $n = m + 1$". Es cierta, pero $n = m + 1$ solo dice algo con $m = 9$. Arreglo:

    > No es $v_5$: con $m = 9$ vale $n - k \ge 19 > 10$.

  - Línea 12: "Con $m = 9$ deja afuera un vector (§4)". El sujeto, la base, quedó en la frase anterior. Arreglo:

    > Con $m = 9$, la base excluye $v_5$, el vector del Lema 5 (§4).

- **O18. `anchos` mira solo tres valores de $n$ (líneas 219, 274 y 275).** La línea 219 dice que quedan cuatro vectores. Vale para todo $n \le 21$, pero el modo corre con $n \in \{10, 12, 13\}$. Falta la razón: más bloques no quitan descomposiciones. El docstring de `intentos.py` la da. La comprobé en el código: los genéricos útiles solo descartan sumas de dos genéricos más angostos. Arreglo:

  > Más bloques no quitan descomposiciones. Así basta mirar $n \in \{10, 12, 13\}$.

- **O19. Estilo.** Dos frases nuevas tienen 16 palabras. El arreglo de O14 cubre la línea 138. Para la línea 95:

  > Los cómputos de abajo dan una cuadrícula relajada a cada vector de $R_m(n)$, salvo $v_5$.

- **O20. Un `import` repetido.** [segmentos/bloques.py](segmentos/bloques.py) importa `mezcla as mz` dos veces, en las líneas 34 y 35. No cambia nada.
- **O21. "El Lema 5" en otras notas.** `RESULTADO.md`, línea 118, y `PROMPT_SIGUIENTE.md`, línea 18, nombran "el Lema 5". La entrada anterior de `RESULTADO.md` nombra el Lema 5 de MEZCLA. Arreglo: escribí "el Lema 5 de INDUCCION" en las dos.

### Frases nuevas en otras notas

- MEZCLA.md, líneas 18 y 244: correctas.
- `PROMPT_SIGUIENTE.md`, línea 18: correcta. Ver O21.
- `RESULTADO.md`, línea 118: ver M8 y O21. El resto es correcto.

### Reproducción de la ronda 3

Desde `revision_induccion/`. `testigos_m9.gz` es el archivo de testigos de `bloques.py base 9`, fuera del repo:

```
python3 lema5_propio.py grados
python3 lema5_propio.py sat A
python3 lema5_propio.py sat B
python3 lema5_propio.py control 5 12 600
python3 lema5_propio.py vecinos 600
python3 lema5_busqueda.py caso A
python3 lema5_busqueda.py caso A filtro
python3 lema5_busqueda.py caso B filtro
python3 lema5_busqueda.py caso B trozo i 5
python3 lema5_busqueda.py filtro_control 7 100
python3 lema5_busqueda.py control 1 5
python3 lema5_busqueda.py cruce A 300
python3 lema5_busqueda.py cruce B 300
python3 bloques_control.py 9 testigos_m9.gz 10,9,7,17,0,0
python3 lema3.py 9 22 60
python3 induccion_testigos.py 9 testigos_m9.gz 30 20000 10,9,7,17,0,0
python3 v5_rejilla.py relajada 7200
python3 v5_rejilla.py relajada 100 10,9,8,16,1,0
python3 v5_rejilla.py relajada 100 10,9,6,18,0,0
python3 v5_rejilla.py autor ../segmentos/intentos_z3_m9.log
python3 region_m2.py
python3 estilo.py ../INDUCCION.md
```

En `caso B trozo i 5`, i va de 0 a 4. Desde la carpeta de la nota, los modos del autor:

```
python3 segmentos/intentos.py anchos 9 10,12,13 4 5
python3 segmentos/intentos.py anchos 9 10,12,13 5 6
python3 segmentos/intentos.py z3 10,9,7,17,0,0
```

Los tiempos son de una Mac con otros cómputos en paralelo. `sat A` tardó 29 minutos. La opción 0 de `sat B` tardó 13 minutos. La opción 1 corrió 59 minutos sin terminar. `caso A` tarda un minuto sin filtro. Con filtro, los dos casos tardan segundos. Sin filtro, el caso B pide unos 80 minutos. `control 5 12 600` tardó 7 minutos. `bloques_control.py 9` tardó 15 minutos. `lema3.py 9 22 60` tardó menos de 20 minutos. `induccion_testigos.py` tardó 4 minutos. Los modos del autor tardaron entre 1 y 5 minutos. El resto tarda menos de un minuto.

### Archivos de la ronda 3

Todos están en [revision_induccion/](revision_induccion/). El archivo de testigos quedó fuera del repo.

| archivo | contenido |
|---|---|
| `lema5_propio.py` | Lema 5: grados, codificación z3 propia y controles |
| `lema5_busqueda.py` | Lema 5: búsqueda exhaustiva sin SAT y cruce con z3 |
| `v5_rejilla.py` | cuadrículas para $v_5$, con y sin (R3″) |
| `induccion_testigos.py` | cadenas del paso con $m = 9$ sobre los testigos |
| `region_m2.py` | vectores de $R_2(n)$ sin estructura de rectas mixtas |
| `bloques_control.py` | cambiado: acepta vectores excluidos |
| `lema5_grados.log` | grados en $T$ y en $Q$, y $h_3^{\max}(10, 9, 17, 0)$ |
| `lema5_sat_A.log`, `lema5_sat_B.log` | codificación z3 en los casos A y B |
| `lema5_control.log`, `lema5_vecinos.log` | controles de la codificación z3 |
| `lema5_busqueda_A.log`, `lema5_busqueda_filtro.log` | búsqueda exhaustiva, sin filtro y con filtro |
| `lema5_busqueda_B_trozos.log` | caso B sin filtro, en cinco trozos, cortado |
| `lema5_busqueda_control.log`, `lema5_busqueda_filtro_control.log` | controles de la búsqueda y del filtro |
| `lema5_busqueda_cruce.log` | cruce de la búsqueda con z3 |
| `bloques_control_m9.log` | mi control de la base de $m = 9$ |
| `lema3_m9_n60.log` | Lema 3 con $m = 9$ y $22 \le n \le 60$ |
| `induccion_testigos_m9.log` | cadenas del paso con $m = 9$ y $22 \le n \le 30$ |
| `v5_rejilla.log`, `v5_rejilla_vecinos.log` | cuadrículas para $v_5$ y para dos vecinos |
| `v5_rejilla_autor.log` | control de la cuadrícula del autor con (R3″) |
| `region_m2.log` | vectores de $R_2(n)$ sin estructura de rectas mixtas |
| `reproduce_anchos_m9_45.log`, `reproduce_anchos_m9_56.log`, `reproduce_z3_m9.log` | salidas de los modos del autor |

## 12. Ronda 4

11 de diciembre de 2026. Revisé la versión de INDUCCION.md con SHA-1 `9476617a`, de 298 líneas. Los números de línea de esta sección remiten a esa versión. El commit `544c13d` tiene la ronda 3. Revisé lo nuevo desde ese commit. Revisé también dos programas de `segmentos/`:

| archivo | líneas | SHA-1 |
|---|---|---|
| [segmentos/bloques.py](segmentos/bloques.py) | 283 | `b2647bdc` |
| [segmentos/intentos.py](segmentos/intentos.py) | 260 | `69076591` |

### Qué leí

- INDUCCION.md, entera. Lo nuevo está en 7, 12, 14, 16, 92, 94, 96, 97, 99 y 101. También en 154 a 161, 179, 189, 201, 203, 207 y 208. En la §5, en 224, 230, 232 y 233. En la §6, en 267, 286 y 292 a 295.
- El cambio de [segmentos/bloques.py](segmentos/bloques.py) y el modo `cota_f` de [segmentos/intentos.py](segmentos/intentos.py). Los leí después de mis cómputos.
- Los registros `segmentos/bloques_m10.log` e `induccion_red_m10.log`.
- Los registros `segmentos/intentos_anchos_m10.log`, `intentos_z3_m10.log` e `intentos_cota_f.log`.
- Las frases nuevas de MEZCLA.md, del índice `RESULTADO.md` y de `PROMPT_SIGUIENTE.md`.

### Dictamen

**El Lema 6 está probado.** Su prueba a mano es correcta. La cota por punto de $T$ sale del Lema 1, (f). Con carga $nm$, cada punto cumple la igualdad. Con $V = 0$, $3h_{3,t}$ tiene la paridad de $n$. La prueba no usa el rango 3 ni que $Q$ sea pavimento.

**Mi código confirma las cifras del Lema 6.** Los dos vectores están en mi $R_{10}(19)$. Mis cotas de (b) a (f) dan las cifras de la línea 158. La carga vale $190 = nm$, y $mo = 50 < 54$.

**La cota (f) con los $h_t$ vale 53, 53 y 7.** La calculé de dos modos, sin el código del autor. Coincide con `segmentos/intentos_cota_f.log`.

**La base de $m = 10$ está comprobada.** Mi verificador aprobó los 9.917.590 testigos, con su conteo. Mi región tiene 9.917.592 vectores con $4 \le n \le 23$. Cada vector fuera de $E$ tiene un testigo aprobado. Los dos vectores del Lema 6 están en mi $R_{10}(19)$. No tienen testigo.

**El Teorema 4 con $2 \le m \le 10$ está probado.** Excluir $E$ no rompe la inducción. Cada vector de $E$ cumple $n \le 2m - 1$. El paso baja a $n - k \ge 2m + 1$. Mi control del Lema 3 con $m = 10$ recorrió $24 \le n \le 60$. Los 384.091.470 vectores reducidos quedan en la región. Las cadenas con $24 \le n \le 30$ llegan a la base sin pasar por $E$.

En INDUCCION.md no hallé errores. Hallé un problema menor, M10. Hallé cuatro observaciones, O22 a O25. O25 está en `PROMPT_SIGUIENTE.md`. Los arreglos de la ronda 3 están bien aplicados.

| afirmación | dictamen | base |
|---|---|---|
| Lema 6 | probado | prueba a mano revisada; cifras con mi código |
| Teorema 4 con $m \le 10$ | probado | Lemas 1 a 3, 5 y 6; base comprobada |
| base de $m = 10$ | comprobada | 9.917.590 testigos aprobados por mi verificador |
| reducción con $m = 10$ | reproducida | 384.091.470 vectores con mi `lema3.py` |
| cota (f) con los $h_t$ | reproducida | 53, 53 y 7 con mi `lema6.py` |
| los dos vectores sin cuadrícula relajada | confirmado | mi codificación z3 de cuadrículas: unsat |
| cifras nuevas | iguales a los registros | tabla de abajo |
| arreglos de la ronda 3 | aplicados | M8, M9 y O14 a O21 |
| línea 232, "Con $m = 10$ quedan 21" | inexacta | M10 |
| estilo | sin frases largas en INDUCCION.md | O25, en `PROMPT_SIGUIENTE.md` |

### El Lema 6 a mano

- *Cota por punto.* La prueba del Lema 1, (f), da $3h_{3,t} + 2c_t + 2h_t + v_t \le n$. Las rectas por $t$ son disjuntas en $Q$.
- *Suma.* Cada recta $(3,1)$ y cada $(2,1)$ tiene un solo punto de $T$. Cada $(2,2)$ y cada $(1,2)$ tiene dos. Así la suma sobre $t$ es $3H_3 + 4C + 2H + 2V$: la carga. La nota usa esto sin decirlo.
- *Igualdad.* La carga vale $nm$, y cada sumando es $\le n$. Así cada $t$ cumple la igualdad.
- *Paridad.* Con $V = 0$, $3h_{3,t} = n - 2c_t - 2h_t$. Así $h_{3,t}$ tiene la paridad de $n$. Con $3h_{3,t} \le n$, vale $h_{3,t} \le o$.
- *Los dos vectores.* Con $n = 19$, $\lfloor 19/3 \rfloor = 6$ es par. Así $o = 5$ y $mo = 50$. Las cinco cotas de la línea 158 son exactas.

**Cuándo actúa el lema.** $o$ es menor que $\lfloor n/3 \rfloor$ solo con $n \equiv 1$ módulo 3. Con $n \equiv 0$ o $2$, vale $o = \lfloor n/3 \rfloor$. Así $mo \ge h_3^{\max}$, y la cota $H_3 \le mo$ no agrega nada a (f).

### Mi cómputo del Lema 6 y de la cota (f)

`lema6.py cotas` usa mi región de la ronda 1. Para los tres vectores de $E$ da:

| vector | en mi región | holguras de (b) a (f) | carga | $mo$ | (f) sin $h_t$ | (f) con $h_t$ |
|---|---|---|---|---|---|---|
| $(19, 10, 54, 5, 4, 0)$ | sí | 40, 85, 0, 0, 1 | 190 | 50 | 55 | 53 |
| $(19, 10, 54, 6, 2, 0)$ | sí | 39, 83, 1, 0, 0 | 190 | 50 | 54 | 53 |
| $v_5$ | sí | 19, 6, 7, 1, 0 | 89 | 18 | 7 | 7 |

Cada cota sale de dos modos: una programación dinámica sobre los puntos de $T$ y un recorrido de multiconjuntos con poda. Los dos coinciden. La cota sin $h_t$ coincide también con mi `h3max_dp` de la ronda 1.

**El Lema 6 descarta más vectores.** `lema6.py lista 10` busca en las bases con $m \le 10$. Halla 100 vectores con $V = 0$, carga $nm$ y $H_3 > mo$. Todos tienen $n \equiv 1$ módulo 3. El primero es $(7, 3, 5, 1, 1, 0)$. Con $m = 10$ son 29, con $n = 19$ y $n = 22$. Los 100 violan también la cota (f) con los $h_t$. Ver O23.

**Los dos vectores sin cuadrícula.** `v5_rejilla.py relajada` usa mi codificación z3 de la ronda 1. Con los dos vectores del Lema 6 da unsat. Da unsat también con (R3″) libre, es decir, con unidades de $G_T^0$. Cada corrida tarda menos de 35 s. Como control, el vecino $(19, 10, 53, 5, 5, 0)$ da sat en 1 s. Mi verificador aprueba esa cuadrícula.

### Mi control de la base de $m = 10$

`bloques_control.py` acepta ahora un rango de $n$. Salta los testigos de otros $n$. Enumera mi región solo en ese rango. Corrí cuatro rangos en paralelo: 4 a 17, 18 a 20, 21 y 22, y 23. El modo `junta` suma los cuatro registros. Exige cada $n$ de 4 a 23 una sola vez. Probé los dos modos con $m = 4$: dos rangos dan lo mismo que una corrida entera.

| $m$ | $n$ | vectores de mi región | con testigo aprobado | excluidos sin testigo | testigos rechazados | testigos fuera de mi región |
|---|---|---|---|---|---|---|
| 10 | 4 a 23 | 9.917.592 | 9.917.590 | 2, los del Lema 6 | 0 | 0 |

Los 20 conteos por $n$ coinciden con `segmentos/bloques_m10.log`. Cada rango leyó las 9.917.590 líneas del archivo. El archivo de testigos vino con el pedido de la ronda. Su SHA-1 empieza con `79399b63`. No lo copié al repo.

### El paso inductivo

- Cada vector de $E$ cumple $n \le 2m - 1$. $v_5$ tiene $10 \le 17$, y los del Lema 6, $19 \le 19$. El paso usa solo vectores con $n - k \ge 2m + 1$. Así nunca pide la cuadrícula de un vector de $E$.
- Con $m = 10$, los vectores del Lema 6 tienen $n = 19 = 2m - 1$. El piso del paso es $2m + 1 = 21$. Un vector excluido con $n \ge 2m + 1$ rompería la inducción. No es el caso.
- `lema3.py` corrió con $m = 10$ en cuatro rangos: 24 a 42, 43 a 50, 51 a 55 y 56 a 60. Suman 384.091.470 vectores. Ningún reducido sale de mi región. Los márgenes mínimos son 0 en (b), (e) y (f). Son 15 en (c) y 4 en (d).
- `induccion_testigos.py` recorre $R_{10}(n)$ con $24 \le n \le 30$: 20.200.245 vectores. Baja cada uno con mi regla del Lema 3 hasta la base. Cada cadena queda en mi región y termina con $21 \le n \le 23$. Ninguna pasa por los dos vectores del Lema 6. Cada vector final tiene testigo.
- En 20.000 vectores por cada $n$, el programa arma la cuadrícula entera. Pone los bloques del Lema 2 a la izquierda del testigo. Mi verificador aprobó las 140.000 cuadrículas y los 136.417 testigos usados.

### Las cifras nuevas

| lugar | cifra | mi resultado |
|---|---|---|
| línea 158, cotas de los dos vectores | (b) a (f) | iguales, con mi `lema6.py` |
| línea 158, $o$ y $mo$ | 5 y 50 | iguales |
| línea 160, cota (f) con los $h_t$ | 53, 53 y 7 | iguales, con mi `lema6.py` |
| tabla de bloques, $m = 10$ | 9.917.592 vectores y 9.917.590 con cuadrícula | iguales, con mi región y mi verificador |
| tabla de bloques, finales de ancho $\ge 3$ con $m = 10$ | 2.323 | 2.323 en el registro |
| tabla de bloques, tiempo con $m = 10$ | 33 min | 1.966 s en el registro |
| línea 203, finales de ancho 5 con $m = 10$ | doce | 12 en el registro: uno con $n = 13$ y once con $n = 18$ |
| línea 207, sin descomponer | 21: catorce con $n = 10$ y siete con $n = 19$ | iguales al registro y a `intentos_anchos_m10.log` |
| línea 207, cuadrículas de z3 | 19 | 19 en el registro |
| línea 224, reducción con $m = 10$ | 384.091.470 | igual, con mi `lema3.py` |
| línea 232, genéricos útiles con $m = 10$ | 2.120 | 2.120 en el registro |
| línea 160, z3 sin cuadrícula relajada | unsat con y sin unidades de $G_T^0$ | igual al registro; mi codificación da unsat en los dos |
| `RESULTADO.md`, z3 en 26 vectores | 26 | siete con $m = 9$ y 19 con $m = 10$ en los registros |

### Hallazgos de la ronda 4

En INDUCCION.md no hallé errores.

- **M10. "Con $m = 10$ quedan 21" (línea 232).** Las frases siguientes hablan de $m = 9$: "quedan cuatro" y "Uno es $v_5$". Detrás de $m = 10$, parecen hablar de $m = 10$. Lo mismo pasa con "Mira solo $n \in \{10, 12, 13\}$". Con $m = 10$, `anchos` miró $4 \le n \le 23$ (línea 292). Arreglo:

  > Con $m = 9$ ya no alcanzan: quedan ocho vectores. Con genéricos de ancho 5 y finales de ancho 6 quedan cuatro. Uno es $v_5$. Con $m = 10$ quedan 21. El modo `anchos` de [segmentos/intentos.py](segmentos/intentos.py) da las cifras. Con $m = 9$ mira solo $n \in \{10, 12, 13\}$. Basta: más bloques no quitan descomposiciones. Con $m = 10$ mira $4 \le n \le 23$.

- **O22. Tres frases sobre $E$ y el Lema 6.**
  - Línea 12: "Con $m \in \{9, 10\}$, la base excluye los tres vectores". Cada $m$ excluye solo los suyos. Arreglo:

    > Con $m = 9$, la base excluye $v_5$. Con $m = 10$, excluye los dos vectores del Lema 6 (§4).

  - Línea 154: "ninguna configuración tiene los vectores" $A$ "y" $B$. Con "y", la frase admite otra lectura: ninguna tiene los dos. La línea 14 usa "ni". Arreglo:

    > Así ninguna configuración tiene el vector $(19, 10, 54, 5, 4, 0)$ ni el $(19, 10, 54, 6, 2, 0)$.

  - Línea 160: "La cota (f) de la región descarta los $h_t$". `RESULTADO.md` y `PROMPT_SIGUIENTE.md` usan "descartar" para vectores. Arreglo:

    > La cota (f) de la región omite los $h_t$.

- **O23. El Lema 6 descarta más vectores (línea 233).** En las bases con $m \le 10$, el lema descarta 100 vectores de la región. Mis controles de las bases dan testigo a 98 de ellos. Así tienen cuadrícula relajada. Pero ninguna configuración los tiene. La nota menciona solo dos. El dato muestra cuánto sobra en la región. Arreglo, en la línea 233:

  > En las bases con $m \le 10$, el Lema 6 descarta 100 vectores. Solo dos no tienen cuadrícula relajada.

- **O24. Un paso breve del Lema 6 (línea 156).** La frase "La suma sobre $t$ es la carga" calla un dato. Falta cuántos puntos de $T$ tiene cada recta. Arreglo:

  > Cada recta $(3,1)$ o $(2,1)$ tiene un punto de $T$. Cada $(2,2)$ o $(1,2)$ tiene dos. Así la suma sobre $t$ es la carga, $nm$.

- **O25. Estilo en `PROMPT_SIGUIENTE.md` (línea 18).** La frase nueva sobre z3 y los Lemas 5 y 6 tiene 18 palabras. Arreglo:

  > Con $m = 9$ y $m = 10$, z3 completa 26 vectores. Hacen falta también los Lemas 5 y 6 de INDUCCION.

### Mis arreglos de la ronda 3

| hallazgo | estado | dónde |
|---|---|---|
| M8 | aplicado | líneas 16 y 233; `RESULTADO.md`, línea 118 |
| M9 | aplicado | línea 213 |
| O14 | aplicado | líneas 124, 133 y 139 |
| O15 | aplicado | $h_{3,t}$, $r$, $Q_3$, $Q_1$, $u_1$, $u_2$, $X$ e $Y$ |
| O16 | aplicado | línea 149 |
| O17 | aplicado | líneas 12 y 97; esta ronda las reescribió con $E$ |
| O18 | aplicado | línea 232; ver M10 |
| O19 | aplicado | `estilo.py` no halla frases largas en INDUCCION.md |
| O20 | aplicado | [segmentos/bloques.py](segmentos/bloques.py) importa `mezcla` una vez, en la línea 34 |
| O21 | aplicado | `RESULTADO.md` y `PROMPT_SIGUIENTE.md` dicen "de INDUCCION" |

El arreglo de O14 en la línea 139 usa otra redacción. Dice lo mismo.

### Frases nuevas en otras notas

- MEZCLA.md, líneas 18 y 244: correctas.
- `RESULTADO.md`, línea 118: correcta. Los 26 vectores de z3 son siete con $m = 9$ y 19 con $m = 10$.
- `PROMPT_SIGUIENTE.md`, línea 18: correcta. Ver O25.

### Reproducción de la ronda 4

Desde `revision_induccion/`. `testigos_m10.gz` es el archivo de testigos de `bloques.py base 10`, fuera del repo:

```
python3 lema6.py cotas
python3 lema6.py lista 10
python3 bloques_control.py 10 testigos_m10.gz n=4-17 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=18-20 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=21-22 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=23-23 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py junta 10 bloques_control_m10_rangos.log
python3 lema3.py 10 24 42
python3 lema3.py 10 43 50
python3 lema3.py 10 51 55
python3 lema3.py 10 56 60
python3 induccion_testigos.py 10 testigos_m10.gz 30 20000 19,10,54,5,4,0 19,10,54,6,2,0
python3 v5_rejilla.py relajada 1800 19,10,54,5,4,0
python3 v5_rejilla.py relajada 1800 19,10,54,6,2,0
python3 v5_rejilla.py relajada 600 19,10,53,5,5,0
python3 estilo.py ../INDUCCION.md
```

Los tiempos son de una Mac con otros cómputos en paralelo. Los cuatro rangos de `bloques_control.py` tardaron de 12 a 20 minutos. Corrieron en paralelo. Los cuatro rangos de `lema3.py` tardaron de 8 a 20 minutos. `induccion_testigos.py` tardó 9 minutos. Cada corrida de `v5_rejilla.py` tardó menos de un minuto. `lema6.py` tarda segundos.

### Archivos de la ronda 4

Todos están en [revision_induccion/](revision_induccion/). El archivo de testigos quedó fuera del repo.

| archivo | contenido |
|---|---|
| `lema6.py` | Lema 6: cotas de los vectores de $E$ y vectores que descarta el lema |
| `bloques_control.py` | cambiado: rango de $n$ y modo `junta` |
| `lema6_cotas.log` | región, holguras, carga, $mo$ y cota (f) de los vectores de $E$ |
| `lema6_lista.log` | vectores de las bases con $m \le 10$ que descarta el Lema 6 |
| `bloques_control_m10_rangos.log` | mi control de la base de $m = 10$, en cuatro rangos de $n$ |
| `bloques_control_m10.log` | la junta de los cuatro rangos |
| `lema3_m10_n60.log` | Lema 3 con $m = 10$ y $24 \le n \le 60$, en cuatro rangos |
| `induccion_testigos_m10.log` | cadenas del paso con $m = 10$ y $24 \le n \le 30$ |
| `v5_rejilla_m10.log` | cuadrículas para los dos vectores del Lema 6 y para un vecino |

## 13. Ronda 5

12 de diciembre de 2026. Revisé la versión de INDUCCION.md con SHA-1 `3488254a`, de 329 líneas. Los números de línea de esta sección remiten a esa versión. El commit `5e1428d` tiene la ronda 4. Revisé lo nuevo desde ese commit. Revisé también estos programas de `segmentos/`:

| archivo | líneas | SHA-1 |
|---|---|---|
| [segmentos/no_realizables.py](segmentos/no_realizables.py) | 61 | `2dcd0595` |
| [segmentos/cuadricula_pb.py](segmentos/cuadricula_pb.py) | 167 | `365b3ffe` |
| [segmentos/realizables_m11.py](segmentos/realizables_m11.py) | 78 | `c76e150d` |
| [segmentos/bloques.py](segmentos/bloques.py) | 299 | `4847da0d` |

### Qué leí

- INDUCCION.md, entera. Lo nuevo está en 3, 7, 12, 15, 16 y 18. En la §4, en 94, 96, 98, 99, 101 y 103. También en 166 a 181, 199, 209, 210, 218 a 223, 225, 231 y 249. En la §5, en 255 y 257 a 259. En la §6, en 294, 314, 324 a 326 y 329.
- MEZCLA.md, §1 y §6. TRES_MAS_UNO.md, §1.2 y Lema 3 (Dos Caras), con sus tres casos.
- El código nuevo de `segmentos/`: `cumple_g` y `motivo`, `relajado_q`, `partido` y `controla_partido`. También el cambio de `bloques.py` y los datos de `realizables_m11.py`. Leí el código después de mis cómputos del Lema 7 y de las configuraciones.
- Los registros `segmentos/bloques_m2.log` a `bloques_m11.log`, `induccion_red_m11.log`, `intentos_anchos_m11.log`, `cuadricula_pb_m11.log` y `realizables_m11.log`.
- Las frases nuevas de MEZCLA.md, del índice `RESULTADO.md` y de `PROMPT_SIGUIENTE.md`.

### Dictamen

**El Lema 7 está probado.** Su prueba a mano es correcta. Las dos cotas por punto salen de rectas disjuntas fuera de $q$. Las sumas por punto son correctas. La suma de las cotas da (e) y el doble de (d). El ejemplo es correcto.

**Mi código confirma los vectores de $E$.** Los doce de $m = 11$ están en mi región. Los cinco con $n = 10$ no cumplen (g). Los siete con $n = 22$ caen por el Lema 6. Dos de ellos tampoco cumplen (g). La cota (g) descarta los dos vectores del Lema 6 con $m = 10$. No descarta $v_5$.

**El párrafo del eje partido es correcto.** Valen todas las hipótesis del Lema 3 de TRES_MAS_UNO y de su caso 1. No falta ninguna hipótesis. `controla_partido` controla todo lo que usa la prueba. Mi verificador propio controla los dos ejes partidos. Con las configuraciones de $v_A$ y $v_B$ armé el ideal 3D entero. Es de orden, puro y tiene la serie pedida.

**$v_A$ y $v_B$ son realizables.** Mi control propio confirma las dos configuraciones. Mi codificación z3 no les halla cuadrícula relajada: `unsat`.

**Las bases de $m = 9$, 10 y 11 están comprobadas.** Mi verificador aprobó cada testigo, con su conteo. Con $m = 11$ aprobó 22.211.016 testigos: 22.211.014 cuadrículas relajadas y dos ejes partidos. Mi región tiene 22.211.028 vectores con $4 \le n \le 25$. Cada vector fuera de $E$ tiene un testigo aprobado. Los doce de $E$ están en mi región y no tienen testigo. Con $m = 9$ y $m = 10$, los testigos nuevos también pasan: 4.082.116 y 9.917.590.

**El Teorema 4 con $2 \le m \le 11$ está probado.** Excluir $E$ y tratar $P$ aparte no rompe la inducción. Cada vector de $E \cup P$ cumple $n \le 2m$. El paso baja a $n - k \ge 2m + 1$. Mi control del Lema 3 con $m = 11$ recorrió $26 \le n \le 60$. Los 649.995.810 vectores reducidos quedan en la región. Las cadenas con $26 \le n \le 30$ llegan a la base sin pasar por $E \cup P$.

En INDUCCION.md no hallé errores. Hallé un problema menor, M11, en MEZCLA.md. Hallé cinco observaciones, O26 a O30.

| afirmación | dictamen | base |
|---|---|---|
| Lema 7 | probado | prueba a mano revisada; cifras con mi código |
| los doce vectores de $E$ con $m = 11$ | confirmados | mi `lema7.py`: región, Lema 6 y cota (g) |
| (g) con los vectores del Lema 6 de $m = 10$ y con $v_5$ | confirmado | mi `lema7.py` |
| párrafo del eje partido | correcto | Lema 3 de TRES_MAS_UNO, caso 1; ideal 3D propio |
| `controla_partido` | completo | lo leí; mi verificador hace lo mismo |
| configuraciones de $v_A$ y $v_B$ | correctas | mi `realizables_control.py` |
| Teorema 4 con $m \le 11$ | probado | Lemas 1 a 3, 5, 6 y 7; eje partido; bases comprobadas |
| bases de $m = 9$, 10 y 11 | comprobadas | testigos aprobados por mi verificador |
| reducción con $m = 11$ | reproducida | 649.995.810 vectores con mi `lema3.py` |
| $v_A$ y $v_B$ sin cuadrícula relajada | confirmado | mi codificación z3: `unsat` |
| los doce de $E$ sin cuadrícula relajada | confirmado | mi codificación z3: `unsat` |
| cifras nuevas | iguales a los registros | tabla de abajo |
| arreglos de la ronda 4 | aplicados | M10 y O22 a O25 |
| MEZCLA.md, línea 244 | vieja | M11 |
| estilo | sin frases largas en INDUCCION.md | O30 |

### El Lema 7 a mano

- *Primera cota.* Dos rectas por $q$ solo comparten $q$. Así sus puntos de $T$ son distintos. Una recta $(2,2)$ o $(1,2)$ aporta dos. Una $(3,1)$ o $(2,1)$ aporta uno. El total es $\le m$.
- *Segunda cota.* Fuera de $q$, sus puntos de $Q$ también son distintos. Una recta $(3,1)$ aporta dos. Una $(2,2)$ o $(2,1)$ aporta uno. Una $(1,2)$ no aporta. El total es $\le n - 1$.
- *Sumas.* Cada recta cuenta una vez por cada punto suyo en $Q$. Así $\sum_q e_q = 3H_3$, $\sum_q d_q = 2C$, $\sum_q h_q = 2H$ y $\sum_q v_q = V$.
- *Relación con (d) y (e).* La primera cota suma $3H_3 + 4C + 2H + 2V \le nm$: es (e). La segunda suma $6H_3 + 2C + 2H \le n(n - 1)$: es el doble de (d).
- *Ejemplo.* $(10, 11, 8, 21, 0, 0)$ cumple (d) con igualdad: $24 + 21 = 45$. Así cada $q$ cumple $d_q + 2e_q = 9$. Con la primera cota sale $3e_q \ge 7$, o sea $e_q \ge 3$. Así $3H_3 \ge 30$, contra $24$. Las cuentas son correctas.
- La cota (g) es la parte de $Q$ del modelo por punto de MEZCLA, §6. Está en su línea 174. Allí $d_q$ y $e_q$ se llaman $c_q$ y $h_{3,q}$. Ver O26.

### Mi cómputo del Lema 7

`lema7.py` decide (g) de dos modos propios. El primero es programación entera con z3. El segundo es una programación dinámica propia. Las cotas tienen coeficientes $\ge 0$. Así alcanza con sumas $\ge$ las pedidas: después se bajan valores sueltos. La programación guarda el mayor $\sum_q v_q$ para cada terna de sumas. No usé `cumple_g`.

`lema7.py prueba` compara los dos modos con una fuerza bruta. Usa 240 vectores chicos al azar: 37 cumplen (g) y 203 no. Los tres métodos coinciden.

| vectores | en mi región | Lema 6 | cota (g) |
|---|---|---|---|
| cinco de $E$ con $m = 11$ y $n = 10$ | sí | no | no la cumplen |
| siete de $E$ con $m = 11$ y $n = 22$ | sí | los descarta | cinco la cumplen; $(22, 11, 70, 6, 4, 0)$ y $(22, 11, 70, 7, 2, 0)$ no |
| los dos del Lema 6 con $m = 10$ | sí | los descarta | no la cumplen |
| $v_5$ | sí | no | la cumple |
| $v_A$ y $v_B$ | sí | no | la cumplen |
| el ejemplo $(10, 11, 8, 21, 0, 0)$ | sí | no | no la cumple |

Así cada vector de $E$ con $m = 11$ cae por el lema que dice el registro.

**El barrido.** `lema7.py barrido 2 11` recorre cada base con $m \le 11$. Es mi región con $4 \le n \le 2m + 3$. La programación dinámica decide (g) en cada vector.

| $m$ | vectores de la base | (g) descarta | también el Lema 6 | en $E$ |
|---|---|---|---|---|
| 2 | 15 | 0 | 0 | 0 |
| 3 | 476 | 6 | 0 | 0 |
| 4 | 4.984 | 39 | 1 | 0 |
| 5 | 31.048 | 129 | 2 | 0 |
| 6 | 139.225 | 357 | 0 | 0 |
| 7 | 499.527 | 794 | 4 | 0 |
| 8 | 1.520.886 | 1.656 | 5 | 0 |
| 9 | 4.082.117 | 3.164 | 0 | 0 |
| 10 | 9.917.592 | 5.510 | 9 | 2 |
| 11 | 22.211.028 | 9.322 | 9 | 7 |

- Los conteos de vectores son los de mis controles de las bases.
- En total, (g) descarta 20.977 vectores. Solo nueve están en $E$. Ver O27.
- Con $m = 11$ y $n = 10$, (g) descarta 375 vectores. Cinco están en $E$.
- Con cada $m$, (g) descarta solo vectores con $n \le 2m$.
- Con $n \ge 2m + 1$, la segunda cota sale de la primera: $d_q + 2e_q + h_q \le 2(2d_q + e_q + h_q + 2v_q) \le 2m \le n - 1$. Allí (g) usa solo la primera cota. En las bases, esa cota sola no descarta ningún vector.

**El cruce.** `lema7.py cruce 11 10 200` controla la programación dinámica con z3 en $R_{11}(10)$. Esa región tiene 81.126 vectores. z3 confirma los 375 descartes. Confirma también 200 vectores al azar que cumplen (g).

### El eje partido en la prueba

Contrasté el párrafo de la línea 103 con MEZCLA, §1 y §6. Lo contrasté también con TRES_MAS_UNO, §1.2 y Lema 3.

- *Hipótesis del Lema 3.* $Q$ es simple de rango tres: es parte de un espacio lineal, y el Lema 2 de MEZCLA da $\operatorname{rk}(Q) = 3$. Vale $n = 12 \ge 4$. Vale $q_1 = 4 \le \lfloor 12/3 \rfloor$ y $q_2 = 3 \le \lfloor 12/3 \rfloor - 1$. Vale $q_1 + q_2 = 7 \le H_3 \le L_3$: cada recta $(3,1)$ da una recta de tres puntos de $Q$.
- *Caso 1.* Pide que la recta más grande de $Q$ tenga tres puntos. Lo da $Q$ pavimento con $H_3 \ge 1$. El caso da $\sigma = 0$. $G_Q^0$ omite $(3t, n - 3 - 3t, 0)$ con $t < q_1$ y $(3u, 0, n - 3 - 3u)$ con $u < q_2$.
- *Cierre.* El Lema 2 de TRES_MAS_UNO pide dos cosas. La columna $n - 1$ de cada cuadrícula lleva rebajas $\le a$: es (R4). La fila de abajo de cada una lleva $0$, $w$ o $2w$: es (R5). Los $2w$ de abajo van en columnas que $G_Q^0$ omite: lo da el caso 1.
- *Pureza.* Cada celda con rebaja tiene su sucesor en su propia cuadrícula. El eje partido no usa (R3′) ni (R3″). Así no pide unidades en $G_Q^0$ ni en $G_T^0$. Sirve cualquier $G_T^0$ puro con la serie de $T$. Con $m = 11$, el Lema 2 de MEZCLA da $\operatorname{rk}(T) = 3$.
- *Conteo.* Cada rebaja de las dos cuadrículas resta el término (1) de TRES_MAS_UNO. Así basta el conteo conjunto.

No falta ninguna hipótesis. Los dos testigos no tienen $2w$ en la fila de abajo de la cuadrícula 2. Ver O28.

**`controla_partido`.** Controla $1 \le m_1 \le m - 1$ y la cantidad de filas de cada cuadrícula. Controla $q_1 \le \lfloor n/3 \rfloor$, $q_2 = 0$ o $q_2 \le \lfloor n/3 \rfloor - 1$, y $q_1 + q_2 \le H_3$. Corre `mezcla.verifica_grilla` en cada cuadrícula, sin unidades. Esa función controla alturas, (R1) a (R5) y (R3) sin unidades. Acepta un $2w$ abajo solo en las columnas $3t$ o $3u$. Después controla el conteo conjunto. Es todo lo que usa la prueba. No controla el largo de cada fila. No importa: z3 da filas de $n$ celdas, y mi verificador lo controla.

**Mi verificador.** `nucleo.verifica_partido` es propio. En cada cuadrícula controla alturas, (R1) a (R5) y (R3) sin unidades. Las alturas usan las filas de esa cuadrícula. Controla también las columnas de los $2w$ de abajo y las hipótesis del Lema 3. Al final controla el conteo conjunto. `bloques_control.py negativo_eje` daña los dos ejes partidos de cinco modos: $q_1 = \lfloor n/3 \rfloor + 1$, $q_2 = \lfloor n/3 \rfloor$, $q_1 - 1$, $m_1 + 1$ y $H + 1$ en el vector. Cada daño es rechazado. Un sexto daño, $\sigma = 2$, no cambia nada: la cuadrícula 2 no tiene $2w$ abajo. Con $q_2 = 0$, mi verificador aprueba los dos testigos. Una $w$ abajo sin $0$ a su derecha usa (R3′): la versión estricta la rechaza.

**El ideal entero.** `realizables_control.py ideal` arma el ideal 3D de las cinco piezas de TRES_MAS_UNO, §1.2. Usa las dos configuraciones del autor y sus ejes partidos. $G_Q^0$ sale del caso 1 del Lema 3, escrito desde su prueba. $G_T^0$ es el símplice de grado 8: $T$ es uniforme en las dos. Controlé seis pares $(w, a)$, de $(1, 1)$ a $(4, 3)$. En cada uno, el ideal es de orden y puro. Tiene la serie del dual de la expansión ponderada, calculada por bases. Así Stanley vale para esas dos configuraciones con esos pesos.

### $v_A$ y $v_B$

`realizables_control.py configuraciones` lee las listas de rectas del autor con `ast`. No corre su código. Para cada configuración controla:

- cada par de puntos en una sola recta, con las rectas de dos puntos agregadas;
- rango tres del total, de $Q$ y de $T$;
- tipos de las rectas mixtas y vector;
- $Q$ pavimento, con $L_3 = 12$ en $v_A$ y $L_3 = 10$ en $v_B$;
- la cota por punto del Lema 7 en cada $q$;
- la cota por punto del Lema 1, (f), en cada $t$.

Las dos pasan. Las rectas de $T$ tienen a lo sumo dos puntos: $T$ es uniforme. La carga es $132 = nm$: no hay rectas $(1,1)$.

**Sin cuadrícula relajada.** `v5_rejilla.py fd` usa mi codificación z3 de la ronda 1, con el solver QF_FD de z3. La codificación es la misma. El solver es más rápido. Reproduce las respuestas de las rondas 3 y 4. Son las de $v_5$, los dos vectores del Lema 6 y su vecino. Con $v_A$ y $v_B$ da `unsat` en 1 s cada uno. Como control, dos vecinos con $n = 12$ dan `sat`: $(12, 11, 9, 26, 0, 0)$ y $(12, 11, 8, 26, 2, 0)$. Mi verificador aprueba sus cuadrículas. Así coincido con la nota: $v_A$ y $v_B$ no tienen cuadrícula relajada.

Con (R3″) libre, mi codificación sí halla cuadrícula para los dos. La de $v_A$ usa unidades de $G_T^0$ en siete filas. La de $v_B$, en nueve. Esas unidades existen si $T$ es uniforme, como en las dos configuraciones. El Teorema 4 no supone eso, como dice la línea 258. El eje partido no pide esas unidades.

**Los doce vectores de $E$.** Con `v5_rejilla.py fd`, los doce dan `unsat` en la clase relajada. Cada búsqueda tarda menos de 8 s. Con (R3″) libre, los cinco con $n = 10$ dan `sat`. Los siete con $n = 22$ dan `unsat`. No importa: ninguna configuración tiene esos vectores. Así mi codificación confirma la línea 258: los catorce no tienen cuadrícula relajada.

Con el solver general de z3, mi codificación no terminó en seis minutos. Pasó con $v_A$ y con $v_B$. Corté esas dos corridas.

### Mi control de las bases

`bloques_control.py` lee ahora también las líneas con eje partido. Las controla con mi `nucleo.verifica_partido`. Corrí cada base en rangos de $n$, en paralelo. Cada rango enumera mi región solo en sus $n$. El modo `junta` suma los rangos. Exige cada $n$ de 4 a $2m + 3$ una sola vez.

| $m$ | $n$ | vectores de mi región | con testigo aprobado | con eje partido | excluidos sin testigo | testigos rechazados | testigos fuera de mi región |
|---|---|---|---|---|---|---|---|
| 9 | 4 a 21 | 4.082.117 | 4.082.116 | 0 | 1, $v_5$ | 0 | 0 |
| 10 | 4 a 23 | 9.917.592 | 9.917.590 | 0 | 2, los del Lema 6 | 0 | 0 |
| 11 | 4 a 25 | 22.211.028 | 22.211.016 | 2, $v_A$ y $v_B$ | 12, los de $E$ | 0 | 0 |

- *$m = 11$.* Siete rangos: 4 a 17, 18 y 19, 20 y 21, 22, 23, 24, y 25. Los 22 conteos por $n$ coinciden con `segmentos/bloques_m11.log`. Los doce vectores de $E$ están en mi región y no tienen testigo. Las dos líneas con eje partido son las de $v_A$ y $v_B$. Mi verificador las aprueba. Los 22.211.016 testigos aprobados incluyen esos dos.
- *$m = 10$.* Cuatro rangos, como en la ronda 4: 4 a 17, 18 a 20, 21 y 22, y 23. Los 20 conteos por $n$ coinciden con `segmentos/bloques_m10.log`. Los dos vectores del Lema 6 están en mi región y no tienen testigo.
- *$m = 9$.* Dos rangos: 4 a 18, y 19 a 21. Los 18 conteos por $n$ coinciden con `segmentos/bloques_m9.log`. $v_5$ está en mi región y no tiene testigo.

Los archivos de testigos vinieron con el pedido de la ronda. Sus SHA-1 empiezan con `b72ff8c2` ($m = 9$), `f2724396` ($m = 10$) y `9f9a35d0` ($m = 11$). No los copié al repo. No corrí `bloques.py`: mi control no depende de cómo se armaron los testigos.

### El paso inductivo

- Cada vector de $E \cup P$ cumple $n \le 2m$. Con $m = 11$, los de $E$ tienen $n = 10$ o $n = 22$. $v_A$ y $v_B$ tienen $n = 12$. El paso usa solo vectores con $n - k \ge 2m + 1 = 23$. Así nunca pide la cuadrícula de un vector de $E \cup P$.
- Siete vectores de $E$ tienen $n = 22 = 2m$. Quedan justo debajo del piso del paso. Un excluido con $n \ge 23$ rompería la inducción. No es el caso. `bloques.py` lo exige con un `assert`.
- `lema3.py` corrió con $m = 11$ en cinco rangos de $n$: 26 a 40, 41 a 47 y 48 a 52. Siguen 53 a 57 y 58 a 60. Suman 649.995.810 vectores, como `segmentos/induccion_red_m11.log`. Ningún reducido sale de mi región. Los márgenes mínimos son 0 en (b), (e) y (f). Son 5 en (c) y 12 en (d).
- `induccion_testigos.py` recorre $R_{11}(n)$ con $26 \le n \le 30$: 26.119.910 vectores. Baja cada uno con mi regla del Lema 3 hasta la base. Cada cadena queda en mi región y termina con $23 \le n \le 25$. Ninguna pasa por un vector de $E \cup P$. Cada vector final tiene testigo.
- En 20.000 vectores por cada $n$, el programa arma la cuadrícula entera. Pone los bloques del Lema 2 a la izquierda del testigo. Mi verificador aprobó las 100.000 cuadrículas y los 99.325 testigos usados.
- `induccion_testigos.py` lee ahora el archivo de testigos dos veces. La primera guarda solo claves. Así usa menos memoria. Con $m = 4$ da la salida de la versión de la ronda 4. Solo agrega líneas de avance.

### Las cifras nuevas

| lugar | cifra | mi resultado |
|---|---|---|
| línea 96, vectores de $E$ | uno con $m = 9$, dos con $m = 10$ y doce con $m = 11$ | iguales a los registros y a mis controles de las bases |
| línea 176, ejemplo | $2C + 6H_3 = 90$, $e_q \ge 3$ y $3H_3 \ge 30$ | correctas |
| línea 178, cota (g) | cinco vectores con $n = 10$; los dos del Lema 6 con $m = 10$; no $v_5$ | iguales, con mi `lema7.py` |
| línea 180, rectas de $v_A$ y $v_B$ | 12 y 24; 10, 25 y 1; carga 132 | iguales, con mi `realizables_control.py` |
| línea 180, eje partido | $m_1 = 3$, $q_1 = 4$ y $q_2 = 3$ | igual al registro; mi verificador lo aprueba |
| línea 210, las dos codificaciones con $m \le 10$ | los mismos vectores | los registros nuevos de $m = 9$ y 10 listan los vectores de la ronda 4 |
| tabla de bloques, $m \le 10$ | sin cambios en los conteos | registros rehechos: mismos conteos |
| tabla de bloques, $m = 11$ | 22.211.028 vectores y 22.211.016 con cuadrícula | iguales, con mi región y mi verificador |
| tabla de bloques, finales de ancho $\ge 3$ con $m = 11$ | 4.560 | 4.560 en el registro |
| tabla de bloques, tiempos con $m = 6$ a 11 | 9 s, 51 s, 5 min, 19 min, 52 min y 120 min | 9, 51, 293, 1.168, 3.106 y 7.196 s en los registros |
| línea 225, finales de ancho 5 con $m = 11$ | 33 | 33 en el registro: 13 con $n = 13$, 5 con $n = 16$, 1 con $n = 19$ y 14 con $n = 21$ |
| línea 231, sin descomponer con $m = 11$ | 81: cuarenta con $n = 10$ y los demás con $12 \le n \le 22$ | iguales al registro y a `intentos_anchos_m11.log` |
| línea 231, z3 con $m = 11$ | 67 cuadrículas; catorce sin ella: cinco, siete y dos | iguales al registro |
| línea 249, reducción con $m = 11$ | 649.995.810 | igual, con mi `lema3.py` |
| línea 257, con $m = 11$ | quedan 81; 2.867 genéricos útiles | iguales a los registros |
| línea 258, catorce sin cuadrícula relajada | catorce | mi codificación z3 da `unsat` en los catorce |
| `RESULTADO.md` y `PROMPT_SIGUIENTE.md` | 93, quince y diecisiete | $7 + 19 + 67$; $1 + 2 + 12$; $15 + 2$ |

### Estilo

`estilo.py` no halla frases de más de 15 palabras en INDUCCION.md. Tampoco en las frases nuevas de MEZCLA.md, `RESULTADO.md` y `PROMPT_SIGUIENTE.md`. Hay un adverbio de relleno en la línea 209: "mucho más rápido". Ver O30.

### Hallazgos de la ronda 5

En INDUCCION.md no hallé errores.

- **M11. Una sugerencia vieja en MEZCLA.md (línea 244).** La línea dice: "El mapa sugiere que alcanzan cuadrículas únicas relajadas (§6)". Esta ronda la cambió, pero dejó esa frase. INDUCCION.md muestra lo contrario con $m = 11$: $v_A$ y $v_B$ son realizables y no tienen cuadrícula relajada. Arreglo:

  > El mapa sugería que alcanzan cuadrículas únicas relajadas (§6). Con $m = 11$ no alcanzan: INDUCCION.md da dos vectores realizables sin ellas.

- **O26. Las letras del Lema 7 (líneas 166 y 170).** El lema usa $d_q$ y $e_q$, como la prueba del Lema 5 (línea 118). MEZCLA, §6, línea 174, llama $c_q$ y $h_{3,q}$ a las mismas cantidades. La línea 170 remite a ese modelo. No dice el cambio de letras. Además, "sus rectas" nombra rectas, no cantidades. La línea 118 tiene la misma frase. Arreglo, en la línea 166:

  > Sea $d_q$ la cantidad de rectas $(2,2)$ por $q$. Sean $e_q$, $h_q$ y $v_q$ las de $(3,1)$, $(2,1)$ y $(1,2)$.

  Y en la línea 170:

  > Allí $d_q$ y $e_q$ se llaman $c_q$ y $h_{3,q}$.

- **O27. La cota (g) descarta muchos más vectores (líneas 15 y 258).** Mi barrido recorre las bases con $m \le 11$. La cota (g) descarta 20.977 vectores. Con $m = 11$ y $n = 10$ descarta 375. Solo nueve de los 20.977 están en $E$. Los demás tienen testigo aprobado en mis controles de las bases. Así tienen cuadrícula relajada, aunque ninguna configuración los tiene. La línea 15 dice "ninguna configuración tiene cinco vectores de $R_{11}(10)$". La frase es cierta, pero sugiere que son solo cinco. Arreglo, en la línea 15:

  > Así ninguna configuración tiene 375 vectores de $R_{11}(10)$. Cinco de ellos no tienen cuadrícula relajada (§4).

  Y en la línea 258, después de "Solo dos no tienen cuadrícula relajada":

  > En las bases con $m \le 11$, la cota (g) descarta 20.977 vectores (REVISION_INDUCCION.md, §13). Solo nueve no tienen cuadrícula relajada.

- **O28. Los dos ejes partidos sirven para todo $Q$ (líneas 103 y 259).** En los dos testigos, la cuadrícula 2 no tiene $2w$ abajo. Así sirven también con $q_2 = 0$. Mi verificador los aprueba con $q_2 = 0$. Con $q_2 = 0$, el Lema 3 de TRES_MAS_UNO vale en sus tres casos. Así los dos testigos están en la clase eje robusto de MEZCLA, §6. Esa clase vale para todo $Q$. La línea 103 los pone en la clase eje $\sigma = 0$. La línea 259 dice "Pide $Q$ pavimento, como el Teorema 4". Para estos dos testigos no hace falta. La prueba no cambia: el Teorema 4 supone $Q$ pavimento por las cuadrículas relajadas. Arreglo, en la línea 259:

  > Con $m = 11$, alcanza el eje partido. Los dos testigos no tienen $2w$ abajo en la cuadrícula 2. Así sirven para todo $Q$.

- **O29. Una frase ambigua (línea 96).** "Los Lemas 5, 6 y 7 descartan cada uno" admite dos lecturas. Arreglo:

  > Cada uno cae por el Lema 5, el 6 o el 7.

- **O30. Dos detalles de la base por bloques (línea 209 y registro de $m = 11$).**
  - Línea 209: "Es mucho más rápido que la codificación con enteros de mezcla.py". "Mucho" es un adverbio de relleno, y la frase no da cifras. Arreglo:

    > Es más rápido que la codificación con enteros de mezcla.py.

  - `bloques.py` no escribe la respuesta de z3 con los vectores de $E$. Escribe solo el lema que los descarta. La línea 258 dice que los catorce de $m = 11$ no tienen cuadrícula relajada. Para los doce de $E$, eso pide `unsat`, no un tope. En el registro, la fase de z3 entera tardó 83 s. Tiene 81 búsquedas de cuadrícula relajada y dos de eje partido. El tope es de una hora por búsqueda. Así z3 respondió `unsat`, pero el registro no lo dice. Mi codificación da `unsat` con los doce. Arreglo: que `bloques.py` escriba la respuesta de z3 en la línea de cada vector descartado.

### Mis arreglos de la ronda 4

El commit `5e1428d` ya tiene los arreglos de la ronda 4.

| hallazgo | estado | dónde |
|---|---|---|
| M10 | aplicado | línea 257 |
| O22 | aplicado | líneas 12, 158 y 164 |
| O23 | aplicado | línea 258 |
| O24 | aplicado | línea 160 |
| O25 | aplicado | `PROMPT_SIGUIENTE.md`, línea 18, con otra redacción |

### Frases nuevas en otras notas

- MEZCLA.md, línea 18: correcta. Línea 244: ver M11.
- `RESULTADO.md`, línea 118: correcta. Los 93 vectores de z3 son 7, 19 y 67, con $m = 9$, 10 y 11. Los quince vectores son 1, 2 y 12. Los diecisiete son los quince y $v_A$ y $v_B$.
- `PROMPT_SIGUIENTE.md`, línea 18: correcta.

### Reproducción de la ronda 5

Desde `revision_induccion/`. Los archivos `testigos_m9.gz`, `testigos_m10.gz` y `testigos_m11.gz` son los de `bloques.py base m`, fuera del repo:

```
python3 lema7.py prueba
python3 lema7.py vectores
python3 lema7.py barrido 2 11
python3 realizables_control.py configuraciones
python3 realizables_control.py ideal testigos_m11.gz
python3 bloques_control.py negativo_eje 11 testigos_m11.gz
python3 lema7.py cruce 11 10 200
python3 v5_rejilla.py fd 40 12,11,12,24,0,0
python3 v5_rejilla.py fd 40 12,11,10,25,0,1
python3 v5_rejilla.py fd 40 12,11,9,26,0,0
python3 v5_rejilla.py fd 40 12,11,8,26,2,0
E11="10,11,7,21,2,0 10,11,8,21,0,0 10,11,8,21,0,1 10,11,7,21,0,2 10,11,7,22,0,0 22,11,70,1,14,0 22,11,70,2,12,0 22,11,70,3,10,0 22,11,70,4,8,0 22,11,70,5,6,0 22,11,70,6,4,0 22,11,70,7,2,0"
for v in $E11; do python3 v5_rejilla.py fd 600 $v; done
python3 bloques_control.py 11 testigos_m11.gz n=4-17 $E11
python3 bloques_control.py 11 testigos_m11.gz n=18-19 $E11
python3 bloques_control.py 11 testigos_m11.gz n=20-21 $E11
python3 bloques_control.py 11 testigos_m11.gz n=22-22 $E11
python3 bloques_control.py 11 testigos_m11.gz n=23-23 $E11
python3 bloques_control.py 11 testigos_m11.gz n=24-24 $E11
python3 bloques_control.py 11 testigos_m11.gz n=25-25 $E11
python3 bloques_control.py junta 11 bloques_control_m11_rangos.log
python3 bloques_control.py 10 testigos_m10.gz n=4-17 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=18-20 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=21-22 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py 10 testigos_m10.gz n=23-23 19,10,54,5,4,0 19,10,54,6,2,0
python3 bloques_control.py junta 10 bloques_control_m10_r5_rangos.log
python3 bloques_control.py 9 testigos_m9.gz n=4-18 10,9,7,17,0,0
python3 bloques_control.py 9 testigos_m9.gz n=19-21 10,9,7,17,0,0
python3 bloques_control.py junta 9 bloques_control_m9_r5_rangos.log
python3 lema3.py 11 26 40
python3 lema3.py 11 41 47
python3 lema3.py 11 48 52
python3 lema3.py 11 53 57
python3 lema3.py 11 58 60
python3 induccion_testigos.py 11 testigos_m11.gz 30 20000 $E11 12,11,12,24,0,0 12,11,10,25,0,1
python3 estilo.py ../INDUCCION.md
```

Los tiempos son de una Mac con otros cómputos en paralelo. Los siete rangos de `bloques_control.py` con $m = 11$ tardaron de 15 a 28 minutos cada uno. Los cuatro de $m = 10$ tardaron de 10 a 16 minutos. Los dos de $m = 9$ tardaron 8 y 9 minutos. Los cinco rangos de `lema3.py` tardaron de 15 a 38 minutos. `induccion_testigos.py` tardó 15 minutos. `lema7.py barrido 2 11` tardó 24 minutos. `lema7.py cruce` tardó 11 minutos. Cada búsqueda de `v5_rejilla.py fd` tardó menos de 8 s. Los otros modos tardan segundos.

### Archivos de la ronda 5

Todos están en [revision_induccion/](revision_induccion/). Los archivos de testigos quedaron fuera del repo.

| archivo | contenido |
|---|---|
| `lema7.py` | Lema 7: la cota (g) por z3 y por programación dinámica, y el barrido de las bases |
| `realizables_control.py` | las configuraciones de $v_A$ y $v_B$, y su ideal 3D con el eje partido |
| `nucleo.py` | cambiado: `verifica_estricta` y `verifica_partido`, para el eje partido |
| `bloques_control.py` | cambiado: testigos con eje partido y modo `negativo_eje`, con el control de $q_2 = 0$ |
| `v5_rejilla.py` | cambiado: modos `sola` y `fd`; `fd` usa el solver QF_FD de z3 |
| `induccion_testigos.py` | cambiado: lee el archivo de testigos dos veces; la primera guarda solo claves |
| `lema7_prueba.log` | la programación dinámica y z3 contra fuerza bruta |
| `lema7_vectores.log` | región, Lema 6 y cota (g) de $E$, $v_5$, $v_A$, $v_B$ y el ejemplo |
| `lema7_barrido.log` | vectores de las bases con $m \le 11$ que descarta (g) |
| `lema7_cruce.log` | z3 confirma la programación dinámica en $R_{11}(10)$ |
| `realizables_configuraciones.log` | las configuraciones de $v_A$ y $v_B$ |
| `realizables_ideal.log` | el ideal 3D con el eje partido, con seis pares $(w, a)$ |
| `bloques_negativo_eje.log` | los daños de cada eje partido, y los dos ejes con $q_2 = 0$ |
| `v5_rejilla_m11.log` | mi búsqueda de cuadrícula relajada: $v_A$, $v_B$, dos vecinos y los doce de $E$ |
| `bloques_control_m11_rangos.log` | mi control de la base de $m = 11$, en siete rangos de $n$ |
| `bloques_control_m11.log` | la junta de los siete rangos |
| `bloques_control_m10_r5_rangos.log` | mi control de los testigos nuevos de $m = 10$, en cuatro rangos |
| `bloques_control_m10_r5.log` | la junta de los cuatro rangos |
| `bloques_control_m9_r5_rangos.log` | mi control de los testigos nuevos de $m = 9$, en dos rangos |
| `bloques_control_m9_r5.log` | la junta de los dos rangos |
| `lema3_m11_n60.log` | Lema 3 con $m = 11$ y $26 \le n \le 60$, en cinco rangos |
| `induccion_testigos_m11.log` | cadenas del paso con $m = 11$ y $26 \le n \le 30$ |

## 14. Ronda 6

12 de diciembre de 2026. Revisé la versión de INDUCCION.md con SHA-1 `eb9a6403`, de 346 líneas. Los números de línea de esta sección remiten a esa versión. El commit `8b11e86` tiene la ronda 5. Revisé lo nuevo desde ese commit. Revisé también el cambio de [segmentos/bloques.py](segmentos/bloques.py). Su versión nueva tiene 305 líneas, y su SHA-1 empieza con `100eafb8`.

### Qué leí

- INDUCCION.md, entera. Lo nuevo está en 7, 12, 16 y 19. En la §4, en 95, 97, 99, 100 y 102. También en 181 a 190, 210, 221 y 235. Por último, en 237, 245, 246 y 264. En la §5, en 270, 272 y 273. En la §6, en 310 y 331.
- El diff de `segmentos/bloques.py` y el registro nuevo `segmentos/induccion_red_m12.log`.
- Los registros de las dos corridas de `bloques.py base 12`. El de la segunda es `segmentos/bloques_m12.log`.
- Las frases nuevas de MEZCLA.md, del índice `RESULTADO.md` y de `PROMPT_SIGUIENTE.md`.

### Dictamen

**El Lema 8 está probado.** Su prueba a mano es correcta. En el caso (i), la carga y la cota $nm$ bajan $3m$. $V$ no cambia. Sumar uno da una biyección entre dos conjuntos. Uno tiene los enteros $\le n'/3$ con la paridad de $n'$. El otro tiene los enteros $\le n/3$ con la paridad de $n$. Así $o(n) = o(n - 3) + 1$. En los casos (ii) y (iii) vale $o(n') \ge 1$ y $H_3' = H_3 \le m$. Así el Lema 6 no descarta $v'$.

**La estructura nueva del Teorema 4 es correcta.** La inducción corre fuera de $E \cup P \cup X$. La base da cuadrícula a todo vector fuera de $E \cup P$: cubre de más. El paso parte de $v$ fuera de $X$. El Lema 8 deja $v'$ fuera de $X$. Con $n - k > 2m$, eso deja $v'$ fuera de $E \cup P$. El cierre vale. El Lema 6 saca la configuración de $X$. Los Lemas 5, 6 y 7 la sacan de $E$.

**Los ocho excluidos de $m = 12$ están en $R_{12}(25)$ y en $X$.** Lo comprobé con `lema8.py`. Mi codificación z3 tampoco les halla cuadrícula relajada: responde `unsat` en los ocho.

**El Lema 8 vale en mis números.** Con $2 \le m \le 12$ y $2m + 4 \le n \le 60$, ningún vector fuera de $X$ tiene su reducido en $X$. Con $m = 12$ y $28 \le n \le 30$, las cadenas enteras tampoco pasan por $X$.

**La base de $m = 12$ está comprobada.** Mi verificador aprueba los 46.513.707 testigos del archivo nuevo. Mi región coincide $n$ por $n$ con la del autor. Solo los ocho excluidos quedan sin testigo. El archivo nuevo repite el primero y agrega ocho vecinos con $H_3 = 87$. Mi z3 ya les había hallado cuadrícula.

**La reducción de $m = 12$ queda en la región.** Mi `lema3.py` recorre $28 \le n \le 60$: 1.041.143.983 vectores, como el registro del autor. Todos los reducidos caen en mi región.

**El cambio de `bloques.py` es correcto.** El `assert` nuevo pide lo que usa la prueba. Los índices de `pad` caben en `int16`.

En INDUCCION.md no hallé errores. Dejo tres observaciones, O31 a O33.

| afirmación | dictamen | base |
|---|---|---|
| Lema 8 | probado | prueba a mano revisada; `lema8.py o`; el Lema 8 en números |
| estructura del Teorema 4 con $X$ | correcta | lectura de la prueba |
| Teorema 4 con $m \le 12$ | probado, con la base comprobada | Lemas 1 a 3 y 5 a 8; bases comprobadas |
| los ocho excluidos de $m = 12$ | en $R_{12}(25)$ y en $X$ | mi `lema8.py vectores` |
| los ocho sin cuadrícula relajada | sin cuadrícula: `unsat` | mi codificación z3 |
| base de $m = 12$ | comprobada | archivo nuevo con mi verificador |
| reducción con $m = 12$ | comprobada | mi `lema3.py` |
| cambio de `bloques.py` | correcto | lectura del diff |
| arreglos de la ronda 5 | aplicados | M11 y O26 a O30 |
| estilo | sin frases largas en INDUCCION.md | `estilo.py` |

### El Lema 8 a mano

- *Definición.* El Lema 6 descarta $v$ si la carga es $nm$, $V = 0$ y $H_3 > m\,o(n)$. Llamo $X$ a ese conjunto, como la prueba del Teorema 4.
- *Caso (i).* Vale $v' = (n - 3, m, H_3 - m, C, H, V)$. La carga baja $3m$: $3(H_3 - m) + 4C + 2H + 2V$. La cota baja $3m$: $(n - 3)m$. Así $v'$ tiene carga $n'm$ si y solo si $v$ tiene carga $nm$. $V$ no cambia.
- *La paridad.* Sea $k \le n'/3$ con la paridad de $n'$. Entonces $k + 1 \le n/3$, y $k + 1$ tiene la paridad de $n$. La vuelta resta uno. Así $o(n) = o(n') + 1$. Luego $H_3 = H_3' + m > m\,o(n') + m = m\,o(n)$.
- *Casos (ii) y (iii).* Vale $n' = n - 2$ o $n' = n - 1$. Así $n' \ge 2m + 2 \ge 6$. Con $n'$ par, $2 \le n'/3$. Con $n'$ impar, $n' \ge 7$ y $1 \le n'/3$. Así $o(n') \ge 1$. Además $H_3' = H_3 \le m$: es la condición de esos casos. Luego $H_3' \le m\,o(n')$.
- *Una observación.* En el caso (i) vale también la vuelta: $v \in X$ si y solo si $v' \in X$. En los casos (ii) y (iii), ni $v$ ni $v'$ están en $X$: vale $o(n) \ge 1$ y $H_3 \le m$. Mis números lo muestran: cada vector de $X$ tiene su reducido en $X$.

`lema8.py o` controla $o(n)$ contra una fuerza bruta con $0 \le n \le 3000$. Controla también $o(n) = o(n - 3) + 1$ y $o(n) \ge 1$ con $n \ge 6$.

### La estructura del Teorema 4

- *Inducción.* La afirmación es: todo vector de $R_m(n)$ fuera de $E \cup P \cup X$ tiene una cuadrícula relajada. Es más débil que la de la ronda 5. Alcanza: una configuración no está en $X$, por el Lema 6.
- *Base.* Los cómputos dan cuadrícula a todo vector de $R_m(n) \setminus (E \cup P)$, con $n \le 2m + 3$. Eso incluye la afirmación.
- *Paso.* Sea $n \ge 2m + 4$ y $v \notin X$. El Lema 3 da $v' \in R_m(n - k)$, con $n - k \ge 2m + 1$. Por el Lema 8, $v' \notin X$. Cada vector de $E \cup P$ cumple $n \le 2m$ o está en $X$. Como $n - k > 2m$, vale $v' \notin E \cup P$. La hipótesis inductiva da la cuadrícula de $v'$. El Lema 2 la extiende a $v$.
- *La condición sobre $E \cup P$.* Con $m \le 11$, cada vector de $E \cup P$ cumple $n \le 2m$. Con $m = 12$, los ocho de $E$ tienen $n = 25 = 2m + 1$, y están en $X$. `bloques.py` lo exige con su `assert` nuevo.
- *Cierre.* El vector de una configuración está en $R_m(n)$, por el Lema 1. No está en $X$, por el Lema 6. No está en $E$, por los Lemas 5, 6 y 7. Fuera de $P$, la inducción le da su cuadrícula relajada.

### Los ocho vectores excluidos

`lema8.py vectores` controla los ocho $(25, 12, 88, C, 18 - 2C, 0)$, con $1 \le C \le 8$.

- *Región.* Los ocho están en mi $R_{12}(25)$. Mi $h_3^{\max}(25, 12, C, 0)$ vale $96 - C$. Con $C = 8$, la cota (f) es justa. Con $C = 9$, el vector $(25, 12, 88, 9, 0, 0)$ ya no está en la región: $h_3^{\max} = 87$.
- *Las otras cotas.* (b) y (c) sobran. (d): $3H_3 + C + H = 282 - C \le 300 = \binom{25}{2}$. (e): la carga vale 300, justa.
- *Lema 6.* La carga vale $3 \cdot 88 + 4C + 2(18 - 2C) = 300 = 25 \cdot 12$. Vale $V = 0$. Vale $o(25) = 7$: 7 es impar y $7 \le 25/3$. Así $m\,o = 84 < 88$. El Lema 6 descarta los ocho.
- *Vecinos.* Los nueve $(25, 12, 87, C, 19 - 2C, 0)$, con $1 \le C \le 9$, tienen carga 299. El Lema 6 no los descarta. Están en mi región.
- *Previos.* El caso (i) del Lema 3 llega a los ocho desde $(28, 12, 100, C, 18 - 2C, 0)$. Los casos (ii) y (iii) no llegan: piden $H_3 \le m$. Los ocho previos están en mi región y en $X$. Tienen carga $336 = 28 \cdot 12$, y $100 > 96 = 12\,o(28)$.
- *Cota (g).* Mi `lema7.py` (ronda 5) dice que los ocho cumplen la cota (g). La cumplen también los otros 22 vectores de $X$ con $n = 25$ y los nueve vecinos. Así solo el Lema 6 descarta los ocho. Con $m = 10$, la cota (g) descartaba también los dos del Lema 6.
- *z3 con mi codificación.* `v5_rejilla.py` (ronda 3) busca una cuadrícula relajada con mi codificación. Usa el solver QF_FD de z3. Responde `unsat` en los ocho, entre 3 y 37 segundos. Con (R3″) libre, es decir, con unidades de $G_T^0$, también responde `unsat`. Así confirmo con código propio la respuesta de z3 del autor. Este cómputo no es parte de la prueba: el Lema 6 descarta los ocho.

### $X$ en los pisos de la base

`lema8.py base 12` cuenta los vectores de mi región en $X$ con $2m + 1 \le n \le 2m + 3$. El paso llega a esos $n$.

| $m$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| $n$ | 7 | 10 | 13 | 13 | 16 | 19 | 19 | 22 | 25 | 25 |
| vectores en $X$ | 1 | 2 | 4 | 6 | 9 | 12 | 16 | 20 | 25 | 30 |

- *Solo con $n \equiv 1 \pmod 3$.* Es fácil de probar. Si $n \not\equiv 1 \pmod 3$, vale $o(n) = \lfloor n/3 \rfloor$. La cota (f) da $H_3 \le m \lfloor n/3 \rfloor$: cada punto de $T$ aporta a lo sumo $\lfloor n/3 \rfloor$. Así ningún vector de $R_m(n)$ está en $X$. Si $n = 3k + 1$, vale $o(n) = k - 1$: $k$ tiene la otra paridad.
- *La cantidad.* Sea $n = 3k + 1 \ge 2m + 1$, con $m \ge 3$ y $V = 0$. Un punto con $c \ge 1$ rectas $(2,2)$ pierde $\lceil (2c - 1)/3 \rceil \ge c/2$ ternas. Así $h_3^{\max} = mk - C$, con $1 \le C \le m$. Lo alcanzan $C$ puntos con $c = 2$.
- Sigue la cantidad. Un vector de $X$ tiene $H_3 = m(k - 1) + j$, con $j \ge 1$. La carga $nm$ da $2H = 4m - 3j - 4C$. Así $j = 2i$ es par, y $H = 2m - 3i - 2C$. La cota (f) da $C \le m - 2i$, y eso implica $H \ge 0$. Las cotas (b), (c) y (d) sobran: (d) usa $3k \ge 2m$.
- Así $X \cap R_m(n)$ tiene $\sum_{i \ge 1} \max(0, m - 2i) = \lfloor (m - 1)^2 / 4 \rfloor$ vectores. No depende de $n$. La tabla lo comprueba con $3 \le m \le 12$.
- Con $m \le 11$, la base da cuadrícula relajada a todos. Con $m = 12$, son los $(25, 12, H_3, C, H, 0)$ con carga 300 y $H_3 \in \{86, 88, 90, 92, 94\}$. Hay 10, 8, 6, 4 y 2. Solo los ocho con $H_3 = 88$ no tienen cuadrícula.
- Así el paso puede llegar a $X$ con todo $m \ge 3$. Antes no importaba: la base cubría esos vectores. Con $m = 12$, el Lema 8 hace falta.

### El Lema 8 en números

`lema3.py` aplica la regla del Lema 3 a cada vector de mi región, con $2m + 4 \le n \le 60$. Ahora cuenta también $X$. Para cada $v$ mira si $v$ está en $X$. Mira también si su reducido $v'$ está en $X$. El Lema 8 falla si $v'$ está en $X$ y $v$ no.

| $m$ | $n$ | vectores | reducidos fuera de la región | en $X$ | con $v' \in X$ | fallas del Lema 8 | $X$ esperado |
|---|---|---|---|---|---|---|---|
| 2 | $8 \le n \le 60$ | 22.196 | 0 | 0 | 0 | 0 | 0 |
| 3 | $10 \le n \le 60$ | 289.692 | 0 | 17 | 17 | 0 | 17 |
| 4 | $12 \le n \le 60$ | 1.725.345 | 0 | 32 | 32 | 0 | 32 |
| 5 | $14 \le n \le 60$ | 6.728.909 | 0 | 60 | 60 | 0 | 60 |
| 6 | $16 \le n \le 60$ | 20.088.510 | 0 | 90 | 90 | 0 | 90 |
| 7 | $18 \le n \le 60$ | 49.904.904 | 0 | 126 | 126 | 0 | 126 |
| 8 | $20 \le n \le 60$ | 108.391.534 | 0 | 156 | 156 | 0 | 156 |
| 9 | $22 \le n \le 60$ | 212.484.634 | 0 | 208 | 208 | 0 | 208 |
| 10 | $24 \le n \le 60$ | 384.091.470 | 0 | 240 | 240 | 0 | 240 |
| 11 | $26 \le n \le 60$ | 649.995.810 | 0 | 275 | 275 | 0 | 275 |
| 12 | $28 \le n \le 60$ | 1.041.143.983 | 0 | 330 | 330 | 0 | 330 |

- Ningún vector fuera de $X$ tiene su reducido en $X$. Es el Lema 8.
- Cada vector de $X$ tiene su reducido en $X$. Es la vuelta del caso (i). Todo vector de $X$ usa el caso (i): vale $H_3 > m\,o(n) \ge m$.
- Con $6 \le m \le 12$, los totales coinciden con la tabla del paso de la §4. Con $3 \le m \le 5$, esa tabla usa otros rangos de $n$.
- La última columna es $\lfloor (m - 1)^2/4 \rfloor$ por la cantidad de $n \equiv 1 \pmod 3$ del rango. Coincide con la columna de $X$ en cada $m$.

**Las cadenas con $X$.** `induccion_testigos.py` tiene ahora un modo `X`. Sigue la prueba del Teorema 4. Salta los vectores de $X$. Baja cada vector con el Lema 3 hasta la base. Exige que ningún reducido quede en $X$. Exige que cada cadena llegue a un vector con testigo. Arma 20.000 cuadrículas al azar por $n$, con los testigos de la base. Las controla con `nucleo.verifica`.

Con el primer archivo y $28 \le n \le 30$:

| $n$ | fuera de $X$ | en $X$ | cadenas a un vector sin testigo |
|---|---|---|---|
| 28 | 8.060.134 | 30 | 8 |
| 29 | 8.980.005 | 0 | 0 |
| 30 | 9.952.684 | 0 | 0 |

- Ningún reducido queda en $X$. Ninguna cadena pasa por los ocho excluidos.
- Los 30 vectores de $X$ con $n = 28$ son los que da la fórmula de arriba.
- Ocho cadenas llegan a vectores sin testigo en el primer archivo. Son las de los $(28, 12, 99, C, 19 - 2C, 0)$, con $2 \le C \le 9$. El caso (i) los baja a los ocho vecinos que faltan. Con el archivo nuevo, toda cadena llega a un vector con testigo.
- Con $n = 28$, el caso (i) llega a 5.619.190 vectores con $n = 25$. Son todos los de $R_{12}(25)$ fuera de $X$: el caso (i) es inyectivo.
- La muestra arma 60.000 cuadrículas: el testigo de la base y los bloques del Lema 2 a su izquierda. `nucleo.verifica` las aprueba, con su conteo. Aprueba también los 59.922 testigos de la base que usan.

### La base de $m = 12$ con mi verificador

- *Un verificador por columnas.* Mi `nucleo.verifica` tarda unos 450 µs por cuadrícula con $m = 12$. Con 46,5 millones de líneas, son unas seis horas de CPU. Escribí `nucleo.verifica_texto`. Hace los controles de `verifica` columna por columna.
- *Por qué alcanza la columna.* Cada regla de `verifica` mira una celda y su vecina derecha. Mira también su vecina de abajo y la celda de abajo de su columna. Así el control de la columna $j$ depende de pocos datos: $n$, $m$, $j$ y las columnas $j$ y $j + 1$. Un caché guarda las columnas aprobadas. El conteo y la cota $|S| \le H_3$ miran toda la cuadrícula.
- *La igualdad, comprobada.* El modo `igual` de `bloques_control.py` compara los dos verificadores. Toma líneas al azar. Las sanas deben pasar los dos, con conteo. Después cambia una, dos o tres celdas al azar. Sin conteo, los dos deben dar el mismo veredicto. Con $m = 9$, 3.000 líneas y 18.000 cuadrículas cambiadas dan el mismo veredicto. Con $m = 12$, 20.000 líneas y 120.000 cuadrículas cambiadas también. De esas, 6.480 pasan los dos y 113.520 fallan en los dos. El caché terminó con 106.822 columnas.
- *Los mismos números.* Probé el control nuevo con $m = 9$ y $4 \le n \le 16$. Repite las líneas por $n$ del registro de la ronda 5.
- *Daños.* El modo `negativo` detecta los tres daños con $m = 9$ y con $m = 12$. Son una celda prohibida, una línea borrada y un conteo cambiado.
- *Memoria.* Las claves van en arreglos ordenados. Las comparaciones usan búsqueda binaria. Cada rango usó menos de 300 MB.

**El primer archivo.** Corrí el control en cuatro rangos: $4 \le n \le 21$, $22 \le n \le 24$, $25 \le n \le 26$ y $n = 27$. Cada rango tardó menos de cinco minutos. `junta` une los registros.

- Leí 46.513.699 testigos. Mi verificador aprueba todos. No hay repetidos.
- Mi región tiene 46.513.715 vectores. Coincide $n$ por $n$ con el registro del autor, con $4 \le n \le 27$.
- Ningún testigo cae fuera de mi región.
- Los ocho excluidos están en mi región y no tienen testigo.
- Faltan ocho testigos, todos con $n = 25$. Son los $(25, 12, 87, C, 19 - 2C, 0)$, con $2 \le C \le 9$. La primera corrida se cortó antes de escribirlos.
- *Los ocho que faltan, con mi z3.* `v5_rejilla.py` halla una cuadrícula relajada para los nueve $(25, 12, 87, C, 19 - 2C, 0)$. Tarda entre 1 y 6 segundos en cada uno. `nucleo.verifica` aprueba las nueve, con su conteo. Así la base de $m = 12$ queda completa con el primer archivo y mis ocho cuadrículas.

**El archivo nuevo.** Es la salida de la segunda corrida de `bloques.py base 12`. Tiene 46.513.707 líneas. Le corrí tres controles. Revisé también el registro nuevo y el código de la corrida.

- *Contra el primer archivo.* `compara_testigos.py` compara los dos archivos. Las 46.513.699 líneas del primero abren el nuevo, iguales y en el mismo orden. El nuevo agrega ocho líneas al final. Son los $(25, 12, 87, C, 19 - 2C, 0)$, con $2 \le C \le 9$.
- *Con mi verificador.* Corrí `bloques_control.py` en los mismos cuatro rangos. Mi verificador aprueba los 46.513.707 testigos, con su conteo. No hay repetidos. Mi región coincide $n$ por $n$ con el registro nuevo. Ningún testigo cae fuera de mi región. Solo los ocho excluidos quedan sin testigo.
- *Las cadenas.* Corrí `induccion_testigos.py` con el archivo nuevo y $28 \le n \le 30$. Cada cadena llega a un vector de la base con testigo. Ningún reducido queda en $X$. La muestra arma 60.000 cuadrículas, y `nucleo.verifica` las aprueba.
- *El registro nuevo.* `segmentos/bloques_m12.log` tiene 86 líneas. Sus primeras 69 repiten el registro de la primera corrida, salvo los tiempos. Siguen 16 líneas de z3 con $n = 25$ y la línea final. Hay 51 cuadrículas de z3 y 8 respuestas `unsat`. Son $42 + 9$ cuadrículas y los ocho excluidos. El registro termina a los 20.834 s: son 347 minutos.
- *El código de la corrida.* La corrida usó una copia de `segmentos/`. Su `bloques.py` es el que revisé, con SHA-1 `100eafb8`. Los demás programas de la copia son iguales a los del repositorio.

Así la base de $m = 12$ queda comprobada con un solo archivo: el de la corrida nueva.

### La reducción de $m = 12$

- `lema3.py` corrió con $m = 12$ en tres tramos de $n$: 28 a 42, 43 a 52 y 53 a 60. Suman 1.041.143.983 vectores, como `segmentos/induccion_red_m12.log`. Ningún reducido sale de mi región.
- Los márgenes mínimos son 0 en (b), (e) y (f). Son 18 en (c) y 9 en (d). Los dan vectores con $n = 28$.
- Hay 330 vectores en $X$: 30 por cada $n \equiv 1 \pmod 3$. Cada uno tiene su reducido en $X$. Ningún vector fuera de $X$ tiene su reducido en $X$.
- El paso llega a $n = 25$ solo por el caso (i), desde $n = 28$. Allí están los ocho de $E$. El Lema 8 deja el reducido fuera de $X$, y así fuera de $E$.
- Las cadenas con $28 \le n \le 30$ están en la subsección del Lema 8 en números.

### El diff de `bloques.py`

- *El `assert` nuevo.* Antes pedía $n \le 2m$ a todo vector sin cuadrícula relajada. Ahora pide $n \le 2m$ o motivo `Lema 6`. `motivo` mira $v_5$, el Lema 6 y el Lema 7, en ese orden. Un vector con $n > 2m$ que solo cae por el Lema 7 rompe el `assert`. Es lo que pide la prueba: el Lema 8 solo lleva el Lema 6 por el paso.
- *El `assert` va antes del uso.* Ningún vector con $n > 2m$ y sin motivo llega a la búsqueda del eje partido.
- *`pad` en `int16`.* `pad[w]` guarda el índice `b` de un bloque de `lista`, o $-1$. El `assert` nuevo pide `len(lista) < 2**15`. Así cada índice cabe en `int16`. Con $m = 12$ hay 3.652 bloques genéricos útiles. La lectura `lista[pad[w][r]]` acepta un entero de numpy.
- *La documentación.* El encabezado dice lo mismo que el código.

### Las cifras nuevas

| cifra | dónde | control |
|---|---|---|
| 46.513.715 vectores con $m = 12$ | tabla de la base | mi región, $n$ por $n$ |
| 46.513.707 con cuadrícula controlada | tabla de la base | mi verificador, con el archivo nuevo |
| 5.086 con final de ancho $\ge 3$ | tabla de la base | suma del registro de `bloques.py` |
| 38 con final de ancho 5 | línea 237 | suma del registro: $3 + 10 + 1 + 10 + 14$ |
| 59 sin descomponer | línea 245 | registro: 30, 3, 2, 1, 4, 2 y 17, con $n$ = 10, 12, 14, 16, 21, 24 y 25 |
| 51 cuadrículas de z3 y 8 `unsat` | línea 245 | $42 + 9 = 51$; `unsat` con mi z3 |
| 1.041.143.983 vectores del paso | tabla del paso | $241.622.905 + 357.860.947 + 441.660.131$, con mi `lema3.py` |
| 347 min con $m = 12$ | tabla de la base | registro nuevo: 20.834 s |

### Frases nuevas en otras notas

- MEZCLA.md, líneas 18 y 244: correctas.
- `RESULTADO.md`, línea 118: correcta. Los 144 vectores de z3 son 93 y 51. Los veintitrés son los quince de antes y los ocho. Los veinticinco son los veintitrés, $v_A$ y $v_B$.
- `PROMPT_SIGUIENTE.md`, línea 18: correcta.

### Estilo

`estilo.py` no halla frases de más de 15 palabras en INDUCCION.md. Tampoco en las frases nuevas de MEZCLA.md, `RESULTADO.md` y `PROMPT_SIGUIENTE.md`.

### Hallazgos de la ronda 6

En INDUCCION.md no hallé errores.

- **O31 (observación).** El enunciado del Lema 8 (línea 181) escribe $H_3 > mo$. Allí $o$ no está definido. El Lema 6 lo define para el $n$ de una configuración. El Lema 8 habla de dos vectores, con $n$ y $n'$. Arreglo:
  > El Lema 6 **descarta** los vectores con carga $nm$, $V = 0$ y $H_3 > m\,o(n)$. Aquí $o(n)$ es el $o$ del Lema 6.
- **O32 (observación).** La línea 272 da los genéricos útiles de ancho $\le 4$ con $6 \le m \le 11$. Con $m = 12$ son 3.652, según el registro de `bloques.py base 12`. Arreglo:
  > Los genéricos útiles de ancho $\le 4$ crecen con $m$: 499, 782, 1.113, 1.594, 2.120, 2.867 y 3.652 con $m = 6$ a 12.
- **O33 (observación).** $X$ corta la región solo con $n \equiv 1 \pmod 3$. Con $n \ge 2m + 1$, tiene $\lfloor (m - 1)^2/4 \rfloor$ vectores. Así el paso llega a $X$ con todo $m \ge 3$. Hasta $m = 11$, la base les daba cuadrícula. Con el Lema 8, la base puede saltar todo $X$. Eso puede servir para todo $m$. Arreglo posible, en la §5, después de "Hace falta otra idea en el cono":
  > Con el Lema 8, la base puede omitir los vectores de $X$. Con $n \ge 2m + 1$, $X$ corta $R_m(n)$ solo si $n \equiv 1 \pmod 3$. Allí tiene $\lfloor (m - 1)^2/4 \rfloor$ vectores (REVISION_INDUCCION.md, §14).

**Estado.** El autor ya aplicó O31, O32 y O33 con mis textos. Están en las líneas 181, 272 y 270 de INDUCCION.md, con SHA-1 `a2a5693b`. Esa versión completa también la tabla de la base. Su línea 20 cuenta la ronda 6.

### Mis arreglos de la ronda 5

El commit `8b11e86` ya tiene los arreglos de la ronda 5.

| hallazgo | estado | dónde |
|---|---|---|
| M11 | aplicado | MEZCLA.md, línea 244 |
| O26 | aplicado | líneas 119, 167 y 171 |
| O27 | aplicado | líneas 15 y 273 |
| O28 | aplicado | línea 274 |
| O29 | aplicado | línea 97 |
| O30 | aplicado | línea 220; `bloques.py` escribe la respuesta de z3 |

### Reproducción de la ronda 6

Todo corre desde `revision_induccion/`. `testigos_m12.gz` es la salida de `python3 segmentos/bloques.py base 12 testigos_m12.gz`. Su contenido sin comprimir tiene SHA-256 `1d578afd39f086ab`. `primera_m12.gz` es la salida de la primera corrida, con el `bloques.py` anterior. Ninguno va al repositorio. `E` son los ocho vectores excluidos, como `25,12,88,C,18-2C,0`.

```
python3 lema8.py o
python3 lema8.py vectores
python3 lema8.py base 12
python3 lema8.py formula
python3 lema8.py tabla 8
python3 bloques_control.py igual 9 testigos_m9.gz 3000
python3 bloques_control.py igual 12 primera_m12.gz 20000
python3 bloques_control.py negativo 12 primera_m12.gz n=4-8
python3 bloques_control.py 12 primera_m12.gz n=4-21 E       # y n=22-24, n=25-26, n=27-27
python3 bloques_control.py 12 testigos_m12.gz n=4-21 E      # los mismos cuatro rangos
python3 bloques_control.py junta 12 registro_1 registro_2 registro_3 registro_4
python3 compara_testigos.py primera_m12.gz testigos_m12.gz
python3 v5_rejilla.py fd 900 25,12,88,C,18-2C,0             # 1 <= C <= 8
python3 v5_rejilla.py fd 900 25,12,87,C,19-2C,0             # 1 <= C <= 9
python3 lema3.py m 2m+4 60                                  # 2 <= m <= 11
python3 lema3.py 12 28 42                                   # y 43 52, 53 60
python3 induccion_testigos.py 12 primera_m12.gz 30 20000 X E
python3 induccion_testigos.py 12 testigos_m12.gz 30 20000 X E
```

Tiempos, con la Mac ocupada por otros cómputos:

- Cada rango del control de la base: menos de cinco minutos, con cuatro rangos a la vez. Usó menos de 300 MB.
- `igual 12`: dos minutos. `lema8.py tabla 8`: once minutos.
- Cada búsqueda de z3: entre 1 y 37 segundos.
- `lema3.py 12`: 13, 19 y 23 minutos por tramo, con los tres a la vez. Cada tramo usó 35 MB.
- `lema3.py` con $9 \le m \le 11$: entre 11 y 18 minutos por corrida, con cuatro a la vez.
- Las cadenas de $m = 12$ con el primer archivo: ocho minutos.
- El control del archivo nuevo: unos ocho minutos por rango, con cuatro rangos a la vez. Cada rango usó menos de 320 MB.
- `compara_testigos.py`: menos de un minuto.
- Las cadenas con el archivo nuevo: ocho minutos y 510 MB.

### Archivos de la ronda 6

Todos están en [revision_induccion/](revision_induccion/). Los archivos de testigos quedaron fuera del repo.

| archivo | contenido |
|---|---|
| `lema8.py` | nuevo: $o(n)$, los ocho excluidos, $X$ en la base, la fórmula de $h_3^{\max}$ y la tabla |
| `nucleo.py` | cambiado: `region_iter`, claves enteras, `o_de` y `lema6`; la tabla de $h_3^{\max}$; `verifica_texto` |
| `bloques_control.py` | cambiado: `verifica_texto`, arreglos ordenados, búsqueda binaria y modo `igual` |
| `lema3.py` | cambiado: cuenta $X$ y las fallas del Lema 8; usa la tabla de $h_3^{\max}$ |
| `induccion_testigos.py` | cambiado: modo `X`, arreglos de claves, muestra por reservorio y vectores sin testigo |
| `lema8_o.log` | $o(n)$ contra la fuerza bruta |
| `lema8_vectores.log` | los ocho excluidos, sus vecinos, sus previos y los 30 de $X$ con $n = 25$ |
| `lema8_base.log` | vectores de $X$ con $2m + 1 \le n \le 2m + 3$ |
| `lema8_formula.log` | $h_3^{\max}(3k + 1, m, C, 0) = mk - C$ |
| `lema8_tabla.log` | la tabla de $h_3^{\max}$ contra la programación dinámica |
| `bloques_igual.log` | `verifica_texto` contra `verifica`, con $m = 9$ y $m = 12$ |
| `bloques_negativo_m12.log` | los tres daños con $m = 12$ |
| `bloques_control_m12_primera_rangos.log` | mi control del primer archivo de $m = 12$, en cuatro rangos |
| `bloques_control_m12_primera.log` | la junta de los cuatro rangos |
| `v5_rejilla_m12.log` | mi z3 con los ocho excluidos y sus nueve vecinos |
| `lema3_lema8_m2-11.log` | Lemas 3 y 8 con $2 \le m \le 11$ y $n \le 60$ |
| `lema3_m12_n60.log` | Lemas 3 y 8 con $m = 12$ y $28 \le n \le 60$, en tres tramos |
| `induccion_testigos_m12_primera.log` | cadenas del paso con $m = 12$ y $28 \le n \le 30$, con el primer archivo |
| `compara_testigos.py` | nuevo: compara dos archivos de testigos |
| `compara_testigos_m12.log` | el primer archivo de $m = 12$ contra el nuevo |
| `bloques_control_m12_rangos.log` | mi control del archivo nuevo de $m = 12$, en cuatro rangos |
| `bloques_control_m12.log` | la junta de los cuatro rangos del archivo nuevo |
| `induccion_testigos_m12.log` | cadenas del paso con $m = 12$ y $28 \le n \le 30$, con el archivo nuevo |

No usé un worktree. No hice commit.

## 15. Ronda 7: CONO.md

12 de diciembre de 2026. Revisé [CONO.md](CONO.md), una nota nueva de teoría. Su versión tiene 684 líneas. Su SHA-1 empieza con `6b188aa4`. Los números de línea de esta sección remiten a esa versión. Revisé también los nueve programas y las 22 salidas de [cono/](cono/). La nota no prueba la base para todo $m$. Deja un mapa de lo que falta. Revisé sus pruebas, sus cómputos y el alcance de cada marca. Al repositorio entró la versión del segundo parche: 761 líneas, SHA-1 `40bb7296`. La controlé en "Control de los arreglos". Esta sección no cubre la §3.5 de CONO.md, sobre la franja. Tampoco cubre los archivos de `cono/` sobre la franja, agregados después.

### Qué leí

- CONO.md, entera.
- Los nueve programas de `cono/`. Los leí después de mis cómputos.
- Las 22 salidas de `cono/`. También los controles que el autor corrió aparte.
- [MEZCLA.md](MEZCLA.md), el Lema 5 y su prueba: la serie de $Q$ y la pureza.
- `segmentos/intentos_anchos_m9.log`, por el ejemplo de la §2.4.
- INDUCCION.md: la región, el Lema 2 y los vectores excluidos de $G$.

### Dictamen

**Las pruebas marcadas "probado" son correctas.** Revisé a mano U1 a U8, B1, B2, C1, C3 y C2 con $n \ge 10$. No hallé huecos en ellas. La prueba de U8 tiene un índice de columna corrido (O42). B2 pide la cota (*). C1 y C3 piden C2.

**El Lema C2 con $n \le 9$ es falso tal como está escrito.** La nota lo marca como conjetura. Falla con $n \in \{6, 7, 9\}$, aun con $|U| \ge 1$. Sin $|U| \ge 1$, falla con todo $4 \le n \le 9$. `lema_c2.py` ya lo muestra: calcula el máximo exacto, no solo la construcción con $A$. Con $|U| \ge 1$, C2 vale con $n \in \{4, 5, 8\}$. También falla con $S$ y $K$ sacados de filas válidas. Es M12.

**eje1 se salva con una fila 2 no llena.** En eje1 se elige la fila de la cuadrícula 2. Con fila no llena, (iii) y C2 valen con toda fila 1 y $n \le 9$. Lo controla `cono_c2.py ejes 9`. Hay una sola excepción, con $n = 7$. Ningún vector depende de ella. Con $n \ge 10$, lo prueban C2 y la regla de la línea 491. Con $m = 7$, 8 y 9 quedan vectores sin control. Son 54, 92 y 73 con $n \le 9$, y 0, 1 y 1 con $n \ge 10$. Piden la fila llena o eje2 (M14).

**B3 no da (*) para todo $n \ge m + 3$.** Una cota única de $3m + 3$ no alcanza con anchos 1 y 2. Las cotas por ancho sí alcanzan: 1, $m + 2$, $3m + 1$ y $3m + 3$. Tienen una prueba corta por filas. Con ellas, B2 vale en todo $F_m$, también con $m = 20$. Es M13.

**Los cómputos marcados "comprobado" coinciden con los míos.** Con código propio controlé U1 a U4, U6 y la cobertura estándar. También U7, U8, $F_m$ y el conteo de C2. Las tablas largas las reproduje con los programas del autor: la §3.2 con $3 \le m \le 9$ y la §4.5 entera. No las controlé con código propio. Abajo digo qué controlé y cómo.

**La nota afirma de más en tres lugares.** El ítem 6 del resumen da por comprobado el eje. El cómputo controla solo la aritmética de los vectores. El eje pide C2 y la condición (iii) (M14). El ítem 3 atribuye a U8 un enunciado que U8 no tiene (M15). La §4.5 dice que los vectores sin clase tienen casi siempre $H_3 = 1$. Solo 286 de 1914 lo tienen (M16).

**Ninguna frase dice "vale para todo $m$" sin prueba.** La única implicación falsa es la de B3 (M13). Los enunciados generales tienen prueba: U1 a U7, B1, B2 con (*) y C2 con $n \ge 10$. C1 y C3 valen bajo C2.

Dejo cinco problemas menores, M12 a M16, y nueve observaciones, O34 a O42. El control de los arreglos agrega O43 a O45. El segundo parche los aplica.

| afirmación | marca de la nota | dictamen | base |
|---|---|---|---|
| U1 a U4 | probado | correcto | prueba a mano; mi `cono_unidades.py local 7` |
| U5 | probado | correcto | prueba a mano |
| U6 | probado y comprobado | correcto | prueba a mano; mi programación dinámica con $m \le 8$ |
| cobertura estándar | comprobado | coincide con $m \le 7$ | mi `cono_unidades.py estandar 7` |
| U7 | probado | correcto para cuadrículas | mi verificador; O34 |
| U8 | probado | correcto, salvo un índice | prueba a mano; mis bloques con $m = 2$; O42 |
| B1 | probado | correcto | prueba a mano |
| B2 | probado, con (*) | correcto; (*) probada abajo | mi prueba por filas; M13 |
| B3 | conjetura | cierta, pero no da (*) | mi prueba por filas; M13 |
| testigos de $F_9$ y $F_{20}$ | comprobado | correctos | mi `cono_ejemplos.py familia` |
| C1 y C3 | probado, bajo C2 | correctos | prueba a mano |
| C2 con $n \ge 10$ | probado | correcto | prueba a mano; mi `cono_c2.py conteo 250` |
| C2 con $n \le 9$ | conjetura | falso con $n \in \{6, 7, 9\}$ | mi `cono_c2.py chico` y `ejes`; M12 |
| reducción en un paso, §3.2 | comprobado | reproduje $3 \le m \le 9$; el eje pide C2 y (iii) | programas del autor; mi `eje_llena.py`; M14 |
| inducción con clases y profundidad, §4.5 | comprobado | reproduje todas las celdas | programas del autor; M16 |
| estilo | — | sin frases largas | `estilo.py` |

### Las pruebas a mano

**U1 a U5.** Son correctas. U5 usa U1, U3, U4 y (R4). Una unidad que termina antes de $n - 1$ no toca las celdas de altura nula. Mi programa lo confirma para las unidades del borde.

**U6.** Rehice las cuentas de P, T1 y T2. En P, la fila $m - h$ tiene $w$ si las $w + a$ caben más abajo. Eso pide $c \le \lfloor (h - 1)/2 \rfloor$. Así salen las dos cotas de $A$. En T, la pureza de cada $2w$ pide una $w$ a su derecha. Una $w + a$ justo sobre los $2w$ pediría una $a$ sobre una $w$. Esa $a$ no es pura. De ahí salen T1 y T2. Las cotas de $A$ cuentan las celdas libres como en P.

**U7.** El patrón es válido. Mi verificador lo aprueba con $n \in \{8, 12, 16, 20\}$ y $m \in \{2, 3, 4\}$. La única columna de corte es la última. Ver O34.

**U8.** La prueba es correcta, salvo un índice de columna (O42). Un bloque de ancho 2 tiene a lo sumo un $2w$. Uno de ancho 3 tiene a lo sumo dos. Mi enumeración de bloques con $m = 2$ lo confirma. Ninguna suma de bloques de ancho $\le 3$ da $(3, 0, 0, 0)$ en 4 columnas.

**B1 y B2.** B1 es correcto. Las alturas no cambian al agregar filas arriba ni columnas a la izquierda. B2 es correcto si vale (*). La fila nula y la franja dejan la carga sobre $n(m - 1)$. Un bloque deja el resto de (d) sobre $\binom{n - k}{2}$.

**C1.** Es correcto. La fila única es la de abajo. Cada $2w$ pide una $w$ a su derecha. Las $w$ son puras por (R3′) o por altura nula.

**C2 con $n \ge 10$.** La prueba es correcta. Vale $|A| = \binom{n - 3}{2}$ y $|A \setminus R| \ge \lceil (n - 3)(n - 4)/3 \rceil$. Los cuatro casos de la pureza están bien. El de $\mu = (d - 1, 0, 0)$ usa (i) en $S_1$ o en $S_2$. Con $n = 10$: $L_3 \le 13 \le 14$. Con $n \ge 11$ vale $n^2 - 13n + 24 \ge 0$. Mi `cono_c2.py conteo 250` lo confirma con $10 \le n \le 250$.

**C3.** Es correcto. Un bloque agrega a $S_1$ columnas sin $2w$ vecinos. La esquina sigue en la columna $n - 3$.

**La línea 491.** Con una cuadrícula 2 de una fila no llena, (iii) se puede cumplir. Basta poner un $0$ en $n - 2$. Con la fila llena, (iii) falla en dos casos. Uno: $k = 0$ y $n - 3 \in S_1$. Otro: $l = 0$ y $n - 3 \in K_1$. La frase de la nota es correcta. Mi `cono_c2.py esquina 12` confirma la regla con toda fila 1 y $4 \le n \le 12$.

### El Lema C2 con $n \le 9$

La serie de $Q$ quita $L_3$ monomios de grado $d$ al símplice de grado $\le d$. Lo dice MEZCLA, §5. Un $G_Q^0$ con esa serie borra $L_3$ monomios de grado $d$. Es puro si cada monomio de grado $d - 1$ conserva un sucesor. En el caso más duro, $K_1$ y $K_2$ son los complementos. Así toda unidad está en $S$ o en $K$. Solo queda libre $A$.

**Un contraejemplo con $n = 6$.** Sea $Q$ el cuadrilátero completo: seis puntos y cuatro rectas de tres. Vale $L_3 = 4$ y $d = 3$. Tomá $S_1 = \emptyset$, $K_1 = \{0, 1, 2, 3\}$, $S_2 = \{0\}$ y $K_2 = \{1, 2, 3\}$. Valen (i), (ii) y (iii). El ideal debe borrar cuatro monomios de grado 3. Borra la unidad $(0, 0, 3)$ de $S_2$. Las otras seis unidades están en $K_1$ o en $K_2$. Entonces borra los tres puntos de $A$: $(1, 1, 1)$, $(0, 2, 1)$ y $(0, 1, 2)$. Así $(0, 1, 1)$ pierde sus tres sucesores. El ideal no es puro. C2 falla.

Con $n = 7$ pasa lo mismo con el plano de Fano y $S_2 = \{0\}$. Vale $L_3 = 7$ y $|A| = 6$. El ideal borra todo $A$, y $(1, 1, 1)$ pierde sus sucesores. Con $n = 9$, $\mathrm{AG}(2, 3)$ da $L_3 = 12$. Se pueden borrar a lo sumo 10 puntos de $A$, y hacen falta 11.

**La nota no saca la conclusión de su programa.** La línea 499 dice que falla la construcción con $A$. La línea 500 pide otra construcción. Pero `lema_c2.py` calcula la cobertura mínima exacta. Su número es el máximo de puntos de $A$ que se pueden borrar. En el caso más duro, ninguna unidad queda fuera de $S$ y de $K$. Entonces no hay otra construcción: falla C2.

**El caso más duro omite casos.** `lema_c2.py` pide $d \in S_1$ si y solo si $d \in S_2$. Pero (iii) admite la esquina en un solo $S$, con $d$ fuera del otro $K$. Mi `cono_c2.py chico` recorre todo $S_1$, todo $S_2$, el peor $K$ y todo $L_3 \le D(n)$. $D(n)$ es el empaque de ternas.

| $n$ | $\lvert A \rvert$ | $D(n)$ | fallas de `lema_c2.py` | fallas con $L_3 = D(n)$ y $\lvert U \rvert \ge 1$ | fallas con todo $L_3$ y $\lvert U \rvert \ge 1$ | fallas con todo $L_3$, sin pedir $\lvert U \rvert \ge 1$ |
|---|---|---|---|---|---|---|
| 4 | 0 | 1 | 0 | 0 | 0 | 1 |
| 5 | 1 | 2 | 0 | 0 | 0 | 1 |
| 6 | 3 | 4 | 7 | 9 | 9 | 11 |
| 7 | 6 | 7 | 37 | 53 | 64 | 67 |
| 8 | 10 | 8 | 0 | 0 | 0 | 1 |
| 9 | 15 | 12 | 13 | 15 | 15 | 17 |

Las dos primeras columnas de fallas cuentan pares $(S_1, S_2)$. Las dos últimas cuentan ternas $(S_1, S_2, L_3)$. Sin $|U| \ge 1$, el caso $S_1 = S_2 = \emptyset$ con $L_3 = D(n)$ falla con todo $4 \le n \le 9$. Toda cantidad $L_3 \le D(n)$ es la de un $Q$ pavimento: basta quitar ternas de un empaque máximo.

Mi programa y el del autor son independientes. Coinciden en las fallas del caso más duro: 7, 37 y 13. Mi construcción con $A$ falla en esos mismos casos.

**Con filas de cuadrículas válidas.** El caso más duro usa $K$ abstractos. Mi `cono_c2.py ejes` saca $S$ y $K$ de filas de abajo válidas. Una $w$ en $j \le n - 3$ entra en $K$ si su vecina derecha no es $0$. Toma $L_3 = D(n)$ y pide (ii), (iii) y $|U| \ge 1$. Conté las cuádruplas $(S_1, K_1, S_2, K_2)$ distintas. C2 falla en 21 con $n = 6$ y en 212 con $n = 7$. Con $n = 9$ falla en 39. Con $n \in \{4, 5, 8\}$ no falla. Ejemplo con $n = 6$: la fila 1 es $(2w, w, w, w, 0, 0)$, y la fila 2 es $(w, w, w, w, w, 0)$. Toda unidad queda en $S$ o en $K$. Así las fallas no son un artificio del enunciado.

**eje1 con la fila 2 elegida.** En eje1, la cuadrícula 1 es la de $v'$. La región pide $H_3(v') \ge 1$. Por U1, $S_1 \ne \emptyset$. La fila de la cuadrícula 2 se elige. Fijé la fila 1 y el contenido $(k, l)$. Busqué una disposición de la fila 2 con (iii) y C2. Tomé $L_3 = D(n)$. Un éxito con $D(n)$ vale también con todo $L_3$ menor que cumpla (ii).

- Fila 2 no llena, con $2k + l < n - 1$. Hay disposición en 12083 de 12084 casos, con $4 \le n \le 9$. La excepción es $n = 7$, fila 1 $(w, w, w, w, 2w, w, 0)$ y contenido $(0, 5)$.
- Fila 2 llena, con $2k + l = n - 1$. Falla a menudo. Con $n = 7$, falla en 87 de 280 casos: 45 por C2 y 42 solo por (iii). Con $4 \le n \le 9$, falla en 408 de 3118: 65 por C2 y 343 solo por (iii).

El caso de $n = 7$ se controla a mano. La fila 1 da $S_1 = \{4\}$ y $K_1 = \{0, 1, 2, 3\}$. Si el $0$ de la fila 2 va antes de la columna 4, (iii) falla. Si va en la 4 o en la 5, quedan a lo sumo 7 libres. Con $L_3 = 7$ hay que borrar 6. Pero $(0, 1, 2)$, $(0, 2, 1)$ y $(1, 1, 1)$ piden dos puntos de $A$ sin borrar.

**Cuántos vectores tocan.** Mi `eje_llena.py` usa `eje_filas.py` como biblioteca. Repite sus pasos en todo el cono y separa los vectores que piden el eje.

| $m$ | $n$ | piden el eje | eje1 con fila 2 no llena | solo eje1 con fila llena | solo eje2 |
|---|---|---|---|---|---|
| 7 | $n \le 9$ | 951 | 897 | 1 | 53 |
| 7 | $n \ge 10$ | 2841 | 2841 | 0 | 0 |
| 8 | $n \le 9$ | 1222 | 1130 | 1 | 91 |
| 8 | $n \ge 10$ | 7716 | 7715 | 0 | 1 |
| 9 | $n \le 9$ | 1274 | 1201 | 3 | 70 |
| 9 | $n \ge 10$ | 18392 | 18391 | 1 | 0 |

Las sumas dan 3792, 8938 y 19666: son los vectores de la §3.2 que piden el eje.

Con $n = 7$, ningún vector tiene $(0, 5)$ como única opción no llena. Así, con $n \le 9$, eje1 con fila 2 no llena salva 897, 1130 y 1201 vectores. Quedan 54, 92 y 73. Piden la fila llena o eje2. No los controlé. Con $n \ge 10$, C2 está probado. Una fila 2 no llena da (iii): basta un $0$ en $n - 2$. Ahí quedan 0, 1 y 1 vectores. Mi `eje_casos.py` los lista con sus opciones. Son $(10, 8, 6, 15, 0, 1)$, solo con eje2, y $(11, 9, 9, 18, 0, 0)$. Este último pide la fila llena con $(k, l) = (5, 0)$. Con esa fila, (iii) depende de la cuadrícula 1: falla si $8 \in K_1$.

**Qué queda.** Con $|U| \ge 1$, C2 vale con $n \in \{4, 5, 8\}$ (comprobado) y con $n \ge 10$ (probado). Con $n \in \{6, 7, 9\}$ falla, también con filas válidas. Pero eje1 con fila 2 no llena se salva. Con $n \ge 10$ lo prueban C2 y la regla de la línea 491. Quedan 54, 92 y 73 vectores con $n \le 9$, y 0, 1 y 1 con $n \ge 10$. Son de $m = 7$, 8 y 9. Piden la fila llena o eje2. No los controlé. Es un problema finito, como dice la nota. Pero el lema que falta es otro. No es C2 para todo $(S, K)$: es C2 para las filas que usa el eje.

### La cota (*) y B3

**B3 no da (*).** (*) pide (d) $< \binom{n}{2} - \binom{n - k}{2} = kn - k(k + 1)/2$. Con $k = 1$ y $n = m + 3$, eso es $m + 2$. Una cota de $3m + 3$ no lo asegura. Ejemplo: el testigo $(13, 9, 23, 9, 0, 0)$. B3 da (d) $\le 30$. (*) con $k = 1$ pide (d) $< 12$. Con $2 \le m < 200$ y $m + 3 \le n < m + 60$, la cota única falla en 19014 ternas $(m, n, k)$.

**Lema (cota por ancho).** Sea un bloque genérico relajado de ancho $k \le 4$. Su contenido (d) es a lo sumo 1, $m + 2$, $3m + 1$ o $3m + 3$. Las cotas son, en orden, las de $k = 1$, 2, 3 y 4.

*Prueba.* El contenido (d) es $2\#(2w) + \#w$. Contá por filas. La última columna es de corte: liviana, o liviana con una $w$ abajo. El bloque está en posición genérica: no tiene celdas de altura nula.

- Fila que no es la de abajo. Su última celda es liviana. Una $w$ pide un $0$ a la derecha. Un $2w$ pide una $w$ a la derecha. Así cada $2w$ va en un trozo $2w, w, 0$, que vale 3. Cada otra $w$ va en un trozo $w, 0$, que vale 1. El máximo es 0, 1, 3 y 3 con $k = 1$ a 4.
- Fila de abajo. Lleva $0$, $w$ y $2w$, por (R5). Cada $2w$ pide una $w$ a la derecha. La última celda es $0$ o $w$. Así $\#(2w) \le \lfloor k/2 \rfloor$ y $\#(2w) + \#w \le k$. Su (d) es a lo sumo $\lfloor k/2 \rfloor + k$: 1, 3, 4 y 6.

Sumá $m - 1$ filas de arriba y la fila de abajo. $\square$

Con $n \ge m + 3$ y $m \ge 2$, las cotas por ancho dan (*). El lado derecho de (*) crece con $n$. Con $n = m + 3$ vale $m + 2$, $2m + 3$, $3m + 3$ y $4m + 2$. Cada cota queda debajo, pues $m \ge 2$. Las cotas son justas con $2 \le m \le 8$: mi enumeración de bloques da esos máximos. El autor da 1, 11, 28 y 30 con $m = 9$. Es la misma fórmula.

**$F_{20}$.** `familia_d.py` calcula los máximos de bloque solo con $m = 9$. La línea 56 dice "Probado con una cota comprobada" para los dos testigos. Con $m = 20$ la cota no está comprobada. Con las cotas por ancho, (*) vale: 1, 22, 61 y 63 contra 29, 57, 84 y 110.

**B4.** La línea 400 dice que los movimientos no cierran "para ningún $m$ grande". B4 da infinitos $m$, no todo $m$ grande.

### Las cuadrículas de U7, U8 y la §2.7

**U7.** Las cuadrículas del patrón son válidas. Tienen $V = -n/4 < 0$. Con $n = 8$ y $m = 2$, vale $(H_3, C, H, V) = (5, 2, -1, -2)$. No son cuadrículas de vectores de la región. U7 vale para cuadrículas, no para vectores del cono. El dato para la base es el ejemplo de z3.

**El ejemplo de z3.** Corrí `cuadricula_pb.py relajado_q 12,9,8,21,0,0`. Mi verificador aprueba la cuadrícula. Su $(H_3, C, H, V)$ es $(8, 21, 0, 0)$. Sus filas 7 y 8 siguen el patrón. Su única columna de corte es la última. Todo coincide con la nota. Pero una cuadrícula no explica por qué `bloques.py` no arma el vector. Lo muestra `segmentos/intentos_anchos_m9.log`. Con bloques de ancho 4 y finales de ancho 5 no lo arma. Con 5 y 6 tampoco.

**U8 y su final.** Mi verificador aprueba el bloque de ancho 4 y el final de ancho 5.

**La §2.7.** La unidad T1 con una columna nula tiene carga $7 \le 8 = nm$. No viola (e). Dos unidades T1 seguidas sí la violan. Mi verificador aprueba esa cuadrícula de $n = 6$. Su carga es $14 > 12$. Con tres unidades: $21 > 18$.

**Bloques chicos con (R3′).** El bloque $(w, w), (0, w)$ es válido y de corte al final. Su $w$ de abajo en la columna 0 tiene una $w$ a la derecha. Es pura solo por (R3′). Con ancho 3, el bloque $(w, w), (0, 2w), (0, w)$ pasa lo mismo.

### Mis cómputos

Los programas de esta tabla usan solo `nucleo.py` y numpy. No usan `cono/` ni `segmentos/`. Corrí los primeros antes de leer el código del autor. `esquina`, `ejes` y `control` vinieron después, por M12.

| programa | qué controla | resultado |
|---|---|---|
| `cono_unidades.py local 7` | U1 a U4 en todo par de columnas, $2 \le m \le 7$ | 0 fallas; 18, 105, 477, 1960, 7677 y 29013 pares, como la nota |
| `cono_unidades.py contenidos 8` | U6 contra mi programación dinámica, $m \le 8$ | iguales; 5, 86 y 468 contenidos con $m = 8$ |
| `cono_unidades.py estandar 7` | cobertura estándar con $m \le 7$ | igual a la tabla de la §2.6 |
| `cono_ejemplos.py u7` | U7, U8 y la §2.7 | válidas; ver arriba |
| `cono_ejemplos.py bloques 8` | máximos de (d) y de $\#(2w)$ por ancho | 1, $m + 2$, $3m + 1$ y $3m + 3$ con $m \le 8$ |
| `cono_ejemplos.py familia` | los testigos de $F_m$ y (*) | en $F_9$ y $F_{20}$; (*) vale con las cotas por ancho |
| `cono_ejemplos.py extra` | la cuadrícula de z3, los bloques chicos y el contraejemplo de C2 | ver arriba |
| `cono_c2.py conteo 250` | el conteo de C2 con $10 \le n \le 250$ | sin fallas |
| `cono_c2.py chico` | C2 con $4 \le n \le 9$, por fuerza bruta | la tabla de arriba |
| `cono_c2.py esquina 12` | la regla de (iii) con una fila 2, $4 \le n \le 12$ | sin discrepancias |
| `cono_c2.py ejes 9` | C2 con filas de abajo válidas y eje1, $4 \le n \le 9$ | ver arriba |
| `cono_c2.py control 500` | la cobertura mínima de `ejes` contra búsqueda exhaustiva | 2000 casos al azar, 0 diferencias |

El ejemplo $(15, 8, 1, 1, 54, 0)$ de la §2.6 está en mi región. No tiene cuadrícula estándar, por U5 y U6. Pide 56 celdas $w$ y un solo $2w$. Entonces tiene una sola T. Cada unidad P o T tiene a lo sumo 8 celdas $w$. Una T y seis P dan 56. La única $w + a$ quita una $w$. Así una cuadrícula estándar tiene a lo sumo 55.

### Lo que controlé con los programas del autor

Corrí los programas del autor en una copia con la forma del repo. Comparé cada línea de salida con sus registros. Donde no hay registro, comparé con la nota. Coinciden todas, salvo los tiempos. Así reproduje las tablas largas. El registro de estas corridas es `cono_autor.log`.

- `lema_c2.py`, `familia_d.py` y `controla_ejemplos.py`.
- `eje_resto.py` con los siete vectores de $m = 5$ y los dos de $m = 6$. No halla reducción.
- `eje_filas.py m` con $3 \le m \le 9$. Da las siete filas de la tabla de la §3.2.
- `induccion_m.py 4 6` en las tres variantes e `induccion_m2.py 4 6`. Dan las filas de base $m \le 4$ de la tabla de la §4.5. `induccion_m3.py 4 6` deja 9 y 2 vectores sin clase, como anidar.
- `induccion_m.py 6 7` en las variantes sin y anidar. `induccion_m.py 6 8` en las variantes sin y bloquesJ. Dan las columnas sin y bloquesJ con $m \in \{7, 8\}$: 241, 418, 0 y 0.
- `induccion_m.py 6 9 anidar`. Da la columna anidar: 0, 0 y 0 con $m \in \{7, 8, 9\}$.
- `induccion_m2.py 6 9`, con mi `alto_h3.py`. Da la columna alto: 0, 0 y 1914. También da el conteo de $H_3$ de M16.
- `induccion_m3.py 6 9`. Da la tabla de profundidad. Con $m = 9$: 3928084, 152270 y 1763. La profundidad 2 aparece con todo $5 \le n \le 21$. Los tres ejemplos de la línea 597 están en la salida.

Comparé también los controles del autor con sus registros. `contenidos_m8`, `estandar_m8`, `local_m7` y `eje_filas_m4` coinciden, salvo los tiempos.

No corrí `eje_filas.py 10`. Leí su registro: la línea 353 lo copia bien.

Con código propio no controlé la §3.2, la §3.3, la §4.5 ni la profundidad. Esas tablas dependen solo de los programas del autor. Tampoco controlé contra C2 y (iii) los vectores que piden la fila llena o eje2.

### Estilo

`estilo.py` no halla frases de más de 15 palabras en CONO.md. Tampoco en esta sección.

### Hallazgos de la ronda 7

Uso los grados de la §4. En CONO.md no hallé errores graves.

- **M12. C2 con $n \le 9$ es falso tal como está escrito (líneas 460 y 495 a 503).** La nota lo marca como conjetura. El contraejemplo de $n = 6$ está arriba. La línea 500 pide otra construcción. En el caso más duro no la hay. El enunciado tampoco pide $|U| \ge 1$, que la línea 497 usa. No invalida una prueba: la nota no da C2 con $n \le 9$ por probado. Pero cambia el mapa de la §4.6. Arreglo, en la línea 460:

  > Estado: **probado con $n \ge 10$.** Con $|U| \ge 1$, **comprobado** con $n \in \{4, 5, 8\}$. **Falso** con $n \in \{6, 7, 9\}$: hay contraejemplos con el caso más duro. Con $n \le 9$, C2 pide además $|U| \ge 1$.

  En las líneas 498 a 503:

  > `lema_c2.py` calcula el máximo exacto de puntos de $A$ que se pueden borrar. En el caso más duro, toda unidad está en $S$ o en $K$. Con $n \in \{6, 7, 9\}$, ningún $G_Q^0$ cumple C2: falla en 7, 37 y 13 casos. Si se admite la esquina en un solo $S$, falla en 9, 53 y 15. Ejemplo: $n = 6$, $Q$ el cuadrilátero completo, $S_1 = \emptyset$, $S_2 = \{0\}$ y $K$ los complementos. C2 también falla con $S$ y $K$ de filas válidas. En eje1 sirve una fila 2 no llena. Ahí valen (iii) y C2, salvo un caso con $n = 7$. Ese caso no decide ningún vector (REVISION_INDUCCION.md, §15). Falta un lema para la fila llena y para eje2.

  Cambiá igual el ítem 7 del resumen y el ítem 1 de la §4.6. También el ítem 10 de la §5 y la línea 15 de `eje_filas.py`.

- **M13. B3 no da (*) (líneas 56 y 396 a 400).** La línea 397 dice: "Con B3, (*) vale para todo $n \ge m + 3$". Es falso: la cota única no alcanza con $k \in \{1, 2\}$. La línea 56 da por comprobada la cota de $F_{20}$. Pero `familia_d.py` la calcula solo con $m = 9$. La línea 400 dice "para ningún $m$ grande". B4 da solo infinitos $m$. Arreglo, en las líneas 396 a 400:

  > **Lema B3 (probado).** Sea un bloque genérico de ancho $k \le 4$. Su contenido (d) es a lo sumo 1, $m + 2$, $3m + 1$ o $3m + 3$, según $k$. Con $n \ge m + 3$, eso da (*). Prueba: contá por filas (REVISION_INDUCCION.md, §15).
  >
  > **Conjetura B4.** $F_m$ no es vacío para infinitos $m$. Con B4, los movimientos universales no cierran la inducción para infinitos $m$.

  En la línea 56: "Hay testigos con $m = 9$ y $m = 20$. **Probado** con el Lema B3."

- **M14. El ítem 6 del resumen da por comprobado el eje (líneas 58 y 59).** El cómputo controla solo la aritmética de los vectores. El eje es válido si valen C2 y (iii). C2 falla con $n \in \{6, 7, 9\}$ (M12). (iii) no está controlada (línea 493). Con $n \le 9$, piden el eje 951, 1222 y 1274 vectores con $m = 7$, 8 y 9. Mi control de arriba salva a los de eje1 con fila 2 no llena: 897, 1130 y 1201. Quedan 54, 92 y 73: piden la fila llena o eje2. Con $n \ge 10$, C2 está probado y la fila 2 no llena da (iii). Ahí piden el eje 2841, 7716 y 18392 vectores. Quedan 0, 1 y 1. Las clases J de la §4.5 tienen el mismo hueco. No las controlé. Arreglo:

  > 6. Con eje1 y eje2, todo vector del cono tiene una reducción aritmética en un paso. Vale con $m \in \{7, 8, 9\}$ (**comprobado**, §3.2). El eje pide C2 y (iii). eje1 con una fila 2 no llena los cumple. Quedan sin control los vectores que piden la fila llena o eje2 (§4.3).

  En la línea 493:

  > Los cómputos de §3.2 y §4.5 no controlan (iii) ni C2. eje1 con una fila 2 no llena cumple los dos. Hay una excepción con $n = 7$, que no decide ningún vector (REVISION_INDUCCION.md, §15). Quedan sin control la fila llena y eje2.

- **M15. El ítem 3 del resumen atribuye a U8 otro enunciado (líneas 49 y 50).** Dice: "El ancho 4 de bloques.py es el primero con (R3′) dentro del bloque". Es falso: $(w, w), (0, w)$ ya usa (R3′) con ancho 2. U8 prueba otra cosa. Arreglo:

  > Con $m = 2$, el contenido $(3, 0, 0, 0)$ en 4 columnas pide un bloque de ancho 4. **Probado** (Proposición U8, §2.5).

- **M16. "Casi siempre $H_3 = 1$" es falso (línea 577).** La línea habla de los vectores sin clase de $m = 9$, variante alto. Corrí `induccion_m2.main(6, 9)` con mi `alto_h3.py`. Conté $H_3$ en los 1914 vectores sin clase. Solo 286 tienen $H_3 = 1$. Otros 949 tienen $H_3 \ge 42$. Los 679 restantes tienen $2 \le H_3 \le 41$. Con $n \ge 18$, ninguno tiene $H_3 = 1$. Ejemplo: $(18, 9, 42, 8, 0, 2)$. La explicación de las líneas 583 y 584 cubre solo a los 286. La conjetura de la línea 585 también. Arreglo, en la línea 577:

  > De los 1914 vectores sin clase de $m = 9$ (variante alto), 286 tienen $H_3 = 1$. Otros 949 tienen $H_3 \ge 42$. Con $n \ge 18$, ninguno tiene $H_3 = 1$.

  En la línea 585, empezá con "Conjetura, para los de $H_3 = 1$:".

- **O34. U7 y el ejemplo de z3 (líneas 233 a 241).** Las cuadrículas de U7 tienen $V < 0$: no son de vectores de la región. Las líneas 239 y 240 dicen "Por eso bloques.py no la arma". Una cuadrícula de z3 no explica eso. Arreglo, después de la línea 233:

  > Las cuadrículas del patrón tienen $V = -n/4$. No son de vectores de la región. El ejemplo de abajo sí lo es.

  En las líneas 240 y 241:

  > `bloques.py` no arma este vector con bloques de ancho 4 y finales de ancho 5. Tampoco con anchos 5 y 6 (`segmentos/intentos_anchos_m9.log`).

- **O35. La nota de (e) no muestra una violación (línea 300).** La cuadrícula controlada tiene carga $7 \le 8$. No viola (e). Arreglo:

  > Comprobado: dos unidades T1 seguidas dan una cuadrícula válida con $n = 6$ y carga $14 > 12$.

- **O36. La definición de $G$ omite el Lema 6 (línea 35).** La línea 650 y el código lo usan con $n > 2m + 3$. Arreglo:

  > $G(v)$ quiere decir: $v \in R_m(n)$, $m \le 12$, $v$ fuera de EXC (§6), y $v$ fuera del Lema 6 si $n > 2m + 3$.

- **O37. El alcance de "la circularidad es real" (líneas 64 y 574).** La línea 574 dice "sin anidar, el paso falla en $m = 9$". Las dos frases valen solo con los movimientos de la §4.5. Otro movimiento puede cerrar el paso. Arreglo, en la línea 574:

  > Con estos movimientos, la inducción sin anidar no cierra en $m = 9$.

- **O38. Tres o cuatro piezas (línea 73).** La línea 73 dice "Faltan tres piezas". La §4.6 enumera cuatro. Arreglo:

  > Faltan cuatro piezas: C2 con $n \le 9$, el eje anidado, la reducción en un paso y EXC.

- **O39. Referencias viejas en `cono/`.** Los docstrings citan "INFORME.md" con números viejos. `familia_d.py` cita la Proposición B3: es B2. Arreglo: cambiá "INFORME.md" por "CONO.md" y estos números.

  | programa | dice | debe decir |
  |---|---|---|
  | `unidades_teoria.py` | §1 | §2 |
  | `eje_filas.py` | §2 y §3 | §3 y §4 |
  | `eje_resto.py` | §2 y §3 | §3.3 |
  | `familia_d.py` | Proposición B3 | Proposición B2, §3.4 |
  | `induccion_m.py` | §3.4 | §4.5 |
  | `induccion_m2.py` | §3.5 | §4.5 |

- **O40. La revisión pendiente (línea 11).** La línea dice "Revisión independiente: pendiente". Arreglo:

  > Revisión independiente: [REVISION_INDUCCION.md](REVISION_INDUCCION.md), §15.

- **O41. La variante alto usa más que C2 y C3 (líneas 548 a 551).** La línea 551 dice: "Es la variante que usa solo C2 y C3". También usa B1 y el Lema 2 de INDUCCION.md en cada cuadrícula. Así lo hace `induccion_m2.py`. Los dos movimientos valen en un eje. Una fila arriba no toca la fila de abajo. Una terna partida suma la columna 0 a $S_1$ y a $S_2$. Las columnas viejas de $S$ pasan a $j + 3 \ge 3$: (i) sigue. Arreglo, en la línea 551:

  > Usa C2 y C3. En cada cuadrícula usa también B1 y el Lema 2 de INDUCCION.md.

- **O42. La columna de (R3′) en la prueba de U8 (línea 253).** La nota cuenta las columnas desde 0. El bloque es $(2w, 2w)$, $(w, w)$, $(0, 2w)$, $(0, w)$. Su $w$ de abajo pura por (R3′) está en la columna 1. La columna 2 tiene un $2w$ abajo. Arreglo:

  > La $w$ de abajo de la columna 1 es pura por (R3′).

La §3.2 deja abierta una diferencia de un vector con $m = 6$ (línea 351). La nota lo dice. No la cuento como hallazgo.

### Control de los arreglos

El coordinador aplicó los arreglos de esta sección. La versión nueva de CONO.md tiene 758 líneas. Su SHA-1 empieza con `a7f8617c`. Los números de línea de esta subsección remiten a esa versión.

**Qué controlé.**

- Comparé la versión nueva con la revisada, línea por línea.
- Controlé cada arreglo contra su texto de arriba: M12 a M16 y O34 a O42. Controlé también los siete cambios propios del coordinador.
- Comparé los nueve programas de `cono/` por su árbol sintáctico, sin docstrings. Ocho cambian solo en docstrings y comentarios. `controla_ejemplos.py` agrega una cuadrícula.
- Corrí `controla_ejemplos.py`, `lema_c2.py` y `familia_d.py` en una copia con la forma del repo. Las salidas viejas no cambian. `cono_autor.log` trae la salida nueva de `controla_ejemplos.py`.
- `controla_ejemplos.py` aprueba la cuadrícula de dos T1 con $n = 6$. Su conteo da dos $2w$, cuatro $w$ y dos $a$. Eso da carga 14. El programa no calcula la carga: la da el rótulo.
- `estilo.py` da 0 en CONO.md. CONO.md y `cono/` no tienen rutas locales.

**Resultado.** Los arreglos están aplicados y son correctos. Las cuentas nuevas también:

- 54, 93 y 74 suman los vectores sin control con $n \le 9$ y con $n \ge 10$.
- Con $m = 20$ y $n = 30$, B3 da 1, 22, 61 y 63. (*) pide menos de 29, 57, 84 y 110.
- El patrón de U7 con $n = 8$ y $m = 2$ da $(5, 2, -1, -2)$.
- El cierre de C3 es correcto. El eje nuevo tiene $n + k$ columnas. C2 vale con $n + k \ge 10$.
- "Algún $2w$ abajo" equivale a $|U| \ge 1$.
- Los docstrings siguen la tabla de O39. Ninguno cita INFORME.md.

**Tres observaciones nuevas.**

- **O43. "Sin corte de todo ancho" (línea 50).** U7 da cuadrículas con $n = 4k$, no con todo ancho. Arreglo:

  > En la clase relajada hay cuadrículas sin corte de ancho no acotado (Lema U7, **probado**).

- **O44. "Con la esquina en un solo $S$" (línea 556).** La frase sugiere que esos casos solos fallan 9, 53 y 15 veces. Esas cuentas son totales: incluyen los 7, 37 y 13. Arreglo:

  > Con la esquina en un solo $S$, el total sube a 9, 53 y 15.

- **O45. Falta la salvedad de M14 en §3.2, §4.5 y §5 (líneas 351, 636 y 708).** Esas partes no dicen que el eje cuenta solo la aritmética. No lo marqué en la primera lectura. Arreglo, después de la línea 351:

  > Las columnas "+ eje1" y "+ eje2" controlan solo la aritmética. El eje pide además C2 y (iii) (§4.3).

  En la lectura de §4.5, agregá: "Las clases J cuentan solo la aritmética del eje (§4.3)." En la línea 708: "Hasta ahí, todo vector tiene una reducción aritmética."

Dos detalles no cuentan como hallazgos. "Anchos 4 a 6" resume dos corridas (líneas 52 y 697). Una usa bloques de ancho 4 y finales de ancho 5. La otra usa anchos 5 y 6. "C2 en el eje" omite (iii) (línea 81). La §4.6 la nombra.

**El segundo parche.** El autor aplicó O43 a O45 y el detalle de los anchos. CONO.md tiene ahora 761 líneas. Su SHA-1 empieza con `40bb7296`. La comparé con la versión que controlé, de SHA-1 `a7f8617c`.

- El diff tiene solo los cambios del parche. Son las líneas 50, 52, 352, 353, 558, 641, 700 y 711.
- Cada texto nuevo repite mi arreglo de O43, O44 u O45.
- Las líneas 52 y 700 dicen ahora "con los anchos probados (§2.4)". La §2.4 nombra las dos corridas.
- `cono/` no cambió.
- `estilo.py` da 0 en CONO.md. CONO.md sigue sin rutas locales.
- Queda el otro detalle: la línea 81 no nombra (iii). No es un hallazgo.

### Reproducción de la ronda 7

Todo corre desde `revision_induccion/`.

```
python3 cono_unidades.py local 7
python3 cono_unidades.py contenidos 8
python3 cono_unidades.py estandar 7
python3 cono_ejemplos.py u7
python3 cono_ejemplos.py bloques 8
python3 cono_ejemplos.py familia
python3 cono_ejemplos.py extra
python3 cono_c2.py conteo 250
python3 cono_c2.py chico
python3 cono_c2.py esquina 12
python3 cono_c2.py ejes 9
python3 cono_c2.py control 500
```

Los programas del autor se llaman con `../cono/`. `alto_h3.py`, `eje_llena.py` y `eje_casos.py` son míos, pero usan `cono/` como biblioteca. Lo buscan junto a `revision_induccion/`. `alto_h3.py` corre `induccion_m2.main(6, 9)` y cuenta $H_3$. `eje_llena.py` repite los pasos de `eje_filas.py` y separa los vectores que piden el eje. `eje_casos.py` lista los que piden la fila llena o eje2.

```
python3 ../cono/lema_c2.py
python3 ../cono/familia_d.py
python3 ../cono/controla_ejemplos.py
python3 ../cono/eje_resto.py resto 5 4,5,1,1,0,6 6,5,1,6,0,0 6,5,1,6,1,0 6,5,2,6,0,0 7,5,1,7,0,0 7,5,1,7,1,0 7,5,1,7,2,0
python3 ../cono/eje_resto.py resto 6 7,6,2,8,0,2 8,6,4,9,0,0
python3 ../segmentos/cuadricula_pb.py relajado_q 12,9,8,21,0,0
python3 ../cono/induccion_m.py 4 6 sin  # también bloquesJ y anidar
python3 ../cono/induccion_m2.py 4 6
python3 ../cono/induccion_m3.py 4 6
python3 ../cono/induccion_m.py 6 7 sin  # también 6 7 anidar
python3 ../cono/induccion_m2.py 6 7
python3 ../cono/induccion_m3.py 6 7
python3 ../cono/induccion_m.py 6 8 sin  # también 6 8 bloquesJ
python3 ../cono/induccion_m.py 6 9 anidar
python3 ../cono/induccion_m3.py 6 9
python3 alto_h3.py
python3 eje_llena.py 0 7 8 9
python3 eje_casos.py 9 11               # también 8 10
python3 ../cono/eje_filas.py 3          # también 4 a 9
```

Después corrí de nuevo, desde `revision_induccion/`, parte de estas órdenes:

- mías: los modos de `cono_unidades.py`, `cono_ejemplos.py` y `cono_c2.py`, salvo `estandar 7` y `ejes 9`;
- mías también: `eje_casos.py` y `eje_llena.py 0 7`;
- del autor: `lema_c2.py`, `familia_d.py`, `controla_ejemplos.py` y `eje_resto.py`;
- del autor también: las de `4 6` y `eje_filas.py` 3 a 5.

Repiten sus registros, salvo los tiempos. De `alto_h3.py` probé solo que importa `induccion_m2.py` desde `cono/`. De algunos programas del autor, `cono_autor.log` guarda solo las líneas de resumen. Su encabezado dice cuáles.

Tiempos, con la Mac ocupada por otros cómputos:

- `contenidos 8`: 80 segundos. `local 7`: 22 segundos. `estandar 7`: siete minutos.
- `bloques 8`: 17 segundos. `extra`: 12 segundos. `ejes 9`: tres minutos. `control 500`: tres segundos. Los demás modos: menos de un segundo.
- `estandar 7` usó 633 MB. `ejes 9` usó 196 MB. Mis demás corridas usaron menos de 100 MB.
- Los programas del autor con $m = 9$: `alto_h3.py`, 12 minutos. `induccion_m3.py 6 9`, 11 minutos. `induccion_m.py 6 9 anidar`, 4 minutos. `eje_filas.py 9`, 4 minutos. Ninguno pasó de 250 MB.
- `eje_llena.py 0 7 8 9`: 4 minutos y 125 MB. `eje_casos.py`: 20 segundos.

### Archivos de la ronda 7

Todos están en [revision_induccion/](revision_induccion/).

| archivo | contenido |
|---|---|
| `cono_unidades.py` | nuevo: U1 a U4, U6 y la cobertura estándar |
| `cono_ejemplos.py` | nuevo: U7, U8, la §2.7, bloques por ancho, $F_m$ y controles extra |
| `cono_c2.py` | nuevo: el conteo de C2 con $n \ge 10$, C2 con $n \le 9$, la regla de (iii) y C2 en filas válidas |
| `alto_h3.py` | nuevo: corre la variante alto del autor y cuenta $H_3$ |
| `eje_llena.py` | nuevo: separa los vectores que piden el eje, con `eje_filas.py` como biblioteca |
| `eje_casos.py` | nuevo: lista los vectores que piden la fila llena o eje2, con sus opciones |
| `cono_unidades_local_m7.log` | U1 a U4 y los pares relajados |
| `cono_unidades_contenidos_m8.log` | U6 contra la programación dinámica |
| `cono_unidades_estandar_m7.log` | la cobertura estándar con $m \le 7$ |
| `cono_ejemplos_u7.log` | U7, U8 y la §2.7 |
| `cono_ejemplos_bloques_m8.log` | máximos por ancho con $m \le 8$ |
| `cono_ejemplos_familia.log` | los testigos de $F_m$ y (*) |
| `cono_ejemplos_extra.log` | la cuadrícula de z3, bloques chicos y el contraejemplo de C2 |
| `cono_c2_conteo.log` | el conteo de C2 con $10 \le n \le 250$ |
| `cono_c2_chico.log` | C2 con $4 \le n \le 9$ |
| `cono_c2_esquina.log` | la regla de (iii) con una fila 2, $4 \le n \le 12$ |
| `cono_c2_ejes.log` | C2 con filas válidas y eje1, $4 \le n \le 9$ |
| `cono_c2_control.log` | la cobertura mínima contra búsqueda exhaustiva |
| `cono_eje_llena.log` | los vectores que piden el eje, por tipo de fila 2 |
| `cono_eje_casos.log` | los dos vectores de $n \ge 10$ sin fila 2 no llena |
| `cono_autor.log` | las salidas de los programas del autor que corrí |

No usé un worktree. No hice commit.

## 16. Resguardo de testigos

12 de diciembre de 2026. Revisé el resguardo de los testigos de la base. Parto del commit `8f388b8`. Revisé tres archivos nuevos de `segmentos/`, sin commit:

- `controla_z3.py`, de 60 líneas, con SHA-1 `b190831c`;
- `cuadriculas_z3.txt`, de 149 líneas, con SHA-1 `92cd2cc8`;
- `testigos_huellas.txt`, de 16 líneas, con SHA-1 `f1341b81`.

Revisé también el texto nuevo de la §6 de INDUCCION.md. Lo leí en el parche del autor, fuera del repositorio.

### Dictamen

**El resguardo es correcto.** No hallé errores. Dejo tres observaciones, O46 a O48.

| afirmación | dictamen | base |
|---|---|---|
| huellas de $m = 2$ a 12 | correctas | mis bytes, líneas y SHA-256 de los once archivos |
| testigos de $m \le 8$ | comprobados | mi verificador; $m = 6$ y 7 regenerados con `bloques.py` |
| testigos de $m = 9$ a 12 | comprobados | el mismo contenido que aprobé en las §13 y §14 |
| `cuadriculas_z3.txt` | completo y correcto | registros, mi verificador y archivos de testigos |
| `controla_z3.py` | correcto; no acepta de más | lectura; 117.927 líneas cambiadas |
| texto de la §6 | correcto | cifras y versiones controladas; O46 a O48 |

### Las huellas

- `resguardo_control.py huellas` recalcula las once filas de `testigos_huellas.txt`. Los bytes, las líneas y los SHA-256 coinciden. Cada archivo termina en salto de línea.
- Cada archivo tiene una línea por vector con cuadrícula. Con $m = 11$ son 22.211.016: 22.211.014 cuadrículas y 2 ejes.
- *$m = 9$ a 12.* Con $m = 9$, 10 y 11, el contenido es el que aprobé en la §13. Los `.gz` difieren de aquellos: cambia el SHA-1, no el SHA-256 del contenido. Es el caso que la huella prevé. El de $m = 12$ es el que aprobé en la §14.
- *$m \le 8$.* `bloques_control.py` aprueba los siete archivos con mi verificador, con su conteo. Mi región coincide $n$ por $n$ con cada registro: 70 pares $(m, n)$. Ningún vector queda sin testigo.
- *Regenerados.* Regeneré $m = 6$ y $m = 7$ con el `bloques.py` del repositorio. El contenido repite la huella de la tabla. El registro repite el del repositorio, salvo los tiempos. Unas copias de $m = 3$ a 8, del 11 de diciembre, dan la misma huella.

### Las cuadrículas de z3

- Los registros de $m = 9$ a 12 dan 144 cuadrículas de z3 y 2 ejes partidos. Son las líneas "cuadrícula controlada" y "eje partido controlado". Las cuadrículas son 7, 19, 67 y 51. Los dos ejes son de $m = 11$.
- `cuadriculas_z3.txt` tiene 3 líneas de comentario y 146 de datos. Cada vector de los registros tiene una sola línea. No sobra ninguna. Cada eje tiene los datos del registro: $m_1 = 3$, $q_1 = 4$ y $q_2 = 3$.
- Mi verificador aprueba las 146 líneas, con su conteo. Usa `nucleo.verifica` y `nucleo.verifica_partido`. No importa z3.
- Cada línea es igual a la del mismo vector en su archivo de testigos.

### `controla_z3.py`

- Lo leí después de mis cómputos. Controla las cuadrículas relajadas con `induccion.controla`, como `bloques.py`. Controla los ejes con su `controla_partido`. Sus controles repiten, línea por línea, los de `cuadricula_pb.controla_partido`. `bloques.py` usa esa función. Así usa los mismos controles que los testigos de bloques.
- Aprueba las 146 líneas. Informa 144 cuadrículas y 2 ejes.
- *No acepta de más.* `resguardo_control.py igual` cambia cada línea y compara su veredicto con el mío. Probé todos los cambios de una celda: 86.900. Probé los cambios de ±1 y ±2 en el encabezado: 1.984. En cada eje probé todo $(m_1, q_1, q_2)$ con $q_1, q_2 \le 5$: 718. Sumé 28.325 cambios al azar. Cambian de una a tres celdas, el encabezado o el eje. Ningún veredicto difiere del mío.
- Los dos aprueban solo los ejes con $q_2 \in \{0, 1, 2\}$. Son correctos: la cuadrícula 2 no tiene $2w$ abajo (§13). Todo otro cambio falla en los dos.
- *z3 instalado.* `controla_z3.py` no llama a z3. Pero importa `mezcla.py`, y `mezcla.py` importa z3. Sin z3-solver instalado, el programa no corre. Mi control corre sin z3.

### El texto de la §6

- Apliqué el parche a una copia de INDUCCION.md, con SHA-1 `6dd6892f`. Entra sin conflictos. `estilo.py` da 0.
- Las cifras son correctas. Los once archivos suman 846.535.576 bytes: "unos 850 MB". Hay 144 cuadrículas, 2 ejes y 146 piezas.
- Las versiones coinciden con las instaladas: Python 3.12.7, numpy 2.4.6 y z3-solver 5.4.1.0.
- Comprobé la regeneración de $m \le 8$ con $m = 6$ y $m = 7$. Comprobé también sus registros.

### Hallazgos de la §16

En el resguardo no hallé errores.

- **O46 (observación).** El texto dice que `controla_z3.py` controla "sin z3". No llama a z3, pero lo necesita instalado. Arreglo:
  > [segmentos/controla_z3.py](segmentos/controla_z3.py) las controla sin llamar a z3. Necesita z3-solver instalado: `mezcla.py` lo importa.

  Otro arreglo: importar z3 solo en las funciones de `mezcla.py` que lo usan.
- **O47 (observación).** "Así se controla una copia regenerada" vale con el mismo código y las mismas versiones. Con otra versión de z3, las líneas de z3 pueden cambiar. Arreglo, después de esa frase:
  > Con otra versión de z3, pueden cambiar las líneas que halla z3. Entonces la huella cambia, pero la copia puede ser válida.
- **O48 (observación).** La §6 lista un registro por programa. Falta el de `controla_z3.py`. Arreglo: guardar su salida en `segmentos/controla_z3.log` y sumarlo a la lista.

**Estado.** El commit `d908c6a` aplica O46 a O48. Los textos aplicados de O46 y O47 difieren poco de los míos. Dicen lo mismo. `segmentos/controla_z3.log` repite la salida actual de `controla_z3.py`.

### Reproducción de la §16

Todo corre desde `revision_induccion/`. `carpeta` es la carpeta de los testigos, fuera del repositorio.

```
python3 resguardo_control.py huellas carpeta ../segmentos/testigos_huellas.txt
python3 resguardo_control.py z3 ../segmentos/cuadriculas_z3.txt ../segmentos/bloques_m9.log ../segmentos/bloques_m10.log ../segmentos/bloques_m11.log ../segmentos/bloques_m12.log --testigos carpeta
python3 resguardo_control.py igual ../segmentos/cuadriculas_z3.txt 0
python3 resguardo_control.py igual ../segmentos/cuadriculas_z3.txt 200 7
python3 bloques_control.py m carpeta/testigos_mM.gz                  # 2 <= m <= 8
python3 resguardo_control.py regenerado m testigos_mM.gz ../segmentos/testigos_huellas.txt registro ../segmentos/bloques_mM.log   # m = 6, 7
```

El archivo regenerado sale de `python3 bloques.py base m testigos_mM.gz`, desde `segmentos/`. `registro` es su salida.

Tiempos: las huellas, un minuto. La comparación con los testigos, un minuto y medio. `igual`, un minuto. `bloques_control.py` con $m = 8$, 47 s. La regeneración de $m = 7$, dos minutos. Cada proceso usó menos de 250 MB.

### Archivos de la §16

Todos están en [revision_induccion/](revision_induccion/).

| archivo | contenido |
|---|---|
| `resguardo_control.py` | nuevo: huellas, cuadrículas de z3, comparación con `controla_z3.py` y archivos regenerados |
| `resguardo_huellas.log` | las once huellas |
| `resguardo_z3.log` | las 146 líneas contra los registros, mi verificador y los testigos |
| `resguardo_igual.log` | mi verificador contra `controla_z3.py` |
| `resguardo_bloques_m2-8.log` | mi verificador con los testigos de $m = 2$ a 8 |
| `resguardo_regenerado.log` | $m = 6$ y $m = 7$ regenerados, contra la tabla y los registros |

No usé un worktree. No hice commit.

## 17. Ronda 8: Lema 9 (pares libres)

12 de diciembre de 2026. Revisor: Claude Opus 5.5, en una instancia independiente. Ningún humano revisó este texto. Revisé el Lema 9 de INDUCCION.md, su prueba y su ejemplo. Revisé la versión con SHA-1 `9e026ee1`, de 385 líneas. Los números de línea de esta sección remiten a esa versión. Parto del commit `c6bf5e4`. Revisé también dos archivos nuevos de `segmentos/`, sin commit:

| archivo | líneas | SHA-1 |
|---|---|---|
| [segmentos/pares_libres.py](segmentos/pares_libres.py) | 168 | `03063409` |
| `segmentos/pares_libres.log` | 15 | `76fc01c7` |

Esta ronda no cubre la base con $m = 13$. Tampoco cubre los otros tres vectores sin lema de la línea 260. Los uso solo como entradas de prueba del código.

### Qué leí

- INDUCCION.md, §4: el Lema 7 (líneas 169 a 181) y el Lema 9 (líneas 193 a 201).
- Las líneas 17 y 260, que citan el Lema 9.
- La prueba del Lema 5, por "par libre", "tocar" y $\ell_q$ (líneas 112 y 123).
- El Lema 6 (líneas 161 a 165).
- El paso del Teorema 4 (línea 102) y la línea 233.
- [segmentos/pares_libres.py](segmentos/pares_libres.py), entero, y su registro.
- `cumple_g` de `segmentos/no_realizables.py` y las listas de `segmentos/realizables_m11.py`.

Rehíce el ejemplo a mano antes de leer el programa. Leí el programa del autor antes de escribir el mío. El mío usa otro método (ver "Cómputos").

### Dictamen

**El Lema 9 está probado.** Revisé su prueba a mano: es correcta. No falta ningún caso de recta por $q$. La prueba usa el marco en un solo paso. Ese paso clasifica las rectas con otro punto de $Q$ y puntos de $T$. La prueba no usa $Q$ pavimento.

**La frase sobre la carga $nm$ es correcta (línea 197).** Sumado sobre $q$, el lado izquierdo de la primera cota da la carga. El lado derecho da $nm$. Cada sumando es $\le m$. Así, con carga $nm$, vale la igualdad en cada $q$. La redacción es breve: ver O49.

**El ejemplo es correcto.** El vector $(12, 13, 10, 31, 1, 0)$ está en $R_{13}(12)$ y cumple la cota (g). El Lema 6 no lo descarta. Hay cuatro multiconjuntos de tuplas por punto. Tres cumplen $h_q \le H = 1$: son los casos de la nota. El cuarto tiene un punto con $h_q = 2$: es el de la línea 201. Ninguna de las cuatro sucesiones es gráfica. No faltan casos.

**El ejemplo no choca con el paso.** El paso llega solo a vectores con $n - k \ge 2m + 1$ (línea 102). Según la línea 233, un vector de $E$ con $n > 2m$ debe descartarlo el Lema 6. El ejemplo tiene $n = 12 \le 2m = 26$. Así, con $m = 13$, el Lema 9 puede ponerlo en $E$. No revisé esa base.

**El código es correcto.** `tipos`, `sucesiones` y `grafica` hacen lo que dice la línea 197. La poda es válida. La suma de los $d_q$ queda bien al final. Mi programa da las mismas sucesiones en cada vector que deciden los dos programas. Son 393 vectores en `cruce`, 432 en `llenas` y 192 configuraciones en `azar`.

**Ningún vector realizable se pierde en mis controles.** Armé 200 configuraciones al azar en el marco. En todas, $u_q$ es el grado de $q$ en $G$. El programa del autor decide 192 de ellas. En las 192, `cumple_g2` da `True`, y la sucesión real está entre las calculadas. Lo mismo vale con $v_A$ y $v_B$.

En el Lema 9 no hallé errores graves. Hay un problema menor, M17, en la línea 201. Dejo cuatro observaciones, O49 a O52.

| afirmación | dictamen | base |
|---|---|---|
| Lema 9 | probado | prueba a mano revisada; mis configuraciones al azar; O50 |
| carga $nm$: igualdad en cada $q$ (línea 197) | correcta | cuenta a mano; O49 |
| el ejemplo está en $R_{13}(12)$ y cumple (g) | correcto | a mano; mis `nucleo.en_region` y `lema7.g_dp`; `cumple_g` del autor |
| ninguna configuración tiene el ejemplo | correcto | a mano; mis multiconjuntos de tuplas; O51 y O52 |
| la sucesión $(3, 3, 2)$ (línea 201) | correcta | a mano; mi programa; M17 |
| `pares_libres.py` | correcto | lectura; mis cruces |
| `pares_libres.log` | reproducido | mis dos corridas |
| estilo | sin frases largas en las líneas 193 a 201 | `estilo.py` |

### Controles a mano

Controlé a mano tres cosas: la prueba del Lema 9, la carga $nm$ y el ejemplo. Leí el código del autor línea por línea. Estos controles no usan programas.

**La prueba del Lema 9.**

- *El grafo.* Dos puntos de $Q$ están en una sola recta. Así $G$ está bien definido y es simple.
- *Rectas sin puntos de $T$.* Dan las aristas de $q$. Una recta de $Q$ con $k$ puntos da $k - 1$ vecinos.
- *Rectas sin otro punto de $Q$.* Son las $(1,1)$ y las $(1,2)$ por $q$. No cambian el grado.
- *Rectas con otro punto $q'$ de $Q$ y puntos de $T$.* Tienen al menos tres puntos: $q$, $q'$ y uno de $T$. En el marco, las rectas mixtas con tres o más puntos son de cuatro tipos. Son $(3,1)$, $(2,2)$, $(2,1)$ y $(1,2)$. Con dos puntos de $Q$ o más, quedan $(3,1)$, $(2,2)$ y $(2,1)$.
- *La cuenta.* Las rectas por $q$ son disjuntas fuera de $q$. Las mixtas cubren $2e_q + d_q + h_q$ puntos de $Q$ fuera de $q$. Es la cuenta de la segunda cota del Lema 7. Los otros $u_q$ puntos son los vecinos de $q$.
- *Erdős y Gallai.* Toda sucesión de grados de un grafo simple cumple esa condición. Es la parte fácil del teorema.
- *Sin $Q$ pavimento.* Una recta de $Q$ con cuatro puntos agrega aristas. El grado de $q$ sigue siendo $u_q$. Mis configuraciones al azar con esas rectas lo confirman.
- *El Lema 5.* Allí vale $n = 10$ y $H = 0$. Así $u_q$ es el $\ell_q$ de la línea 123. El Lema 9 generaliza esa cuenta.

**La carga $nm$.**

- Sumé la primera cota del Lema 7 sobre $q$. El lado izquierdo da $4C + 3H_3 + 2H + 2V$: es la carga. El lado derecho da $nm$.
- Cada sumando del lado izquierdo es $\le m$. Con carga $nm$, la suma de las holguras es cero. Así cada $q$ cumple la igualdad.
- El Lema 6 usa la misma cuenta con los puntos de $T$ (línea 163).

**El ejemplo.** Sea $v = (12, 13, 10, 31, 1, 0)$.

- *Región.* (a) vale. (b) $31 \le 78$. (c) $62 \le 72$. (d) $62 \le 66$. (e) La carga es $30 + 124 + 2 = 156 = nm$.
- *Cota (f).* Con $V = 0$, cada $t$ cumple $3h_{3,t} + 2c_t \le 12$ (línea 163). Así $c_t \le 6$. Sea $s_t = 6 - c_t$. Vale $\sum_t s_t = 78 - 62 = 16$. Cada $t$ aporta a lo sumo $\lfloor 2s_t/3 \rfloor$. Así $h_3^{\max} \le 32/3$, y $h_3^{\max} \le 10$. Cinco puntos con $s_t = 3$, uno con $s_t = 1$ y siete con $s_t = 0$ dan $10$. Así $h_3^{\max} = 10 = H_3$: la cota (f) es justa.
- *Lema 6.* Vale $o(12) = 4$ y $m\,o = 52 \ge 10$. No lo descarta.
- *Cota (g).* Un testigo: diez puntos con $(d_q, e_q, h_q, v_q) = (5, 3, 0, 0)$ y dos con $(6, 0, 1, 0)$. Las sumas dan $62$, $30$, $2$ y $0$. Cada punto cumple las dos cotas.
- *Igualdad.* Como $V = 0$, vale $v_q = 0$. La carga es $nm$: cada $q$ cumple $2d_q + e_q + h_q = 13$. Así $u_q = (9 - 3e_q - h_q)/2$.
- *Tuplas.* La segunda cota del Lema 7 es $u_q \ge 0$, o sea $3e_q + h_q \le 9$. $d_q$ entero pide $e_q + h_q$ impar.
- Con $h_q = 0$: $e_q \in \{1, 3\}$, y $u_q \in \{3, 0\}$. Con $h_q = 1$: $e_q \in \{0, 2\}$, y $u_q \in \{4, 1\}$. Con $h_q = 2$: $e_q = 1$, y $u_q = 2$.
- *Casos.* La única recta $(2,1)$ da $h_q = 1$ en dos puntos. Sean $a$ y $b$ como en la nota. La suma de los $e_q$ da $a + b = 10$, con $b \le 2$. Los tres casos dan $(4, 4)$, $(4, 3, 1)$ y $(3, 3, 1, 1)$. En los tres, la suma de los $d_q$ da $62 = 2C$.
- *$h_q = 2$.* Sin la cota $h_q \le H$, un punto puede tener $h_q = 2$. Los otros once tienen $h_q = 0$. La suma de los $e_q$ pide nueve con $e_q = 3$. Así sale $(3, 3, 2)$, como dice la línea 201.
- *Gráficas.* Un vértice de grado 4 pide cuatro vecinos de grado positivo. En $(4, 4)$ hay un candidato, y en $(4, 3, 1)$ hay dos. En $(3, 3, 2)$, un vértice de grado 3 tiene dos candidatos. En $(3, 3, 1, 1)$, los vértices de grado 3 son vecinos de los otros tres. Así los de grado 1 tendrían grado 2. Ninguna es gráfica.

La conclusión de la nota es correcta. No faltan casos.

**El código del autor.** La función `tipos` devuelve las tuplas por punto.

- *`grafica`.* Aplica Erdős y Gallai a la sucesión ordenada, sin ceros. Quitar ceros no cambia la respuesta. Con $k = 1$, la condición ya acota el grado mayor.
- *`tipos` con carga $nm$.* Sea $r = m - 2d - e - h$. Toma $x = r/2$. Descarta $r$ impar y $x > V$. Es la igualdad de la línea 197.
- *`tipos` con carga menor.* Toma $x = \min(\lfloor r/2 \rfloor, V)$, el mayor posible. $x$ no entra en $u_q$ ni en la segunda cota. Así las sumas de $v_q$ posibles van de $0$ a $\sum_q x_q$. `sucesiones` guarda $\min(\sum_q x_q, V)$ y pide $V$ al final. Es correcto.
- *Rangos de `tipos`.* $d \le \min(2C, \lfloor m/2 \rfloor)$, $e \le \min(3H_3, m)$ y $h \le \min(2H, m)$. Toda solución de (g) los cumple.
- *`sucesiones` recorre todo.* Toma las tuplas en orden. A cada estado le suma 0, 1, 2 o más copias de la tupla. Así recorre todos los multiconjuntos de tuplas. Junta los estados iguales: el resto de la cuenta depende solo del estado.
- *La poda.* Corta con $k > n$ o con una suma sobre su meta. Con cada copia, ninguna de las cinco cantidades baja. Así un estado cortado no llega a las metas exactas. La poda es válida.
- *La suma de los $d_q$.* Vale $\sum_q u_q = n(n - 1) - \sum_q d_q - 2\sum_q e_q - \sum_q h_q$. El programa fija $\sum_q e_q = 3H_3$ y $\sum_q h_q = 2H$. Entonces $\sum_q u_q = n(n - 1) - 2C - 6H_3 - 2H$ equivale a $\sum_q d_q = 2C$. Los $u_q$ nulos no suman.
- *El tope.* Con más de 2.000.000 estados, devuelve `None`. En el ejemplo no lo alcanza.
- *El control de la fórmula.* `controla_configuracion` cuenta los pares de $Q$ fuera de las rectas mixtas de la lista. Falla solo si dos rectas mixtas por $q$ comparten otro punto de $Q$. Es un control válido y débil. Mi modo `formula` arma el espacio lineal entero.
- *La muestra.* "(g′) implica (g)" vale por construcción: sin solución de (g) no hay sucesiones.

Corrí `python3 -B pares_libres.py 12,13,10,31,1,0`. Tardó 0,2 s. Su línea es igual a la del registro. Corrí también la corrida completa, sin argumentos. Tardó 413 s. Sus nueve líneas son iguales a las del registro. Las dos salidas están en `ronda8_autor.log`.

### Cómputos

`ronda8_pares.py` es propio. Usa mis `nucleo.py` (ronda 1), `lema7.py` y `realizables_control.py` (ronda 5). Importa `pares_libres.py` y `no_realizables.py` solo para los cruces. Su programación dinámica difiere de la del autor:

- recorre los puntos de a uno, y cada punto toma una tupla $(d, e, h, w)$;
- guarda las cuatro sumas y el multiconjunto de los $u_q > 0$;
- no usa la igualdad de la carga $nm$: poda con cotas necesarias de lo que falta;
- pide las cuatro sumas exactas al final, sin la suma de los $u_q$.

`soluciones` lista los multiconjuntos por búsqueda en profundidad. `bruto` los recorre todos, sin poda, en vectores chicos.

| modo | qué controla | resultado |
|---|---|---|
| `ejemplo` | región, Lema 6, (g), tuplas y sucesiones del ejemplo | cuatro multiconjuntos; ninguna sucesión gráfica; igual al autor |
| `grafica` | Havel y Hakimi y `grafica` contra los 2.097.152 grafos de 7 vértices | 1.716 sucesiones, 342 gráficas, 0 diferencias |
| `formula` | $u_q$ contra el grafo de $v_A$ y $v_B$, con el espacio lineal entero | iguales; las sucesiones del registro del autor |
| `llenas 2 4` | toda mi región con carga $nm$, $m \le 4$ y $n \le 2m + 3$ | 432 vectores; las mismas sucesiones |
| `cruce 400 3` | 400 vectores al azar de mi región y los 10 del registro del autor | las mismas sucesiones en 393; 17 pasan el tope |
| `azar 200 5` | 200 configuraciones al azar en el marco | $u_q$ es el grado en las 200; `True` en las 192 decididas |

- *`ejemplo`.* Hay 83 tuplas posibles por punto. Solo cinco cumplen la igualdad en la primera cota. `soluciones` halla cuatro multiconjuntos con las sumas exactas. No usa la carga $nm$. Aun así, los cuatro usan solo tuplas justas: lo piden las sumas. Mis sucesiones son las cuatro de arriba. `pares_libres.sucesiones` da el mismo conjunto.
- *`grafica`.* Recorre los grafos de 7 vértices con un código Gray. Halla 342 sucesiones gráficas entre 1.716. Havel y Hakimi y `grafica` del autor aciertan en las 1.716.
- *`formula`.* Lee las listas de $v_A$ y $v_B$ con `ast`, sin correr su código. Arma el espacio lineal con las rectas de dos puntos. El grado de cada $q$ es su $u_q$. En $v_A$ hay doce grados 1. En $v_B$, los grados positivos son $(4, 4, 4, 2)$ y ocho 1. Es lo del registro. Las dos sucesiones están entre las mías. Los dos programas aceptan los dos vectores.
- *`llenas 2 4`.* Son 3, 59 y 370 vectores con $m = 2$, 3 y 4. No lo corrí con $m \ge 5$: mi programación dinámica es lenta. En los 432, mis sucesiones son las del autor. `tipos` es igual a mi lista. Mi (g) vale si y solo si hay sucesiones. (g) descarta 0, 3 y 16 vectores. (g′) descarta 1, 3 y 6 más. El primero es $(5, 2, 2, 1, 0, 0)$, con la sucesión $(3, 3)$.
- *`cruce 400 3`.* Los 400 vectores tienen $4 \le n \le 10$ y $2 \le m \le 10$. La mitad tiene carga $nm$, con $V \le 6$. La otra mitad tiene $H \le 4$ y $V \le 4$: así mi programación dinámica no explota. En los 400, `tipos` es igual a mi lista. En 383, mis sucesiones son las del autor. Los otros 17 pasan el tope de 200.000 estados. En 188, `bruto` da también las mismas sucesiones. Mi (g) vale si y solo si hay sucesiones. Hay 17 vectores con (g) y sin (g′): 16 tienen carga $nm$.
- *Los 10 vectores del registro.* Los dos programas dan las mismas sucesiones. Los otros tres vectores de la línea 260 cumplen (g′): el Lema 9 no los descarta. $v_5$ también cumple (g′): el Lema 9 no reemplaza al Lema 5.
- *`azar 200 5`.* Cada configuración es un espacio lineal al azar con $4 \le n \le 9$ y $2 \le m \le 8$. La mitad pide carga $nm$. Hay 103 con carga $nm$. Hay 14 con una recta de $Q$ de cuatro puntos. En las 200 controlé el espacio lineal y los tipos del marco. Las 200 cumplen las cotas por punto del Lema 7. También cumplen las cotas (b) a (f) de la región. Solo 63 están en la región: las otras 137 tienen $H_3 = 0$ o $C = 0$. En las 200, $u_q$ es el grado en $G$. Mi (g) y la del autor valen en las 200. En 192, los dos programas dan las mismas sucesiones, con la real entre ellas. Ahí `cumple_g2` da `True`. Entre las 192 están las 103 con carga $nm$ y las 14 sin $Q$ pavimento. Las otras 8 pasan el tope de 200.000 estados del autor. En 7 de ellas, mi programa decide: la real está entre las mías. Hay 155 vectores distintos.

### Estilo

`estilo.py` da 0 frases largas en INDUCCION.md. Las líneas 193 a 201 también dan 0. Esta sección también da 0.

### Hallazgos de la ronda 8

Uso los grados de la §4. En el Lema 9 no hallé errores graves. Ningún hallazgo cambia una conclusión.

- **M17. "Solo las sumas" (línea 201).** La línea dice: "El programa usa solo las sumas del Lema 7". Es inexacto: `tipos` usa también las dos cotas por punto. Lo que el programa no usa es $h_q \le H$. Por eso admite $h_q = 2$. Arreglo:

  > El programa usa las cotas y las sumas del Lema 7. No usa $h_q \le H$. Así admite $h_q = 2$ en un punto.

  Otro arreglo, opcional: sumá a `tipos` las cotas $d \le C$, $e \le H_3$ y $h \le H$. Valen en toda configuración: cada recta por $q$ cuenta una vez. Con ellas, el ejemplo da las tres sucesiones de la nota. Entonces borrá las frases de $(3, 3, 2)$.

- **O49. La frase de la carga $nm$ (línea 197).** La frase da la conclusión antes que la razón. "Su suma" puede remitir a la cota o a su lado izquierdo. Arreglo:

  > Sumamos la primera cota del Lema 7 sobre $q$. El lado izquierdo da la carga. El derecho da $nm$. Así, con carga $nm$, cada $q$ cumple la igualdad.

- **O50. "Par libre" cambia de sentido (líneas 112 y 195).** El Lema 5 llama libre a un par fuera de rectas $(2,2)$ y $(3,1)$. El Lema 9 se llama "pares libres", pero no define la palabra. Sus aristas excluyen también los pares de rectas $(2,1)$. Con $H = 0$, las dos ideas coinciden. El ejemplo tiene $H = 1$: allí difieren. Arreglo, en la línea 195, después de la frase de las aristas:

  > Son los **pares libres**. Con $H = 0$, es la definición del Lema 5. Allí $u_q$ es el $\ell_q$ del Lema 5.

- **O51. "Tocan" en el ejemplo (línea 199).** El Lema 5 define "tocar" entre un punto de $Q$ y uno de $T$. El ejemplo usa la palabra para vértices vecinos de $G$. Arreglo:

  > En la tercera, los dos vértices de grado 3 son vecinos de los otros tres.

- **O52. Pasos breves en el ejemplo (línea 199).** El ejemplo no da las cotas de la región. Los Lemas 5 y 6 sí las dan. Tampoco da un testigo de la cota (g). Pasa de la carga $nm$ a $2d_q + e_q + h_q = 13$ sin decir $v_q = 0$. "La paridad" no dice de dónde sale. Arreglo, después de "Está en $R_{13}(12)$ y cumple la cota (g).":

  > Cumple las cotas: (b) $31 \le 78$; (c) $62 \le 72$; (d) $62 \le 66$; (e) la carga es $156 = nm$; (f) $h_3^{\max} = 10$. Un testigo de (g): diez puntos con $(d_q, e_q, h_q, v_q) = (5, 3, 0, 0)$ y dos con $(6, 0, 1, 0)$. Como $V = 0$, vale $v_q = 0$.

  Cambiá también "la paridad" por "$d_q$ entero".

### Reproducción de la ronda 8

Mis programas corren desde `revision_induccion/`, con `python3 -B` y `nice -n 10`:

```
python3 ronda8_pares.py ejemplo
python3 ronda8_pares.py grafica
python3 ronda8_pares.py formula
python3 ronda8_pares.py llenas 2 4
python3 ronda8_pares.py cruce 400 3
python3 ronda8_pares.py azar 200 5
```

El programa del autor corre desde `segmentos/`:

```
python3 pares_libres.py 12,13,10,31,1,0
python3 pares_libres.py
```

Tiempos: `ejemplo` y `formula`, menos de un segundo. `grafica`, un segundo. `llenas 2 4`, 143 s. `cruce 400 3`, 608 s. `azar 200 5`, 220 s. `pares_libres.py` sin argumentos, 413 s. Varias corridas fueron en paralelo.

### Archivos de la ronda 8

Todos están en [revision_induccion/](revision_induccion/).

| archivo | contenido |
|---|---|
| `ronda8_pares.py` | nuevo: gráficas, tuplas, sucesiones, configuraciones al azar y cruces |
| `ronda8_ejemplo.log` | el ejemplo: región, Lema 6, (g), multiconjuntos y sucesiones |
| `ronda8_grafica.log` | Havel y Hakimi y `grafica` contra los grafos de 7 vértices |
| `ronda8_formula.log` | $u_q$ y el grafo en $v_A$ y $v_B$ |
| `ronda8_llenas.log` | mi región con carga $nm$ y $m \le 4$ |
| `ronda8_cruce.log` | mis sucesiones contra las del autor, en vectores al azar |
| `ronda8_azar.log` | configuraciones al azar en el marco |
| `ronda8_autor.log` | mis dos corridas de `pares_libres.py` |

No usé un worktree. No hice commit.

### Control de los arreglos

El coordinador aplicó los arreglos de esta sección. Leí la versión nueva de INDUCCION.md. Tiene 385 líneas. Su SHA-1 empieza con `85b19dae`. Los números de línea de esta subsección remiten a esa versión. Valen también para la versión revisada: los cambios no mueven líneas.

**Qué controlé.**

- Comparé la versión nueva con la revisada, línea por línea. Cambian solo las líneas 22, 195, 197, 199 y 201.
- Controlé cada arreglo contra su texto de arriba: M17 y O49 a O52.
- Releí el Lema 9, su prueba, la cota (g′) y el ejemplo. Seguí de nuevo cada paso del ejemplo.
- Controlé la frase nueva de la línea 22.
- Busqué el texto viejo en las notas y en los programas. Solo esta sección lo cita.
- `estilo.py` da 0 en INDUCCION.md. Las líneas 22 y 193 a 201 también dan 0. INDUCCION.md no tiene rutas locales.
- `pares_libres.py` y su registro no cambian. No volví a correr programas.

**Resultado.** Los cinco arreglos están bien aplicados. No hallé nada roto.

- M17 (línea 201): bien. Es el arreglo de texto. `tipos` no cambia: el arreglo opcional no se aplicó.
- O49 (línea 197): bien. Las cuatro frases reemplazan a las dos viejas.
- O50 (línea 195): bien. Las tres frases siguen a la de las aristas.
- O51 (línea 199): bien. "Tocan" ya no aparece en el ejemplo.
- O52 (línea 199): bien. El bloque sigue a "cumple la cota (g)". "La paridad" pasó a "$d_q$ entero".
- Línea 22: correcta. "Sin errores" sigue la costumbre de la lista: no hay errores graves. La ronda 7 revisó CONO.md: por eso no está en la lista.

**Una observación nueva.**

- **O53. La razón de la igualdad en el ejemplo (línea 199).** El coordinador quitó "Tiene carga $156 = nm$". El dato quedó en (e). Ahora "Así cada $q$ cumple $2d_q + e_q + h_q = 13$" sigue a "vale $v_q = 0$". Parece seguir solo de $v_q = 0$. La cuenta sigue siendo correcta. Arreglo:

  > Así, con carga $nm$, cada $q$ cumple $2d_q + e_q + h_q = 13$.

## 18. Ronda 9: configuraciones con $m = 13$

Ningún humano revisó este texto. Un revisor (modelo de lenguaje) controló las tres configuraciones de [segmentos/realizables_m13.py](segmentos/realizables_m13.py). Escribió su propio programa: [revision_induccion/ronda9_realizables.py](revision_induccion/ronda9_realizables.py). No usa código del repo. Lee las listas con `ast`. El registro es `revision_induccion/ronda9_realizables.log`.

| Vector | Rectas mixtas | Puntos | Pares, cada uno una vez | $(3,1)$ | $(2,2)$ | $(1,1)$ |
|---|---|---|---|---|---|---|
| $(12, 13, 9, 32, 0, 0)$ | 41 | 25 | 300 | 9 | 32 | 1 |
| $(14, 13, 10, 38, 0, 0)$ | 48 | 27 | 351 | 10 | 38 | 0 |
| $(16, 13, 12, 43, 0, 0)$ | 55 | 29 | 406 | 12 | 43 | 0 |

- Las rectas listadas comparten a lo sumo un punto. Con rectas de dos puntos, cada par de puntos queda en una sola recta.
- Las rectas mixtas con tres puntos o más son $(3,1)$ o $(2,2)$.
- El vector coincide con el pedido en los tres casos.
- Ninguna recta tiene más de tres puntos de $Q$: $Q$ es pavimento.
- Ninguna recta tiene más de dos puntos de $T$.
- La carga es $155 = nm - 1$, $182 = nm$ y $208 = nm$. En el primero, un solo par $(q, t)$ queda en una recta de dos puntos.

Veredicto: las tres configuraciones pasan. La ronda no revisa `realiza_sat.py`. Sus respuestas `unsat` no se usan en ninguna afirmación.
