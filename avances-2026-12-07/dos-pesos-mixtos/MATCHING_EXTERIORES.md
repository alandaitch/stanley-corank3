# Emparejamientos de centros con pesos propios sobre dos colores

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Sea $N$ simple de rango tres sobre dos clases no vacías $B,C$, de tamaños $b,c$ y pesos $\beta\ge\gamma$, y una cantidad arbitraria de puntos exteriores llamados centros. Todos los pesos son enteros positivos. Las rectas de al menos cuatro puntos están contenidas en $C$. No hay ternas con tres centros. Cada terna con dos centros define una arista entre ellos, marcada con el color de su tercer punto.

**Teorema.** Si esas aristas forman un emparejamiento y cada centro pesa por lo menos $\beta$, el vector $h$ del dual de la expansión es una O-sucesión pura. Se puede dar peso positivo libre a un centro aislado. No se exige que las aristas de igual marca usen puntos inferiores diferentes.

[Dos sobre dos](DOS_SOBRE_DOS.md) y [Tres sobre dos](TRES_SOBRE_DOS.md) admiten todas las ternas con dos o tres centros en total. [Exteriores con pesos propios](EXTERIORES_PESOS.md), en adelante EP, admite cualquier número de centros sin aristas. La [variante con rectas internas](A_INTERNA.md) incluye otras configuraciones entre centros y mantiene la condición de un solo centro en cada terna que cruza la base. Aquí se admiten simultáneamente tantas aristas como se quiera y todos los perfiles de ternas que usan un solo centro.

Para cada centro $a$ sea $s_a$ el número de ternas $aBC$. Las ternas de $a$ con dos puntos de la base inducen un emparejamiento en $B,C$. Si $a$ pertenece a una arista de marca $i$, el punto inferior de esa terna queda libre en este emparejamiento, por unicidad de la recta por cada par. **Reservamos una letra del color $i$ en las dos filas de esa arista.** En una fila aislada no se reserva ninguna.

## 2. Bloques y signos

Usamos las filas virtuales y los signos de EP, §2. En la palabra sobre $B,C$ llamamos $L=[BB],S=[CC],X=[BC]$ a las parejas fusionadas. Solo abriremos parejas puras. Las comparaciones de palabras usan siempre todas las puras viejas abiertas y todas las nuevas cerradas. Un corte es una suma parcial de bloques, incluidos los extremos.

Para cada corte viejo buscamos un corte nuevo. Sean $(i,j)$ las diferencias entre sus prefijos, nuevo menos viejo, contadas en letras de $B,C$. Pedimos
$$
 \begin{array}{ll}
 + & i,i+j\in\{0,1\},\\
 - & i,i+j\in\{0,-1\}.
 \end{array}
$$
La diferencia de masa es $i(\beta-\gamma)+(i+j)\gamma$, luego queda en $[0,\beta]$ o $[-\beta,0]$, respectivamente. Cuando pasa a la fila siguiente el centro de peso $w\ge\beta$, se inserta inmediatamente a la derecha de esta palabra para $+$ o inmediatamente a la izquierda para $-$. Las listas exteriores de centros anteriores no cambian su orden. Todo corte viejo tiene así un testigo global con avance en $[0,w]$.

Para una arista queremos insertar el centro anterior junto a la letra reservada y cerrar esa pareja en la segunda fila. La tabla del §3 reserva la misma letra en el mismo extremo en las dos filas. Explicamos por qué se puede cerrar.

- Con la reserva inicial de peso $v$ usamos el signo $-$. El corte viejo inicial de la palabra tiene testigo antes del centro entrante. Si un corte local viejo positivo $t$ usaba como testigo el inicio local nuevo, entonces $v\le t\le\beta$. Se puede usar el final de la primera letra nueva, pues $-\beta\le v-t\le0$.
- Con la reserva final de peso $v$ usamos el signo $+$. Sea $D=b\beta+c\gamma$. El corte viejo final puede usar el final de la pareja nueva. Si un corte local viejo $t<D$ usaba el final local nuevo, entonces $t\le D-v$ y $D-t\le\beta$. Se puede usar el principio de la última letra.

Los extremos también sirven para las listas exteriores. Al pasar a la fila siguiente se deshace la pareja, lo cual solo elimina una exigencia en la comparación desde la fila que la tenía cerrada. Los centros ya ingresados pueden pesar más que la letra entrante porque se mantienen como sueltas fuera de esa única operación.

## 3. Familia de palabras

Disponemos primero las aristas de marca $C$, después las de marca $B$ y por último los centros aislados, de tipo $N$. Cada arista ocupa dos filas consecutivas. Su orientación se decidirá en §4. Si no hay aristas sirve EP. El centro aislado de peso libre, si se usa, se pone al final.

Sean $M=\min(b,c)$ y $h=\max(0,\lfloor(M-2)/2\rfloor)$. Tomamos $h$ paquetes ordinarios de dos letras de cada color. Si los tamaños son distintos, quitamos además paquetes fijos de dos letras del color más numeroso hasta que el exceso quede en uno o dos, conservando el color mayor. Si son iguales no hay paquetes fijos. Llamamos $(p,r)$ a los tamaños que quedan para un paquete terminal, primero $B$ y después $C$. Su mínimo $m=M-2h$ es uno, dos o tres. Toda fila de parámetro $s=s_a$ lleva
$$
 t=\min(h,\lfloor s/2\rfloor),\qquad q=s-2t.
$$
Los primeros $t$ ordinarios según una numeración fija son $XX$ y los demás $LS$. Cada paquete fijo es $L$ o $S$. El terminal va al inicio en las filas señaladas I y al final en las D. El orden físico de los paquetes se conserva en todas las filas. La numeración de los ordinarios puede elegirse independientemente de su orden físico.

Usamos la fila de tabla cuyo código concatena $p,r$. **Si no hay aristas de marca $B$** y el código tiene una variante con sufijo a, se usa esa variante. Las listas dan el terminal de cada tipo en orden de $q=0,1,\ldots$.

| Código | Extremo | Tipo C | Tipo B | Tipo N |
|---|---|---|---|---|
| 11 | D | BC | CB | BC,X |
| 21 | D | LC | CBB,XB | CL,XB |
| 21a | D | LC | - | LC,BX |
| 12 | D | CBC,XC | SB | SB,CX |
| 31 | D | BLC | LCB,BXB | LBC,LX |
| 13 | D | SBC,CXC | CSB | CSB,SX |
| 22 | I | CLC,CBX | BBS,BXC | LS,BXC,XX |
| 22a | D | LCC,BXC | - | LS,BXC,XX |
| 32 | D | LCBC,LXC | LSB,BXCB,XXB | LSB,LCX,BXX |
| 23 | I | CLS,CBXC,CXX | BBCS,BXS | LCS,BXS,XCX |
| 23a | I | CLS,CBXC,CXX | - | CLS,XBS,CXX |
| 42 | I | CLCL,CBXL | BBSL,BXCL,BXXB | LSL,BXCL,XXL |
| 42a | D | LLCC,BLXC | - | LLS,BLXC,LXX |
| 24 | I | CLCS,CBXS,CXCX | BBSS,BXCS | LSS,BXCS,XSX |
| 24a | D | SLCC,SBXC,CXXC | - | SLS,CXBS,SXX |
| 33 | D | LSBC,LCXC,BXXC | LCSB,BXSB,XCXB | LCSB,LSX,BCXX,XXX |
| 43 | D | LSLC,BXCLC,XXLC | LCSBB,LSXB,BCXXB,XXXB | LCSL,BXSL,XCXL,XXXB |
| 43a | D | LSLC,BXCLC,XXLC | - | LSLC,LSBX,LCXX,BXXX |
| 34 | D | LCSBC,LSXC,BCXXC,XXXC | LSSB,BXCSB,XSXB | LSSB,LCSX,BSXX,XCXX |
| 53 | D | LSBLC,LCXLC,BXXLC | LSLCB,LSBXB,LCXXB,BXXXB | LSLBC,LSLX,BCXLX,XXLX |
| 35 | D | SLSBC,SLCXC,SBXXC,CXXXC | SLCSB,SBXSB,CXSXB | SLCSB,SLSX,CXBSX,SXXX |

El terminal de tipo $i=B,C$ lleva su letra $i$ reservada en el extremo indicado, siempre suelta antes de cerrar la arista. En cada columna la lista termina en $q=\min(p-\mathbf1_{i=B},r-\mathbf1_{i=C})$. Se llega a todo valor necesario porque para el tipo $i$ se tiene $s\le\min(b-\mathbf1_{i=B},c-\mathbf1_{i=C})$, se conservó el signo del exceso y si $h>0$ entonces $m\ge2$. Fuera de la reserva y de las $X$ se ofrece el máximo de parejas puras por color. Basta contar en el terminal, pues los otros paquetes consumen números pares de letras de cada color fuera de las $X$.

## 4. Comparaciones en la tabla

Para los tipos consecutivos que puedan presentarse usamos las siguientes propiedades finitas de la tabla. Dentro de una misma columna comparamos cualquier par de palabras en ambos órdenes. Entre columnas diferentes comparamos de izquierda a derecha. Se omite el paso de $C$ a $N$ en la fila principal de cada código que tiene variante a, pues allí siempre pasa por medio el grupo $B$.

1. Si $q,q'\le1$ hay testigos de ambos signos.
2. Si $q\le1<q'$ hay testigos de signo $-$. Si $q'\le1<q$ los hay de signo $+$.
3. Si $q,q'\ge2$, hay testigos de algún signo. Dentro de una misma columna se puede escoger un signo que funcione junto con el opuesto en la comparación inversa.

Todo se comprueba por sumas de prefijos con el criterio de §2. Por ejemplo en 22, de $CBX$ a $BBS$, los cortes internos tras $C,CB$ alcanzan $B,BB$ con signo $+$ y el inicio y $B$ con signo $-$. En 33, de $BXXC$ a $XCXB$ los cortes internos tras $B,BX,BXX$ alcanzan, con signo $-$, el inicio y los cortes tras $X,XCX$, con diferencias $-\beta,-\beta,\gamma-\beta$. Para una comprobación completa se incluye el [control de las tablas](verificar_matching_exteriores.py), que lee las palabras de esta nota. Su prueba finita toma cada prefijo abierto viejo y recorre todos los prefijos cerrados nuevos hasta hallar uno de los dos pares de cotas del §2 con el signo pedido.

Se combina el terminal con los ordinarios. El paso $LS$ a $XX$ admite $-$, y $XX$ a $LS$ admite $+$, como en EP. Un paquete inalterado admite ambos. Cuando sube $t$ elegimos $-$ y cuando baja elegimos $+$. Esta elección es compatible con los puntos 1 y 2 porque $q\ge2$ implica $t=h$. En el punto 3 no cambia ningún ordinario. Dentro de un tipo, al permutar dos centros hay por tanto orientaciones opuestas disponibles. Para cada arista elegimos el orden de sus dos centros que da el signo de su extremo de reserva, $-$ en I y $+$ en D. Los pasos entre aristas y entre tipos solo necesitan un signo. Así se conserva la libertad de orientar cada arista independientemente de las demás.

## 5. Preparación de la entrada

Sea $H=\#BBC$. Usamos el entero $k$ mínimo entre cero y $\min(b-1,c)$ con
$$
 bk-k(k+1)/2\ge H .
$$
La existencia y el descenso a las filas anteriores de $B$ están en EP, §§4 y 5. Para la primera palabra superior $P$ buscamos una última palabra inferior $R$ de tamaños $b-1,c$ con $k$ mixtas, el máximo de puras de cada color y, cuando $k>0$ y queda una $C$ suelta, esa $C$ contigua a una $X$. Debe valer el signo $+$ desde $R$ a $P$. La primera palabra pertenece a $C$ o $B$, pues ya apartamos el caso sin aristas.

**Si todos los $s_a$ son cero**, usamos la frontera del §7. En lo que sigue suponemos $\sum_a s_a>0$.

Para $c\ge2$ se tiene $k<M$. En efecto la única dificultad sería $b>c$ y $k=c$. Entonces
$$
 H>(c-1)(b-c/2),\qquad bc/2-(c-1)(b-c/2)\le1
$$
por $b\ge c+1$ y $c\ge2$. Como el primer límite es entero, $H\ge bc/2$, lo cual contradice $2H+\sum_a s_a\le bc$. Para $c=1$ y $b>1$ admitimos también $k=1$.

Los paquetes fijos se sitúan en el extremo opuesto al terminal y se copian abajo. Cada pareja pura copiada se compara con sus letras abiertas inferiores, usando el final con ventaja inicial cero o el principio para el corte interior con ventaja $\beta$. Quedan solo el terminal y los ordinarios.

**Terminal a la derecha, D.** Se emplean las siguientes propiedades de entrada de la tabla. Para cada terminal de tipo $B,C$ y cada $0\le j<m$ existe una palabra inferior de tamaños $p-1,r$ con $j$ mixtas que satisface las condiciones de entrada del primer párrafo de este §5. Para $r=1<p$ se incluye $j=1$. La comprobación es finita. Se prueban todas las permutaciones de $j$ bloques $X$, el máximo de $L,S$ en las letras restantes y las posibles sueltas, conservando el contacto y el signo $+$. Es el bucle de entradas del control citado.

Tomamos $j=0$ si $k=0$. Para $k$ impar tomamos $j=1$. Para $k$ positivo par tomamos $j=2$ si $m=3$ y $j=0$ si $m=2$. Con $m=1$ no hay ordinarios y se usa $j=k$. Esto deja $(k-j)/2\le h$ ordinarios cuya palabra inferior será $XX$. En los demás ordinarios ponemos $LS$ debajo de $LS$ y $SL$ debajo de $XX$. Con ventaja cero estos dos órdenes funcionan. En el segundo, los avances internos desde $CCBB$ son $\beta,\beta-\gamma,\beta$. También $XX$ inferior llega a $LS$ o a $XX$. Si $k>0$ y $j=0$, se tiene $m=2$ y en todas las filas D de ese tamaño $r$ es par, de modo que no hay suelta de $C$ que necesite contacto.

## 6. Terminal a la izquierda, I

En este caso $m=2$. Si $k\le1$ se usa la entrada de tamaños $p-1,r$ del terminal con $j=k$, salvo la excepción de más abajo. Se comprueba por las mismas permutaciones del §5. En los ordinarios restantes se pone siempre $LS$ abajo, con desplazamiento inicial $\beta$. Hacia $XX$ los tres avances internos son $0,\gamma,0$.

Si $k\ge2$ hay al menos un ordinario. Cuando $r$ es par o $k$ es par, usamos debajo del terminal una palabra de tamaños $p,r$ con dos $X$ y las máximas puras. Si sobra una $C$ se pide contacto. La tabla admite siempre esta entrada de igual masa, verificada también por el control. Ponemos $d=k-2$ y usamos $\lfloor d/2\rfloor$ ordinarios con $XX$ abajo, antes de un ordinario especial. Cabe porque $d\le2h-1$. Si $d$ es par ponemos $BS$ abajo en el especial, y si es impar $XC$. Ambos sirven con ventaja inicial cero hacia $LS$ y hacia $XX$ y dejan ventaja final $\beta$. Los ordinarios posteriores tienen $LS$ abajo. Si $d$ es impar, $r$ es par y la única suelta de $C$ es la que toca $X$ en el especial.

Si $r=3$ y $k\ge3$ es impar, ponemos $XX$ debajo del terminal. Se comprueba el signo $+$ y la ventaja final es $\gamma$. Siguen $(k-3)/2$ ordinarios con $XX$ abajo, hacia $XX$ o $LS$ con la misma ventaja $\gamma$. El avance interior es $\gamma$ o $\beta$ respectivamente. En el ordinario especial ponemos ahora $XS$ abajo. Sus dos cortes interiores alcanzan el final del primer bloque superior con avances $\beta,\beta-\gamma$ hacia $LS$ o $\gamma,0$ hacia $XX$. Se termina con ventaja $\beta$. Después se copia $LS$ abajo en cada ordinario. Ningún color tiene suelta.

**Excepción de entrada.** Para $k=0$, tipo $C$, $q=0$ y $r$ par, el terminal I es $CLC$, $CLCL$ o $CLCS$. Debajo usamos $CBC$, $CBCL$ o $CBCS$ respectivamente. Vale el signo $+$ y se pierde una sola oportunidad de $CC$ en la última fila de $B$. En el primer borrado retiramos la $B$ aislada entre las dos $C$, recuperando el cupo completo desde entonces. Se conserva siempre todo el cupo de $BB$. Dado que $k=0$ tenemos $H=0$, y
$$
 2\#BCC+\sum_a s_a\le bc .
$$
Aquí $c$ es par y hay al menos una $s_a$ positiva, por lo que $\#BCC\le bc/2-1$. El cupo reducido alcanza. Los demás pasos de borrado de EP se mantienen.

Así quedan construidas las filas hasta la primera del emparejamiento. Junto con las aperturas y los cierres de §§2 a 4, se obtiene cada terna fuera de $C$ una vez con sus tres pesos correctos. La [pila virtual](TODOS_LOS_TIPOS.md) y la cuenta por último punto exterior de [Extremos](EXTREMOS_TIPOS.md) dan el resultado con la serie y la pureza requeridas.

## 7. Si ningún centro usa mixtas inferiores

Cuando todos los $s_a$ son cero usamos [Frontera con tres letras, §1](FRONTERA_TRIPLES.md) con $s=0$. Se obtiene una entrada pura con el máximo de parejas de ambos colores y una frontera de colores distintos donde cada color de tamaño impar presenta su suelta. Los tamaños $b,c$ son positivos, así que ambos colores están presentes.

Mantenemos el orden de las letras inferiores y colocamos a los centros ya insertados en el intervalo de esa frontera. Para la segunda fila de cada arista se inserta el nuevo centro en el extremo del intervalo que toca el color requerido y se cierra la pareja. En tamaño impar se usa la suelta. En tamaño par se abre la pareja pura del borde, pues el emparejamiento real deja una letra libre y por tanto no necesita todas las parejas puras. En las demás filas basta insertar en cualquier extremo del intervalo. Cada arista aparece una sola vez al poner sus extremos consecutivos.

La regla del orden maestro se aplica aunque un centro anterior sea más pesado que el entrante. Un corte antiguo se desplaza en cero o en el peso $w$ que entra. Si se pierde, se usa respectivamente el fin o el comienzo de la pareja nueva que lo tapa. Las dos letras de cada cierre nuevo pesan a lo sumo $w$, porque solo se hacen cierres puros inferiores o uno que usa al propio centro entrante. Se mantiene así la ventana sin exigir monotonía de los pesos. La cuenta final es la misma de §6. $\square$

[Registro del control](verificar_matching_exteriores.log). [Revisión independiente](REVISION_MATCHING_EXTERIORES.md) con [otro programa](rev_matching_tabla.py) y su [registro](rev_matching_tabla.log).
