# Revisión independiente del empalme de las dos clases iniciales

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una obstrucción al teorema de [Dos primeras](DOS_PRIMERAS.md). La entrada en la clase 3 puede hacerse para el emparejamiento concreto elegido por [Todos los tipos](TODOS_LOS_TIPOS.md), en adelante TT. No se necesita que ese emparejamiento sea una contracción real compatible con las ternas de las dos primeras clases. Verifiqué a mano las partes necesarias de [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md), en adelante SC, y [Cinco tipos en tres colores](CINCO_TIPOS_TRES_COLORES.md), en adelante CT. En el §5 doy además fórmulas que permiten prescindir tanto de la tabla como del transporte en esta aplicación a una sola columna. No leí programas del autor ni usé búsquedas numéricas.

## 1. Sentido de las ventanas y cantidades necesarias

Denoto por $R_j$ la fila de $B$ con $j$ letras anteriores de $B$ y las $c$ de $C$. Sea $P$ la primera fila de la clase 3. Las comprobaciones de SC y CT se leen en el orden de borrado
$$
 P,\ R_{b-1},\ R_{b-2},\ldots,R_0.
$$
Cada corte $l$ de la segunda palabra de un paso debe tener un corte en $[l,l+\beta]$ en la primera. Es exactamente la ventana requerida en el orden inverso de construcción de TT. En particular, el espesor de la primera fila de la clase 3 no entra en la anchura del empalme.

Las cantidades $H,Y,F$ son enteros no negativos. Para $H$ se cuenta un par de $B$ por terna y, en cada centro de $C$, un emparejamiento de $B$. Para $Y$ se cuenta un emparejamiento de $C$ en cada centro de $B$. Cada terna de los dos tipos consume dos pares entre clases, sin repeticiones. Las ternas internas de $B$ consumen tres pares internos cada una, distintos de los de $H$. Esto prueba (1) aunque haya rectas largas en $C$ o ternas que pasen por $f$. El lema usa solo esas desigualdades y la integridad de las cantidades.

Sea $S(t)=bt-t(t+1)/2$. El mínimo $k$ con $S(k)\ge H$ está entre cero y $\min(b-1,c)$. Se usa $S(b-1)=\binom b2$ y, si $c<b$, $S(c)\ge bc/2\ge H$. Para $H=0$ se toma $k=0$ y $h_j=0$. Si $H>0$, se pone
$$
 u=H-S(k-1),\qquad h_j=\min(j,k-1)+\mathbf1_{j\ge b-u}.
$$
Como $1\le u\le b-k$, el valor inicial en orden de borrado es $h_{b-1}=k$, la suma es $H$ y las bajadas son unitarias. Después de la primera bajada rige $h_j=\min(j,k-1)$. En la segunda bajada y las posteriores ya no hay letras de $B$ fuera de las parejas mixtas antes de retirar una de ellas.

Las capacidades para los tipos puros son simultáneas. En la lista de $j-h_j$ el valor uno ocurre a lo sumo dos veces. Para todo $d\ge0$ el triple de $\lfloor d/2\rfloor$ alcanza $d$ salvo un déficit de uno si $d=1$. Luego
$$
 3\sum_j\lfloor(j-h_j)/2\rfloor\ge\binom b2-H-2\ge3F-2.
$$
La integralidad da capacidad para $F$. Con $c$ par, la pérdida respecto de $bc/2$ es $\sum_j\lceil h_j/2\rceil\le H$. Con $c$ impar y $H\le b-1$, todos los $h_j$ valen cero o uno y no se pierde nada respecto de $b\lfloor c/2\rfloor$. Si $c$ es impar y $H>b-1$, hay $b-1$ valores positivos. La pérdida respecto de $b\lfloor c/2\rfloor$ es $\sum_j\lfloor h_j/2\rfloor\le H-(b-1)\le H-b/2$. Se conserva capacidad para $Y$.

## 2. La rama de CT

Escribo $X$ para una pareja $BC$, $L$ para $BB$ y $S$ para $CC$ cuando son bloques fusionados. Sea $s$ la cantidad de $X$ en $P$. Si $k\le s$, se separan $k$ parejas comunes al principio. En la cola quedan $p=b-k\ge1$, $q=c-k$ letras de cada tipo y $d=s-k$ mixtas de la fila superior. La orientación de las $d$ parejas dada en CT permite, al abrirlas, formar pares consecutivos de $C$ y dejar una letra inicial si $q$ es impar. Para la paridad impar y $d>0$ se empieza por $C,B$. Las mixtas restantes se abren de dos en dos como $B,C,C,B$, con un posible $B,C$ final cuya $C$ queda junto a las $C$ restantes. Para $d=0$ basta poner las $C$ primero.

Comprobé el transporte de las $C$ entre las $p$ letras de $B$. Una $C$ con $j$ letras $B$ antes pasa a tener $g(j)=\min(2\lfloor j/2\rfloor,p-1)$, manteniendo el orden de las $C$. Esta función es no decreciente y $g(j)\in\{j-1,j\}$. Para un corte de la nueva palabra abierta con $i$ letras $B$ y un prefijo fijo de $C$, la última $C$ de ese prefijo tenía a lo sumo $i+1$ letras $B$ previas. La primera $C$ siguiente tenía al menos $i$. Por tanto en la palabra superior abierta hay un corte con el mismo prefijo de $C$ y con $i$ o $i+1$ letras $B$. En los extremos se usan las cotas cero y $p$ cuando falta la $C$ correspondiente.

El testigo está en $l$ o $l+\beta$. Si al cerrar las parejas de $P$ se pierde, sirve el final o el comienzo de la pareja, respectivamente. El desplazamiento es de una sola letra de peso a lo sumo $\beta$. Las $C$ emparejables permanecen juntas y la sobrante inicial sigue al inicio. Ninguna $C$ separa la primera y segunda $B$ restantes, ni la tercera y cuarta, y así sucesivamente, porque el único destino impar posible es el final. Todo esto admite $p=1$, $q=0$ o $s=b$ en los casos en que corresponden. Si $b=1$ queda una única fila $R_0$ y la cuenta sigue siendo válida.

## 3. La rama de SC y las catorce filas

Cuando $k>s$, se separan $s$ parejas comunes. Quedan $p=b-s$, $q=c-s$ y $l=k-s$, con $1\le l\le\min(p-1,q)$. Como solo hay una columna superior, basta comparar $P_0$ con $R$. La tabla siguiente da todos los testigos de los cortes propios de $R$ en la lista $P_0$ con las parejas puras cerradas. Los índices cuentan bloques de $P_0$ desde uno. Las diferencias son corte de $P_0$ menos corte de $R$. Los extremos usan siempre los respectivos extremos, con diferencias cero y $\beta$.

| $(p,q,l)$ | $P_0$ | $R$ | Índices | Diferencias |
|---|---|---|---|---|
| $(2,1,1)$ | CL | X | ninguno | ninguna |
| $(2,2,1)$ | SL | CX | 1 | $\gamma$ |
| $(2,3,1)$ | CLS | XCC | 2, 2 | $\beta,\beta-\gamma$ |
| $(3,1,1)$ | BCL | XB | 2 | $0$ |
| $(3,2,1)$ | BSL | XCB | 2, 2 | $\gamma,0$ |
| $(3,3,1)$ | BCSL | XCCB | 2, 3, 3 | $0,\gamma,0$ |
| $(3,2,2)$ | BSL | XX | 2 | $\gamma$ |
| $(3,3,2)$ | BCLS | XXC | 2, 3 | $0,\beta-\gamma$ |
| $(4,2,2)$ | LSL | XXB | 1, 2 | $\beta-\gamma,0$ |
| $(4,3,2)$ | CLSL | XXCB | 2, 3, 3 | $\beta,\gamma,0$ |
| $(4,3,3)$ | CLSL | XXX | 2, 3 | $\beta,\gamma$ |
| $(4,4,3)$ | LSLS | XXXC | 1, 2, 3 | $\beta-\gamma,0,\beta-\gamma$ |
| $(5,3,3)$ | BCLSL | XXXB | 2, 3, 4 | $0,\beta-\gamma,0$ |
| $(5,4,3)$ | BSLSL | XXXCB | 2, 3, 4, 4 | $\gamma,\beta,\gamma,0$ |

Las extensiones también preservan las ventanas. Al anteponer $LS$ arriba y $XX$ abajo, el corte interior de abajo usa $2\beta$ con diferencia $\beta-\gamma$. Los sufijos se trasladan por igual. Si se agrega $L$ arriba y $BB$ abierto abajo, el comienzo superior del tramo añadido coincide con el corte interior inferior. Si se agrega $S$ y $CC$, la diferencia es $\beta-\gamma$. En ambos casos el extremo final conserva diferencia $\beta$. Las reducciones de SC llegan a la tabla porque al restar dos de $p,q,l$ se preservan $p-l\ge1$ y $q-l\ge0$. Fijado $l=2$ o $3$, quedan dos paridades de $p$ y dos de $q$. Para $l=1$ se contemplan $p=2,3$ y $q=1,2,3$.

Abrir parejas puras superiores agrega cortes y cerrar parejas puras inferiores los quita. Por eso se pueden imponer las cantidades de parejas puras previstas en $P$ y elegir libremente las inferiores dentro de los cupos. Las parejas mixtas del prefijo común añaden los mismos cortes y el mismo desplazamiento en ambas palabras.

## 4. Compatibilidad de los pisos inferiores

En las filas de la tabla y en las extensiones hay suficientes parejas consecutivas por cada color fuera de las $X$. Si el número de $C$ libres es impar, una puede dejarse al principio de la cola, salvo en la fila $CX$ y sus extensiones, donde está inmediatamente antes de la última $X$. Las extensiones por pares no modifican esa propiedad.

Cuando $h_j$ se mantiene, se retira una $B$ libre de $X$, usando primero la sobrante en una partición en parejas si existe. Si no existe se quita un miembro de una pareja y se deja su compañero como sobrante. Nunca se deshace una adyacencia de $C$ que se necesitaba conservar. Cuando $h_j$ baja por primera vez se borra la $B$ de la última $X$. La $C$ liberada puede usar la sobrante previa, ya sea a su derecha o a su izquierda en la excepción $CX$. Si antes todas las $C$ estaban en parejas, se deja libre la nueva. Desde la segunda bajada todas las $C$ restantes fuera del prefijo mixto son consecutivas.

En estas transiciones se conserva la palabra abierta salvo una letra $B$. El argumento del §2 recupera todo corte requerido en la lista superior con sus fusiones activas. Las plazas de $BB$ y $CC$ son disjuntas en cada fila. Se pueden seleccionar exactamente $F$ e $Y$ en total, puesto que cada intervalo de selección empieza en cero.

## 5. Segunda comprobación mediante palabras explícitas

Para una sola columna se puede dar un empalme directo. En las fórmulas siguientes quito el prefijo común $X^{\min(k,s)}$ y llamo $p,q$ a las cantidades restantes de $B,C$ en la palabra superior $P_*$. En la palabra inferior $R_*$ hay $p-1,q$ letras de cada color. Cada potencia de una letra indica repeticiones. En $P_*$ cierro el máximo de parejas puras dentro de cada potencia de letras sueltas. En $R_*$ mantengo abiertas inicialmente todas las parejas puras.

**Caso $k=s$.** Tomo $P_*=C^q B^p$ y $R_*=C^q B^{p-1}$. Basta suprimir la última letra y usar la regla del §2 para un corte que divida una pareja.

**Caso $k>s$.** Pongo $l=k-s$, $d=p-l-1\ge0$ y $e=q-l\ge0$. Si $l$ es par uso
$$
 P_*=(LS)^{l/2} C^e B^{d+1},\qquad
 R_*=X^l C^e B^d.
$$
Cada bloque doble $LS$ sirve a $XX$ como en el §3. Al resto se le quita la última $B$. Si $l$ es impar, pongo $m=(l-1)/2$ y $\varepsilon=e\bmod2$, y uso
$$
 P_*=(LS)^m C^{1+\varepsilon} L C^{e-\varepsilon} B^d,\qquad
 R_*=X^{2m} C^\varepsilon X C^{e-\varepsilon} B^d.
$$
En la parte $C^\varepsilon X$, el posible corte $\gamma$ usa $2\gamma$ y el final usa el final de $C^{1+\varepsilon}L$ con diferencia $\beta$. Quedan sufijos idénticos en abierto con un desplazamiento de $\beta$. Si un corte superior cae dentro de una pareja se retrocede al comienzo de esa pareja. La $C$ impar está justo antes de la última $X$ en el caso excepcional. Se preservan los cupos del §4.

**Caso $k<s$.** Pongo $d=s-k$, $h=1$ si $d$ es impar y $h=2$ si es par, $m=(d-h)/2$, $\delta=(q-d)\bmod2$, $n=p-d$ y $a=q-d-\delta$. Tomo
$$
 P_*=C^\delta X^h B^n C^a (XX)^m,\qquad
 R_*=C^{\delta+h} B^{h-1+n} C^a (BBCC)^m.
$$
La primera $C^\delta$ es común. Para $h=1$ se pasa de $X$ a $C$ quitando $B$. Para $h=2$ se pasa de $XX$ a $CCB$. Los cortes locales $\gamma,2\gamma,2\gamma+\beta$ usan los finales de la primera, primera y segunda $X$, respectivamente. Las diferencias son $\beta,\beta-\gamma,\beta$. En ambos casos la parte superior queda adelantada en $\beta$. El tramo $B^n C^a$ funciona por ese desplazamiento y la posibilidad de retroceder al inicio de una pareja. Cada $XX$ superior frente a $BBCC$ inferior sirve sus tres cortes propios con el comienzo del tramo y dos veces el final de la primera $X$. Las diferencias, incluido el desplazamiento de $\beta$, son $0,\gamma,0$. El final mantiene ese desplazamiento.

Aquí $a$ es par. En $R_*$ toda posible $C$ sobrante se puede dejar al principio y todas las $B$ de los grupos finales están de dos en dos. El único grupo de $B$ que puede tener longitud impar es el de longitud $h-1+n$. Por tanto sirve el §4. En todos los casos las palabras superiores admiten el máximo número de parejas puras de cada color una vez apartadas sus mixtas. Basta abrir las que sobren.

## 6. División en tramos y agrupación de paquetes

Para $c=c'+2t$ con $c'\ge b$ y $Y'=\max(0,Y-bt)$ se conservan las desigualdades de partida. En particular $H\le\binom b2\le c'\lfloor b/2\rfloor$. Si $Y'>0$, de $2(H+Y)\le bc$ se resta $2bt$. Si $Y'=0$ basta $2H\le b(b-1)$. El límite por centro se conserva porque $\lfloor c/2\rfloor=\lfloor c'/2\rfloor+t$. Quedan $Y-Y'\in[0,bt]$ parejas para los tramos laterales.

En orden de construcción, un corte del tramo izquierdo puede avanzar al siguiente corte local, a distancia cero o $\gamma$. En el derecho puede retroceder al anterior porque toda la parte a su izquierda creció en $\beta$. Se obtienen diferencias globales cero o $\gamma$ a la izquierda y $\beta$ o $\beta-\gamma$ a la derecha. El prefijo lateral izquierdo desplaza en la misma masa los dos órdenes de la parte central. Las cantidades pares a cada lado permiten repartir la capacidad total $bt$ sin redondeos y sin cortar bloques en la fila superior. Si $c'=c<b$ se aplica directamente el lema, sin tramos laterales.

Para $b\ge M$ se usa [Extremos](EXTREMOS_TIPOS.md). Para $b<M$ se descompone primero el cuadro de las etapas superiores, incluyendo la fila de $f$ si corresponde. Si $K$ acota los paquetes iniciales, la agrupación de todos los que contienen $B$ requiere a lo sumo $b$ paquetes. Al añadir paquetes con alguna $C$ se necesitan a lo sumo otros $b$ para alcanzar $b$ letras de $C$ o agotarlas. Si quedan fuera un número impar de letras $C$, existe al menos un paquete externo de paridad impar. Al agregarlo, el resto de paquetes con cantidad impar de $C$ se puede reunir por parejas.

Se puede tomar $K'=(2M+1)K$ antes de elegir los grupos de anclas y $k_{\rm TT}=rK'$ para los paquetes agrupados. La agrupación central y los paquetes que contienen letras excepcionales excluyen solo una cantidad acotada de candidatos. Los otros paquetes contienen un número par de $C$ y ninguna $B$. Cualquier agrupación posterior conserva esa paridad. Las reservas de TT siguen siendo abundantes para cada clase superior. La constante $M$ ya estaba fijada antes de elegir $K'$ y el número de pasos orientados, de modo que el nuevo umbral depende solo de $r$.

La fila superior exigida puede estar prescrita con sus parejas concretas. En la agrupación central se asigna cada pareja de esa fila a una posición de su mismo tipo después de las aperturas. Se asignan las sueltas a posiciones de su color. No hay que trasladar ninguna pareja a otro paquete agrupado. El orden interior de la agrupación central se puede cambiar en las primeras preparaciones de TT. Los tramos externos conservan los órdenes prescritos. Las letras inferiores de las anclas son sueltas en la primera fila superior y quedan disponibles para la extracción posterior. El empalme con $B$ no las vuelve a usar dentro de esa misma fila.

## 7. Serie y extremos de rango bajo

La fila $R_0$ consta de unos y doses en unidades de $\gamma$. Si $C$ tiene rango tres, la proyección del ideal inicial dilatado cumple $\lfloor z/\gamma\rfloor+\lfloor y/\gamma\rfloor\le c-3$. Esto deja dos enteros consecutivos posibles para el corte, uno de los cuales debe aparecer. Si $C$ tiene rango menor la base es vacía. Se cuenta cada soporte generador genérico con algún punto exterior a $C$ por su último punto exterior. La contribución de la fila abierta requiere dos puntos anteriores distintos y es cero cuando no los hay. La cuenta vale también para $b=1$ o $c=1$.

Las correcciones de las filas de $B$ dan exactamente $BBC,BCC,BBB$. Las de la clase 3 y siguientes las paga TT, y las de $f$ se reservaron para su propia fila. Las rectas largas quedan íntegramente en $C$. Las ventanas incluidas las dos de frontera permiten el pegado por losas con pureza. Así se obtiene la conclusión en el alcance declarado, sin dependencia del tamaño relativo de $B,C$ ni de las razones de pesos.
