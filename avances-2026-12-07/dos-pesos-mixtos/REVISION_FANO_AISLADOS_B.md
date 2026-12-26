# Segunda lectura independiente de FANO_AISLADOS

19 de diciembre de 2026. Codex, instancia distinta de la autora. Ningún humano revisó el texto. No leí el código del autor ni otras revisiones de la nota.

## Dictamen

Favorable. La caracterización y la reducción son válidas. El resultado de complejidad corresponde a entradas con pesos binarios y a un orden prescrito. No es la decisión con orden libre ni la conjetura de Stanley. No hay prueba general.

## §4. Reducción

- El certificado enumera a lo sumo un número cuadrático de letras con sus fronteras. Reconstruir las palabras, comparar los bloques y probar las ventanas es polinómico. Sumar $n$ enteros de a lo sumo $b$ bits usa a lo sumo $b+\lceil\log_2 n\rceil$ bits para la masa total. El orden se puede fijar en los empates y la reducción ni siquiera tiene empates.
- La reducción usa una instancia con números y objetivo positivos. Para los signos $\beta_i$, $|\sum\beta_i b_i-t|\le\sum b_i+t=K-1$. La reducción módulo $K$ entrega igualdad exacta incluso con signos negativos. Con las partes bajas anuladas, en el menor índice con coeficiente no nulo la divisibilidad por cinco contradice que el coeficiente esté entre $-3$ y $1$. Así $\alpha_i+\beta_i=1$ obliga a $(1,0)$ o $(0,1)$. Esto prueba ambas direcciones y evita acarreos. No hacen falta cotas sobre $t$ con respecto a $\sum b_i$.
- Los pesos en un par están en $[4K5^i,4K(5^i+1))$, intervalos disjuntos. Incluso si se repiten $b_i$, siguen siendo distintos. Cada aislado pesa a lo sumo $U<l$. Luego $d=l+1<x=l+J$ porque $J\ge4$. Se cumple $r-x=U+8>0$, y $s,g,g+1$ completan el orden estricto. Las potencias de cinco y sus sumas usan $O(m)$ bits, y tras multiplicar se necesitan $O(m+\log K)$ bits por peso. El tamaño total y el tiempo para escribirlo son polinómicos.
- En la segunda fila, $x+s$ supera a $d+r$ y a $l+g$ en $J$ y $J-1$, respectivamente. Así $q=x+s$. Se obtiene $H-q=U+8$, $S-q=2$, $r-d=U+J+7$. Se anulan las primeras cuatro opciones. La quinta exige $J\le\delta\le J+3$, y $4\mid\delta,J$. La equivalencia con Subset Sum es exacta.
- Con orden libre, poner los aislados primero preserva la pila del plano. El resultado no da NP-completitud fuerte. En la familia de la nota se puede calcular el conjunto de sumas con signo por programación dinámica en el intervalo entero $[-U,U]$ en tiempo seudopolinómico. Esto explica por qué importa la representación.

## §§1 a 3. Caracterización

- Bajo las fallas de 1 y 2 se tiene $C>g$, $P,R>C+U$, $l>U$, $l+U<r<l+d$ y por tanto $d>U$. Para descartar $H$ primero, el servidor del corte $w$ es anterior a toda pareja y tiene masa al menos $w$. Por ello cualquier corte con dos parejas suma también esos aislados. La cota de imposibilidad sigue siendo estricta para $w=0$.
- El intervalo prohibido es abierto. Con $x=r$ se pueden renombrar las dos sueltas solo en la primera palabra. Si salta $r$ el arranque es exactamente $G$. Si salta $B$, $B+x+U=C+l+U<C+r$, mientras $r+x>C+U$. Esto obliga a $r$ antes y $x$ después. Los empates en los bordes se incluyen en $[x-l,C-r]$. Las dos sumas de masas aisladas pueden compartir términos, que se cancelan.
- En 1, la suma parcial minimal en el orden elegido sobrepasa el objetivo en menos que el último sumando añadido. Como $q\ge s+\min(l,d)$, se tiene $v\le r$. Si $M=T$, el bloque con $x$ pesa al menos $x+r\ge l+v$ y a lo sumo $T$. El servicio de $H+C+p$ deja diferencia entre $0$ y $v+T-F\le g$. Usar bloques distintos con igual masa no cambia esto.
- En 4, la cota $P\le C+g-U$ se deduce porque la letra de $\{x,d\}$ ausente de $P$ pesa más que $U$. En 5 los intervalos valen para todo prefijo de las listas. En particular $s-l-v+w-p\ge s-l-v>0$ y $s-l-v+w-p\le s$ pues $w<l$. La construcción inicial puede borrar una letra de peso máximo específica en un empate, sin afectar las desigualdades.
- Al apartar términos de signo cero se antepone la misma lista en todas las palabras a partir del núcleo. Antes de llegar a él basta restringir la lista final de aislados a las letras ya presentes, insertando una nueva letra en su posición. Esto funciona aun si el subconjunto apartado se intercala con los demás en el orden de peso.

## Dos pesos con la misma suma y controles privados

En la segunda fila, pesos $(l,d,x,r,s,g)=(20,21,24,39,40,41)$ y último peso 42. Con $U=9$, $q=64$, $H=79$, $S=65$, $d+U=30$. Las primeras cuatro condiciones fallan y el intervalo es $[4,6]$. Con aislados de pesos 1 y 8, las sumas con signo no negativas son $0,1,7,8,9$. No hay pila. Con 2 y 7 sirve únicamente $7-2=5$. Así importan tanto la distribución como los signos.

En un programa propio probé 130 vectores de pesos con dos aislados, incluidos los dos anteriores, sobre las tres filas con y sin la terna que termina en 3. A partir de la palabra de 3 enumeré órdenes de masas de bloques y conservé listas de cortes alcanzables por ventanas. Cualquier orden en la palabra de 3 se obtiene abriendo su pareja si la hay y borrando la última letra insertada. Hubo 722 casos con pila y 58 sin ella. Coincidencia con el criterio en los 780 casos. Es un control privado de ejemplos.

## Ajustes editoriales sugeridos

Al hacer esta revisión no encontré el destino del enlace OCHO_CORTES. Verificarlo antes de publicar. Para $k=1$ la especialización corresponde solamente a las seis filas con el punto aislado antepuesto. Si se anuncia que $U$ no basta, conviene incluir el ejemplo anterior.
