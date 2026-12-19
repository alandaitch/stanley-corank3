# Revisión de Ajuste del umbral para dos franjas

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

## Ronda 1. Comparaciones, grupos y primeras filas

Revisé [Franjas tres](FRANJAS_TRES.md) en papel sin consultar códigos ni registros del autor. Usé [Franjas de centros](FRANJAS_CENTROS.md) para las notaciones y los casos de inserción conservados. La reducción a $B\ge3a+E$ se comprueba con los márgenes nuevos. En I la pérdida de un centro compensa tres ordinarios y el error de pesos. En II la ganancia de un centro compensa dos ordinarios, el error y la longitud máxima $a$ de la zona abierta. Las comparaciones de igual recuento usan las hipótesis anteriores. Para $n=1$ basta la cota de Dos órdenes.

Dentro de $YUU,qU$ las variaciones de $c-k$ quedan entre cero y dos, incluido el final $YU$. Dentro de $UYU,Uq$ van de menos uno a uno, incluido el final $U$. Un ordinario por centro individual pendiente basta en ambos casos. Si falta una suelta para el último individual y solo hay parejas, en la primera regla la pareja entera existe y se gasta una unidad más. En la segunda regla la pareja queda fuera. En los dos sectores el eventual gasto adicional del alto se cubre al separar la primera $U$ del bajo si tiene individuales. Si también el bajo necesita una unidad adicional, una última pareja sigue disponible porque esa necesidad solo se da cuando queda un único individual y no hay sueltas.

El parámetro $\epsilon$ se conoce por los inventarios siguientes. Si vale uno la primera $U$ del siguiente bajo asegura comienzos de mixtas en $(k,k-1)$. Si vale cero se tiene $(k,k)$ y se conserva la preparación especial de $g$ para la mixta inicial. La elección de relleno no modifica esta preparación ni exige una segunda reserva. El intervalo alto es $[2-\epsilon,4-\epsilon]$ tras las dos unidades iniciales. El intervalo bajo ordinario es $[-1,1]$ y el excepcional $[-2,0]$ solo se usa en $m=n-2$ con $\epsilon=0$.

Al llegar al alto se compara con el bajo anterior ordinario y se dispone de los recuentos $k,k+1$. La cota inferior para $k+1$ es $k$, justo $c-2$. Al llegar al bajo se compara con el alto anterior usando los recuentos $k,k-1$ con $k\ge1$. El superior para $k-1$ es $k+3-\epsilon=c+3$. En la fila $m=n-2$ invertir el lado bajo da $[1,3]$ o $[2,4]$ según $\epsilon$, como el alto. Esto incluye el borde $n=2$, donde no se requieren recuentos positivos de centros en esa fila.

## Ronda 2. Enlaces centrales y salida

En $m=n-1$ quedan $j+2$ ordinarios para $j$ centros individuales después del inicio. Ante un paso no saturado, $t=1$ elige B y $t=2$ elige A. Desde $c-k=-1$ se consiguen $[-2,0]$ y $[-1,1]$ respectivamente, antes de la cola con todos los centros ya contados. Sin $U$ la diferencia cero antes de la última suelta sirve en ambos casos. Se obtienen las comparaciones con $k+t-1$ y $k+t-2$ requeridas en el comienzo de cada mixta.

En $m=n$ sin saturación, el relleno $UYU$ solo aparece si $t=2$. La diferencia entonces va de uno a tres. Con $qU$ se eleva una unidad y luego se conserva. Las últimas $t$ individuales la llevan a cero. Para $1\le k<n$ la cota inferior uno sirve y para $0\le k\le n$ la superior tres sirve. En la redacción inicial de §4 señalé que «$c-k\ge1$ para $k<n$» debe excluir el corte inicial $(0,0)$, también en (5) de la referencia. Los comienzos $(k,k-1)$ a los que se aplica la cota vienen después de una $U$, de modo que siempre $k\ge1$. No afecta ninguna de las comparaciones.

En saturación se mantiene la reserva $q_*$ y los argumentos de promedios en ambos pasos. En la primera llegada el margen para $k+1$ centros es $B-2a-E\ge a$ y en la siguiente el de $k-1$ solo requiere $B\ge E$. Después, para $(k,k)$ se necesitan los $k-2$ ordinarios que garantiza la fila L con $k+1$ centros. Para $(k,k-2)$ se permiten $k+1$ en la antigua H con $k-1$ centros. Las mixtas extremas conservan las letras protectoras de masa al menos $a$. La nueva franja de ejemplo usa $a\le w+w/(3n)$ y $E\le2w/3$, así que $3a+E\le5w$.

La única observación fue la exclusión explícita del origen, sin efecto sobre el teorema.

## Ronda 3. Comprobación del ajuste

La versión corregida de §4 y la de §6 de la referencia dicen $1\le k<n$. Corresponde al rango exacto usado para la comparación siguiente. Dictamen favorable sin objeciones pendientes.
