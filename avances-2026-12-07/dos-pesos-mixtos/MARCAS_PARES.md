# Estrellas de ambas marcas cuando los dos tamaños son pares

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Alcance

**Teorema.** En [Dos marcas](DOS_MARCAS.md) se puede quitar la igualdad de los tamaños. Basta que $b,c$ sean pares positivos. Cada componente del grafo de centros es una estrella de marca constante dentro de la componente o un aislado. Se permiten ambas marcas y aislados arbitrarios. Se mantienen las hipótesis sobre pesos y rectas.

Como en esa nota, una comparación con signo $+$ pide que los incrementos de longitud y de número de $B$ en los prefijos estén en $\{0,1\}$. El signo $-$ pide $\{0,-1\}$. Se abren las puras en el origen y se cierran en el destino. El [control de las tablas](control_marcas_pares.py) permite repetir las sumas de prefijos.

La igualdad ya está tratada. Para una sola marca sirve [Aislados y estrellas](AISLADOS_ESTRELLAS.md). Si todas las cantidades $s_a=\#aBC$ son cero, usamos la frontera de [EC, §7](MATCHING_EXTERIORES.md). Los aislados van al principio. En cada estrella, al pasar de la raíz a la primera hoja, se inserta la raíz en el extremo del intervalo que toca el color solicitado. Sigue en ese lugar mientras se insertan sus hojas por fuera, como en Estrellas, §5. En el paso a la estrella siguiente se libera la raíz. Los nuevos cierres solo usan letras inferiores o al centro que entra. Así se usan las dos marcas sin exigir que la ventana cubra el peso de una raíz ya insertada.

Supongamos en adelante que hay alguna mixta superior. Entonces $k<\min(b,c)$ por [EC, §5](MATCHING_EXTERIORES.md). Ponemos $2n=\min(b,c)$, $h=n-1$ y separamos al final de la base todas las parejas fijas del color más numeroso salvo una. Quedan $2n+2,2n$ o $2n,2n+2$ letras. Llamaremos parte activa a estas letras. Usamos los tres grupos de Dos marcas, §2.

Las parejas fijas retiradas se conservan como cola a la derecha de todas las listas de centros anteriores, fuera de la parte activa. En la última fila inferior se copia esa cola. Su ventaja al entrar en la primera fila de centros es $\beta$ y aumenta en cada transición posterior en el peso entrante respecto de la fila anterior. Por tanto, si se tapa un corte interior de pareja, se usa su principio. Los pesos de las letras de la cola no exceden la ventana. Se pueden abrir cualesquiera parejas sobrantes en cada fila. El inventario se conserva pues solo se retiraron pares del color estrictamente mayor y quedaron dos letras de exceso. Las cantidades de mixtas posibles en el centro, descontada su reserva si corresponde, no disminuyen.

## 2. Más letras de $B$

En el grupo 1 y en los aislados del grupo 2 usamos las palabras de Dos marcas con un $L$ adicional justo al final de la parte activa. La entrada desde la base se extiende copiando ese $L$ al final, con ventaja $\beta$. El signo de llegada puede ser cualquiera cuando no cambia esa pareja. La reserva del grupo 1 sigue al principio.

En el grupo 3 el terminal derecho ocupa el último paquete y el $L$ extra. Dejamos $h$ ordinarios antes del terminal. Para $s=\#aBC$ ponemos
$$
 t=\min(h,\lfloor s/2\rfloor),\quad i=s-2t.
$$
El índice 2 solo se usa para $s=2n$, cuando todos los ordinarios están en $XX$. Se admiten las dos listas siguientes, con la reserva $B$ al final.

| Fase del grupo 3 | 0 | 1 | 2 |
|---|---|---|---|
| Antes del máximo | SBLB | CXLB | XXBB |
| Después del máximo | BSLB | XCLB | XXBB |

Usamos la primera lista en todo el grupo si no se alcanza $2n$. Si se alcanza, cambiamos de lista en la fila de máximo seleccionada como en Dos marcas. Las comparaciones entre 0 y 1 admiten ambos signos en ambas listas. El paso de 0 o 1 a 2 admite $+$ en la primera y $-$ en la segunda, con signo inverso para la vuelta. Se mantienen la regla de cambio de los ordinarios y la libertad de numerarlos.

En la entrada al grupo 3 se usan estos hechos de la tabla.

- Si la posición final antigua es $SL$ o $XX$ seguida por $L$, alcanza con ambos signos los dos primeros terminales de la primera lista. Al tercero llega con $+$. Esto basta, pues en ese caso todos los ordinarios de destino son $XX$ y se puede hacer el enlace por aumento.
- Si $n=1$ y se pasa directamente desde el grupo 1, valen las mismas comparaciones desde $CCL$ o $CXB$ seguidos por $L$.
- Si $n=2$ y se pasa directamente desde la sustitución doble $W$ de Dos marcas, $WL=CXLCXL$ llega con $-$ a $ZF_i$ para cada $Z\in\{SL,XX\}$ y cada terminal $F_i$ de la primera lista.

En las demás posiciones se usa el enlace por inclusión de Dos marcas, §5. La posibilidad de aumento hacia un destino completamente activo se mantiene también para el $W$ de esa nota, pues llega a $XXXX$ con $+$.

## 3. Más letras de $C$

En el primer grupo usamos un terminal izquierdo de dos $B$ y cuatro $C$, seguido de $h$ ordinarios. En los grupos 2 y 3 se pone $S$ al comienzo de la parte activa y el resto es exactamente el de Dos marcas. Cada fila del grupo 1 usa $t,i$ como en §2. Los ordinarios siguen la regla de Dos marcas, §3, en particular $SL$ después del último que llega a activarse. Los terminales son

| Fase del grupo 1 | 0 | 1 | 2 |
|---|---|---|---|
| Primera $A_i$ | CCLS | CXBS | CCXX |
| Segunda $D_i$ | CSCL | CSXB | CCXX |

La reserva $C$ va al comienzo. En cada lista el paso entre 0 y 1 admite ambos signos en los dos sentidos. Para llegar a 2 desde los índices anteriores se usa $-$ en la primera lista y $+$ en la segunda, con signo inverso en la vuelta.

Sea $s_*$ el máximo del grupo 1. Hacemos el cambio de familia en la fila de máximo elegida por Estrellas. Si esa fila es la primera usamos directamente la segunda familia, incluidos sus ordinarios. En los demás casos la fila de cambio usa las siguientes palabras.

- Para $s_*=2n$ el terminal común es $CCXX$.
- Para $s_*$ impar usamos el terminal $Y=CXSB$.
- Para $0<s_*<2n$ par usamos $V=CXSLCX$ en lugar del terminal y del primer ordinario. Tiene cuatro $B$, seis $C$, dos $X$ y el máximo de puras tras reservar la primera $C$.
- Para $s_*=0$ se puede usar $D_0$ en todas partes.

Se comprueban con $-$ la llegada y la salida de $Y$ desde $A_i$ y hacia $D_j$ para $i,j\le1$. Para $V$ se comprueban con el mismo signo
$$
 A_i Z\longrightarrow V\longrightarrow D_j Z',\qquad
 Z\in\{LS,XX\},\quad Z'\in\{SL,XX\},\qquad i,j\le1.
$$
Los signos contiguos al máximo son pues los que admite el orden elegido, incluso si el máximo es la primera hoja o la raíz de una estrella.

### Entrada

Para $k=0,1$ se usa la tabla siguiente según el terminal inicial. La fila de cambio si está al principio usa directamente la segunda familia.

| Arriba | $k=0$ | $k=1$ |
|---|---|---|
| CCLS | SBS | SXC |
| CXBS | SBS | XCS |
| CCXX | SSB | SXC |
| CSCL | SSB | SCX |
| CSXB | SSB | SXC |

Tras el terminal hay ventaja $\beta$. En los ordinarios se usan $LS$ debajo de $LS$ o $XX$ y $SL$ debajo de $SL$.

Para $k\ge2$ se eligen $j=2,3$ de igual paridad que $k$ y $u=(k-j)/2\le n-2$. Si la entrada va a la primera familia, debajo del terminal se usa $SXX$ que alcanza los tres $A_i$ con ventaja inicial y final cero. Se completa como en la entrada a $A_i$ de Dos marcas, §3. En los primeros $\min(u,T)$ ordinarios se usa $XX$ abajo. En el siguiente se usa $BS,XC$ para $j=2,3$ si el destino es $LS$ o $XX$, y $SB,CX$ si es $SL$. Queda ventaja $\beta$. Si faltan mixtas se usan $u-\min(u,T)$ ordinarios más con $XX$ debajo de $SL$. Se concluye con $LS$ debajo de $LS$ o $XX$ y $SL$ debajo de $SL$.

Si se usa la segunda familia desde el principio, debajo del terminal y del primer ordinario se toma una palabra de esta tabla.

| Terminal | Ordinario | $j=2$ | $j=3$ |
|---|---|---|---|
| CSCL | XX o SL | SSXXB | SCXXX |
| CSXB o CCXX | XX | SXXSB | SXXXC |
| CSXB o CCXX | SL | SXXSB | SXXCX |

Cada opción deja ventaja $\beta$. En los $u$ ordinarios siguientes se pone $XX$ abajo, hacia $XX$ o $SL$. En los restantes se copia $SL$ debajo de $SL$ o se usa $LS$ debajo de $XX$. Las entradas tienen los inventarios de puras, las $k$ mixtas y el contacto de la eventual suelta de $C$ con una $X$. El descenso de EP se aplica en todos los casos.

### Enlace al salir del grupo 1

El primer paquete de la nueva fila lleva delante el $S$ adicional. Para elegir por inclusión las posiciones $XX$, se asigna a cada terminal viejo el estado auxiliar de esta tabla. La segunda y tercera columnas dan el signo suficiente para llegar a las partes iniciales de la fila de destino.

| Terminal viejo | Hacia $S\,SL$ | Hacia $S\,XX$ | Estado auxiliar |
|---|---|---|---|
| CSCL | ambos | $+$ | SL |
| CSXB | ambos | ambos | SL |
| CCXX | $-$ | ambos | XX |
| CXSB | $-$ | ambos | XX |

Si la fila de salida usa $V$, se le asignan los estados $SL,XX$. Se llega con $-$ a $SZZ'$ para $Z,Z'\in\{SL,XX\}$ y con $+$ a $SXXXX$. Al pasar a un superconjunto estricto de posiciones activas elegimos primero la posición 1, de modo que entonces las dos primeras quedan activas. Para igual cantidad se elige $-$.

Si se entra directamente al grupo 3 con $n=1$, los cuatro terminales de la tabla llegan con $-$ a $SF_j$, donde $F_0=SBB,F_1=CXB$. Con $n=2$, la palabra $V$ también llega con $-$ a $SZF_j$ para los dos $Z$ posibles. Las demás posiciones se enlazan por la regla de Dos marcas.

En cada caso los grupos reciben las ventanas requeridas. Las cuentas y la pureza son las de la referencia. Esto concluye la prueba. $\square$
