# Dos ideales de grado catorce para una misma matroide

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Dos realizaciones

**Resultado candidato a mano.** Sea $N$ de rango tres sin lazos con seis puntos en
la simplificación. Una recta de cuatro puntos tiene pesos $4,2,2,1$.
Los otros dos puntos tienen pesos $5,3$. Todas las demás rectas tienen
dos puntos. Este sistema de rectas existe, por ejemplo tomando cuatro
puntos de una recta real y los dos exteriores en posición general.

El vector $h$ del complejo de independencia de $N^*$ es
$$
             (1,3,6,10,15,21,28,36,43,48,48,42,32,19,7).
$$
Tiene dos realizaciones por ideales puros de monomios en tres variables.

1. El primer ideal admite una M-partición y ninguna M-descomposición
   con prefijos que sean ideales de orden.
2. El segundo ideal admite una M-descomposición con esa propiedad.

Se usa la terminología de [Siete cajas sin prefijos](SIETE_CAJAS_SIN_PREFIJOS.md),
abreviado SC. Una M-partición divide el ideal de orden en intervalos con
extremos superiores maximales. Pedir una M-descomposición ordenada
(*M-shelling*) exige además un orden de los intervalos en que todo prefijo
sea un ideal de orden. La primera afirmación excluye todas las
M-descomposiciones ordenadas **del primer ideal**, aun cambiando la partición.
La segunda muestra que la separación no vale para el vector por sí solo.
No se contradice la conjetura de Chari.

## 2. El primer ideal

En exponentes usamos cajas $[b,p)$ con $b_i\le x_i<p_i$ en los tres ejes.
Su sitio $p$ representa al maximal de exponentes $p-\mathbf1$. Se usa la
disposición cíclica de SC, §2, con otros parámetros. Las coordenadas se
leen siempre en el orden usual.

| Caja | $b$ | $p$ |
|---|---|---|
| Central | $(0,0,0)$ | $(7,5,5)$ |
| $P_0$ | $(7,0,0)$ | $(10,1,6)$ |
| $Q_0$ | $(7,1,0)$ | $(9,5,3)$ |
| $P_1$ | $(0,5,0)$ | $(8,8,1)$ |
| $Q_1$ | $(0,5,1)$ | $(5,7,5)$ |
| $P_2$ | $(0,0,5)$ | $(2,6,9)$ |
| $Q_2$ | $(2,0,5)$ | $(7,3,7)$ |

Escribimos $c=(7,5,5)$, $g=(3,3,4)$, $k=(1,1,1)$, $d=(2,2,2)$.
Para $j=i+1$ y $a=i+2$ módulo tres ponemos $l_i=c_j-g_i-k_i$,
de modo que $l=(1,1,2)$. En orden de ejes $i,j,a$ los sitios de
$P_i,Q_i$ son respectivamente
$$
 (c_i+g_i,l_i,c_a+k_i),\qquad(c_i+d_i,c_j,c_a-d_i).
$$
Sus cajas tienen coordenada $i$ al menos $c_i$ y coordenada $j$ menor que
$c_j$, separándose dentro de la pareja por $l_i$. Esto prueba la disjunción.
Cada vecino inferior al salir de $Q_i$ cae en la central si se desciende
por $i$, y en $P_i$ si se desciende por $j$. Al salir de $P_i$ por su cara
inferior en el eje $i$ se cae en la central si la coordenada $a$ es menor
que $c_a$. Si vale $c_a$, se cae en $Q_a$ pues $c_i-1\ge l_a$ y
$l_i\le c_j-d_a$. No quedan más caras inferiores fuera de los planos
coordenados. La unión es un ideal y los siete sitios suman 17 cada uno.
Por tanto la tabla da una M-partición de un ideal puro.

### Ninguna elección de intervalos da los prefijos pedidos

Si una caja $[b,p)$ es la última, el prefijo anterior tiene que ser la
unión de las cajas completas desde cero de todos los restantes sitios.
Por ello $b$ no está estrictamente por debajo de ningún otro sitio en los
tres ejes a la vez. Además si $b_r>0$ tiene que haber otro sitio $q$ con
$$
              q_r=b_r,\qquad q_s\ge p_s\quad(s\ne r).                 \tag{1}
$$
En efecto el vecino inferior de la esquina superior de la cara $r$ debe
caer en el prefijo anterior. Una coordenada $q_r>b_r$ cubriría $b$.
Este es el criterio del §3 de [Árboles ternarios](SECCION_ARBOL.md).

Para cada $i$ solo $P_i,Q_i$ tienen coordenada $i$ al menos $c_i+2$.
Por (1), para que $P_i$ fuese última se necesitaría $b_j=b_a=0$ porque
tiene el máximo único sobre $i$. Además $b_i\le c_i+1$ y el único sitio
con coordenada $i$ igual a $c_i+1$ es $P_j$, cuya coordenada $a$ vale
$l_j<c_a+k_i$. De ahí $b_i\le c_i$. Pero entonces el sitio de $P_j$
cubre $b$.

Para que $Q_i$ fuese última se necesitaría $b_a=0$ y $b_j\le l_i$
porque solo $P_i$ tiene coordenada $i$ mayor o igual que la de $Q_i$
entre los demás. También $b_i\le c_i$ porque $P_j$ no alcanza $c_a-d_i$
sobre $a$. Otra vez $P_j$ cubre $b$. En particular la única candidata
a última es la central. Si se la retira, los mismos argumentos siguen
excluyendo las seis cajas restantes, pues en ningún paso se necesitó
conservar el sitio central. Esto prueba la imposibilidad incluso si las
cajas se redefinen desde el principio.

## 3. El segundo ideal y la serie común

Para la segunda realización usamos dos filas consecutivas. Ponga
$(s_0,s_1,s_2,s_3,s_4)=(0,4,6,8,9)$. En la primera fila use
$[0,5)\times[s_{j-1},s_j)\times[0,12-s_j)$ para $1\le j\le4$.
Luego use $[5,8)\times[s_{j-1},s_j)\times[0,9-s_j)$ para $1\le j\le3$.
En cada fila se sigue el orden creciente de $j$. Las alturas decrecen
en cada fila y la segunda está soportada por la primera. Todos los
prefijos son ideales de orden, las cajas son disjuntas y de nuevo cada
sitio suma 17.

Escriba $[a]=1+t+\cdots+t^{a-1}$. Una caja de lados $e,f,g$ aporta
$t^{|b|}[e][f][g]$ a la serie. Sumando esas expresiones en cualquiera
de las dos tablas se obtiene el vector del §1. Para comprobarlo contra la
matroide, las masas de las rectas son $9,9,8,7,7,7,6,5,5,4$. Cada punto
de la recta larga está en tres rectas y cada exterior en cinco. Así
[Diferencias](DIFERENCIAS.md), §2, da la siguiente fórmula hasta grado
14 para la serie $H$ de la matroide.
$$
 (1-t)^3H(t)\equiv
 1-2t^8-t^9-3t^{10}-t^{11}+2t^{12}+t^{13}+4t^{14}
 \pmod{t^{15}} .
$$
Dividiendo se recuperan todas las entradas del §1.

**Familia infinita.** Multiplique los seis pesos y todas las coordenadas
de ambas tablas por un mismo entero $m\ge1$. La serie se convierte en
$[m]^3H(t^m)$, ya que cada celda se sustituye por un cubo de lado $m$.
Para la matroide se obtiene lo mismo sustituyendo $t^m$ en el numerador
completo de [Diferencias](DIFERENCIAS.md), antes de truncarlo. El único
término allí omitido de la identidad completa es el del conjunto vacío,
de grado $n$ y coeficiente determinado por la suma de coeficientes cero.
Se conservan los prefijos de la segunda realización. En la primera, el
criterio (1) sigue obligando a que toda coordenada positiva de un origen
final sea una coordenada de otro sitio. Las comparaciones que excluyen
los seis sitios se conservan al multiplicar por $m$. Se tiene por tanto
la misma separación para todo grado $17m-3$. $\square$

## 4. Control

El [programa](control_dos_ideales_de_grado_catorce.py) calcula la serie
por subconjuntos generadores agrupados según las clases que tocan.
Compara las dos uniones de cajas y enumera las posibles últimas cajas por
sus celdas privadas, es decir las que solo domina el sitio elegido.
El [registro](dos_ideales_de_grado_catorce.log) se reproduce con Python
3.10 o posterior y las aserciones activas.

~~~sh
python3 -B control_dos_ideales_de_grado_catorce.py | diff - dos_ideales_de_grado_catorce.log
~~~
