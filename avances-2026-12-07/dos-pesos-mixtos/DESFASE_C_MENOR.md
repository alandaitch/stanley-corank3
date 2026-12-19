# Dos marcas con la clase liviana impar y de menor tamaño

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

**Teorema.** En el marco de [Dos marcas](DOS_MARCAS.md) salvo la igualdad de tamaños, se admite $b>c$ con $b$ par y $c$ impar.

Usamos las notaciones y la división en dos grupos de [Desfase de la clase liviana mayor](DESFASE_C_MAYOR.md), en adelante CM. En el grupo 1 la reserva es $C$ a la izquierda. En el 2 es $B$ a la derecha. Los aislados tienen una letra disponible de algún color por paridad. Suponemos que existen estrellas de ambas marcas y que hay alguna mixta superior. Los demás casos están en [Marcas pares, §1](MARCAS_PARES.md).

Sea $c=2n+1$. Como en Marcas pares retiramos a una cola fija $(b-c-1)/2$ parejas $L$. Quedan $2n+2,2n+1$ letras activas. El parámetro $k$ de las filas de base satisface $k<c$ si $c>1$ y $k\le1$ si $c=1$. Reservamos para §6 los tamaños $n=0,1$.

## 2. Disposición con $n\ge2$

Ponemos $h=n-1$. En el primer grupo, para $s=\#aBC$, sea $i=0$ para $s=0$, $i=1$ para $s$ impar e $i=2$ para $s$ par positivo. Usamos $t=(s-i)/2\in[0,h]$ y $T=\max t$ en este grupo. En el segundo grupo, para elegir la rama de la prueba, ponemos $d=\min(h,\lfloor s/2\rfloor)$ en su primera fila. Sea $a$ el valor de $t$ en la última fila del primero.

Hay dos disposiciones. Llamamos subida al caso $d>a$ y bajada al caso $d\le a$. En §5 se modifica la elección para $k=2n$.

El primer grupo lleva un terminal izquierdo y después $h$ ordinarios. En bajada se agrega $L$ a la derecha de todos ellos. El segundo grupo lleva un terminal izquierdo de tres letras de cada color y un terminal derecho de tres $B$ y dos $C$. Entre ambos hay $h-1$ ordinarios.

Los ordinarios del primer grupo siguen la regla de CM. Se activan los primeros $t$ en $XX$. Hasta $T$, los inactivos son $LS$ antes del máximo elegido y $SL$ después. Los posteriores a $T$ permanecen en $SL$ salvo en §5. Los terminales del primer grupo son los siguientes.

| Rama | Antes | Después | En el máximo impar |
|---|---|---|---|
| Subida | CLLS,CLBXC,CLXX | CLSL,CLCXB,CLXX | CLXCB |
| Bajada | CLS,CBXC,CXX | CSL,CCXB,CXX | CXCB |

En cada lista el índice es $i$. Entre índices contiguos se admiten ambos signos en ambos sentidos. Para pasar de 0 a 2 se usa $-$ antes del cambio y $+$ después, con el signo inverso al volver. En el máximo par positivo ambas listas coinciden. En el máximo impar se usa la columna especial, que acepta signo $-$ tanto al entrar como al salir. Se trata de la fila de cambio seleccionada según Estrellas, §3. Si el máximo es cero se usa **el índice 0 de la lista posterior** en todas las filas.

### Segundo grupo

La pareja de terminales y los $h-1$ ordinarios intermedios se distribuyen de la siguiente manera. Elegimos para cada $s$ dos números $u,j$ con $2u+j=s$.

- En bajada usamos $u=\min(h,\lfloor s/2\rfloor)$.
- En subida usamos $u=\max(0,\lfloor s/2\rfloor-1)$. Así un $s\ge2$ usa $j=2$ o 3, incluso antes de agotar los ordinarios.

En ambas ramas $0\le u\le h$. Se activan $u$ posiciones de izquierda a derecha entre los $h-1$ ordinarios y una última posición situada dentro del terminal derecho. Esta última posición es un paquete seguido de la reserva $B$. El paquete usa $XX$ al activarse. Todos los paquetes inactivos hasta el máximo de $u$ usan $SL$ antes del máximo de $s$ elegido y $LS$ después. Los posteriores usan siempre $SL$.

El terminal izquierdo usa estas listas según $j$.
$$
 (SBCL,SXL,XXCB,XXX),\qquad (LSBC,LSX,XXCB,XXX).
$$
Entre 0 y 1 y entre 2 y 3 se admiten ambos signos en cualquier dirección. De $\{0,1\}$ a $\{2,3\}$ se admite $+$ en la primera lista y $-$ en la segunda. El orden inverso admite el signo opuesto. Se cambia de lista en el máximo cuando las listas coinciden en el índice de esa fila. Si no se alcanza el índice 2 ni el 3, se mantiene la primera lista. Esto es suficiente pues cuando $s$ crece, $u$ no disminuye y el índice $j$ solo puede descender entre 0 y 1 o entre 2 y 3.

El terminal izquierdo concentra todas las sueltas de la parte activa excepto la reserva, puesto que en los demás lugares todas las letras se consumen de a pares. Se conserva el máximo de puras permitido.

## 3. Transición entre grupos

**Subida.** La parte inicial pierde una $B$. El signo global será $-$ y el local posterior $+$ como en [Desfase de una letra pesada, §2](DESFASE_B.md). Como $d>a$ se tiene $s\ge2$ al entrar al segundo grupo y su $u$ inicial cumple $u\ge d-1\ge a$. La llegada desde cualquiera de $CLSL,CLCXB,CLXX,CLXCB$ a $XXCB$ o $XXX$ tiene signo $-$. En el medio solo aumenta la actividad, de modo que se usa $+$ local. Si el último ordinario antiguo es $SL$, llega a $SLB$ o $XXB$ con signo $+$ local. Si es $XX$ se tiene $u=h$ y llega a $XXB$.

**Bajada.** La parte inicial gana una $B$. El signo global será $+$ y el local posterior $-$. Si $d<h$ se llega a $SBCL$ o $SXL$. El paso desde $CSL,CCXB,CXX,CXCB$ admite $+$. Si $d=h$ se tiene $a=h\ge1$, por lo que $CSL$ no puede ser el origen. Los otros tres llegan también a $XXCB,XXX$ con $+$. En el medio solo se pierde actividad porque $u=d\le a$. La parte final antigua es $SL\,L$ o $XX\,L$. Ambas llegan a $SLB$ con $-$ y si el destino es $XXB$ se tiene $a=h$ y basta $XX\,L\to XXB$ con $-$.

## 4. Entrada con $k<2n$

**En bajada con algún $s$ positivo en el primer grupo**, se aplica literalmente la entrada de CM, §2, en la parte que precede al $L$ final. Se usa $b'=2n,c'=2n+1$ solo para esa parte, con el mismo $k\le2n-1$. La pareja $L$ se copia con ventaja $\beta$ y no afecta el contacto.

**En bajada con máximo cero en el primer grupo**, el terminal es $CSL$ y todos los ordinarios son $SL$. Para $k=0,1$ se usa $SCB,SX$ abajo. Para $k\ge2$ par se usa $SXB\,CX$ debajo del terminal y el primer ordinario. Para $k\ge3$ impar se usa $SXXX$ en ese lugar. Las ventajas finales son $\beta$. Para completar las mixtas se añaden los $XX$ que falten, a lo sumo $h-1$ en los dos casos largos. Después se copian $SL$ y la pareja final $L$.

**En subida con máximo positivo en el primer grupo**, la entrada de $k=0,1$ es la de esta tabla. Añadimos la columna de $k=2$ para el uso de §§5 y 6.

| Terminal | 0 | 1 | 2 |
|---|---|---|---|
| CLLS, CLBXC | CLBS | XLS | XBXC |
| CLXX, CLXCB | CLSB | XLS | XXCB |
| CLSL, CLCXB | CLSB | XSL | XXCB |
| CXXL | SLCB | XSL | XXCB |

Para $2\le k<2n$ usamos la misma elección de ordinarios y de la posición especial que en CM, §2. Solo cambia el comienzo de la palabra inferior. En $CLLS,CLBXC$ se pone $XLXC$ si $k$ es par. En $CLXX,CLXCB$ se pone $XXCL$ en ese caso. Para $k$ impar se usa $XLX$ en los cuatro terminales. La ventaja es cero para $k$ par y $\gamma$ para impar. El resto de la entrada de CM se conserva, incluidos el contacto y los inventarios. En efecto, estas palabras agregan dos $B$ como pareja pura a las cantidades de aquella entrada.

**En subida con máximo cero en el primer grupo**, todos los ordinarios son $SL$. Se usa la fila de $CLSL$ de la tabla para $k=0,1$ y para $k$ par positivo ponemos $XXCB$. Para $k$ impar mayor que uno tomamos $XXX$. Completamos las mixtas con $XX$ y los demás lugares con $SL$, con ventaja $\beta$.

En todos los usos de la tabla para $k=0,1$ con ordinarios restantes se lleva ventaja $\beta$. Se pone $LS$ abajo hacia $LS$ o $XX$, y $SL$ hacia $SL$.

## 5. Entrada y elección de rama para $k=2n$

Como $c\ge5$, la cuenta de Desfase de una letra pesada, §5, da $\sum_a s_a\le4$. Dividimos según $T$.

**Si $T=0$** usamos la subida aun si $d=0$. Todos los ordinarios del primer grupo están en $SL$. Para entrar a su primer terminal usamos la columna 2 de la tabla de §4 y después $h$ veces $XX$ con ventaja $\beta$. Esto paga $2+2h$ mixtas.

Si $d>0$ se aplica la salida ya explicada en §3. Si $d=0$ volvemos al parámetro $u=\min(h,\lfloor s/2\rfloor)$ del segundo grupo. La primera fila tiene $j=0,1$. Ajustamos sus listas izquierdas para obtener signo $-$ desde la última fila del primer grupo.

- Si el origen es $CLSL$ o $CLCXB$ tomamos $(BSCL,XSL,XXCB,XXX)$ como primera lista y $(LSBC,LSX,XXCB,XXX)$ como segunda. Las comparaciones internas son las requeridas en §2.
- Si el origen es $CLXX$ o $CLXCB$ hay al menos una mixta en el primer grupo. En el segundo quedan a lo sumo tres, de modo que $j\le1$ porque $h\ge1$. Usamos $(BCLS,XLS)$ antes y después, con ambos signos.

El medio y la parte derecha se conservan como en la subida dado que $a=u=0$ en el enlace.

**Si $T>0$** hay al menos tres mixtas en algún centro del primer grupo. Por tanto $T=1$, en el segundo grupo cada $s\le1$ y $d=0$. Se usa la bajada. Numeramos los ordinarios del primer grupo poniendo el de índice 1 al final físico y mantenemos todos los demás siempre en $LS$. El terminal inicial pertenece a $CLS,CBXC,CXX,CXCB$. Ponemos abajo $XXC$, luego $h$ paquetes $XX$ y una $B$ final debajo de $L$. Los $h$ destinos ordinarios son $LS$ o $XX$, por lo que se puede usar ventaja cero hasta el $L$ final. Se conservan la suelta $C$ junto a $X$ y la suelta $B$.

En el segundo grupo dejamos el medio siempre en $LS$ y el terminal derecho siempre en $SLB$. El enlace de la bajada en §3 se mantiene porque el medio no cambia y el último ordinario antiguo es $XX$ o $SL$. El terminal izquierdo solo usa $SBCL,SXL$.

## 6. Tamaños pequeños

Para $n=0$ la parte activa tiene dos $B$ y una $C$. El primer grupo usa $CL$ y recibe $CB$ para $k=0$ o $X$ para $k=1$. El segundo usa $CBB,XB$ según la paridad. Sus dos términos admiten ambos signos internamente y reciben $CL$ con algún signo.

Para $n=1$ la parte activa tiene cuatro $B$ y tres $C$. No se usan ordinarios. La entrada figura en la tabla de §4, pues $k\le2$. El primer grupo usa una de estas elecciones.

- Si nunca se llega a $s=2$ usamos $CLSL,CLCXB$ en todo el grupo.
- Si se llega a 2 y la fila final del grupo tiene índice 0 o 1 usamos $(CLLS,CLBXC,CLXX)$ antes del cambio y $(CLSL,CLCXB,CLXX)$ después.
- Si la última fila tiene índice 2 usamos $(CLSL,CLCXB,CXXL)$ y $(CSLL,CCXLB,CXXL)$.

El segundo grupo usa $(CBSLB,XSLB,CBXXB,XXXB)$ y $(CBLSB,XLSB,CBXXB,XXXB)$. Los índices de cada grupo ahora son los propios valores de $s$. Entre 0 y 1 se admiten ambos signos. Si el mayor índice es al menos 2, el paso hacia el índice mayor admite $-$ en la primera familia del primer grupo y $+$ en la primera familia del segundo. El regreso y el cambio de familia invierten el signo. Si en el segundo grupo no se llega a 2 basta mantener la primera familia. Los terminales de salida $CLSL,CLCXB,CXXL$ llegan con algún signo a cualquiera de los cuatro terminales de entrada del segundo grupo.

Esto completa las entradas y las ventanas. La realización de los perfiles y el descenso con la serie y la pureza son los de las referencias. $\square$

El [control de prefijos](control_desfase_c_menor.py) permite verificar los inventarios y las comparaciones locales.

[Registro](control_desfase_c_menor.log) y [revisión con 395 comparaciones](REVISION_DESFASE_C_MENOR.md).
