# Tableros de dos triples o de uno con nueve unitarios o más

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos,
con $u\ge9$ clases unitarias, $d$ dobles, $t=1$ o $2$ triples y sin otras
clases paralelas. Sean $r$ el rango del dual y $h$ el vector de su complejo
de independencia. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una O-sucesión pura.

[Uno o dos triples](UNO_O_DOS_TRIPLES.md), en adelante UT, demuestra el caso
de masa $n=u+2d+3t\ge48$. Aplicamos las reducciones de su §1. Tenemos
$D=h_{r-2}-h_{r-1}>0$, al menos seis puntos de la simplificación fuera de
cada recta, $d+t\ge3$, $d\ge1$ y ninguna recta con todos sus exteriores
del mismo peso. En particular los $U=u+t$ puntos de peso impar y los
$d+t$ de peso mayor que uno tienen rango tres por separado.

Escribimos $W=n-4=r-1$, $12\le W\le43$. Para cada recta de masa $w$ su
corte es $c=(w-4)_+$ cuando es positivo. Ordenamos los cortes en una lista
no creciente de longitud $m_c$ y ponemos
$$
 B=\max c\ge t,\quad T=W-B\ge7,\quad l=W-\sum c\ge0,\quad
 H=\binom{W+1}2-\sum\binom{c+1}2 .
$$
Sea $o$ el número de cortes impares. Por UT, §2, el tablero $E$ de $H$
celdas se obtiene del triángulo $x+y<W$ en coordenadas enteras no negativas
con los cortes y $l$ posiciones libres. Cada corte en $[a,a+c)$ elimina
las celdas con $x\ge a$, $y\ge W-a-c$. Se admite cualquier orden sin solapes.

Sea $J=h_{r-1}-h_r$, $R=J-D$, $y=2D-J$, $F=3h_r-h_{r-1}$. Usaremos también
$y$ para la segunda coordenada de una celda cuando no haya confusión.
Con $f_p$ rectas por $p$, sean $F_3,F_1$ las sumas de $f_p-1$ sobre los
triples y los unitarios. Por UT,
$$
 \begin{aligned}
 R&=\#\{\text{rectas sin triples de masa al menos tres}\},\\
 y&=F_3-l-\#\{w=3\},\qquad D=R+y,\qquad J=2D-y,\\
 F&=F_1=2H-8D+3y,\qquad h_r=H-3D+y.                         \tag{1}
 \end{aligned}
$$
Llamamos marca a una celda elegida. Su primera sombra la forman ella misma
y sus vecinas inmediatas abajo y a la izquierda dentro del tablero.
La segunda sombra itera la operación. Basta elegir $h_r$ marcas de modo
que falten $D$ celdas en la primera sombra y ninguna en la segunda.
Se usan los maximales $X^iY^jZ^{r-i-j}$ para las marcas $(i,j)$.

### Caso sin rectas contadas por R

Si $R=0$, cada recta por un doble debe contener algún triple.
Con uno solo se contradice el rango. Con dos triples, si hay dos dobles,
la recta por esos dobles contiene al menos un triple. Cualquier punto
exterior tiene que alinearse con cada doble y el segundo triple. Esto
deja como máximo un punto exterior.

Queda un doble. Los dos rayos hacia los triples cubren los unitarios en
grupos de tamaños $a\ge b\ge5$. Sus cortes son $a+1,b+1$ y el corte de la
recta de los triples es dos. Los demás son nulos. Así $B=a+1$, $T=b+3$
y $D=J=a+b+2$ por (1). Con el corte mayor a la derecha caben
$T\lfloor B/3\rfloor$ columnas de tres en franjas de borde de UT, §3.1.
Esto alcanza porque $(a-1)(b+3)\ge3(a+b+2)$ para $a\ge6$, y para $a=b=5$
hay capacidad 16. Se usan $D$ columnas en franjas de hasta $T$ columnas,
siempre hasta el borde derecho, y se marca el resto del tablero.

En adelante
$$
 R\ge R_0=\max\left(1,\left\lceil\frac{W+2}{B+2}\right\rceil-2\right).
$$
En efecto un doble reparte la masa $W+2$ de los demás en grupos de masa
hasta $B+2$. A lo sumo dos rectas por él contienen triples.

## 2. Interpolación por sucesoras

La siguiente observación vale para cualquier tablero. Llame sucesoras de
una celda a sus vecinas inmediatas de arriba y de la derecha que pertenecen
al tablero. Parta de cualquier conjunto de $M$ marcas que cubre el tablero
con la segunda sombra. Sean $A$ las $a$ celdas ausentes de la primera.
Numérelas en orden decreciente de primera coordenada y a igualdad de ella
en orden decreciente de la segunda. Para $1\le D\le a$ retenga las primeras
$D$ y llame $V_D$ a la unión de estas con todas sus sucesoras.

Para ciertas celdas $z$ elija como grupo el conjunto de celdas de $A$
en la primera sombra de $z$ o una parte de ese conjunto que contenga
a $z$ si $z\in A$. Se exigen al menos dos miembros por grupo y grupos
disjuntos. Defina $b_D$ como la suma de tamaño menos
uno sobre los grupos cuyos miembros están todos después de los $D$ retenidos.

**Lema.** Se pueden usar todas las cantidades de marcas entre
$$
                    M+a-D-b_D\quad\text{y}\quad H-|V_D|                 \tag{2}
$$
con exactamente $D$ ausencias en la primera sombra y cobertura total en la segunda.

En efecto las marcas iniciales están fuera de $V_D$. Para cada grupo
computado en $b_D$ se añade su celda $z$, que tampoco pertenece a $V_D$
pues no cubre ningún retenido. En efecto, si $z\notin A$, el grupo
de dos agota las posibilidades. Si $z\in A$ pertenece al grupo y aparece
antes que las eventuales ausencias que puede cubrir hacia abajo o a la
izquierda. Todas ellas están entonces después del prefijo retenido.
Para las demás ausencias posteriores a $D$
se marcan esas mismas celdas. Ninguna es sucesora de una retenida, por el
orden. Esas marcas son distintas y se alcanza el extremo inferior. Ahora
se pueden marcar las demás celdas fuera de $V_D$ en cualquier orden. $\square$

Por (1), una sola disposición da para cada $D$ un intervalo de valores de $y$
$$
             M+a+2D-H-b_D\le y\le3D-|V_D|.                             \tag{3}
$$
No se necesita que las marcas de partida provengan de una matroide.

### Disposiciones del control

Se puede comenzar con cualquier subconjunto de celdas. Se recorre todo el
tablero en el orden del lema, marcando cada celda que aún no pertenezca a
la segunda sombra. Ninguna marca posterior puede alcanzar una celda ya leída.
Esto determina las marcas de partida y $A$ en una pasada. En la segunda
serie de ensayos se usan los grupos del lema. Se recorren sus posibles
centros en el orden inverso. Se quitan las ausencias usadas por grupos
anteriores y se acepta lo que queda si contiene al menos dos ausencias y
también al centro cuando este pertenece a $A$. En la primera serie se toma $b_D=0$.

Para reproducir las elecciones, escriba $(i,j)$ para las coordenadas.
La primera serie ensaya cada residuo de $i+j$ módulo tres y también
$i\equiv j\not\equiv0\bmod3$. La segunda añade cada residuo de $i$ o de
$j$ módulo tres, las nueve traslaciones de la regla de residuos iguales no
nulos y los residuos cero y uno de $i+j$ módulo cuatro.

Ambas series ensayan también, para cada $k=0,\ldots,\lfloor W/3\rfloor$,
los cuadrados completos de tres por tres de esquinas inferiores $(3a,3b)$
con $a+b<k$. Dentro de ellos se toma la regla de residuos iguales no nulos.
En el resto se selecciona $(i,j)$ si se cumplen ambas condiciones siguientes.

- $i$ es impar o falta la vecina de la derecha.
- $j$ es impar o falta la vecina de arriba.

Los tres órdenes de cortes de la primera serie son el de
[Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), §2, abreviado AS,
el no creciente con las posiciones libres al final y el inverso del segundo.
En AS se listan por separado en orden creciente los pares y los impares,
con las libres antes que los impares verdaderos. Si $W$ es impar se intercalan
las dos mitades de la lista impar empezando por la mitad superior más larga.
Si es par se ponen las libres sin pareja, los impares sin pareja y luego
las parejas de libre e impar. Los pares se colocan en el extremo que deja
un corte máximo al final. Para la segunda serie se agregan trece órdenes.
Para $p=3,\ldots,15$ en sucesión se invierte la lista anterior y para cada
índice $j$ desde cero en orden creciente se permutan las entradas $j$ y
$(13p+29j+pj)\bmod(m_c+l)$. Se detienen los ensayos si ya hay cobertura.

## 3. Criterios que preceden a la interpolación

Usamos el orden de AS. Sean $q$ la cantidad de cuadrados completos de dos
por dos de origen par en ambas coordenadas, $L=H-4q$,
$\sigma=|o-l-(W\bmod2)|$ y $F_0=(2L+3\sigma)/4$. Se usan las fórmulas
del §2 de AS para $L$. El tablero contiene el triángulo $i+j<T$ y el
rectángulo de ancho $T$ y altura $B$ desde el origen. Ponga
$$
 x=q-R,\quad F=2L+8x-5y,\quad
 p=\max(\lceil y/8\rceil,\lceil (y-x)/3\rceil).
$$
Sirve cualquiera de estos criterios.

1. Si $y\le0$, $D\le q$ y $F+y\ge\sigma$, aplique AS, §3, con cero zonas.
2. Si $y\le0$ y $F\ge W+T-2$, aplique [Nueve unitarios](NUEVE_UNITARIOS.md),
   §2. Basta $p\le0$. Para $p=1$ basta $T\ge11$ o $\min(T,B)\ge8$.
   Para $p=2$ basta $T\ge17$.
3. Si $p>0$, use la construcción de UT, §4, con zonas de seis por seis.
   Se comprueban directamente todas sus necesidades
   $$
     D\ge18p,\quad F\ge F_0+2(x+3p-y),\quad
     p\le\sum_{j=6,12,\ldots,\ j\le T-2}
        \max(0,\lfloor(\max(B,T-j-1)-2)/6\rfloor).
   $$
   En efecto $q+3p-D=x+3p-y\ge0$ y $8p-y\ge0$ por definición de $p$.
   No se usan las cotas de tamaños grandes de UT.
4. Para $y>0$ se intentan las dos franjas de UT, §3, como se detalla abajo.

### Franjas

Para $y\le T\lfloor B/3\rfloor$ escriba $y=2Tm+v$ con $0\le v<2T$.
Use $m$ parejas de franjas de borde completas, que bloquean
$3m\lfloor T/2\rfloor$ cuadrados. Si $v>0$ hay dos opciones.
Con $B\ge6(m+1)$ se admite la pareja de anchos más iguales posibles
que bloquea a lo sumo $3\lfloor(v+3-2(T\bmod2))/4\rfloor$ más.
Con $v\le T$ se admite una sola franja de ancho $v$ que bloquea a lo
sumo $2\lfloor(v+1-(T\bmod2))/2\rfloor$ más. En ambos casos se cuentan
las parejas de columnas que toca el tramo más ancho, como en UT.
Basta que el total bloqueado no supere $x$ para dejar $R$ cuadrados libres.

Para las franjas interiores, ponga $S=y+2$. Pruebe cada entero positivo
$h\le S/3$ con $w=\lceil S/h\rceil$. Use $h$ franjas de anchos lo más
iguales posibles con tres columnas comunes. Basta que quepa la caja
$3h$ por $w$ en el rectángulo anterior en alguna orientación o bien
$3h+w-1\le T$ por el triángulo. Desde el origen bloquea a lo sumo
$\lceil 3h/2\rceil\lceil w/2\rceil$ cuadrados. Basta que este producto
menos uno no supere $x$, pues se necesitan $R-1$ cuadrados libres.

## 4. Enumeración y primer filtro

Para cada $12\le W\le43$ generamos todas las listas no vacías de cortes
positivos no crecientes de suma a lo sumo $W$ y con $B\le W-7$.
El rango $-126\le y\le99$ es suficiente. La cota superior viene de
$F_3\le t(u+d+t-2)\le2W$. Para la inferior contamos los puntos de peso
impar. Si una recta contiene $k$ de estos puntos, (1) da
$$
                  F+y=o-l+2\sum\lfloor k/2\rfloor-U\ge o-l+U.          \tag{4}
$$
En efecto, al sumar $k$ aparecen las incidencias de unitarios y triples.
Las rectas de masa impar son las de corte impar y las de masa tres.
Hay al menos $U$ rectas con dos o más puntos de peso impar. La matriz de
incidencias restringida a esos puntos y esas rectas, multiplicada por su
traspuesta, es la matriz de unos más una diagonal estrictamente positiva
por no colinealidad. Por tanto si $y<-126$, $F\ge127-W+10>W+T-2$.
Además $8(q-D)=F-3y-2L>0$ por $2L\le2W+T$ de UT. Sirve el criterio 2.

Para cada $W$ ensayamos $t=1,2$ con $t\le B$, $3-t\le d\le23$ y $u=W+4-2d-3t\ge9$.
El límite para $d$ excede la cota por masa. Se elige la composición
$(a,b,p)$ de una recta de masa $B+4$, en orden de peso creciente.
Sean $v=u-a$, $z=d-b$, $e=t-p$, $s=v+z+e$. Exigimos
$$
 v+e,z+e\ge1,\quad s\ge6,\quad eb+tz+t(t-1)-p(p-1)\le T .
$$
La última restricción es (5) de UT. Por sus (6) y (7) y el reparto de
masa $W+3$ en grupos de a lo sumo $B+3$ por cada unitario, para
$C=\min(B+4,v+1)$ obtenemos
$$
\begin{aligned}
 y&\le ps+e(u+d+t-2)-l,\\
 F&\ge\max\left(
 u\left\lfloor\frac{W+2}{B+3}\right\rfloor,
 as-\binom s2+v(a+b+p-1),\right.\\
 &\hspace{18mm}\left.
 \operatorname{trunc}((a-1)T/3)+v(a+b+p-1),
 v(b+p-1)+u(z+e)-\left\lfloor\max(2,C)T/2\right\rfloor
 \right).
\end{aligned}
$$

El truncado se hace hacia cero, en particular si $a=0$. Es válido
porque UT da la cota antes del truncado y $F$ es entero.

Para una recta con $i$ unitarios, $j$ dobles y $h$ triples de corte
positivo $c$ se tiene
$$
       c(2j+3h)\ge5jh+12\binom h2,\qquad c\ge jh+2\binom h2.
$$
Para $h=1$, $j\ge1$ usamos $c\ge2j-1$ y para $h=2$ usamos $c\ge2j+2$.
Todas las parejas de doble y triple y de dos triples están en cortes positivos.
Sumando $3(f_p-1)=W-\sum_{L\ni p}(w_L-4)$ en los unitarios resulta
$$
                  3F\ge uW+5dt+12(t-1)-\sum c(c+4).                  \tag{5}
$$

Para cada $(W,B,l,y)$ se guardan los mínimos por separado de la cota
de $F$ y de $uW+5dt+12(t-1)$ entre opciones admisibles. La suma de (5)
es $W(W+1)-2H+3(W-l)$. Sin opciones se descarta la tupla.
Con esos mínimos se recorre $x$ desde la primera posibilidad para $F$
hasta $q-R_0$, exigiendo $D>0$ y (4) con $U$ reemplazado por 10.
Se omiten las soluciones del §3. A lo que resta se aplica la primera
serie del §2.

## 5. Composición de las rectas

Para los casos abiertos de una lista volvemos a ensayar los tamaños
$u,d,t$ del §4 con $B\ge t$. Distribuimos las seis cantidades de parejas
entre las rectas. Llevamos en orden los saldos
$$
          X,Y,Z,G,V,A=\binom u2,\binom d2,ud,ut,dt,\binom t2 .
$$
Se ensaya en cada corte $c$ toda terna $(i,j,h)$ de masa $c+4$ dentro
de los tamaños disponibles, con $2\le i+j+h\le u+d+t-6$, $i+h<U$ y
$j+h<d+t$. En cortes iguales se ordena por $(h,j)$ creciente en sentido
amplio. Las cantidades de unitarios, de dobles o de puntos totales entre
dos rectas suman a lo sumo el total respectivo más uno por unicidad de la
recta de dos puntos. Se descuentan las seis cantidades de parejas dentro
de la recta y no se admiten saldos negativos.

Durante el recorrido se llevan
$$
 P=uW-\sum_{\rm todos} c(c+4)+\sum_{\rm elegidos} c(2j+3h),\qquad
 Y_0=t(u+d+t-2)-l-\sum_{\rm elegidos} h(i+j+h-2).
$$
La segunda expresión descuenta las parejas agrupadas en cada recta por
cada triple. En cualquier continuación, por (5) y (1),
$$
 3F\ge P+5V+12A,\quad y\le Y_0,\quad
 V+2A\le\sum_{\rm restantes}c,\quad
 V\le dA+\sum_{\rm restantes}\lfloor(c+1)/2\rfloor.
$$
En la última se usa $j\le\lfloor(c+1)/2\rfloor$ con un triple y
$2j\le d+\lfloor(c+1)/2\rfloor$ con dos. Se poda si no se cumplen las
dos últimas condiciones o si ningún caso abierto con $y\le Y_0$ tiene $3F$
suficientemente grande.

Al final de los cortes $V=A=0$. Toda recta restante tiene masa hasta
cuatro. Se eligen $p,r,s$ cantidades de los tipos $(2,1,0)$, $(3,0,0)$
y $(4,0,0)$. Las de los tipos $(2,0,0)$, $(1,1,0)$, $(0,2,0)$ y $(1,0,1)$
son respectivamente
$$
               a=X-p-3r-6s,\qquad b=Z-2p,\qquad Y,\qquad G.
$$
Se prueban todas las elecciones no negativas con saldos no negativos.
Las ternas finales se obtienen por
$$
 \begin{aligned}
 y&=Y_0-b-r,\quad D=m_c-l-1+Y+G+p+s,\\
 3F&=P+4a+3r+b.
 \end{aligned}
$$
La fórmula de $D$ cuenta las rectas de masa al menos cuatro y resta
$l+1$, por la primera diferencia del vector en grado $W$. La de $3F$
restituye las contribuciones de las rectas de masa menor que cuatro.
Se pueden omitir valores de $s$ con $P+3r+b$ ya excesivo y detener el
bucle de $r$ cuando $y$ queda por debajo del mínimo pendiente.
Cada par $(D,y)$ que sobrevive para una lista pasa a la segunda serie del §2.

## 6. Resultado del recorrido

El [control](control_tableros_de_dos_triples.cpp) recorre 2 124 860 listas.
Quedan 11 239 287 ternas de lista, $D$ e $y$ después del primer filtro y
los criterios del §3. Tras la interpolación y el filtro de parejas, restan
93 vectores distintos con $13\le W\le18$. Se incluyen perfiles que
podrían no proceder de matroides.

La [tabla](maximales_de_dos_triples.txt) da en cada línea el vector y,
tras la barra vertical, los pares de exponentes de los maximales de grado
$r$, con el tercero dado por diferencia. Se buscaron mediante intercambios
de maximales y recocido simulado. El control exige exactamente la tabla
necesaria y enumera todos los divisores. Para la comparación se usa
$$
 h_i=\binom{i+2}2-\sum_c\binom{i-W+c+2}2,\qquad 0\le i<W,
$$
con binomial cero para argumento superior menor que dos, y se agregan
$H-D,H-3D+y$. Coinciden los 1666 coeficientes. Esto completa la prueba
candidata. $\square$

Desde la carpeta de la nota se reproduce el [registro](tableros_de_dos_triples.log)
con C++17 y las aserciones activas.

~~~sh
c++ -std=c++17 -O3 control_tableros_de_dos_triples.cpp -o control_tableros
./control_tableros | diff - tableros_de_dos_triples.log
~~~
