# Un punto pesado: torres sobre diseños transversales

Fecha: 28 de noviembre de 2026. Revisión: solo IA y cómputo. Falta revisión humana.

## Resumen

- Probamos la conjetura para todo diseño transversal con su centro pesado (teorema 3).
- El peso del centro es arbitrario. Los demás puntos pesan uno.
- La familia está en el régimen crítico de `ESCALA_CRITICA.md`: rayos y rectas exteriores de orden $\sqrt W$.
- Cinco criterios previos fallan en infinitos casos de la familia (sección 5).
- El caso general de un punto pesado sigue abierto (sección 6).

## 1. Notación y hechos previos

$N$ es una matroide de rango 3 sin lazos. Un punto $p$ tiene peso $a\ge1$.
Los otros $W$ puntos pesan uno. $Q=N-p$ es simple.
Los rayos son las rectas por $p$. Sus tamaños sin $p$ son $g_1,\dots,g_t$.
Una recta exterior evita $p$. Escribimos $\ell=|L|$.
$P$ es la contracción por $p$. $E$ es la escalera de la composición $(g_1,\dots,g_t)$.
$H_X$ es el polinomio $h$ del dual de $X$.

Usamos tres hechos del informe `continuacion-2026-11-27/informe.md`.

- (F1) Sección 6.2, identidad (14): $H_{N(a)}=y^aH_Q+[a]_yH_P$, y $H_E=H_P$.
- (F2) Sección 4: $(1-y)^3H_Q=1-\sum_{L\subseteq Q}y^{W-|L|}+\alpha y^{W-1}+\beta y^W$.
  La suma recorre las rectas de $Q$ con al menos dos puntos.
- (F3) Sección 4: $(1-y)^2H_E=1-\sum_i y^{W-g_i}+(t-1)y^W$.

Una celda $(x,y)$ está en $E$ si $[y+1,W-x-1]$ contiene un corte interno.
Las esquinas de $E$ son $(W-l-1,l-1)$, una por corte interno $l$.

## 2. Pegado por marcas (versión autocontenida)

Este lema reescribe la proposición de `raiz/MARCAS.md`. Damos la prueba completa de la dirección usada.

Sea $U\subseteq E$ un conjunto de marcas que contiene todas las esquinas.
Para $x\in E$ sea $d(x)=\min\{|u|-|x|: u\in U,\ u\ge x\}$.
Pongamos $h(x)=W-2-|x|-d(x)$.

**Lema 0.** Supongamos, para todo $v\ge0$,
$$\#\{x\in E: d(x)=v\}=\sum_{L\text{ exterior}}(\ell-1-v)^+.\tag{M}$$
Entonces, para todo $a\ge1$, el conjunto
$$\Gamma_a=\big(E\times[0,a)\big)\cup\{(x,a+z):x\in E,\ 0\le z<h(x)\}$$
es un ideal de orden puro con función de Hilbert $H_{N(a)}$.

*Prueba.* Toda celda de $E$ está debajo de una esquina de grado $W-2$. Luego $d(x)\le W-2-|x|$ y $h\ge0$.

Paso 1: $h$ no crece. Una marca sobre $x+e_i$ también domina $x$.
Así $d(x)\le d(x+e_i)+1$. Resulta $h(x+e_i)\le h(x)$.
Entonces $\Gamma_a$ es cerrado por divisores.

Paso 2: pureza. Sea $u$ una marca con $|u|-|x|=d(x)$. Tomemos $x'$ en un camino monótono de $x$ a $u$.
Vale $d(x')\le|u|-|x'|$. También $d(x)\le d(x')+|x'|-|x|$. Luego $d(x')=d(x)-(|x'|-|x|)$ y $h(x')=h(x)$.
Sea $(x,a+z)$ maximal en la parte superior. Si $d(x)>0$, el primer paso $x'$ da $(x',a+z)\in\Gamma_a$. Absurdo.
Entonces $d(x)=0$, $z=h(x)-1$ y el grado es $|x|+a+W-3-|x|=W+a-3$.
Sea $(x,a-1)$ maximal en la parte inferior. Entonces $h(x)=0$ y $x$ es maximal en $E$.
Así $x$ es una esquina, de grado $W-2$, y el grado total es $W+a-3$.
Un elemento $(x,z)$ con $z<a-1$ nunca es maximal. Todo maximal tiene grado $W+a-3$.

Paso 3: función de Hilbert. Sumamos columnas:
$$(1-y)\sum_{(x,z)\,:\,z<h(x)}y^{|x|+z}=H_E-\sum_{x\in E}y^{W-2-d(x)}.$$
Por (M), la última suma vale $S(y)=\sum_{L}\sum_{v}(\ell-1-v)y^{W-2-v}=\sum_L y^{W-\ell}(1+2y+\cdots+(\ell-1)y^{\ell-2})$.
Definimos $T=H_P-(1-y)H_Q$. Mostramos $T=S$.
Por (F2) y (F3), $(1-y)^2T=\sum_{L\subseteq Q}y^{W-|L|}-\sum_i y^{W-g_i}+O(y^{W-1})$.
Un rayo con $g_i\ge2$ es una recta de $Q$. Sus dos términos se cancelan.
Un rayo unitario aporta grado $W-1$. Queda $(1-y)^2T=\sum_{L}y^{W-\ell}+O(y^{W-1})$, sobre las exteriores.
También $(1-y)^2S=\sum_L y^{W-\ell}(1-\ell y^{\ell-1}+(\ell-1)y^\ell)=\sum_Ly^{W-\ell}+O(y^{W-1})$.
$T$ y $S$ tienen grado a lo sumo $W-2$. Su diferencia $D$ cumple $(1-y)^2D=y^{W-1}(\alpha'+\beta'y)$.
El factor $(1-y)^2$ no divide a un binomio lineal no nulo. Luego $D=0$.
Así la parte superior tiene serie $y^a(H_E-T)/(1-y)=y^aH_Q$.
La parte inferior tiene serie $[a]_yH_E=[a]_yH_P$. Por (F1) la suma es $H_{N(a)}$. $\square$

## 3. Filas con marcas a la derecha

Las filas de $E$ son horizontales. La fila $y$ tiene ancho $W-l$, con $l$ el menor corte mayor que $y$.
Partimos cada fila en tramos consecutivos. Marcamos el extremo derecho de cada tramo.

**Lema 1.** Supongamos la regla de apoyo: toda marca de la fila $y+1$ en la columna $c$ tiene una marca de la fila $y$ en $c$ o en $c+1$.
Entonces $d(x,y)=e-x$, donde $e$ es el extremo derecho del tramo de $(x,y)$.
Las esquinas de $E$ quedan marcadas.

*Prueba.* Sea $e_s$ la menor columna $\ge x$ con marca en la fila $y+s$.
Afirmamos $e_s\ge e-s$. Vale para $s=0$.
Si la fila $y+s+1$ tuviera una marca $c\ge x$ con $c<e-s-1$, la fila $y+s$ tendría marca en $c$ o $c+1$.
Esa marca estaría en $[x,e-s)$, contra la hipótesis inductiva.
Toda marca $(c,y+s)\ge(x,y)$ cumple entonces $(c-x)+s\ge e-x$. La marca $(e,y)$ alcanza ese valor.
La celda final de la fila $l-1$ es la esquina $(W-l-1,l-1)$. Es extremo de tramo. $\square$

Un tramo de ancho $w$ aporta una celda a cada distancia $0,\dots,w-1$.
Una exterior de tamaño $\ell$ pide una celda a cada distancia de los anchos $1,\dots,\ell-1$.
Por tanto (M) equivale a esto: para cada $w\ge1$, hay exactamente
$$b_w=\#\{L\text{ exterior}:\ell\ge w+1\}$$
tramos de ancho $w$.

## 4. Torres y el teorema

### 4.1. Rayos iguales

Supongamos $g_1=\cdots=g_t=g$, con $t\ge2$. Entonces $W=tg$.
Los cortes son $g,2g,\dots,(t-1)g$. Las filas $y$ con $\lfloor y/g\rfloor=j-1$ tienen ancho $(t-j)g$, para $1\le j\le t-1$.
Dividimos cada fila en bloques de ancho $g$, en las columnas $[ag,(a+1)g)$.
El bloque $a$ existe en las filas con $j\le t-1-a$. Son $cg$ filas, con $c=t-1-a$.
Llamamos torre $c$ a esa columna de bloques, para $1\le c\le t-1$.

**Proposición 2 (torres).** Supongamos enteros $N_{w,c}\ge0$, con $1\le w\le g$ y $1\le c\le t-1$, tales que
$$\sum_w wN_{w,c}=g\quad\forall c,\qquad g\sum_c cN_{w,c}=b_w\quad\forall w.$$
Entonces todo peso $a\ge1$ de $p$ da un ideal puro para $H_{N(a)}$.

*Prueba.* En cada fila de la torre $c$ ponemos la misma composición del bloque: $N_{w,c}$ tramos de ancho $w$.
Todos los bordes de bloque son extremos de tramo.
Dos filas consecutivas tienen bloques idénticos en las columnas comunes.
La fila superior tiene igual o menor ancho. Sus marcas son un subconjunto de las de la fila inferior.
Vale la regla de apoyo. La torre $c$ aporta $cg\,N_{w,c}$ tramos de ancho $w$.
La segunda condición da exactamente $b_w$ tramos de cada ancho. Aplicamos el lema 1 y el lema 0. $\square$

### 4.2. El sistema entero

**Lema 3.** Sean $m\ge0$ y $g\ge m$. Existen enteros $N_{w,c}\ge0$, con $1\le w,c\le m$, tales que
$$\sum_c cN_{w,c}=g\ \ \forall w,\qquad \sum_w wN_{w,c}=g\ \ \forall c.$$

*Prueba.* Llamamos factible al par $(m,g)$. Si $(m,g_1)$ y $(m,g_2)$ son factibles, la suma de matrices prueba $(m,g_1+g_2)$.
Inducción en $m$. Con $m=0$ no hay condiciones. Con $m=1$ basta $N_{1,1}=g$.

Caso $g=m$. Ponemos $N_{w,m-w}=N_{w,w}=1$ para $1\le w\le m-1$, y $N_{m,m}=1$.
Si $w=m/2$, la entrada diagonal vale 2.
La fila $w<m$ suma $(m-w)+w=m$. La fila $m$ suma $m$.
La columna $c<m$ recibe $m-c$ de la fila $m-c$ y $c$ de la fila $c$. La columna $m$ recibe $m$.

Caso $m<g<2m$. Sea $r=g-m$, con $1\le r\le m-1$.
Para $w\in[r,m]$ vale $g-w\in[r,m]$. Ponemos $N_{w,g-w}=N_{w,w}=1$, sumando cuando coinciden.
La fila $w$ suma $(g-w)+w=g$. La columna $c\in[r,m]$ recibe $g-c$ de la fila $g-c$ y $c$ de la fila $c$.
Si $r\le1$ terminamos. Si $r\ge2$, faltan las filas y columnas de $[1,r-1]$.
Como $g\ge r-1$, el par $(r-1,g)$ es factible por inducción. Copiamos esa matriz en el bloque $[1,r-1]^2$.

Caso $g\ge2m$. Escribimos $g=m+(g-m)$ con $g-m\ge m$. La aditividad y la inducción en $g$ concluyen. $\square$

El programa `torres.py` implementa esta prueba literal y la controla para $m\le40$ y $m\le g\le4m+3$.

### 4.3. Diseños transversales

Un diseño transversal $TD(t,g)$ tiene $t$ grupos de $g$ puntos y bloques de $t$ puntos.
Cada bloque toma un punto de cada grupo. Cada par de puntos de grupos distintos está en un solo bloque.
Agregamos un centro $p$ y declaramos rectas a cada grupo con $p$ y a cada bloque.
Resulta un espacio lineal de rango 3. No se pide representación sobre un cuerpo.

**Teorema 3.** Sea $t\ge2$ y $g\ge\max(2,t-1)$. Así $Q$ tiene rango 3. Sea $N$ un $TD(t,g)$ con su centro $p$ de peso $a\ge1$ arbitrario.
Los demás puntos pesan uno. Entonces el vector $h$ de $N^*$ es una O-sucesión pura.

*Prueba.* Los rayos son los $t$ grupos, todos de tamaño $g$.
Las exteriores son los $g^2$ bloques, de tamaño $t$. Así $b_w=g^2$ para $1\le w\le t-1$, y $b_w=0$ después.
Tomamos $m=t-1\le g$ y la matriz del lema 3. Ponemos $N_{w,c}=0$ para $w>m$.
Entonces $\sum_w wN_{w,c}=g$ y $g\sum_c cN_{w,c}=g^2=b_w$. La proposición 2 concluye. $\square$

Observación. Para $t\ge3$, $g\ge t-1$ siempre vale: equivale a $t-2$ cuadrados latinos ortogonales de orden $g$, y hay a lo sumo $g-1$.
Ejemplos representables: $t$ rectas paralelas de $AG(2,q)$ con su punto del infinito, para $q$ potencia de primo y $t\le q$.

### 4.4. Control

`torres.py` construye la pared, las distancias por programación dinámica y el ideal tridimensional.
Compara cada ideal con el vector $h$ calculado por definición (`verificador.py`).
Usa conteo de generadores por rectas y, en casos chicos, enumeración de todos los subconjuntos.
Casos: $AG(2,q)$ con $q\in\{2,3,5,7\}$ y $2\le t\le q$; diseños latinos $TD(3,g)$ con $g\in\{2,4,6\}$; pesos $a\in\{1,2,3,7\}$.
También controla el histograma (M) para $2\le g\le22$ y $2\le t\le g+1$. [Registro](torres.log)

## 5. Qué agrega a lo previo

`familia_td.py` compara la familia $AG(2,q)$ con $t$ columnas contra cinco criterios previos.
Son el presupuesto del tablero de rayos, el criterio lateral, $H\le7$, $W\ge3H(H-1)$ y las franjas con divisor común.
También fallan allí, por tamaño, el tercer rayo hasta cinco, el rayo de $3W/7$ y la exterior de $3W/4$.
Para $(q,t)\in\{(11,9),(11,10),(13,10),(13,11),(13,12)\}$ los cinco fallan. [Registro](familia_td.log)
El teorema 3 los cubre. Para cada $q$ grande, los $t$ con $\max(8,q/3+1)<t<q$ quedan fuera de esos criterios conocidos por nosotros.
No revisamos todos los archivos previos. Algún otro resultado podría cubrir casos sueltos.
`ESCALA_CRITICA.md` cubre $g\ge K_1^2t$ con constante no explícita. El teorema 3 no depende de constantes.

## 6. Qué queda abierto

- El caso general de un punto pesado sigue abierto.
- La proposición 2 exige rayos de igual tamaño. Rayos desiguales cambian el ancho de las torres.
- La proposición 2 también exige que $g$ divida a cada $b_w$. Un diseño con un punto quitado ya no la cumple.
- El tablero de rayos (`raiz/TABLERO_DE_RAYOS.md`) no falló en 6.381 perfiles reales (`barrido_tablero.log`). No tenemos prueba.
- Falló la dicotomía "presupuesto o criterio lateral". La familia de la sección 5 es contraejemplo de la dicotomía, no de Stanley.

**Mejor idea siguiente.** Permitir filas distintas dentro de cada torre.
La regla de apoyo deja correr cortes a la izquierda y crear un corte junto a otro.
Con eso cada torre puede producir conteos variables y los rayos desiguales dan torres de anchos $g_i$.
El paso clave sería un lema de conteo para torres de anchos distintos, análogo al lema 3.

## 7. Resultados auxiliares rigurosos

**Lema 4 (estiramiento).** Sea $\Gamma$ un ideal puro para $H_{N(a_0)}$. Supongamos un eje $t$ y un entero $c$ con dos propiedades.
Todo maximal $v$ cumple $v_t\ge c$. El conjunto $X=\{v+e_t: v\in\Gamma, v_t\ge c, v+e_t\notin\Gamma\}$ tiene serie $y^{a_0}T$.
Entonces todo $a\ge a_0$ tiene ideal puro.

*Prueba.* Definimos $\Gamma'=\{w\in\Gamma: w_t\le c\}\cup\{w+e_t:w\in\Gamma, w_t\ge c\}$.
Es cerrado por divisores: bajar $t$ desde $c+1$ usa $w\in\Gamma$; las demás bajadas son monótonas.
Sus maximales son los trasladados de los maximales de $\Gamma$. Por la primera propiedad no hay otros.
Su serie es $H_\Gamma+H_X$. Por (F1), $H_{N(a_0+1)}-H_{N(a_0)}=y^{a_0}T$.
$\Gamma'$ cumple las dos propiedades con $c+1$, pues su $X$ es $X+e_t$. La inducción concluye. $\square$

El tablero de rayos previo es un caso de este estiramiento: su parte distinguida crece con $a$.
`estirar.py` lo confirma en D′ aplicado a $N$ con poda de niveles nulos.

## 8. Archivos

- `geometria.py`, `verificador.py`: espacios lineales y verificador propio.
- `teoA.py`, `prueba_teoA.py`: reconstrucción del teorema A. [Registro](prueba_teoA.log): 0 fallas.
- `pegado.py`, `prueba_pegado.py`: pegado (15) con seis secciones. [Registro](prueba_pegado.log): 1.096 ideales, 0 fallas.
- `barrido.py`: secciones del teorema A en 3.172 pares (espacio, punto). [Registro](barrido.log). No incluye puntos del infinito.
- `dprima_pesado.py`, `estirar.py`: D′ sobre $N$ y lema 4.
- `tablero.py`, `barrido_tablero.py`, `lateral.py`, `familia_td.py`: tablero, criterio lateral y comparación.
- `torres.py`: teorema 3 y sus controles.
