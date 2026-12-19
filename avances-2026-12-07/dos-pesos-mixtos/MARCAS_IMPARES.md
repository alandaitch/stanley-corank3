# Dos marcas con ambos tamaños impares

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En el marco de [Dos marcas](DOS_MARCAS.md) con $b,c$ impares positivos de cualquier tamaño, si cada componente del grafo de centros es una estrella de aristas de una misma marca o un punto aislado, el vector $h$ del dual de la expansión es una O-sucesión pura. La marca puede variar entre estrellas.

Se usan los tres grupos de Dos marcas, §2. El grupo 1 reserva una $C$ inicial y el grupo 3 una $B$ final. El grupo 2 consta de los aislados sin letras libres. Usaremos $L=[BB]$, $S=[CC]$, $X=[BC]$. El índice de una fila de centro $a$ es $s=s_a=\#aBC$. En los grupos con reserva se admitirán ambos signos entre **cualesquiera** índices. Así basta colocar la raíz de cada estrella seguida de todas sus hojas, en cualquier orden dentro de su grupo. Para el paso a la primera hoja se usa el signo $-$ en el grupo 1 y $+$ en el 3. Se conserva la raíz junto a la reserva mientras se recorren las demás hojas, como en [Estrellas, §2](ESTRELLAS.md). En el grupo 2 los índices son impares, pues las letras de $B$ están todas emparejadas. Los ordenamos por índice no decreciente.

Para una sola marca disponible vale [Aislados y estrellas](AISLADOS_ESTRELLAS.md). Si no hay mixtas superiores usamos la frontera de [Marcas pares, §1](MARCAS_PARES.md). Supondremos que hay estrellas de ambas marcas y alguna mixta superior.

Sea $2n+1=\min(b,c)$, con $n\ge0$. Según Marcas pares, §1, retiramos a una cola fija parejas de la clase mayor hasta que queden dos letras de exceso si los tamaños eran distintos. En caso de igualdad no se retira nada. Escribimos $k$ para el parámetro de la última fila inferior dado por [EC, §5](MATCHING_EXTERIORES.md) antes de retirar la cola. Se tiene $0\le k\le 2n$, salvo que si $c=1<b$ admitimos también $k=1$.

## 2. Las palabras

Definimos para $0\le j\le2n$ las palabras
$$
 P_j=X^j\begin{cases} C&j\text{ par},\\ BS&j\text{ impar}\end{cases}
 (LS)^{n-\lceil j/2\rceil},
\qquad
 Q_j=(LS)^{n-\lceil j/2\rceil}
 \begin{cases} B&j\text{ par},\\ LC&j\text{ impar}\end{cases}X^j.
$$
Para $0\le j\le 2n+1$ usamos
$$
 U_j=X^j\begin{cases} BS&j\text{ par},\\ C&j\text{ impar}\end{cases}
 (LS)^{n-\lfloor j/2\rfloor},
\qquad
 V_j=X^j\begin{cases} CL&j\text{ par},\\ B&j\text{ impar}\end{cases}
 (SL)^{n-\lfloor j/2\rfloor}.
$$
Finalmente para $j$ impar entre 1 y $2n+1$ usamos
$$N_j=X^j(LS)^{n-(j-1)/2}.$$

La tabla da la parte activa de la última fila inferior y de las filas de cada grupo.

| Tamaños | Inferior | Grupo 1 | Grupo 2 | Grupo 3 |
|---|---|---|---|---|
| $b=c$ | $P_k$ | $CQ_s$ | $N_s$ | $P_s B$ |
| $b>c$ | $P_k L$ | $CQ_s L$ | $N_s L$ | $V_s B$ |
| $b<c$ | $S P_k$ | $C U_s$ | $S N_s$ | $S P_s B$ |

La única excepción es $c=1<b$, $k=1$, donde la entrada inferior es $XB$.

Se comprueba por suma que $P,Q,U,V$ tienen respectivamente inventarios $(2n,2n+1),(2n+1,2n),(2n+1,2n+2),(2n+2,2n+1)$ en el orden $B,C$. En $N$ hay $2n+1$ letras de cada color. Los límites de índice son exactamente los permitidos por las letras disponibles una vez hecha la reserva. En todos los casos se usan tantas mixtas como indica el subíndice y quedan a lo sumo una suelta de cada clase fuera de la reserva. Por tanto las puras alcanzan el máximo permitido y se pueden abrir las que sobren. La entrada inferior tiene una $B$ menos y, para $k>0$, si hay una $C$ suelta queda junto a una $X$.

## 3. Comparación por residuos

Para un corte de longitud $m$ con $d$ letras de $B$ ponemos $z=2d-m$. Para el signo $+$ se puede usar un corte nuevo de la misma longitud con cambio de $z$ igual a 0 o 2, o de longitud $m+1$ con cambio de $z$ igual a $\pm1$. Para $-$ se cambian 2 por $-2$ y $m+1$ por $m-1$. Es el criterio de Dos marcas. Se abren las puras en el origen y se cierran en el destino. Si en el destino falta la longitud $m$, están $m-1,m+1$ pues ningún bloque supera dos letras. En las entradas inferiores el destino tiene una letra adicional.

Usaremos una observación. Si los valores $z$ en los cortes de varias palabras vienen dados por una función común $f(m)$ con pasos de tamaño uno, se admiten ambos signos entre palabras de la misma longitud. Basta tomar la misma longitud cuando esté disponible y, si falta, la longitud vecina en la dirección del signo. Para una palabra de origen más corta sigue valiendo $+$. Basta comprobar el patrón con las puras abiertas en todas las palabras, pues cerrarlas solo quita cortes.

### Igualdad o exceso de $B$

El patrón común para la entrada inferior y los grupos 1 y 3 es
$$
\begin{array}{c|rrrr}
m\bmod 4&0&1&2&3\\\hline
f(m)&0&-1&0&1 .
\end{array}
$$
Si $b>c$ se reemplaza el último valor $f(4n+4)$ por 2. En efecto las rachas de $X$ de estas palabras tienen cortes de longitud par y valor cero. Una copia de $LS$ desde longitud $1\bmod4$ parte de $-1$ y recorre $0,1,0,-1$. Las copias de $SL$ en $V$ empiezan en $3\bmod4$ con valor 1 y recorren $0,-1,0,1$. Las letras restantes de las fórmulas dan los valores intermedios indicados. El último $L$ adicional de la fila inferior acaba en $4n+3$ con valor 1. La entrada $XB$ de la excepción da los valores 0 y 1 tras sus dos bloques. Esto verifica la observación, incluida la transición directa del grupo 1 al 3 si el grupo 2 es vacío.

En el grupo 2 cerrado hay cortes en todas las longitudes pares. En las congruentes con 2 el valor es cero. En las divisibles por 4 es cero o 2. Con las puras abiertas solo se agregan cortes impares de valor 1. De aquí se obtiene la entrada al grupo 2 con signo $+$. Se conservan las longitudes pares y se aumentan las impares en uno. Para la salida al grupo 3 se usa $-$. En efecto $f(m)$ coincide con el valor antiguo o lo reduce en 2. Si falta la longitud $m$, el valor $f(m-1)$ difiere en uno del antiguo. Para verlo en los cortes divisibles por 4 positivos se tiene $f(m-1)=1$ y en los de residuo 2 se tiene $f(m-1)=-1$. En los impares se tiene $f(m-1)=0$.

Dentro del grupo 2 usamos $-$ cuando aumenta el índice. Se sustituye una o más copias de $LS$ por $XX$, con signo $-$ en cada una, manteniendo idéntico el resto. Las copias iguales admiten ambos signos.

### Exceso de $C$

Los cortes de las palabras $CU_s$ del grupo 1 siguen el patrón $F$ y los de $SP_k,SP_s B$ siguen $G$ de la tabla para $m>0$. En longitud cero se toma valor cero en ambas filas.
$$
\begin{array}{c|rrrr}
m\bmod4&0&1&2&3\\\hline
F(m)&-2&-1&0&-1\\
G(m)&-2&-1&-2&-3 .
\end{array}
$$
En $CU_s$ la $C$ inicial y cada $X$ dejan valor $-1$ en longitud impar. Para $s$ par, $BS$ lleva a $-2$ en un múltiplo de cuatro. Para $s$ impar ocurre lo mismo con $C$. Desde allí se repite $LS$. El patrón $G$ se obtiene del de igualdad anteponiendo $S$.

Cada grupo con reserva admite ambos signos por la observación. Se tiene $F(m)-G(m)\in\{0,2\}$ y $|F(m+1)-G(m)|=1$ para todas las longitudes relevantes. Esto da la entrada inferior con $+$ y el paso directo del grupo 1 al 3 con $-$.

Si hay grupo 2 se llega a él con $-$. En $SN_s$ cerrado hay cortes en todas las longitudes pares. En los múltiplos positivos de 4 tienen valor $-2$ y en las congruentes con 2, valor 0 o $-2$. Conservamos longitud en los cortes pares de origen y la reducimos en uno en los impares de valor $-1$. Los pasos dentro del grupo 2 y de este al 3 son los del caso de igualdad, anteponiendo la misma pareja $S$.

Quedan comprobadas todas las ventanas. Aplicamos la bajada y la proyección de la base, el pago de las aristas con las reservas y la cuenta de serie y pureza de las referencias. $\square$

El [control de las palabras](control_marcas_impares.py) verifica los inventarios y todos los pares de índices para varios tamaños iniciales. La prueba por residuos no depende del control.

[Registro del control](control_marcas_impares.log) y [revisión independiente](REVISION_MARCAS_IMPARES.md). Véase también la [extensión a orugas](ORUGAS_IMPARES.md).
