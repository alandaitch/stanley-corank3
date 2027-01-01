# Dos puntos de pesos propios sobre una base de dos colores

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. El resultado

Sean $B,C$ clases no vacías de tamaños $b,c$ y pesos enteros positivos $\beta\ge\gamma$. Agregamos dos puntos $a,f$ con pesos respectivos $\alpha\ge\beta$ y $\varphi>0$. El último peso puede estar en cualquier posición respecto de los otros.

**Teorema.** Para cualquier matroide simple de rango tres en esos puntos, con todas las rectas de cuatro o más puntos contenidas en $C$, el vector $h$ del dual de la expansión es una O-sucesión pura.

Esto permite cuatro pesos con dos clases unitarias, una de ellas de peso al menos tan grande como los dos pesos de la base. Se admiten todas las ternas, incluidas las que contienen a ambos puntos nuevos. El antecedente de [Dos arriba](DOS_ARRIBA.md) toma $\alpha=\varphi$ y puede equilibrar las mixtas entre las filas. Aquí se conserva cada perfil por separado. La [entrada de Dos primeras](DOS_PRIMERAS.md) admite una fila superior arbitraria sobre $B,C$. Construiremos dos a la vez.

Usamos tres palabras, en orden de inserción.

- $R$ es la última fila de $B$.
- $P$ es la fila de $a$ y contiene las letras de $B,C$.
- $Q$ es la de $f$ y contiene además la letra $a$.

En $Q$ contamos provisionalmente $a$ como una letra $B$. Escribimos $X=[BC]$, $L=[BB]$, $S=[CC]$. Para $R$ usamos el entero $k$ mínimo tal que
$$
 0\le k\le\min(b-1,c),\qquad bk-\binom{k+1}2\ge H=\#BBC.
$$
Su existencia y las cuentas de las filas anteriores se recuerdan en §5. Sean $s,t$ las respectivas cantidades reales de $X$ en $P,Q$, contando en $t$ la pareja $[aC]$ si existe.

## 2. Lema de las tres palabras

**Lema.** Para cualesquiera $k,s,t\ge0$ y
$$
 b\ge b_0=\max(k+1,s,t-1),\qquad c\ge c_0=\max(k,s,t),
$$
existen palabras $R,P,Q$ con $k,s,t$ bloques $X$ respectivamente, $b-1,b,b+1$ letras de color $B$ respectivamente y $c$ de color $C$ en cada una. Se pueden pedir simultáneamente las propiedades siguientes.

1. Fuera de las $X$ se empareja por adyacencia el máximo de letras de cada color, dejando a lo sumo una suelta por color en cada palabra.
2. Si en $R$ sobra una $C$, toca alguna $X$ o es la primera letra. Cuando $k=0$ exigimos lo segundo. Cuando $k>0$ exigimos lo primero.
3. Cada corte de $R$ con todas sus parejas puras abiertas tiene un corte de $P$ con todas las puras cerradas a una distancia hacia delante en $[0,\beta]$. Lo mismo vale de $P$ abierta en sus puras a $Q$ cerrada. Se incluyen los cortes iniciales y finales.

En la propiedad 2 basta que haya una elección de la suelta en cada grupo de letras iguales. Toda pareja pura se podrá abrir o cerrar al final. Un cierre en la palabra inferior quita una condición y una apertura en la superior añade un corte.

Para comprobar los testigos usamos pares de enteros que cuentan letras $B,C$. Si la diferencia entre nuevo y viejo es $(i,j)$, sirve el criterio
$$
 i\in\{0,1\},\qquad i+j\in\{0,1\}. \tag{1}
$$
En efecto la diferencia de masas es $i(\beta-\gamma)+(i+j)\gamma$. Todas las verificaciones de las tablas usan este mismo criterio.

## 3. Reducciones y primera tabla

Escribimos $R/P/Q$. Quitamos $\min(k,s,t)$ mixtas comunes, que luego antepondremos como $X/X/X$. Esto reduce $b,c$ en la misma cantidad y deja al menos una cuenta nula. En toda reducción que quite dos letras de cada color se descuentan dos de $b,c$. Las extensiones usadas para reponerlas son

| Lugar | Palabras añadidas |
|---|---|
| Al principio | XX/XX/LS |
| Al principio | XX/LS/LS |
| Al final | LS/XX/XX |
| Al final | LS/XX/SL |
| Al final | LS/LS/XX |

También se puede añadir al final $L/L/L$ o $S/S/S$, descontando solo dos letras del color correspondiente en la reducción.

La ventaja inicial en cada comparación de un prefijo es cero y en un sufijo es $\beta$. En $XX$ hacia $LS$ por la izquierda el avance interno es $\beta-\gamma$. En $XX$ hacia $SL$ por la derecha es $\gamma$. En $LS$ abierto hacia $XX$ por la derecha, los tres cortes internos usan el principio, el final del primer $X$ y otra vez el final del primer $X$, con avances $0,\gamma,0$. En las partes idénticas se puede tomar el final de la pareja que se cierra por la izquierda o su principio por la derecha. Cada parte añadida tiene la misma masa en las tres palabras. Las extensiones dejan intacta la posibilidad de emparejar letras puras de $R$. Si antes no había $X$ y la suelta $C$ era inicial, el primer prefijo añadido de mixtas la deja contigua a una de ellas.

**Si $s>0$**, se tiene $k=0$ o $t=0$. Mientras sea posible, descontamos dos de cada cuenta que sea al menos dos, dejando las otras iguales. Solo damos el paso si baja alguna cuenta y se conservan las cotas de §2 al descontar dos de $b,c$. La lista anterior contiene todas las extensiones necesarias, porque $k,t$ no pueden ser simultáneamente positivos.

- Con $k=0$, si $s\ge3$ o $t\ge4$ el paso siempre cabe. En efecto, los nuevos mínimos de $b,c$ son a lo sumo los viejos menos dos.
- Con $t=0$ y $k>0$, el paso siempre cabe si $k,s\ge2$, si $k=1,s\ge4$ o si $k\ge3,s=1$.

Así, mientras $s$ siga siendo positivo, basta la tabla siguiente. Si llega a cero, pasamos al §4. En cada tabla se quitan al final de la reducción las parejas puras sobrantes hasta tener $b=b_0+d,c=c_0+e$ con $d,e\in\{0,1\}$. La cabecera de cada columna es $de$. Las tres cifras de esta primera tabla son $k,s,t$.

| $(k,s,t)$ | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| 010 | C/X/LC | S/CX/SL | CB/BX/LBC | SB/BCX/LSB |
| 011 | C/X/BX | S/CX/BCX | CB/BX/LX | SB/BCX/LCX |
| 012 | S/CX/XX | CS/SX/CXX | SB/BCX/BXX | CSB/SBX/BCXX |
| 013 | CSB/SBX/XXX | SSB/SBCX/CXXX | CSL/SXL/XXBX | LSS/LSCX/BXCXX |
| 020 | SB/XX/LSB | CSB/CXX/SLBC | LS/BXX/LSL | CLS/BCXX/LSLC |
| 021 | SB/XX/LCX | CSB/CXX/SLX | LS/BXX/LBCX | CLS/BCXX/LSBX |
| 022 | SB/XX/BXX | CSB/CXX/BCXX | LS/BXX/LXX | CLS/BCXX/LCXX |
| 023 | CSB/CXX/XXX | SSB/SXX/CXXX | CLS/BCXX/BXXX | SLS/SBXX/BCXXX |
| 110 | X/BX/LBC | CX/BCX/LSB | BX/LX/LLC | BCX/LCX/LSL |
| 120 | CX/XX/LSB | SX/CXX/SLBC | BCX/BXX/LSL | SBX/BCXX/LSLC |
| 130 | SBX/XXX/LSLC | SBCX/CXXX/SLSL | LSX/BXXX/LSLBC | SLCX/BCXXX/LSLSB |
| 210 | XX/LCX/LSL | XCX/LSX/LSLC | BXX/LBCX/LLSB | BCXX/LSBX/LSLBC |

La comprobación consiste en sumar letras y aplicar (1) a los cortes de cada casilla. Por ejemplo, en 013, columna 00, $CSB/SBX/XXX$, los cortes de $R$ tras $C,CC,CCC,CCCB$ alcanzan los finales de $S,S,SB,SBX$ con avances $\gamma,0,\beta-\gamma,\beta$. Los cortes de $P$ tras $C,CC,CCB,CCBX$ alcanzan los finales de las mixtas de índices $1,1,2,3$ con avances $\beta,\beta-\gamma,\beta,\beta$.

## 4. Segunda tabla y repetición

**Si $s=0$**, ponemos $\rho=t-k$. Mientras $\rho\le-2$ reponemos después un prefijo $XX/LS/LS$, bajando $k$ de dos en dos. Si $\rho\ge4$ reponemos un sufijo $LS/LS/XX$, bajando $t$ de dos en dos hasta tener $\rho=2$ o $3$. En el primer procedimiento $b\ge k+1,c\ge k$. En el segundo $b\ge t-1,c\ge t$, por lo que las cotas de §2 se mantienen. Con $k=t=0$ tomamos $C^c$ y luego las $B$ en las tres palabras, cerrando el máximo de puras. Cada paso añade una $B$ al final y admite las ventanas.

Para el resto tenemos $\rho\in\{-1,0,1,2,3\}$. Escribimos $k=k_0+2u$ donde $u\ge0$ y $k_0$ es el menor entero de la misma paridad con $k_0\ge1$ si $\rho\le0$ y $k_0\ge0$ en otro caso. Ahora $t=k+\rho$. Por cada unidad de $u$ aumentan en dos ambos mínimos $b_0,c_0$. Los valores $d,e$ se obtienen como antes.

En las tres palabras sustituimos el punto `·` por $u$ copias de un par de bloques. En $R,Q$ ese par es $XX$. En $P$ es $LS$ cuando la letra al final de la casilla es L y $SL$ cuando es S.

| $(\rho,k_0)$ | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| -1,2 | X·X/L·SB/L·BCX S | X·CX/L·SBC/L·SBX S | B·XX/L·SL/L·CXL S | B·CXX/L·SLC/L·SLX S |
| -1,1 | X·/L·C/L·BC S | X·C/L·S/L·SB S | B·X/L·BC/L·LC S | B·CX/L·SB/L·SL S |
| 0,2 | X·X/L·SB/L·XX S | X·CX/L·SBC/L·CXX S | B·XX/L·SL/L·XBX S | B·CXX/L·SLC/L·BCXX S |
| 0,1 | X·/L·C/L·X S | X·C/L·S/L·CX S | B·X/L·BC/L·BX S | B·CX/L·SB/L·BCX S |
| 1,0 | ·C/·BC/B·X L | ·S/·SB/B·CX L | ·CB/C·L/X·L L | B·S/L·S/L·CX S |
| 1,1 | ·XC/·LS/B·XX L | ·XS/·LSC/B·XCX L | B·CX/L·SB/L·XX S | B·SX/L·SBC/L·CXX S |
| 2,0 | S·/S·B/X·X L | C·S/S·BC/CX·X L | ·BS/·LS/B·XX L | C·SB/S·CL/CX·BX L |
| 2,1 | S·X/S·LC/X·XX L | S·XC/S·LS/CX·XX L | ·BSX/·LSBC/B·XXX L | ·BSCX/·LSSB/B·XCXX L |
| 3,0 | ·CBS/C·LS/X·XX L | S·BS/S·LS/CX·XX L | C·SL/S·BCL/X·XBX L | ·LSS/·LSSB/B·XCXX L |
| 3,1 | S·BCX/S·LSB/X·XXX L | S·BSX/S·LSBC/CX·XXX L | ·LSXC/·LSLS/B·XXXX L | ·LSXS/·LSLSC/B·XXXCX L |

Para comprobar cada casilla se separan las tres partes por los puntos. Se usa (1) en los prefijos. Con los avances acumulados hasta los puntos se verifica una copia del par indicado y, con los mismos avances, los sufijos. Esto basta para todo $u$ porque cada copia tiene el mismo inventario en las tres palabras. Para la suelta de $C$ basta comprobar cero y una copias, pues añadir más $X$ a un grupo de $X$ conserva el contacto.

Por ejemplo, en $(-1,2)$ y 00 tenemos $X\cdot X/L\cdot SB/L\cdot BCX$. Al punto se llega con ventajas $\beta-\gamma,0$. En $XX/SL/XX$ cada corte tras una mixta de $R$ usa el final del bloque correspondiente de $P$, con avances $0,\beta-\gamma$. Los cortes internos de $CCBB$ en $P$ usan los finales de las mixtas de índices $1,1,2$ en $Q$, con avances $\beta,\beta-\gamma,\beta$. En los sufijos el corte final de la $X$ de $R$ alcanza el final de $SB$ con ventaja $\beta$. Los cortes tras $C,CC,CCB$ en $P$ alcanzan los finales de $BC,BC,BCX$ en $Q$ con avances $\beta,\beta-\gamma,\beta$.

Esto verifica el lema de las tres palabras. $\square$

**Por qué importa la posición del par repetido.** Anteponer siempre $XX/LS/XX$ no funciona. Para $\gamma<\beta<2\gamma$ el corte tras $BB$ de la palabra intermedia abierta queda después del primer $X$ y a distancia $2\gamma>\beta$ del segundo. El punto de inserción de §4 permite iniciar las dos comparaciones con ventajas diferentes.

## 5. Realización de los perfiles

En la base de dos colores usamos [Cinco tipos en tres colores, §2](CINCO_TIPOS_TRES_COLORES.md) y [Dos primeras, §1](DOS_PRIMERAS.md). Con $Y=\#BCC$ y $F=\#BBB$ se tiene
$$
 H\le\min\{\tbinom b2,c\lfloor b/2\rfloor\},\quad
 Y\le b\lfloor c/2\rfloor,\quad
 2(H+Y)\le bc,\quad 3F+H\le\tbinom b2 .
$$
Estos son recuentos de pares y emparejamientos reales. Garantizan la existencia de $k$. Con $r$ letras $B$ en la fila, $0\le r\le b-1$, la cantidad de mixtas de la construcción citada es $h_r=0$ si $k=0$. En otro caso
$$
 h_r=\min(r,k-1)+\mathbf1_{r\ge b-v},\qquad v=H-b(k-1)+\binom{k}{2}.
$$
Se parte de $R$ y se baja $r$ de uno en uno. Debemos conservar la capacidad máxima de las parejas puras en cada fila, pues así las sumas de los cupos cubren $Y,F$ por la referencia citada. La condición de contacto del lema permite que las $X$ de $R$ estén en varios grupos.

Cuando $h_r$ se mantiene, retiramos una $B$ fuera de las mixtas. Si hay una suelta se quita primero y si no se abre una pareja. Esto conserva todas las adyacencias necesarias en las $C$. Cuando $h_r$ baja, retiramos una $B$ de una $X$. En la primera bajada, si había una suelta $C$, usamos una $X$ contigua a ella y emparejamos ambas $C$. Si no la había, la $C$ liberada queda suelta. Antes de la segunda bajada ya no quedan $B$ externas a las mixtas por la fórmula de $h_r$. Desde ahí tenemos solo grupos de $C$ separados por $X$, con a lo sumo un grupo impar. Si lo hay, elegimos siempre una $X$ vecina de ese grupo. Al liberarse una $C$, el grupo pasa a ser par, incluso si se une con otro grupo par. Si no lo hay, cualquier liberación deja un único grupo impar. Esto alcanza para conservar ambos cupos.

La regla del orden maestro se aplica entre filas de $B$ porque cambia solo una letra de peso $\beta$ y los cierres adyacentes. Así se eligen los números exactos de parejas puras. La primera fila de $B$ recibe la base de $C$ por [Extremos](EXTREMOS_TIPOS.md), incluso en rango inferior a tres.

En $P$ abrimos las parejas puras sobrantes según el emparejamiento real por $a$. Para $Q$ hacemos lo mismo según el emparejamiento por $f$ contando $a$ todavía como $B$. Marcamos una de las $B$ de $Q$ en la posición que pide la letra $a$. Si $a$ va en una mixta, en una pareja pura o suelta, el perfil realizado dispone de tal posición. Se le devuelve su peso $\alpha$. El avance en cada testigo de $P$ hacia $Q$ sube en cero o en $\alpha-\beta$, por lo que pasa de $[0,\beta]$ a $[0,\alpha]$. El peso de $f$ determina solo el espesor de la última fila.

Hemos cobrado cada terna que sale de $C$ con los tres factores de pesos correctos. Se concluye por la [pila virtual](TODOS_LOS_TIPOS.md) y el argumento de Extremos para la base. $\square$

[Revisión independiente en cinco rondas](REVISION_DOS_SOBRE_DOS.md). El [verificador](rev_dos_sobre_dos.py) del revisor coteja las 88 casillas de la prueba, los ocho patrones de extensión y controles adicionales de tamaño pequeño. [Registro](rev_dos_sobre_dos.log).
