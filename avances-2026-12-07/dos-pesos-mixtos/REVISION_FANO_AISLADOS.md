# Revisión independiente de Fano con aislados

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

Revisé [el borrador](FANO_AISLADOS.md), las definiciones y el Lema 4 de la raíz, las tres filas de Fano y la Proposición F. No leí código del autor. El criterio por ventanas y la reducción son correctos. La revisión cubre las seis geometrías indicadas, con cualquier cantidad de aislados previos, en el orden fijo. No resuelve la conjetura general.

## Precisiones de alcance

Para pesos reales conviene definir anidamiento por las ventanas o usar rectángulos en el plano real. La escalera en el retículo de la raíz se usa con pesos enteros. Si se redondearan implícitamente los rectángulos al retículo, al dividir por 1000 los pesos del ejemplo negativo de abajo todas las escaleras serían el origen y se perdería el criterio.

Con cero aislados, la quinta condición implica la tercera. Con uno de peso $u$, una vez descartadas las cuatro primeras, queda exactamente $x-l\le u\le C-r$. No encontré el archivo OCHO_CORTES.md citado en el borrador a la hora de esta revisión.

## Necesidad y suficiencia

En las tres filas, borrar la terna opcional solo cambia la palabra centrada en 3. Los aislados tienen clase unitaria en todo centro posterior.

- Si fallan 1 y 2, $C+U<P,R<S$, $g<C$, $l+U<r$ y $r<l+d$. En particular $U<l,d$. Cada pareja supera $g+U$. Si $H$ va primero entre los tres bloques, la ventana del corte anterior $w$ obliga a tener un prefijo de aislados de masa al menos $w$ en la última disposición. Para $w=0$ basta el prefijo vacío. Así todo corte con dos parejas o más pesa al menos $w+S+H+g-q>w+H+g$. Con una o ninguna no llega a $H$. Invertir conserva las ventanas porque la masa total aumenta exactamente en su ancho.
- Con $C,H,l$ en ese orden, el salto sobre $(G,G+r)$ existe por la masa total, aun si el salto termina en el extremo final. Si lo da $r$, empieza exactamente en $G$. Las cotas $x+U<C$ y $B+x>C+U$ fuerzan $B$ delante sin $x$. Si lo da $B$, la desigualdad $B+x+U<C+r$ exige $r$ delante y $r+x>C+U$ excluye a $x$. Esto produce el intervalo cerrado anunciado, con diferencia de dos sumas de subconjuntos. Los solapamientos se cancelan.
- Los casos 2 y 3 heredan la pila de las seis filas. En 1, la primera suma que llega a $H-q$ es menor que $H-q+\min(l,d)\le r$. El requisito $l+v\le F\le T$ se cumple también con máximos empatados. La diferencia final $v-p+T-F$ cae en $[0,g]$.
- En 4, $C\ge r$ por $d+U\ge r$ y $x\ge U$. Para cualquiera de las parejas $P$ distintas de $T$, $C\le P$ y $C+g-P\ge\min(x,d)>U$. Por ello el mismo corte sirve a todos los prefijos de la lista.
- En 5, $r+v\le C+w\le H$. Las diferencias de los otros dos tipos de cortes son $s+x-l-v+w$ y $s-l-v+w-p$. La primera no supera $s$ por la cota inferior del intervalo y la segunda no supera $s$ porque $w<l$. Ambas son positivas pues $p\le w$ y $s>l+U$. En la última transición $P>C+U$ y $P+R=C+H$ cubren todos los prefijos indicados.

## Arranque

Se puede anteponer cualquier conjunto apartado de aislados a cada disposición sobre las letras ya disponibles. En los pasos que solo tienen sueltas se restringe un orden fijo de las letras al alfabeto disponible. Cada corte se conserva o aumenta en el peso insertado.

En la fila completa, la palabra centrada en 3 tiene una sola pareja $[l\,x]$. Para pasar a la centrada en 4 los incrementos son $r-d$ y $r$ en los tres casos construidos, incluidos los extremos de las listas. Para retroceder un paso se abre la pareja y se borra **el punto 2**, incluso si estaba en la pareja. Si estaba allí, completar la pareja aumenta el corte en el peso de 2. Si estaba fuera, un corte interior se sirve completando la pareja cuando esta precede a 2, o yendo a su comienzo cuando está después. Los incrementos son el peso de la segunda letra o el peso de 2 menos el de la primera. Son admisibles por el orden. En la fila incompleta la misma cuenta vale al abrir $B$ y borrar el punto 3. Antes solo hay letras sueltas. Esto justifica el inicio aun con empates y listas intercaladas.

## Complejidad

La verificación del certificado usa sumas de longitud binaria polinómica. En la reducción, el resto módulo $K$ determina la suma baja porque la discrepancia absoluta es menor que $K$. Los dígitos altos de discrepancia pertenecen a $[-3,1]$, luego la divisibilidad por cinco obliga sucesivamente a que se anulen. Los pesos de los pares son distintos incluso cuando se repiten los $b_i$. La segunda fila tiene $q=x+s$, $H-q=U+8$, $S-q=2$, $r-d=U+J+7$ y el intervalo $[J,J+3]$. Se obtiene la equivalencia por divisibilidad por cuatro. La Proposición F permite el orden libre en la familia completa de la reducción añadiendo los aislados al comienzo.

## Control independiente pequeño

Enumeré desde las ternas las permutaciones de clases de cada centro. Retuve una palabra nueva si tenía alguna predecesora alcanzable sin cortes en los intervalos abiertos $(a,b-h)$ de sus cortes consecutivos $a,b$ incluidos los extremos, donde $h$ es el ancho. Es exactamente la condición de ventanas.

No hubo discrepancias en 288 ejemplos. Usé Python Random(409), las tres filas en orden, primero incompleta y luego completa en cada fila, de cero a tres aislados y doce sorteos por caso. Cada sorteo toma seis pesos uniformes enteros de 10 a 22 y los ordena, toma el último de 1 a 30 y luego los aislados de 1 a 3 y los ordena. Hubo 45 negativos y 213, 3, 12, 7 y 8 positivos según la primera condición satisfecha.

También probé seis listas en la segunda fila completa de pesos $(21,22,27,41,42,43,44)$. El intervalo es $[6,8]$. Con $(2,9)$ la única posibilidad es $9-2$, mientras que $(1,10)$ falla pese a tener la misma masa. Dieron positivo $(1,2,8)$, $(1,1,9)$ y $(1,2,3,4)$, y negativo cinco unos. El máximo fue de doce puntos.
