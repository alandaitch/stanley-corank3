# Dos marcas cuando la clase pesada tiene tamaño impar y menor

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En [Dos marcas](DOS_MARCAS.md) se admite también $b<c$ con $b$ impar y $c$ par. Junto con [Marcas pares](MARCAS_PARES.md) y [Desfase de una letra pesada](DESFASE_B.md) queda cubierto todo tamaño de $B$ si $c$ es par.

Usamos los grupos y signos de Desfase de una letra pesada. En particular, como $b+c$ es impar, cada aislado permite reserva en uno de los dos colores. No queda ningún aislado intermedio. Podemos suponer que existen estrellas de ambas marcas.

Escribimos $b=2n+1$. Separamos como cola fija las $(c-b-1)/2$ parejas $S$ sobrantes, como en Marcas pares. Quedan $2n+1,2n+2$ letras activas de $B,C$. Vale $0\le k\le b-1=2n$ incluso cuando no hay mixtas superiores.

## 2. Primer grupo y entrada

El primer grupo reserva la $C$ de la izquierda. Tiene el terminal $(CCB,CX)$ según la paridad de $s=\#aBC$ y después $n$ ordinarios. Los primeros $t=\lfloor s/2\rfloor$ son $XX$. Entre los siguientes, hasta $T_C=\max t$, se usa $LS$ antes del máximo elegido y $SL$ después. Los posteriores a $T_C$ son siempre $SL$. Los dos términos del terminal admiten los dos signos en ambos sentidos. Usamos el orden del primer grupo de Dos marcas. La última fila tiene sus primeros $a$ ordinarios en $XX$ y los demás en $SL$.

La entrada es la de bajada de [Desfase de una letra pesada, §4](DESFASE_B.md), ahora sin $L$ final ni excepción de frontera. La fila inferior de la parte activa tiene $2n,2n+2$ letras. Para $k=0$ se usa $S$ debajo del terminal con ventaja final $\beta$. Para $k>0$ se usan las dos filas siguientes.

| $k$ | Terminal inferior | Ventaja | $u$ | Especial debajo de $LS$ o $XX$ | Debajo de $SL$ |
|---|---|---|---|---|---|
| par | X | $\gamma$ | $(k-2)/2$ | XS | SX |
| impar | XC | 0 | $(k-1)/2$ | BS | SB |

Siempre $0\le u\le n-1$. Antes del especial se toman $v=\min(u,T_C)$ ordinarios con $XX$ abajo. En el especial se obtiene ventaja $\beta$. Si $u>v$ se añaden $u-v$ ordinarios con $XX$ debajo de $SL$. Se completa, también en el caso $k=0$, con $LS$ debajo de $LS$ o $XX$, y $SL$ debajo de $SL$. La tabla tiene el mismo contacto y las mismas comparaciones que la referencia. La cuenta da las $k$ mixtas exactas.

## 3. Segundo grupo

Si $n=0$, se usa únicamente $SB$ en el segundo grupo. Hay una sola $B$, reservada, por lo que $s=0$. Se llega con ambos signos desde $CCB$ y $CX$. En adelante $n\ge1$.

En este grupo hay $n-1$ ordinarios y la reserva $B$ va al extremo derecho. Los parámetros son $t=\min(n-1,\lfloor s/2\rfloor)$ e $i=s-2t\le2$, con índice 2 solo para $s=2n$. Los $t$ activos se numeran como en Dos marcas. Hasta el máximo de $t$, los inactivos usan $SL$ antes de la fila de cambio y $LS$ después. Los que nunca se activan usan $SL$.

Sea $d$ el número de activos de la primera fila del grupo. Elegimos la disposición de acuerdo con la tabla. Las columnas dan los terminales en orden de $i=0,1,2$.

| Caso | Parte anterior a los ordinarios | Primera familia | Segunda familia |
|---|---|---|---|
| $n\ge2$ y $d\ge a$ | S | SLB,CXBB,XXB | LSB,BXCB,XXB |
| $n=1$ o $d<a$ | vacía | SLSB,CXBSB,XXSB | LSSB,BXCSB,XXSB |

Los terminales usan tres $B$ y respectivamente dos o cuatro $C$. Los pasos entre 0 y 1 tienen ambos signos en ambos sentidos. Para subir al índice 2 se tiene $+$ en la primera familia y $-$ en la segunda, con signos inversos para el regreso. Si no se llega a 2 se mantiene la primera familia. En caso contrario ambas listas coinciden en el máximo. Se aplica el orden del grupo de reserva derecha.

## 4. Enlace

Sea $P=CCB$ o $CX$ el terminal de salida del primer grupo. Usamos $F_i$ para los terminales de la primera familia de la rama correspondiente. En la posición inicial del segundo grupo los ordinarios libres son $SL$ o $XX$ y podemos elegir su numeración. Los pasos de un paquete $SL$ a uno $XX$ tienen signo $+$ y las vueltas tienen signo $-$.

**Si $n\ge2$ y $d\ge a$** usamos el signo global $-$. El primer ordinario de destino se activa precisamente cuando $d>0$. Las comparaciones iniciales con signo $-$ son
$$
 P\,SL\to S\,SL\text{ o }S\,XX,\qquad P\,XX\to S\,XX.
$$
Al pasar a la nueva palabra se ha perdido una $B$, de modo que en adelante basta el signo local $+$. Las $n-2$ posiciones del medio pueden pasar a un superconjunto de las activas. En efecto antes contienen $\max(a-1,0)$ de ellas y después se piden $\max(d-1,0)$. El último ordinario viejo es $SL$ porque $a\le d\le n-1$. Alcanza cualquiera de los $F_i$ con $+$ local.

**Si $n\ge2$ y $d<a$** usamos el signo global $+$. El terminal $P$ llega al primer ordinario nuevo $SL$ o $XX$ con $+$. Se ganó una $B$ y en adelante basta el signo local $-$. En las $n-2$ posiciones del medio el origen tiene $\min(a,n-2)$ activas. Para las $d$ activas de destino se pueden tomar un subconjunto de ellas y, si hace falta, el primer ordinario nuevo. Solo hay pérdidas de actividad en el medio. Las dos últimas posiciones antiguas son $ZZ'$ con $Z,Z'\in\{SL,XX\}$. Toda combinación alcanza a $F_0,F_1$ con signo $-$ local. Si $i=2$ se tiene $d=n-1$, luego $a=n$. Basta el paso $XXXX\to XXSB$ que también tiene $-$.

**Si $n=1$**, el paso $PZ\to F_i$ tiene signo $+$ para ambos $P$, ambos $Z$ y los tres $i$. Así quedan cubiertos todos los tamaños.

Se añade la cola fija, se abren las puras sobrantes y se usa el descenso y la cuenta de serie de las referencias. Esto prueba el teorema. $\square$

El [control de prefijos](control_desfase_b_menor.py) comprueba los dos terminales, los inventarios y las comparaciones del enlace. La entrada se comprueba en el [control de Desfase](control_desfase_b.py).
