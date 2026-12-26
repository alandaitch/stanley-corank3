# Control independiente de tres cuadrículas con $m=13$

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

Releí las condiciones en [MEZCLA, §1](MEZCLA.md) y las alturas en [TRES_MAS_UNO, §1](TRES_MAS_UNO.md). Escribí [un verificador independiente](segmentos/verifica_m13.py). Solo usa la biblioteca estándar. Lee las tres tablas de [este registro](segmentos/intentos_z3_m13.log) y las listas de rectas de [estas configuraciones](segmentos/realizables_m13.py). No ejecuta los programas de búsqueda ni importa código del repositorio.

## Cuadrículas comprobadas

Los dígitos $0,1,2,3,4$ representan $0,a,w,w+a,2w$. Para cada fila y columna calculé la altura como par de valores en $(w,a)=(1,0),(1,1)$. La combinación de esos rayos con coeficientes $w-a,a$ da $(w,a)$. Así se comprueban monotonía y no negatividad para todo $w\ge a>0$. Para una rebaja positiva con altura no idénticamente nula se exige un vecino derecho o inferior de igual altura como forma. Donde falta, se exige (R3′) o (R3″). También comprobé las dos reglas de borde y el conteo.

En los tres casos $H=V=0$. La columna $S$ lista las unidades que debe omitir $G_Q^0$. Debe contener todas las demás de $0$ a $n-3$. La última columna lista las filas que necesitan $(0,10-i,i)$ en $G_T^0$.

| $n$ | $H_3$ | $C$ | $S$ | filas $i$ |
|---|---|---|---|---|
| 12 | 9 | 32 | 4 | 0, 3 a 10 |
| 14 | 10 | 38 | 3, 5 | 0 a 5, 8 a 10 |
| 16 | 12 | 43 | 2, 4, 8, 10 | 0 a 10 |

El control es directo sobre las cuadrículas finales. No exige una secuencia de conversiones.

## Ideales comprobados en seis ejemplos

Para cada configuración probé el original y una variante con estas dos rectas añadidas en $T$. En $T$ se numeran los puntos de 0 a 12. Se completan los pares restantes con rectas de dos puntos. El programa descarta toda repetición de un par.

| $n$ | recta larga | terna | $\sum_t \lambda_2(t)$ de la variante |
|---|---|---|---|
| 12 | 4, 7, 9, 10, 12 | 0, 3, 5 | 130 |
| 14 | 0, 8, 9, 11 | 1, 5, 10 | 138 |
| 16 | 4, 7, 10, 11 | 0, 7, 9 | 138 |

La suma es $156-2\binom{b}{2}-6$, con $b$ el tamaño de la recta larga. Las tres variantes quedan por debajo de $143$. Para ellas recorté el símplice de grado $\le 10$ en $x<13-b$ y borré $(1,9,0)$. En los originales usé todo el símplice. Para $Q$ usé el de grado $\le n-3$. Borré las unidades de $S$ y $H_3-|S|$ puntos de grado $n-3$ con $z=1$, en orden creciente de $x$.

Comprobé cierre por divisores y pureza sobre **cada monomio** del ideal completo. Para contrastar la serie conté los independientes del dual por tamaño $j$. Sus complementos tienen $t=M-j\ge 3$ elementos y rango tres. Sea $b_p$ el peso de $p$, $b_L$ la masa de la recta $L$, $M$ el peso total y $d_p$ el número de rectas por $p$. El conteo es

$$f_j=\binom Mt-\sum_L\binom{b_L}t+\sum_p(d_p-1)\binom{b_p}t.$$

Cada conjunto de rango dos se descuenta una vez. Cada conjunto de rango uno se descuenta $d_p$ veces y se repone $d_p-1$ veces. Comparé el histograma de grados con los coeficientes de $\sum_j f_j u^j(1-u)^{M-3-j}$.

Los treinta ideales pasaron. Usé $(w,a)=(1,1),(2,1),(2,2),(3,2),(5,1)$. [Registro](segmentos/verifica_m13.log). Para reproducir desde esta carpeta ejecutá `python3 segmentos/verifica_m13.py`.

**Alcance.** La comprobación de las reglas es para las tres tablas. La de los ideales es para los ejemplos indicados. No revisé la base entera, la imposibilidad de otras clases de cuadrícula ni un lema general de unidades.
