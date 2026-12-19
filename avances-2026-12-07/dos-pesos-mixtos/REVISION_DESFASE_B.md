# Revisión independiente del exceso impar de la clase pesada

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para DESFASE_B.md. No leí código ni registros del autor. Revisé la prueba a mano y repetí sus tablas en el [control conjunto](rev_desfases.py) y el [registro independiente](rev_desfases.log). El programa se ejecuta con Python 3 sin argumentos. De las 198 comparaciones, 137 pertenecen a esta prueba o a la parte común con DESFASE_B_MENOR. En cada fila del registro se dan los índices de los cortes cerrados de llegada para todos los cortes abiertos de partida, incluidos los extremos. La ventaja acumulada se expresa mediante longitud y cantidad de letras $B$.

### Hipótesis y ventanas

Tomé como resultados previos los casos de una sola marca, la frontera cuando todas las mixtas superiores se anulan y la regla de las raíces de Dos marcas. Cada aislado pertenece a uno de los dos grupos porque un emparejamiento no cubre un conjunto impar. La estrella necesita una reserva de la marca correspondiente y la geometría la asegura. Las hojas pueden usar sucesivamente la misma posición de reserva con nombres distintos.

Las parejas fijas del extremo derecho conservan el cupo por paridad. La parte activa contiene aún una letra más de $B$ que de $C$, por lo que no se pierde capacidad de mixtas ni al reservar una $B$. La cola queda más allá de las listas de centros y su desplazamiento entre filas es la ventana completa. Las puras perdidas por cierre se sirven por el comienzo de la pareja. Para la entrada se calcula $k$ en los tamaños originales. Al haber alguna mixta superior y $c\ge2$, EC da $k<c$.

Los terminales del primer grupo reservan una $C$ al comienzo y los del segundo una $B$ al final. Verifiqué los inventarios de puras máximas, las listas internas y las comparaciones en los cambios. En el segundo grupo el índice 2 requiere todos los ordinarios activos. Si no lo hay, mantener la primera lista es compatible con cambiar las orientaciones de los ordinarios, ya que entre 0 y 1 sirven ambos signos. No aparece ninguna arista entre grupos que imponga otro signo.

### Subida y bajada

En subida la parte inicial pierde una $B$ y deja avance $(-1,-1)$. Mientras se conserve el desfase, los incrementos del signo positivo local producen el signo negativo global. La parte final recupera esa $B$ al pasar de $SL$ a $F_i$. En subida estricta $a<h$ y $d-1\ge a$. Se activa la primera posición nueva, de modo que también funciona la salida desde $Y$ si corresponde. Cuando se sale desde $W$ hay al menos una posición activa antigua y dos nuevas. La segunda nueva se activa preservando la primera antigua. Las dos primeras se sirven juntas. El empate $a=d=0$ que usa subida está reservado para $k=2n-1$ y $h>0$. Allí el índice impar garantiza la lista $D$ y no hace falta el paso de $Y$ a una posición inactiva.

En bajada se gana una $B$ al principio y se usa el signo negativo local. Si $a<h$ caben las $d$ posiciones nuevas entre las $a$ antiguas del medio. Si $a=h$ hay $h-1$ en el medio y la primera nueva permite llegar a $h$. En la primera situación el terminal de destino no puede ser el de índice 2, ya que $d\le a<h$. Esto evita exigir la comparación no prometida desde $SLL$. Desde $XXL$ sirven los tres terminales. Cuando $h=0$, incluidos $k=0,1$, el paso directo desde $CCBL$ o $CXL$ sirve con signo positivo.

### Entradas y frontera alta

En la regla común las entradas pares dejan ventaja $(1,0)$ de masa $\gamma$ y las impares dejan $(0,0)$. Las primeras $v$ posiciones tienen destino $XX$ o $LS$, pues antes del cambio las inactivas hasta $T_C$ usan $LS$, y si se empieza en el máximo están activas hasta $T_C$. El especial cabe por $u\le h-1$ y transforma la ventaja en $(1,1)$ de masa $\beta$. Si $u>v$, las posiciones que reciben las mixtas restantes están después de $T_C$ y son $SL$. El programa comprueba los signos en cada caso con ambas coordenadas de ventaja, el contacto de la única $C$ individual si se pide y los inventarios. Las entradas cortas y la rama de cambio inicial con $k$ par no necesitan el especial.

Para la frontera $k=c-1$ en bajada, $h=0$ se resuelve directamente. Con $h>0$ la excepción de empate de la subida obliga a $a\ge1$. La minimalidad de $k$ da $2\#BBC>(c-2)(2b-c+1)$. El miembro derecho es par, por lo que la diferencia vale al menos dos. Combinando con el presupuesto de pares resulta $\sum s_a\le bc-(c-2)(2b-c+1)-2$. El coeficiente de $b$ es $4-c\le0$ y en $b=c+1$ la cota vale cuatro. Como los máximos se toman en grupos distintos, $2T_C+2T_B\le4$ y $T_B\le T_C$.

El ordinario de índice uno se puede colocar al final físico durante todo el primer grupo. Entonces está activo en el enlace. Las $h-T_C$ posiciones que nunca se activan conservan $LS$ y las otras $T_C$ posiciones del segundo grupo se toman como en el texto. Entre esas últimas se dispone de $a$ posibles activas iniciales, suficientes para $d\le a$. La regla también vale si $T_B=0$. En la entrada alta el terminal $XC$ conserva el contacto y las $h$ copias de $XX$ alcanzan $LS$ o $XX$ sin desfase. La $B$ final llega a $L$ con ventaja final $\beta$. La bajada y el pegado cumplen las hipótesis de las referencias. No encontré objeciones.
