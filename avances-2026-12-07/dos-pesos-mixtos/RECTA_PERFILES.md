# Una recta de pesos arbitrarios con pares y ternas exteriores

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres. Sea $T$ una recta y $Q=N\setminus T$.
Los $n$ puntos de $Q$ tienen peso común $w$.
Cada punto $p$ de $T$ tiene un peso propio $a_p$.
Todos los pesos son enteros positivos.
Las rectas por $p$ distintas de $T$ parten $Q$ en grupos, sus **rayos**.
Pedimos que cada rayo tenga a lo sumo tres puntos.
Las rectas enteramente en $Q$ pueden tener cualquier tamaño.

Escribimos $t_p$ para la cantidad de ternas y $b_p$ para la cantidad de pares de la partición por $p$.
El perfil de $p$ es $(t_p,t_p+b_p)$.
Dos perfiles son comparables si uno es menor o igual al otro en ambas coordenadas.
Una cadena es una lista de perfiles no decreciente en ambas coordenadas.
Llamamos liviano a $p$ si $a_p<w$.

**Teorema.** El vector $h$ del dual de la expansión ponderada de $N$ es una O-sucesión pura si vale al menos una de estas dos condiciones.

1. Los perfiles de los livianos forman una cadena en algún orden.
2. Los perfiles de todos los puntos de $T$ se reparten en a lo sumo dos cadenas.

No se acotan la cantidad de pesos ni sus razones.
En particular basta tener a lo sumo un liviano.
También basta que entre los livianos no haya pares o no haya ternas.
Por la segunda condición basta que en $T$ aparezcan a lo sumo dos valores distintos de $t_p$.

**Corolario.** Con $n\le7$ y rayos de tamaño a lo sumo tres el resultado vale para todos los pesos de $T$.

*Prueba.* Ordenamos por $t$ creciente y en empates por $t+b$ creciente.
Si tres segundas coordenadas en ese orden fueran estrictamente decrecientes, sus primeras coordenadas crecerían estrictamente.
La última sería al menos dos. Por tanto la última segunda coordenada también sería al menos dos, y la inicial al menos cuatro.
Pero $2(t+b)\le3t+2b\le n$.
Asignamos a cada punto la longitud, uno o dos, de la mayor subsucesión estrictamente decreciente de segundas coordenadas que termina allí.
Dos puntos con la misma longitud están en orden no decreciente en ambas coordenadas.
De lo contrario el segundo prolongaría la subsucesión del primero. Son las dos cadenas pedidas. $\square$

El [resultado de exteriores iguales en posición general](../iguales/RESULTADO.md) da la Conjetura A literal cuando $Q$ no tiene ternas colineales.
Acá se prueba Stanley.
La prueba combina el [pegado con perfiles variables](../h-salto/REVISION_SUBSISTEMA.md) con el [Lema de Dos Caras](TRES_MAS_UNO.md).
Solo se requieren omisiones. No hace falta el control finito de F′.

## 2. Dos listas

Cada punto de $T$ recibe una composición $P$ de $n$ con los tamaños de sus rayos.
Sea $e_P(j)$ el primer extremo de parte estrictamente mayor que $j$, incluido el extremo final $n$, para $0\le j<n$.
Dentro de cada lista queremos que de $P$ a $P'$ con punto de llegada $p'$ valga
$$
 w(e_P(j)-e_{P'}(j))\le a_{p'}\qquad(0\le j<n). \tag{1}
$$
Escribimos $q_1,q_2$ para las cantidades de ternas de los últimos puntos de las listas.
Se permite la segunda lista vacía con $q_2=0$.

**Refinamiento.** Supongamos $(t,t+b)\le(t',t'+b')$.
Dada la composición de llegada, se la puede refinar para obtener la de salida.
Conservamos $t$ de los treses.
Cada uno de los $t'-t$ restantes se divide en $(2,1)$ o $(1,1,1)$.
Los $b'$ doses se conservan o se dividen en unos.
Hay $t'-t+b'\ge b$ lugares para formar exactamente $b$ doses.
En un refinamiento se conservan todos los extremos de llegada.
Así $e_P(j)\le e_{P'}(j)$.
En particular podemos fijar la composición final de una cadena y construir hacia atrás.

**Peso de llegada al menos $w$.** Si $t\le t'$, ponemos los treses al principio en ambas composiciones.
Los primeros $t$ coinciden.
Fuera de ellos $e_P(j)\le j+2$ y $e_{P'}(j)\ge j+1$.
Esto da (1).
La misma regla vale si ambas composiciones empiezan con un tramo de suma dos antes de los treses.
En ese tramo todos los saltos son de a lo sumo uno.

**Primera condición.** En la lista 1 ponemos los livianos ordenados por perfil.
Sea $t_0$ la cantidad de ternas del último, o cero si no hay livianos.
Añadimos los demás puntos con $t_p\ge t_0$, por $t_p$ creciente.
La lista 2 contiene los restantes, por $t_p$ creciente.
Solo entran en ella puntos de peso al menos $w$ y con $t_p<t_0$.
Por tanto $q_2=0$ o $q_2\le\lfloor n/3\rfloor-1$.
En la lista 1 ponemos los treses al principio desde el último liviano inclusive, o en toda la lista si no hay livianos.
En la parte anterior usamos refinamiento.
En la lista 2 podemos elegir para todos un tramo inicial de suma $\sigma=0$ o $2$ y a continuación todos los treses.
Si $\sigma=2$ hay espacio porque $n-3t_p\ge3$.
Usamos un dos si lo hay, o dos unos.
Ambas listas cumplen (1).

**Segunda condición.** Usamos las dos cadenas.
Si solo hay una cadena la tomamos como primera. Para dos cadenas no vacías procedemos así.
Si solo una termina en $\lfloor n/3\rfloor$ ternas, la tomamos como lista 1.
Si ambas terminan así, elegimos como lista 1 aquella donde el primer perfil con ese máximo tiene menos pares, desempatando libremente.
Pasamos a ella todos los perfiles de la otra con esa cantidad máxima de ternas.
Reordenamos el tramo de máximo por pares crecientes.
El perfil anterior sigue dominado por el primero del tramo porque su mínimo no cambió.
La segunda lista queda vacía o termina con menos ternas.
En todos los casos $q_2=0$ o $q_2\le\lfloor n/3\rfloor-1$.
Elegimos la composición final de la primera con los treses al principio.
Para la segunda con $q_2>0$ podemos elegir los treses después de un tramo de suma $\sigma=0$ o $2$.
En cada lista refinamos hacia atrás.

**La pieza de $Q$.** Si $Q$ tiene rango menor que tres, es vacía. Usamos $\sigma=0$.
De lo contrario, los rayos de tres puntos son ternas de $Q$.
Dos ternas de centros distintos de $T$ no pueden coincidir, pues dos puntos de $Q$ determinan una única recta que corta a $T$ en a lo sumo un punto.
Así $q_1+q_2\le L_3(Q)$.
Si ambas cantidades son cero, sirve cualquier ideal de [D′](../../continuacion-2026-11-27/informe.md), incluso para $n=3$.
Si alguna es positiva, $n\ge4$.
El Lema 3 de [TRES_MAS_UNO, §2.1](TRES_MAS_UNO.md) da un ideal unitario puro de la serie del dual de $Q$ que omite
$$
 (j,n-3-j,0)\quad(j=3t,\ 0\le t<q_1),\qquad
 (j,0,n-3-j)\quad(j=3t+\sigma,\ 0\le t<q_2).
$$
El lema decide $\sigma$. Las listas admiten esa elección.
Dilatamos el ideal por $w$ y lo llamamos $G_Q$.

## 3. El pegado

Sean $W=nw$, $A_1,A_2$ las masas de las listas y $A=A_1+A_2$.
Para una de las listas, de masa $D$, sean $p_i$ sus puntos en orden, $s_i$ las sumas parciales de sus pesos y $s_0=0$.
Para $jw\le x<(j+1)w$ ponemos
$$f_i(x)=w(n-e_{P_i}(j)).$$
Definimos un conjunto $Z$ de puntos $(x,y,z)$ por
$$
 0\le x<W,\qquad s_{i-1}\le z<s_i,\qquad 0\le y<f_i(x)+D-s_i.
$$
Con la segunda lista vacía tomamos $Z_2$ vacío.
El ideal propuesto es la unión disjunta de

- la caja $[0,W)\times[0,A_2)\times[0,A_1)$,
- $Z_1+A_2e_y$,
- $Z_2$ con $y,z$ intercambiadas y trasladado por $A_1e_z$,
- $G_Q+A_2e_y+A_1e_z$.

**Cierre.** Dentro de cada $Z$ la monotonía en $x$ es inmediata.
La de $z$ es (1).
Los descensos desde los dos brazos a través de su traslación caen en la caja.
Para pasar desde $G_Q$ al primer brazo, un punto unitario $(j,y,0)$ cumple $y\le n-3-j$.
Para que su bloque dilatado quepa basta $y+1\le n-e_P(j)$, con $P$ la composición final.
Solo puede fallar si $e_P(j)=j+3$ e $y=n-3-j$.
La unidad correspondiente es precisamente una de las omitidas.
Para el segundo brazo vale la misma cuenta intercambiando las caras.
Si $A_2=0$ no hay descenso hacia ese brazo.

**Pureza.** Un maximal de un brazo está al final de su tramo en $z$ antes del intercambio.
También está arriba en $y$ y al final de una parte en $x$.
En efecto, de lo contrario puede avanzar en esa parte.
Esto incluye el caso $f_i(x)=0$, cuando debe llegar hasta $x=W-1$.
Así $x+f_i(x)=W-1$.
Su grado antes del traslado es $W+D-3$, y después $W+A-3$.
El mismo grado tienen la esquina de la caja si existe y los maximales de la pieza de $Q$.

**Serie.** Usamos la variable $u$ y $[a]=1+\cdots+u^{a-1}$, con $[0]=0$.
Sea $J_i$ la escalera de los pesos individuales de la lista $i$ y $J$ la de la concatenación.
Sea $E_p$ la escalera de los rayos de $p$ con longitudes multiplicadas por $w$.
Las series de escaleras vacías valen cero.
Al sumar los intervalos en $y$ como en el [pegado por soportes](../h-salto/REVISION_SUBSISTEMA.md), la serie del brazo sin traslado es
$$
 [W]H_{J_i}+\sum_{p\text{ de la lista }i} u^{A_i-a_p}[a_p]H_{E_p}.
$$
Por descomposición en franjas,
$$
 H_J=[A_1][A_2]+u^{A_2}H_{J_1}+u^{A_1}H_{J_2}.
$$
La caja y las tres piezas trasladadas dan entonces
$$
 u^A H_Q+[W]H_J+\sum_{p\in T}u^{A-a_p}[a_p]H_{E_p}.
$$
Aquí $H_Q$ es la serie de $G_Q$.
Es la serie pedida por la clasificación de los soportes generadores según toquen cero, al menos dos o exactamente un punto de $T$.
Con dos o más necesitan y les basta algún punto de $Q$.
Con uno necesitan y les basta tocar dos rayos distintos.
La identidad vale también para $n=1$ y para $Q$ colineal. $\square$

## 4. Por qué separar las listas

**Intento fallido.** Si $a_{p'}<w$, la integridad en (1) obliga a que $P$ refine $P'$.
En efecto, se evalúa en la posición anterior a cada extremo de llegada.
La comparabilidad de perfiles es necesaria para ese refinamiento.

En seis exteriores tomemos las ternas $123,456$ por un punto de la recta y los pares $14,25,36$ por el otro.
Completamos los pares restantes con rectas de dos puntos.
Es un espacio lineal. Con $w=3$ y pesos $1,3$ en ese orden, una lista sola falla.
El paso de las ternas a los pares en $j=3$ tiene extremos $6,4$ y pide un salto de 6, superior a 3.
El paso inverso en $j=2$ tiene extremos $4,3$ y pide 3, superior a 1.
Las composiciones son forzosas.
La primera propuesta intentaba intercalar un uno después de cada dos.
Faltan unos. Las dos listas separan esos puntos.

## 5. Límite del método

Con ocho exteriores de peso cuatro tomemos tres puntos de $T$ de pesos uno, dos y tres.
Sus rayos de tamaño mayor que uno son, respectivamente,

- $14,25,36,78$,
- $157,24,38$,
- $123,456$.

Los quince pares exteriores usados son distintos.
Agregamos los rayos unitarios faltantes y completamos los pares sueltos.
Los tres perfiles $(0,4),(1,3),(2,2)$ son incomparables dos a dos.
Como todos los centros son livianos, (1) exigiría un refinamiento en cada paso.
Cada lista admite un solo centro. Dos listas no alcanzan.
Esto limita la regla (1) aplicada a los perfiles dados.
El ejemplo no refuta Stanley ni excluye otras alturas.

## 6. Revisión

La [revisión del orden](REVISION_RECTA_PERFILES_ORDEN.md) detectó el fallo de la primera versión y propuso separar las listas.
Una [revisión independiente](REVISION_RECTA_PERFILES.md) cubre la nueva prueba, el corolario, la obstrucción y 22 ideales completos.
Un [segundo control](CONTROL_RECTA_PERFILES.md) calcula los independientes por copias y verifica 26 ideales completos.
Estos ejemplos son comprobaciones. El teorema se prueba a mano.
