# Revisión independiente de la cara reservada

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** No encontré un error en el lema, el corolario ni la aplicación a los tres vectores. El argumento de la cara es matemático. La aplicación usa tres cuadrículas explícitas. No revisé el resto de la base de $m=13$. El Teorema 4 conserva $m\le12$. No se deduce la Conjetura F′ general.

## 1. El tablero de un punto menos

Revisé [BANDAS, §§1 a 3](BANDAS.md) y el [informe original de D′, §§1 a 4](../../continuacion-2026-11-27/informe.md). Si hay a lo sumo una recta larga, el rango tres garantiza un punto bueno. Esto cubre el casi lápiz. En los demás casos $K\le v-2$. En particular el término constante de $h'$ es uno.

Conté los pares que no están en la mayor. El área original es $\binom v2-\binom K2$. El tablero reducido pierde $v-1$ casillas. La demanda ponderada no cambia. En efecto, cada recta secundaria de tamaño $a$ aporta $\binom a2-1$. Queda el margen $L-v$. Para $B=\beta_i$ las $B$ rectas tienen en total a lo sumo $k+1+\binom B2$ incidencias exteriores. Cada repetición se paga con un par distinto de rectas. Al restar $iB$ queda $R_i-k\le 1+\binom B2-iB\le\binom B2$. Esto solo se usa con $1\le i\le J$, cuando $B\ge1$.

**Filas.** El único uso de $J\le k-1$ en el Lema 2 es excluir una fila libre de largo $k$ en el primer fallo. Si quedan $r\le p$ filas y una mide $k$, cada largo menor sigue libre o fue reservado. Con dos de largo $k$ habría $r\ge k+1-z\ge p+1$. Con una sola, todos los largos libres son distintos. Al ordenarlos, cada longitud es su posición más el número de reservas más cortas. La fórmula del área libre sigue vigente.

Revisé también la cuenta de desperdicio. Cada ronda con $u_0>u_1$ consume al menos dos filas de las a lo sumo $k$ disponibles desde el primer salto. Para los demás cargos, una reserva de índice $\ell$ recibe hasta $z'-\ell$ cargos antes de la primera ronda con a lo sumo $p'$ filas mayores. Desde allí, esas filas cubren los cargos posteriores y los pares de $X$. La suma es a lo sumo $J-\ell$ porque el primer nivel no salió. Esto incluye las reservas de largo $k$, que nunca reciben cargos. La demanda en el fallo sería a lo sumo
$$
\binom{p+1}2+\lfloor k/2\rfloor+\binom J2-\binom p2-(L-v)\le p-J\le0.
$$

**Control alternativo de $J=k$.** En la igualdad las dos rectas mayores se cortan y cubren todos los puntos. Cualquier otra recta mide dos. Así $R_i=k+1-i$ para $1\le i\le k$. Basta una cadena $(k,k-1,\ldots,1)$. Usa dos filas de largo $k$ y una de cada largo menor. Esto incluye $k=1$. La prueba del borrador también cubre el caso.

**Cadenas y serie.** El Lema 3 usa la cota debilitada de $R_i-k$. Si un nivel $i\ge2$ sigue activo con necesidad positiva, pagó $k$ en la primera ronda, salvo que todavía no hubiera rondas. Con $c$ pagos menores que $k$, la suma de estos pagos es al menos $c+(i+1)\binom c2$. Para $c\ge\beta_i$ excedería $\binom{\beta_i}2$. Así las necesidades positivas decrecen estrictamente. La Proposición 4 aplica, incluso para salidas de resto cero.

En los pisos de D′ se usa $J+1<K$ y $N-s\ge K$. La suma de las contribuciones iniciales es $1-y^k$. Cada parte de tamaño $c$ aporta $-y^{N-1-c}+y^{N-c}$. La primera contribución de las partes de tamaño uno aparece en grado $N-2$, fuera del rango buscado. Para $a\ge3$, $t_{a-1}-t_a$ cuenta exactamente las rectas secundarias de tamaño $a$. Así el truncamiento da $h'$ sin inventar un espacio de $N$ puntos. La unión con $F$ cubre los descensos desde $z=1$ y suma $i+1$ en grado $i$. Se obtiene $h$.

**Cota suficiente.** Los pares fuera de la intersección de las dos rectas mayores recuperan sus extremos por intersección. Dan $L\ge2+(K-1)(J+1)$. Al sumar con $L\ge3v-8$ y restar $2v$ se obtiene al menos $v-5+J^2+2J\ge k+J(J+1)$. La última desigualdad usa $k\le v-J-3$ y $J\ge1$.

## 2. Patrón y pegado

Romper $s$ ternas conserva los pares cubiertos y el rango. Aumenta $L$ en $2s$ y la serie en $s y^{v-3}$. Al borrar las unidades de $S$, solo un divisor inmediato en la cara podría pasar a maximal. Sus dos sucesores en la cara tienen índices consecutivos. Queda al menos uno. Esto exige la hipótesis sobre $S$.

Revisé [MEZCLA, §§1 y 3](MEZCLA.md) y [TRES_MAS_UNO, §1](TRES_MAS_UNO.md). En la última fila, $2w$ en $j<n-3$ tiene altura positiva. Solo la $w$ a su derecha da el sucesor que exige la regla. En $j=n-3$ la altura es cero y ya no cabe otro $2w$ a la derecha. Las columnas de (R5) quedan separadas. Las de (R3′) son disjuntas de ellas. La aplicación del corolario exige que la restricción modificada admita la cara entera. En los tres vectores esto ya se sigue del número de rectas.

Las rectas mixtas con dos o más puntos de un color inducen rectas distintas de la restricción a ese color. En particular $L_T\ge C\ge32$ y $L_Q\ge H_3+C$. Ambas restricciones tienen rango tres. El pegado directo solo usa el conteo y los bordes. Una $w$ inferior en columna $j$ con altura positiva se prolonga por $(j,n-3-j,0)$ en $Q$. Una $a$ derecha en fila $i$ con altura positiva se prolonga por $(0,m-3-i,i)$ en $T$. La condición de cierre sobre $2w$ exige omitir la unidad de esa columna. El Corolario 3 de MEZCLA no hace falta.

## 3. Verificación independiente de los testigos

Tomé únicamente las cuadrículas de [intentos_z3_m13.log](segmentos/intentos_z3_m13.log) y las listas de incidencias de [realizables_m13.py](segmentos/realizables_m13.py). No ejecuté los verificadores del autor. Para cada celda formé la altura en la base $(w-a,a)$. Comprobé sus dos coeficientes, la monotonía por coeficientes y la existencia de un vecino de altura idéntica cuando hace falta. En los bordes computé directamente las unidades faltantes. Comprobé también el conteo de las rebajas.

| $n$ | Omisiones en $Q$ | Unidades pedidas en $T$ |
|---|---|---|
| 12 | 4 | 0 y de 3 a 10 |
| 14 | 3, 5 | de 0 a 5 y de 8 a 10 |
| 16 | 2, 4, 8, 10 | de 0 a 10 |

Cada testigo pide en $Q$ todas las unidades fuera de las omisiones. La verificación por coeficientes cubre todo $w\ge a\ge1$.

Como control adicional reconstruí los ideales completos de las tres realizaciones. También probé una variante de cada una con una recta adicional en $T$. En la tercera agregué además una recta en $Q$. Los índices de cada color empiezan en cero.

| $n$ | Recta agregada en $Q$ | Recta agregada en $T$ |
|---|---|---|
| 12 | ninguna | 4, 7, 9, 10, 12 |
| 14 | ninguna | 0, 8, 9, 11 |
| 16 | 0, 2, 3, 4 | 4, 7, 10, 11 |

Comprobé los pares antes de completar con rectas de dos puntos. Usé $(w,a)=(1,1),(2,1),(3,2),(4,1)$. Los 24 ideales cumplen cierre por divisores, pureza y conteo exacto por grado. Calculé la serie de referencia restando del total los soportes vacíos, los puntuales y los que generan cada recta, según su masa. Estos controles son finitos. La generalidad de la aplicación viene del lema y de la verificación de las cuadrículas por coeficientes.

Desde la carpeta `segmentos`, ejecutá `python3 -B revision_cara.py`. [Código](segmentos/revision_cara.py) y [registro](segmentos/revision_cara.log).
