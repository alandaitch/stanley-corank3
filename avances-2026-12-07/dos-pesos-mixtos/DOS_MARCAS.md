# Estrellas de ambas marcas sobre dos clases del mismo tamaño par

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En el marco de [Estrellas](ESTRELLAS.md) tomamos $b=c=2n>0$. Admitimos pesos propios de los centros, todos al menos $\beta\ge\gamma$. Las rectas de cuatro puntos o más están contenidas en $C$ y no hay ternas de tres centros.

**Teorema.** Si cada componente del grafo de centros es una estrella de aristas de una sola marca o un punto aislado, el vector $h$ del dual de la expansión es una O-sucesión pura. La marca puede variar de una estrella a otra. Los aislados no tienen restricciones adicionales.

Con una sola marca disponible basta [Aislados y estrellas](AISLADOS_ESTRELLAS.md). Aquí se dan todos los pasos para usar ambas marcas. Las comparaciones son las de [EC, §2](MATCHING_EXTERIORES.md). Se usan las puras viejas abiertas y las nuevas cerradas. Las parejas se escriben $L=[BB],S=[CC],X=[BC]$. Para comprobar un signo $+$ o $-$ basta que para cada corte viejo exista un corte nuevo con incrementos de longitud y de número de $B$ ambos en $\{0,1\}$ o ambos en $\{0,-1\}$, respectivamente.

## 2. Tres grupos de filas

Suponemos que hay estrellas de ambas marcas. Repartimos los centros en tres grupos, en este orden.

1. Las estrellas de marca $C$ y los aislados que dejan alguna $C$ libre.
2. Los aislados que no dejan ninguna letra libre.
3. Las estrellas de marca $B$ y los demás aislados, que dejan alguna $B$ libre.

En los grupos 1 y 3 tomamos el orden y la fila de cambio de [Estrellas, §3](ESTRELLAS.md), por separado. En el primero se usa la reserva inicial I. Las estrellas ascendentes van antes del máximo y las descendentes después, entendiendo el reparto preciso de la referencia. En el tercero se usa la reserva final D con **todos los signos invertidos**, manteniendo el mismo criterio de orden de centros. En la transición de raíz a primera hoja se utiliza por tanto siempre $-$ en el grupo 1 y $+$ en el 3. Entre hojas la raíz sigue tocando la reserva por la regla de Estrellas, §2. Entre grupos se libera cualquier raíz y no hay signo obligado.

Usamos $n$ paquetes consecutivos de dos letras de cada color. Cada fila de parámetro $s=\#aBC$ de un grupo con reserva tiene $s\le2n-1$. Usamos $t=\lfloor s/2\rfloor\le n-1$ paquetes $XX$ entre los ordinarios y $i=s-2t$ parejas $X$ en el terminal, salvo la sustitución explícita de la fila máxima del primer grupo. Las parejas puras sobrantes se abren. En cada grupo con reserva escribimos $T=\max t$, referido a ese grupo.

## 3. Primer grupo

El terminal va en la posición 1. Numeramos los $n-1$ ordinarios restantes en su orden físico. Los primeros $t$ son $XX$. Los que siguen hasta $T$ inclusive son $LS$ antes de la fila de cambio y $SL$ después. Todos los posteriores a $T$ son $SL$ en todo el grupo. En particular la última fila solo usa $XX,SL$ fuera de su terminal, salvo la posible sustitución siguiente.

El terminal habitual después del cambio es $D_0=CCL,D_1=CXB$. Antes usamos $A_0=CLC,A_1=CBX$. El cambio se hace en una fila de máximo $s_*$.

- Si $s_*$ es impar, usamos $D_1$ en esa fila.
- Si $s_*>0$ es par, sustituimos el terminal y el primer ordinario juntos por $W=CXLCX$. Ocupa cuatro letras de cada color con dos $X$ y la reserva inicial. Los otros ordinarios siguen la regla dada.
- Si $s_*=0$, usamos simplemente $D_0$ en todas las filas.

Las comparaciones de terminales son las del caso $p=2$ de [Aislados y estrellas, §5](AISLADOS_ESTRELLAS.md). En ambas listas se admiten ambos signos entre los índices 0 y 1 en cada sentido. La fila de cambio acepta el signo $-$ al entrar y al salir. Para $W$ se comparan juntos los dos primeros paquetes. Los ordinarios después de $T$ se mantienen en $SL$ y admiten ambos signos. Si la fila de cambio es la primera, se puede usar directamente la familia posterior en todas las filas, incluido el terminal $D_i$ de la primera, porque ya no se requiere transición de entrada desde la familia anterior.

### Entrada de las filas de base

Sea $k$ el mínimo entero de [EP, §5](EXTERIORES_PESOS.md) para el número de ternas $BBC$. Vale $0\le k\le2n-1$. Construimos la palabra inferior con $2n-1,2n$ letras, $k$ parejas $X$, máximas puras y contacto entre la eventual $C$ suelta y una $X$ cuando $k>0$.

Para $k=0,1$ se puede usar el terminal $D_i$ en **todo** el grupo, manteniendo la regla de los ordinarios sin sustitución por $W$. En efecto $D_0,D_1$ sirven en ambas direcciones con ambos signos. Debajo de $D_0$ usamos $SB,CX$ para $k=0,1$ respectivamente. Debajo de $D_1$ usamos $SB,XC$. En los ordinarios posteriores se pone $LS$ debajo de $LS$ o $XX$, y $SL$ debajo de $SL$. Ya se lleva ventaja $\beta$.

Supongamos $k\ge2$. Se tiene $n\ge2$. Ponemos $j=2$ o 3 de la misma paridad que $k$, y $u=(k-j)/2\le n-2$.

Si se empieza con la familia posterior porque el cambio es inicial o $s_*=0$, se aplica la tabla siguiente a los dos primeros paquetes. Las palabras inferiores se indican para $j=2,3$ en ese orden.

| Arriba | Abajo |
|---|---|
| $CCL\,XX$ | SXXB, CXXX |
| $CCL\,SL$ | SXXB, CXXX |
| $CXB\,XX$ | XXSB, XXXC |
| $CXB\,SL$ | XXSB, XXCX |

Todas las entradas tienen signo $+$. Siguen $u$ ordinarios con $XX$ abajo, que llegan tanto a $XX$ como a $SL$ arriba por la ventaja $\beta$. En los restantes se pone $LS$ debajo de $XX$ y $SL$ debajo de $SL$.

Si se empieza con $A_i$, se pone $XX$ debajo del terminal. Debajo de los primeros $v=\min(u,T)$ ordinarios se pone también $XX$. La ventaja inicial es cero y cada uno llega a $XX$ o a $LS$. En el siguiente ordinario se pone una palabra inferior con $j-2$ mixtas. Si el destino es $LS$ o $XX$ se usa $BS,XC$ según $j=2,3$. Si es $SL$ se usa $SB,CX$. Con esto se alcanza la ventaja $\beta$. Si $u>v$, ya se pasó el ordinario $T$ y se pueden usar $u-v$ ordinarios más con $XX$ debajo de $SL$. Por último se pone $LS$ debajo de $LS$ o $XX$, y $SL$ debajo de $SL$.

En todos los casos el inventario es el solicitado. La rama que usa $A_i$ consume $2+2v+(j-2)+2(u-v)=k$ mixtas y únicamente el ordinario de índice $v+1$ pierde una letra $B$. Las sueltas y el contacto se leen en las palabras indicadas. Por tanto se recibe la base por la bajada y la proyección de EP.

## 4. Segundo y tercer grupos

Cada aislado del grupo 2 tiene $s$ par, pues todas las letras de $B$ están en parejas. Usamos $s/2$ paquetes $XX$ y los demás $SL$. Se ordenan los aislados por $s$ no decreciente y se eligen conjuntos crecientes de posiciones para los $XX$. El paso $SL\to XX$ admite $+$.

El grupo 3 tiene el terminal derecho $F_0=SBB,F_1=CXB$, con la reserva $B$ al final. Los dos terminales se comparan en ambos sentidos con ambos signos. Se elige una numeración de los otros $n-1$ paquetes, independiente de su orden físico. Los primeros $t$ son $XX$, los siguientes hasta $T$ son $SL$ antes del cambio y $LS$ después. Los posteriores a $T$ quedan siempre $SL$. Así la entrada al grupo 3 usa solo $SL$ y $XX$ a la izquierda del terminal. El paso con parámetro creciente antes del cambio tiene signo $+$, y el descendente después también. Son exactamente los signos de §2.

## 5. Enlaces

Cada uno de $SL,XX$ llega a cada $F_i$ con ambos signos, e igualmente cada $D_i$ llega a cada $F_j$ con ambos. Para los demás enlaces se usan las siguientes comparaciones.
$$
 D_i\xrightarrow{\pm}SL,\qquad D_i\xrightarrow{+}XX,\qquad
 XX\xrightarrow{-}SL,\quad SL\xrightarrow{+}XX .
$$
Si el último centro del grupo 1 es el del cambio con sustitución $W$, se usan además
$$
 W\xrightarrow{-} ZZ',\qquad W\xrightarrow{+} Z\,XX,\qquad
 W\xrightarrow{-} Z F_i,\qquad Z,Z'\in\{SL,XX\}.
$$

Para la entrada al grupo 2 asignamos al primer terminal de la fila de partida el estado auxiliar $SL$. En el caso $W$ asignamos $SL,XX$ a sus dos posiciones. El resto conserva sus estados. El número deseado de posiciones $XX$ en la primera fila nueva se obtiene tomando un subconjunto de las activas y usando $-$, o un superconjunto y usando $+$. La lista de comparaciones da siempre los testigos. Para la salida al grupo 3 se ignora la última posición, que llega a $F_i$ con ambos signos. En las otras posiciones se hace la misma elección por inclusión, usando la libertad de numerar sus ordinarios.

Si el grupo 2 es vacío, se combinan ambas operaciones en el mismo paso. Se ignora la última posición y se usan los estados auxiliares al comienzo. Si $n=1$, se compara directamente $D_i$ con $F_j$. Si $n=2$ y se usa $W$, la comparación $W\to Z F_i$ resuelve todo con $-$. Para $n\ge3$ las dos posiciones de $W$ están enteras entre las que se comparan por inclusión.

Con esto cada arista se ha realizado una vez y los otros pagos son los de Estrellas. Los enlaces usan paquetes de igual masa a ambos lados de cada comparación. La cuenta por último punto exterior y la pureza concluyen. $\square$
