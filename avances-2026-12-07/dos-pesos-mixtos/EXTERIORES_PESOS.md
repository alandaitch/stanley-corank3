# Una sucesión de puntos con pesos propios sobre dos colores

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado y antecedentes

Sean $B,C$ clases no vacías de tamaños $b,c$ y pesos enteros positivos $\beta\ge\gamma$. Agregamos puntos $a_1,\ldots,a_n$ de pesos enteros positivos $w_1,\ldots,w_n$ con $w_i\ge\beta$ para $i<n$. El peso final es libre. Los pesos anteriores pueden repetirse y su orden es arbitrario.

**Teorema.** Sea $N$ simple de rango tres en estos puntos. Toda recta de al menos cuatro puntos está contenida en $C$. Toda recta de tres puntos contiene a lo sumo uno de los $a_i$. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En [Colores](COLORES.md) se tratan muchos pesos con a lo sumo una pareja entre colores consecutivos por centro y por frontera. Aquí en cada $a_i$ se permiten hasta $\min(b,c)$ parejas entre $B,C$. [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) permite equilibrar las cantidades de estas parejas al tener peso común arriba. Aquí hay que respetar el inventario de cada centro. [Dos sobre dos](DOS_SOBRE_DOS.md) admite incluso una terna que contenga ambos puntos superiores cuando son dos.

La parte combinatoria es una familia de palabras $P_s$ que se pueden usar en **cualquier sucesión**. No se exige que $s$ varíe poco ni que conserve su paridad.

## 2. Dos sentidos para los cortes

Usamos el [criterio de las filas virtuales, §2](TODOS_LOS_TIPOS.md). En una fila se ordenan los puntos anteriores por bloques de una o dos letras. Incluimos los cortes inicial y final. Si el centro pesa $w$, cada corte viejo de masa $t$ necesita en la fila siguiente un corte en $[t,t+w]$.

Escribimos $L=[BB]$, $S=[CC]$, $X=[BC]$. Las parejas puras $L,S$ de una palabra pueden abrirse independientemente para obtener las cantidades deseadas. Las $X$ se conservan. En cada comparación probaremos lo más exigente, con todas las puras viejas abiertas y todas las nuevas cerradas.

En subpalabras de $B,C$ comparamos cortes por sus dos recuentos. Sean $(i,j)$ los recuentos del prefijo nuevo menos los del viejo. La diferencia de masas es
$$
 i(\beta-\gamma)+(i+j)\gamma .
$$
Llamaremos $+$ al requisito $i,i+j\in\{0,1\}$ y $-$ al requisito $i,i+j\in\{0,-1\}$. El primero da diferencia en $[0,\beta]$ y el segundo en $[-\beta,0]$.

Como en [Centros alternados, §3](CENTROS_ALTERNADOS.md), en las filas superiores la palabra de $B,C$ está entre dos listas de puntos $a_j$ anteriores sueltos. Para el signo $+$ se inserta el nuevo $a_i$ inmediatamente a la derecha de la palabra de $B,C$. Para el signo $-$ se inserta inmediatamente a su izquierda. Así, en el segundo caso se suma $w_i$ a la diferencia local. En ambos casos sirve la ventana porque $w_i\ge\beta$. En la lista izquierda los desplazamientos son cero y en la derecha son $w_i$. Ninguna pareja usa estas listas.

## 3. Las palabras superiores

Sea $M=\min(b,c)$ y $h=\lfloor(M-1)/2\rfloor$. Hacemos $h$ paquetes ordinarios de dos letras de cada color. Cada uno admite dos estados, $LS$ o $XX$. Del resto apartamos tantas parejas puras del color mayor en cantidad como se pueda sin que ese color quede por debajo del otro. Estas parejas serán paquetes fijos. Queda un paquete especial de tamaños $(p,q)$ con $\min(p,q)=M-2h\in\{1,2\}$ y $|p-q|\le1$.

Fijamos un orden físico de los paquetes y numeramos los ordinarios de $1$ a $h$. Para $0\le s\le M$ ponemos
$$
 t_s=\min(h,\lfloor s/2\rfloor),\qquad e_s=s-2t_s .
$$
Los primeros $t_s$ ordinarios en la numeración son $XX$ y los restantes $LS$. El especial usa la columna $e_s$ de esta tabla.

| $(p,q)$ | 0 | 1 | 2 |
|---|---|---|---|
| 1,1 | BC | X | |
| 1,2 | BS | XC | |
| 2,1 | LC | BX | |
| 2,2 | LS | BXC | XX |
| 3,2 | LBS | LXC | BXX |
| 2,3 | LSC | BXS | XXC |

Quedan exactamente $s$ parejas mixtas y el máximo de puras de cada color, pues solo en el especial puede quedar una letra suelta de cada color. El estado 2 ocurre únicamente si $M$ es par y $s=M$.

Al pasar de $P_s$ a $P_{s'}$ usamos $+$ si $s'\le s$ y $-$ en caso contrario. Cada paquete conserva su masa. Cuando el estado se conserva, el corte perdido al cerrar una pareja pura alcanza su final con $+$ o su principio con $-$. En un ordinario el paso $XX$ a $LS$ usa $+$ y el avance interno es $\beta-\gamma$. El paso de $BBCC$ a $XX$ usa $-$ y los cortes internos alcanzan los cortes de índices $0,1,1$, con diferencias $-\beta,\gamma-\beta,-\beta$.

En el especial necesitamos ambos signos para $0\leftrightarrow1$, solo $-$ para llegar a 2 y solo $+$ para salir de 2. La tabla siguiente da testigos para todos los cortes internos viejos, en orden. Cada cifra es el índice del corte en la palabra nueva cerrada, contando el inicial como cero y cada bloque como una unidad. La barra separa los testigos de $+$ y de $-$ en ese orden. Un guion indica que no hay corte interno.

| $(p,q)$ | $0\to1$ | $1\to0$ | $0\to2$ | $1\to2$ | $2\to0$ | $2\to1$ |
|---|---|---|---|---|---|---|
| 1,1 | 1/0 | –/– | | | | |
| 1,2 | 11/01 | 2/1 | | | | |
| 2,1 | 12/01 | 1/0 | | | | |
| 2,2 | 122/012 | 12/01 | 011 | 01 | 1 | 2 |
| 3,2 | 1122/0112 | 113/012 | 0122 | 012 | 12 | 12 |
| 2,3 | 1223/0122 | 122/012 | 0112 | 012 | 12 | 23 |

Se comprueba sumando los prefijos con la regla del §2. Por ejemplo, de $LXC$ a $LBS$ los cortes internos viejos tienen masas $\beta,2\beta,3\beta+\gamma$. Los índices $113$ dan avances $\beta,0,\gamma$ y los índices $012$ dan $-\beta,0,-\gamma$. Esto prueba la compatibilidad superior para cualquier orden fijo de los paquetes.

## 4. Entrada en toda la familia

Sea $0\le k\le\min(b-1,c)$. Necesitamos una palabra $R$ con $b-1$ letras $B$, $c$ letras $C$, $k$ parejas $X$ y el máximo de parejas puras de cada color. Si $k>0$ y $c-k$ es impar exigimos que la $C$ suelta toque una $X$. Con $k=0$ no se necesita esa condición.

**Lema.** Se pueden elegir $R$ y el orden físico de los paquetes del §3 de modo que $R$ sirva simultáneamente para todos los $P_s$ con el signo $+$ del §2.

Separamos paquetes por inducción, conservando siempre $b,c\ge1$. Las extensiones siguientes se expresan en el orden $R/P_s$.

- Si $c\ge b+2$ quitamos dos $C$ y luego añadimos al final $S/S$. Si $b\ge c+2$ y $b\ge k+3$ hacemos lo mismo con $L/L$. En ambos casos el paquete nuevo es fijo.
- Si $M\ge3$ y además $k\ge3$ o bien $k=2$ con $c$ par, quitamos dos de cada color y bajamos $k$ en dos. Reponemos al principio $XX$ en $R$ y un ordinario en la palabra superior.
- Si $M\ge3$, $b\ge k+3$ y $c\ge k+2$, podemos quitar dos de cada color sin cambiar $k$. Reponemos al final $LS$ en $R$ y un ordinario en la palabra superior.

En las dos últimas reglas se pide $M\ge3$. Tomamos el ordinario repuesto como el primero en la numeración. La subpalabra superior restante corresponde a $s$ si $s<2$ y a $s-2$ en otro caso. En efecto $h$ baja en uno y el especial es el mismo. Las reglas conservan el contacto en $R$. Al anteponer $XX$ sobre una palabra sin mixtas, el caso $k=2$ con $c$ par garantiza que ninguna $C$ quede suelta.

Una extensión inicial empieza con diferencia cero. Así $XX$ llega tanto a $LS$ como a $XX$ por §3. Una extensión final empieza con ventaja $\beta$ de la palabra superior. Por eso $LS$ abierto llega a $LS$ o a $XX$ por la regla $-$ del §3 y las parejas puras fijas también sirven. Los cortes del núcleo mantienen sus testigos.

Para comprobar que agotamos las posibilidades, tras las reglas de parejas fijas se tiene $-1\le b-c\le2$, con $b-c=2$ solo para $k=c$. Si $M\ge3$ y no se aplica ninguna regla, con $k=1$ debe ser $b=3$ y con $k=2$ debe ser $c$ impar y además $b\le4$ o $c=3$. No queda otro $k$ para $M\ge3$.

Estos son los dieciocho núcleos. En $R$ escribimos todas las puras abiertas. Los emparejamientos máximos y el contacto se leen en cada grupo de letras iguales, eligiendo la suelta en el extremo conveniente. La lista de $P_s$ va de $s=0$ a $M$. Cada fila usa un mismo orden de paquetes. La última columna indica testigos para los cortes internos de $R$ como en §3, ahora separados por barras según el valor de $s$. El corte inicial tiene avance cero y el final avance $\beta$.

| $(b,c,k)$ | $R$ | $P_s$ | Índices |
|---|---|---|---|
| 1,1,0 | C | BC / X | - / - |
| 1,2,0 | CC | BS / XC | 1 / 1 |
| 2,1,0 | BC | LC / BX | 1 / 1 |
| 2,1,1 | X | LC / BX | - / - |
| 2,2,0 | BCC | LS / BXC / XX | 11 / 12 / 11 |
| 2,2,1 | XC | LS / BXC / XX | 1 / 2 / 1 |
| 2,3,0 | BCCC | LSC / BXS / XXC | 112 / 122 / 112 |
| 2,3,1 | XCC | LSC / BXS / XXC | 12 / 22 / 12 |
| 3,1,1 | BX | LBC / LX | 1 / 1 |
| 3,2,0 | BBCC | LBS / LXC / BXX | 112 / 112 / 122 |
| 3,2,1 | BCX | LBS / LXC / BXX | 11 / 11 / 12 |
| 3,2,2 | XX | LBS / LXC / BXX | 1 / 1 / 2 |
| 3,3,1 | BCCX | LSBC / LSX / XXBC / XXX | 112 / 112 / 112 / 112 |
| 3,3,2 | XCX | LSBC / LSX / XXBC / XXX | 12 / 12 / 12 / 12 |
| 3,4,1 | BCCCX | LSBS / LSXC / XXBS / XXXC | 1122 / 1122 / 1122 / 1122 |
| 4,2,2 | BXX | LSL / BXCL / XXL | 12 / 12 / 12 |
| 4,3,2 | BCXX | LSLC / LSBX / XXLC / XXBX | 112 / 112 / 112 / 112 |
| 4,5,2 | BCXXCC | LSLSC / LSBXS / XXLSC / XXBXS / XXXXC | 11234 / 11244 / 11234 / 11244 / 11234 |

Por ejemplo, en $(4,5,2)$ los cortes internos viejos de $BCXXCC$ tienen masas $\beta,\beta+\gamma,2\beta+2\gamma,3\beta+3\gamma,3\beta+4\gamma$. En $LSBXS$ los índices $11244$ dan avances $\beta,\beta-\gamma,0,\beta,\beta-\gamma$. La $C$ suelta de $R$ es la segunda letra y toca la primera $X$. Así se verifica la tabla por sumas de prefijos y queda probado el lema. $\square$

La posición de la letra extra importa. Si en $(p,q)=(3,2)$ se cambiara $LBS$ por $BLS$, en $(b,c,k)=(3,2,2)$ tendríamos $R=XX$ y $P_0=BLS$. Para $\beta>\gamma$ el corte viejo $\beta+\gamma$ quedaría a distancia $2\beta-\gamma>\beta$ del primer corte nuevo que lo alcanza. Esta obstrucción a la variante no afecta a $LBS$.

## 5. Realización en el matroide

Para la base ponemos $H=\#BBC$, $Y=\#BCC$, $F=\#BBB$. Los recuentos de pares y de emparejamientos reales dan
$$
 H\le\min\{\tbinom b2,c\lfloor b/2\rfloor\},\quad
 Y\le b\lfloor c/2\rfloor,\quad
 2(H+Y)\le bc,\quad 3F+H\le\tbinom b2 .
$$
Tomamos el mínimo $k$ con $bk-\binom{k+1}2\ge H$ entre $0$ y $\min(b-1,c)$. Existe y la construcción de [Dos primeras, §1](DOS_PRIMERAS.md) garantiza la capacidad simultánea para las cantidades $Y,F$ con el reparto siguiente de mixtas en las filas de $B$. Con $r$ letras $B$ anteriores usamos cero mixtas si $k=0$ y en otro caso
$$
 h_r=\min(r,k-1)+\mathbf1_{r\ge b-v},\qquad
 v=H-b(k-1)+\binom{k}{2}.
$$

Partimos de la palabra $R$ del lema con $r=b-1$. Para retroceder seguimos [Dos sobre dos, §5](DOS_SOBRE_DOS.md). Si $h_r$ se mantiene quitamos una $B$ exterior a las mixtas, primero una suelta si existe y en otro caso una de una pareja pura. Cuando baja quitamos una $B$ de una $X$. La primera vez elegimos una vecina de la suelta $C$ si la hay. En las bajadas posteriores ya no hay $B$ exteriores a las mixtas. Si hay un grupo impar de $C$ elegimos una $X$ vecina de ese grupo. La $C$ liberada deja un grupo par, incluso si se le une otro grupo par. En ausencia de grupos impares se crea solo uno. Esto conserva los cupos máximos y permite abrir las parejas puras sobrantes. Para $k=0$ nunca hay bajada de mixtas, lo que explica la condición de contacto del lema. Las ventanas entre filas de $B$ son las del orden maestro de la referencia.

La primera fila de $B$ recibe la base de $C$ por [Extremos](EXTREMOS_TIPOS.md), incluso si la restricción tiene rango inferior a tres. Si $n>0$ usamos la entrada del §4 y las transiciones del §3. En la fila de $a_i$ las ternas que lo contienen forman un emparejamiento de puntos de $B,C$. Tomamos $s$ igual a su número de parejas mixtas y abrimos en $P_s$ las puras sobrantes para dar las cantidades exactas por color. Los demás $a_j$ anteriores quedan sueltos. Solo interviene $w_n$ como espesor de la última fila.

Así se pagan todas las ternas exteriores a $C$ con sus tres factores de pesos correctos. Por la pila virtual y el argumento de serie y pureza de [Extremos](EXTREMOS_TIPOS.md) se obtiene el resultado. $\square$

[Revisión independiente en cinco rondas](REVISION_EXTERIORES_PESOS.md). El [verificador](rev_exteriores_pesos.py) comprueba los índices de las tablas y el orden común de los paquetes. [Registro](rev_exteriores_pesos.log).
