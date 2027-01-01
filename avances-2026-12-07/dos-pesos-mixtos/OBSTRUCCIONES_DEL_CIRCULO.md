# Automorfismos del círculo y obstrucciones a la inserción por cortes

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Las etiquetas posibles

Sea $Z_m$ la geometría de [Mosaicos de rombos](MOSAICOS_DE_ROMBOS.md), MHRX2,
sobre los residuos módulo $m\ge4$.
Las rectas largas son todas las ternas de puntos distintos de suma cero.

**Lema candidato OBCCX1.** Para $m\ge10$ toda función $f$ de los residuos
en un grupo abeliano que sume cero en las ternas de $Z_m$ tiene la forma
$$
                   f(x)=t+xu,\qquad 3t=0,\quad mu=0 .
$$
En particular sus automorfismos son exactamente los afines con $u$ unidad y $3t=0$.
Esta conclusión sobre los automorfismos vale también para ocho.
En los tamaños cuatro, cinco, seis, siete y nueve existen automorfismos adicionales.

Para probarlo comparemos las diferencias $f(x+1)-f(x)$.
Vinculemos $x,y$ si en cada una de las dos listas
$$
                (x+1,y,-1-x-y),\qquad(x,y+1,-1-x-y)
$$
los tres residuos son distintos.
Entonces las diferencias correspondientes son iguales al restar las dos identidades.
Para cada $x$ solo quedan excluidos los $y$ de las condiciones
$$
      y=x\pm1,\quad y=-2x-2,\quad y=-2x-1,\quad
      2y=-1-x,\quad 2y=-2-x .
$$
Las dos últimas juntas excluyen solo dos residuos, también con módulo par.
Con al menos trece residuos, cualesquiera dos puntos tienen un vecino común,
admitiendo vínculos de un punto consigo mismo.
En los tres tamaños restantes bastan los vínculos de la tabla.
Cada entrada indica segundos extremos suficientes para el primero de su columna.

| $m$ | 0 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|
| 10 | 2,3,5,6,7 | 9 | 1 | | 4,8 |
| 11 | 2,3,4,6,7,8 | 10 | 1,5 | 9 | |
| 12 | 2,3,4,6,7,8,9 | 5,11 | 1 | 10 | |

Así todas las diferencias valen $u$ y $mu=0$ por periodicidad.
La ecuación de cualquier terna impone $3t=0$ para $t=f(0)$.
La recíproca es inmediata y la biyección sobre los residuos exige $u$ unidad.

En ocho las ternas son
$017,026,035,125,134,367,457$.
Los puntos de grado dos son $2,4,6$.
La única terna que contiene dos de ellos es $026$.
Quedan fijos cero y cuatro, y los impares se permutan entre sí.
Tras multiplicar por una unidad podemos fijar uno.
Se fijan sucesivamente siete, tres, cinco, dos y seis por las ternas anteriores.
Esto prueba la afirmación para ocho.

En los otros tamaños las siguientes listas de imágenes, desde cero, se comprueban por sustitución.

| $m$ | Imágenes de los residuos |
|---|---|
| 4 | 1,0,2,3 |
| 5 | 0,1,3,2,4 |
| 6 | 0,2,1,3,5,4 |
| 7 | 0,1,4,5,2,3,6 |
| 9 | 0,1,5,6,7,2,3,4,8 |

Las diferencias no son constantes. $\square$

## 2. Dos emparejamientos y pesos casi iguales

Usamos [Dos puntos completan el círculo](STEINER_DESDE_EL_CIRCULO.md), STMCX1.
Sea $m=6h+1$, $h\ge1$.
En esta sección **solo** estudiamos sus cortes en el núcleo de tamaño $m$.
Permitimos cualquier automorfismo de $Z_m$, orden de parejas y orientación de los dos lados.

**Proposición candidata OBCCX2.**
Hay pesos enteros positivos mutuamente distintos y tan cercanos en razón como se quiera
que impiden satisfacer STMCX1 simultáneamente en los dos lados,
cualesquiera sean los emparejamientos perfectos admisibles.
La imposibilidad de los cortes vale incluso con parejas arbitrarias que cubran
una vez cada residuo no nulo en cada lado, sin restricciones de incidencia.
Para $h\ge2$ hay además una elección que impide incluso un solo lado.
Estas obstrucciones persisten bajo perturbaciones suficientemente pequeñas.

### Una obstrucción simultánea

Escribamos los pesos como $C+\delta_x$, con $|\delta_x|<C/(4m)$.
En las sumas de subconjuntos la comparación estricta de cardinalidades se conserva.
Para cualquier $r$ impar, $1\le r\le 2h-1$,
los dos intervalos del mismo grupo exigen un prefijo con $3r-1$ individuos.
En efecto, sus extremos corresponden a cardinalidades
$(3r-2,3r-1)$ y $(3r-1,3r)$ y todo prefijo usa un número par de individuos.
Solo hay un prefijo de ese tamaño.
Por tanto hace falta $b_r\le c_r$ en la notación de STMCX1.

Tomemos desviaciones distintas con $\delta_{-x}=-\delta_x$.
Por ejemplo usemos los representantes entre $-3h$ y $3h$ con $C$ suficientemente grande.
Cualquier automorfismo $f$ del núcleo conserva el cero y los opuestos.
En efecto, el cero es el único punto sin parejas ordinarias y cada terna por él une opuestos.
Por lo tanto los dos lados en $r=1$ exigen
$$
              w_{f(2)}\le w_{f(-1)},\qquad w_{f(-2)}\le w_{f(1)} .
$$
Ambas sumas de pesos, izquierda y derecha, valen $2C$.
Las dos desigualdades darían igualdad de pesos distintos, imposible.

### Un solo lado si $h\ge2$

Para $a\ne0$ usemos su valor absoluto reducido $|a|_m$ entre uno y $3h$.
Pongamos
$$
              X(a)=
              \begin{cases}
                m & |a|_m=1,\\
                |a|_m & |a|_m>1 .
              \end{cases}
$$
Usemos desviaciones $3X(a)+1$ o $3X(a)-1$, según el signo del representante.
Tomemos $\delta_0=0$.

Por OBCCX1 la orientación y el automorfismo se absorben en una unidad $u$.
Basta encontrar un $r$ impar entre uno y $2h-1$ con
$$
                         X(ru)<X(2ru).
$$
Así el peso de $-ru$ es menor que el de $2ru$, contra la condición necesaria.

Si $2\le|u|_m\le2h$, el doble reducido es estrictamente mayor y usamos $r=1$.
Si $|u|_m=1$, usemos $r=3$, permitido porque $h\ge2$.
Si $|u|_m=3h$, el doble reducido es uno y otra vez vale $r=1$.

En los demás casos $d=m-2|u|_m$ es impar entre tres y $2h-1$.
Tomemos el menor impar positivo $r$ con $rd\ge2h+1$.
Se tiene $r\le2h-1$ porque $3(2h-1)\ge2h+1$.
Por minimalidad y paridad,
$$
                  rd\le 2h-1+2d\le6h-3 .
$$
Por tanto $2\le|ru|_m=(m-rd)/2\le2h$.
Esto termina el argumento.
En ambas construcciones, aumentar $C$ hace que las razones se acerquen a uno.
Las contradicciones usan desigualdades estrictas entre un número finito de sumas.
Se conservan en un entorno abierto. $\square$

## 3. Un punto nuevo en múltiplos impares de tres

Sea $m=3k$ con $k$ impar y $k\ge5$.
Tomemos un emparejamiento de parejas ordinarias de $Z_m$.
Al insertar un punto nuevo, sus rayos sobre el núcleo son esas parejas y las letras sueltas.
En cada lado pedimos que cada sitio del mosaico admita un corte de esa lista
según la proyección de STMCX1, §2.

**Proposición candidata OBCCX3.**
Si el emparejamiento tiene al menos $k$ parejas, hay pesos que impiden la inserción
para todos los órdenes de rayos, lados y automorfismos del núcleo.
En cambio hay un emparejamiento de $k-1$ parejas que funciona para todos los pesos.
Esa cantidad coincide con la diferencia de las cotas de MHRX2 en tamaños $m+1$ y $m$.

### Datos del borde

Basta considerar el lado de $m e_0$ a $m e_1$.
Los demás y sus lecturas inversas se obtienen sumando múltiplos de $k$ a las etiquetas
y cambiando el signo.
En esta lectura usamos la coordenada uno creciente y el intervalo $[v_1,N-v_0]$
para el sitio $v$, con $N$ la masa del núcleo.

La lista de etiquetas empieza en $k$.
Sigue con $k-1$ grupos
$$
             A_r=k-2r+1,\quad B_r=k-2r,\quad C_r=k+r
                       \qquad (1\le r<k)
$$
y acaba en $A_k=1-k$ y $-k$.
Dentro de cada grupo se admiten ambos órdenes de $B_r,C_r$ tras $A_r$.

En efecto, las marcas del lado tienen coordenada uno igual a $3r$.
En los trapecios llevan etiqueta $C_r$ por la fórmula de borde de MHRX1.
Las marcas interiores contiguas al tramo anterior y a la base menor son respectivamente
$$
          (m-3r+1,3r-2,1),\qquad(m-3r-1,3r-1,2).
$$
La fórmula interior de MHRX1 en la dirección dos da $A_r,B_r$ respectivamente.
Tras el último trapecio se obtiene $A_k$ por la primera fórmula con $r=k$.
Sean $P_r$ las masas acumuladas hasta $A_r$ incluido.
Los dos vértices interiores de la base menor imponen los intervalos
$$
              [P_r,P_r+w_{C_r}],\qquad
              [P_r+w_{B_r},P_r+w_{B_r}+w_{C_r}].                     \tag{1}
$$
Es la cuenta de longitudes de STMCX1, §2.
Estos son todos los vértices interiores no marcados con coordenada dos igual a uno.
En efecto en esa capa las marcas tienen coordenada uno congruente con uno módulo tres.
El descenso del mismo apartado reduce todos los demás sitios a estos.

Las parejas $B_r,C_r$ son ordinarias porque $B_r=-2C_r$.
Al unirlas los extremos exteriores de (1) siguen siendo cortes.
Esto da la afirmación positiva.

### La obstrucción

Cada pareja ordinaria tiene un único origen $x$ y es $\{x,-2x\}$, con $3x\ne0$.
Su origen no es múltiplo de $k$.
Dos de al menos $k$ parejas tienen orígenes congruentes módulo $k$.
Llamémoslas $E,F$.
Esa congruencia se conserva bajo todos los automorfismos por OBCCX1.
En efecto $x\mapsto ux+t$ conserva también el papel de origen porque $3t=0$.

Asignemos peso $V=10m$ a ambos extremos de $F$, peso $U=10V$ a ambos de $E$
y peso uno a los demás.
Un prefijo de rayos contiene cero o dos extremos de cada pareja especial.

Consideremos una de las dos parejas cuyo origen no sea ningún $C_i$.
Por reflexión podemos suponer que el origen es un entero $i$ entre uno y $k-1$.
En efecto, los otros orígenes posibles son sus opuestos.
El origen está en el grupo $r=\lceil(k-i)/2\rceil$, como $A_r$ o $B_r$.

* Si $2i<k$, su compañero es $A_s$ con $s=(k+1)/2+i$.
* Si $2i>k$, su compañero es $C_s$ con $s=2(k-i)$.

En ambos casos $s>r$.
Para cada $r\le j<s$ el extremo izquierdo del segundo intervalo de (1)
incluye el origen y excluye a su compañero.
Además $C_j$ no pertenece a esta pareja.
Si $E$ fuera esa pareja, el intervalo no podría contener ningún corte.
En efecto todo el intervalo está entre $U$ y $U+2V+m$,
mientras los cortes están a lo sumo en $2V+m$ o al menos en $2U$.

Debe ser entonces $E=\{C_l,B_l\}$ para cierto $l$.
La congruencia obliga al origen de $F$ a estar fuera de los $C_j$.
Tras la reflexión que lo hace positivo, ese origen es $i=l$.
Apliquemos el mismo argumento a $F$ eligiendo $j\ne i$.
Se puede porque si $2i<k$ hay al menos dos índices entre $r$ y $s-1$.
Si $2i>k$, hay también al menos dos salvo para $k-i=1$.
En esa excepción $r=1$, $s=2$, $i=k-1\ne1$.

El intervalo elegido no usa un extremo de $E$ como margen.
Su extremo izquierdo cuenta cero o dos extremos de $E$ y exactamente uno de $F$.
Por ello el intervalo está contenido en $[D+V,D+V+m]$,
donde $D$ es cero o $2U$.
Ningún corte de rayos tiene ese valor, porque solo puede usar cero o dos pesos $V$
y las otras letras aportan menos de $m$.
Esto prueba OBCCX3. $\square$

## 4. Invariancia al ampliar el denominador

**Proposición candidata OBCCX4.**
Para $m\ge10$, toda asignación inyectiva de etiquetas en $\mathbb Z/M$
que cumpla las ecuaciones de MHRX1 para el núcleo $Z_m$ da,
al suprimir las etiquetas ajenas, el mismo conjunto de sitios que alguna
asignación en $\mathbb Z/m$, salvo rotación de los ejes.
Usamos en ambos casos la construcción modular de MHRX1, con pesos positivos arbitrarios
en el núcleo y todas sus ternas.
Se admiten las dos elecciones de triángulo en cada trapecio.
Podemos deshacer hexágonos ajenos antes de anular los pesos.

Por OBCCX1, la asignación es $t+xu$, con $3t=0$ y $u$ de orden $m$.
Así $M=dm$ y $u$ es $d$ por una unidad módulo $m$.
La unidad se absorbe en el etiquetado del núcleo pequeño.
Si $t\ne0$, el número $M$ es múltiplo de tres.
Rotar los ejes conserva las marcas y suma o resta $M/3$ en las etiquetas del borde.
Así se absorbe $t$.
Queda comparar $x$ con $dx$.
La comparación que sigue vale para todo $m\ge4$.

### Desde la esquina de coordenada dos máxima

Empecemos por los mosaicos completos.
Cada marca $v$ de $T_m$ da la marca $dv$ en $T_M$.
Las etiquetas en las marcas del borde y las tres de cada hexágono
se multiplican por $d$ según las fórmulas de MHRX1.
Después de asignar peso cero a las etiquetas que no sean múltiplos de $d$,
la esquina $M e_2$ y su triángulo se sitúan exactamente como los de $m e_2$,
pues ambos triángulos llevan etiqueta cero.

Desde $m e_2$ hacia $m e_1$, el trapecio de coordenada uno $3r$,
con $0<3r<m$, lleva la etiqueta $-r$.
El segmento anterior a la base mayor lleva $2r-1$, y la base menor $2r$.
En efecto, las marcas vecinas son $(1,3r-2,m-3r+1)$ y $(2,3r-1,m-3r-1)$.
La segunda puede ser exterior cuando $m=3r+1$, dando también $2r$
como en STMCX1, §2.
Al llegar al inicio de esa base mayor se han recorrido en el borde los segmentos
de etiquetas cero, $1,\ldots,2r-1$ y $-1,\ldots,-(r-1)$ en algún orden.

En el mosaico grande usamos $dr$ en lugar de $r$.
Entre las etiquetas anteriores al trapecio de $3dr$, las que conservan peso
son precisamente las anteriores al de $3r$ multiplicadas por $d$.
Las bases y los lados oblicuos del trapecio quedan entonces en posiciones idénticas,
pues intervienen las mismas dos longitudes.
Esta comparación no exige que coincida el orden de los dos segmentos en la base mayor.
El intercambio de coordenadas cero y uno cambia el signo de las etiquetas.
Con ello quedan situados los trapecios de ambos lados adyacentes a la esquina.

### Propagación por las marcas

Desde una marca interior $v$, avancemos por marcas con paso
$a=2e_2-e_0-e_1$ hasta uno de los dos lados considerados.
Dos marcas sucesivas $v,v+a$ comparten un lado de sus piezas
perpendicular al eje dos, de etiqueta $b_2$ del hexágono de $v$.
Cuando la segunda marca es de borde, ese lado pertenece al triángulo de la esquina
o es uno de los lados oblicuos del trapecio.

Entre $dv$ y $d(v+a)$ las marcas $dv+ja$, $1\le j<d$, son interiores.
Sus etiquetas en las tres direcciones, según la fórmula de MHRX1, son
$$
                   d b_0-j,\quad d b_1+j,\quad d b_2 .
$$
Por tanto los dos lados de etiqueta $d b_2$ de cada hexágono intermedio
se identifican al anular las etiquetas ajenas.
Los demás lados tienen longitud cero.
El segmento compartido se conserva así de extremo a extremo de la cadena.
Partiendo del borde hacia $v$ queda fijado un lado de cada hexágono
correspondiente a una marca pequeña.
Sus otras longitudes y sus direcciones coinciden en las dos construcciones,
así que sus seis vértices quedan en las mismas posiciones.

Todo vértice interior del mosaico pequeño es vecino de alguna marca interior.
En efecto no está marcado y, como $m\ge4$, alguna coordenada es al menos dos.
Al disminuirla en uno y aumentar una de las otras dos, un candidato es una marca
y ambos siguen en el interior.
Así todo sitio pequeño aparece en el mosaico grande tras la supresión.
Deshacer hexágonos ajenos no cambia la posición de los vértices anteriores.
Por MHRX1 ambos conjuntos de sitios certifican el mismo vector,
y en particular tienen la misma cardinalidad por el coeficiente del último grado.
Por inclusión son iguales. $\square$

En particular, ampliar el denominador conservando el núcleo completo
no evita OBCCX3 ni los límites de OBCCX2 al usar los dos lados correspondientes
a la etiqueta cero para $m\ge10$.
Las obstrucciones se refieren al uso de estos mosaicos y estas inserciones.
No son contraejemplos a Stanley.

## 5. Ensayos auxiliares

El [programa](obstrucciones_del_circulo.py) requiere Python 3.10 o posterior con
aserciones activas, y la [reconstrucción de mosaicos](revision_mosaicos_de_rombos/revision.py)
de mi revisión de MHRX.
El [registro](obstrucciones_del_circulo.log) se obtuvo ejecutando

~~~sh
python3 -B obstrucciones_del_circulo.py
~~~

* Para los seis tamaños de cuatro a nueve enumeré todas las permutaciones.
  Los órdenes de los grupos de automorfismos fueron $6,8,24,12,4,36$ respectivamente.
  Verifiqué los ejemplos no afines, la tabla del §1 y la conexión del grafo hasta tamaño 120.
* Para $1\le h\le300$ controlé las desigualdades de la primera obstrucción del §2
  en 247 530 automorfismos, incluidos los no afines de siete.
  Desde $h=2$ verifiqué la segunda obstrucción en las 247 518 unidades.
* Para $k$ impar entre cinco y 61 recorrí los 5460 pares ordenados de parejas
  disjuntas de orígenes congruentes del §3, en un lado fijo.
  Cada vez algún intervalo evitó incluso el conjunto de cortes que admite
  abrir todas las parejas restantes y ordenar arbitrariamente.
  También comprobé los cortes de las $k-1$ parejas de la afirmación positiva
  bajo esas asignaciones de pesos.
* Para $4\le m\le30$ y $d=2,3,4$ comparé los sitios por sus asignaciones de etiquetas
  en las 81 reducciones, con un total de 8100 sitios tras eliminar repeticiones
  dentro de cada ensayo.
  Se mantuvieron todos los hexágonos y se tomaron elecciones pseudoaleatorias
  en los trapecios.
  En los tamaños múltiplos de tres desde quince hasta treinta verifiqué además
  78 intervalos del §3 con potencias de dos como pesos.
  Para $k$ par en ese último ensayo solo se usó la fórmula de los intervalos.
