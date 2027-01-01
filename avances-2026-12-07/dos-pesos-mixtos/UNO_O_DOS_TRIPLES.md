# Uno o dos triples con nueve o más unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin lazos,
con $u\ge9$ clases unitarias, $d$ dobles, $t=1$ o $2$ triples y sin otras
clases paralelas. Supongamos $n=u+2d+3t\ge48$. Sean $r=n-3$ y $h$ el vector
de independencia del dual. Si $h_{r-2}\ge h_{r-3}$, entonces $h$ es una
O-sucesión pura.

La prueba usa [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md),
abreviado TC, [Nueve unitarios](NUEVE_UNITARIOS.md), abreviado NU, y
[Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), abreviado AS.
Usaremos el §2 de TC y las construcciones de NU y AS con nuevas cotas.
Los umbrales de sus enunciados no son necesarios para esas construcciones.

Por [Caída final](CAIDA_FINAL.md) basta considerar $D=h_{r-2}-h_{r-1}>0$.
Suponemos que toda recta deja al menos seis puntos de la simplificación
fuera, por el [resultado de cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Por [Peso común en el exterior](PESO_COMUN_EN_EL_EXTERIOR.md) suponemos que
no hay ninguna recta fuera de la cual los pesos sean todos iguales.
En particular $d+t\ge3$ y $d\ge1$.

## 2. El tablero

Para una recta $L$ de masa $w_L$ llamamos corte a $c_L=(w_L-4)_+$
cuando es positivo. Ponemos
$$
 W=n-4,\quad l=W-\sum c_L,\quad B=\max c_L,\quad T=W-B .
$$
Se tiene $l\ge0$, $W\ge44$, $B\ge t$ y $T\ge7$. En efecto, para un triple
hay una recta con un doble y para dos triples está su recta común.
Los seis exteriores no pueden ser todos unitarios si son exactamente seis.
Se cuentan las rectas de dos puntos.

Seguimos el orden del §2 de AS dejando **cualquier** corte máximo elegido
a la derecha. Del triángulo $x+y<W$ en enteros no negativos se quita por
cada intervalo $[a,a+c)$ de corte la región $x\ge a$, $y\ge W-a-c$.
El tablero $E$ que queda contiene el triángulo $x+y<T$ y el rectángulo de
ancho $T$ y altura $B$ con origen común. Escriba $H=|E|=h_{r-2}$,
$J=h_{r-1}-h_r$, $g=J-2D$, $\Lambda=h_r-D$.
Sean $f_x$ la cantidad de rectas por el punto $x$,
$F=\sum_{x\text{ unitario}}(f_x-1)$ y $F_3$ la suma análoga de triples.
Por TC,
$$
 \begin{aligned}
 R&=J-D=\#\{L:L\text{ sin triple},\ w_L\ge3\}\ge0,\\
 g&=l+\#\{L:w_L=3\}-F_3,\qquad F=3h_r-h_{r-1},\\
 2\Lambda&=F+g,\qquad 8D=2H-F-3g .
 \end{aligned}                                                        \tag{1}
$$
Por TC basta marcar $h_r$ celdas con $J$ de edad uno y $D$ de edad dos.
La edad es la distancia a una marca subiendo o avanzando a la derecha.
Se usan los maximales $X^xY^yZ^{r-x-y}$ correspondientes a las marcas.

Con las esquinas inferiores izquierdas de coordenadas pares, sea $q$
el número de cuadrados completos de dos por dos y $L_*=H-4q$ la pérdida.
Si $o$ cuenta los cortes impares, el §2 de AS da
$$
 \sigma=|o-l-(W\bmod2)|,\quad 2L_*\le2W+T,\quad
 F_0=(2L_*+3\sigma)/4\le W/2+T+1.                                   \tag{2}
$$
En efecto $o+l\le T+1$, $l\le T$, luego $\sigma\le T+1$.
Cuando $W$ es par, $2L_*\le2W+l-o$ por la fórmula de AS.
Cuando $W$ es impar y $o\ge l+1$ usamos $2L_*\le2W+\sigma$.
Para $o<l+1$ la fórmula de AS da $L_*=U+l-(o+l-1)/2\le W$
con $U$ la suma de cortes pares.

## 3. Franjas con poca pérdida

En este apartado $g<0$. Escriba $y=-g$. Entonces
$$
    D=R+y,\quad J=2R+y,\quad H=4R+3y+\Lambda,\quad
    y\le F_3\le t(u+d+t-2)\le2W-6 .                                \tag{3}
$$
**Criterio de franjas.** Basta $\Lambda\ge L_*+11$. Si
$y\le2T\lfloor B/6\rfloor$, basta $\Lambda\ge L_*+9$.

### 3.1. Franjas en el borde

Suponga $y\le2T\lfloor B/6\rfloor$. Trabajamos en las primeras $B$ filas,
todas de ancho $T$. Tomamos franjas de altura tres que terminan a la derecha.
En cada una marcamos la fila de arriba. Sus tres filas tienen edades cero,
uno y dos de arriba abajo. Las celdas de edad dos no pueden ver una marca
externa en un paso, pues a la derecha la franja alcanza el extremo del tablero.

Se forman parejas de franjas. Usamos tantas parejas de ancho completo como
se pueda hasta reunir $y$ columnas de tres. Cuando sobran $v$ columnas
con $0<v<2T$, se usan dos franjas de anchos $\lceil v/2\rceil$ y
$\lfloor v/2\rfloor$, omitiendo un ancho cero. En una pareja completa
se tocan $3\lfloor T/2\rfloor$ cuadrados de la retícula. En la última
pareja se tocan a lo sumo $3\lceil v/4\rceil$ cuadrados completos.
En efecto, un tramo de ancho $b$ a la derecha encuentra $\lceil b/2\rceil$
columnas de cuadrados si $T$ es par y $\lfloor b/2\rfloor$ si es impar.
Por tanto se inhabilitan a lo sumo $(3y+9)/4$ cuadrados en total.
Por (3) quedan $R$ disponibles si $\Lambda\ge L_*+9$.
Marque en cada uno de los $R$ elegidos su esquina superior derecha
y marque todas las celdas libres fuera de las piezas. Cada cuadrado
aporta una edad dos y dos edades uno. Esto da los recuentos pedidos.

La condición del borde se cumple siempre si $B\ge12$.
Para $T=7$ todos los triples están en la recta que da el corte de tamaño
$B$, porque cualquier triple exterior exigiría masa exterior al menos ocho.
Así $F_3\le14$ y alcanza una pareja. Para $T\ge W/2$ bastan dos parejas.
En el intervalo $8\le T\le W/2$ se tiene
$$
        T(W-T-5)\ge6(W-3).
$$
Se comprueba en los extremos con $W\ge44$ y se usa concavidad en $T$.
Por tanto $2T\lfloor B/6\rfloor\ge2W-6$.

### 3.2. Franjas interiores con tres columnas comunes

Resta $B\le11$. Ahora $R\ge1$. Las rectas por un doble reparten una masa
$W+2$ en grupos de masa a lo sumo $B+2$. Se requieren al menos cuatro
rectas y a lo sumo dos contienen algún triple.

Usamos una construcción de otra instancia de Codex. Para $h\ge1$ tomamos
$h$ franjas de tres filas cada una, apiladas, con anchos $b_i\ge3$ que
pueden variar y con los extremos derechos alineados. Sea $S=\sum b_i$.
En las tres columnas comunes escribimos las edades $2,1,0$ de izquierda
a derecha en cada fila, salvo en la más alta donde van $1,0,0$.
En las demás celdas de cada franja usamos edades constantes por fila
$0,1,2$ de arriba abajo. Se marcan los ceros.

Todo uno alcanza un cero en un paso. Cada dos tiene sus dos sucesoras
inmediatas dentro de la pieza sin marcar, y al menos una tiene edad uno.
Esto vale también al pasar de la parte izquierda a las tres columnas
comunes, pues su primera columna nunca contiene marcas. Se obtienen
$S-1$ edades dos y $S$ edades uno. Tomamos $S=y+2$ y completaremos con
$R-1$ cuadrados ordinarios. Se pueden marcar todas las celdas restantes.

El tablero contiene un rectángulo de altura doce y ancho par
$m=2\lfloor(T-11)/2\rfloor\ge W-23\ge21$ en el origen, por el triángulo
de lado $T$. Se tiene $S\le2W-4\le4m$.

- Para $3\le S\le5$ use una franja de ancho $S$ en una caja de altura cuatro
  y ancho $2\lceil S/2\rceil$. Tiene a lo sumo $3S+9$ celdas.
- Para $6\le S\le2m$ use dos franjas con anchos de suma $S$ lo más iguales
  posible, en una caja de altura seis y ancho $2\lceil S/4\rceil$.
- Para $2m<S\le4m$ use dos cajas apiladas de altura seis, alineadas a la
  derecha. Sus anchos son pares entre cuatro y $m$, de suma
  $2\lceil S/4\rceil$. Existen porque la suma es par, mayor que $m$ y a
  lo sumo $2m$. Comience con dos franjas en cada caja del ancho de la caja.
  Hay que descontar como mucho tres columnas de franja para llegar a $S$.
  Se puede hacer manteniendo todos los anchos al menos tres.

En cada opción las cajas se alinean con la retícula, poniendo el extremo
derecho en $m$. En las dos últimas consumen $12\lceil S/4\rceil\le3S+9$
celdas. En las tres se pierden a lo sumo $(3y+15)/4$ cuadrados.
Por (3), con $\Lambda\ge L_*+11$ quedan al menos $R-1$ cuadrados para
completar la construcción. Esto prueba el criterio.

## 4. Criterios con datos acotados

Sean $f\le F$, $g_0\le g$ y $G\ge F_3$ cotas conocidas.
En este apartado suponemos $f\ge W+T-2$. Si $g\ge0$ y $D\le q$, basta el
criterio del §2 de NU con cero zonas. Sus únicos datos sobre las incidencias
son (1) y $g\ge0$. Recordemos que $8(q-D)=F+3g-2L_*$.

Basta cualquiera de las alternativas siguientes.

1. $g_0\ge0$ y $f+3g_0\ge2W+T-7$.
2. $f+g_0\ge2W+T+22$ o, si $W$ es par, $f-G\ge2W+22$.
   Se puede sustituir 22 por 18 si $-g_0\le2T\lfloor B/6\rfloor$.

En la primera se usa (2) y la integridad de $D-q$.
En la segunda se obtiene $F+g\ge2L_*+22$, con el ajuste indicado.
Para $W$ par se usa $g\ge l-G$ y $2L_*\le2W+l$.
Si $g\ge0$ aplicamos NU y si $g<0$ el criterio de franjas.
Sin el ajuste, ambas alternativas se pueden probar con una cota superior
de $T$ en lugar de $T$.

### Alternativa con zonas de seis por seis

Defina
$$
 y_0=\max(0,-g_0),\quad
 p_0=\max\left(\left\lceil y_0/8\right\rceil,
       \left\lfloor(2W+T-f+3y_0+16)/24\right\rfloor\right).
$$
Sea $H_0$ el mínimo de $H$ al permitir todas las listas de cortes hasta
$B$ y de suma a lo sumo $W$. Por convexidad se toma $B$ tantas veces como
quepa y al final el resto $b=W\bmod B$. Resulta
$$
 H_0=\binom{W+1}2-\lfloor W/B\rfloor\binom{B+1}2-\binom{b+1}2 .
$$
Basta $p_0=0$, o bien
$$
 2H_0-2W-T-22\ge144p_0,\qquad
 p_0\le\sum_{j=6,12,\ldots,\ j\le T-2}
   \max\left(0,\left\lfloor\frac{\max(B,T-j-1)-2}6\right\rfloor\right).    \tag{4}
$$

En efecto, el caso $g\ge0$, $D\le q$ ya está resuelto.
Para $g<0$ podemos suponer $F+g<2W+T+22$ por las franjas.
Así $8D=2H-F-3g\ge 2H_0-2W-T-22$. La misma cota se cumple si $D>q$
por (2). Tomemos
$$
 p=\max\big(0,\lceil-g/8\rceil,\lceil(D-q)/3\rceil\big).
$$
En las ramas que restan $1\le p\le p_0$ por la identidad de $8(q-D)$.
La suma de (4) cuenta lugares con protección como en el §3.1 de
[Perfiles de cinco a ocho unitarios](PERFILES_DE_CINCO_A_OCHO.md).
Usamos $p$ zonas de seis por seis de AS y desarmamos $b'=q+3p-D$
cuadrados ordinarios. Hay $15p+b'$ cuadrados completos disponibles por
$D\ge18p$.

La cuenta del §3 de AS exige $F\ge F_0+2b'$ y $g+8p\ge0$.
La segunda es la razón de incluir el término $\lceil-g/8\rceil$ en $p$.
En efecto, las piezas reservadas sin desarmar tienen $M=D-4p$ marcas
y el exceso de celdas exteriores sobre las marcas restantes es
$J-2M=g+8p$. Si $p=\lceil(D-q)/3\rceil$ se tiene $b'\le2$ y basta (2)
con $F\ge W+T-2$. En otro caso $8p\le-g+7$ y
$$
        4(F-F_0-2b')=3(F-g-\sigma-8p)\ge0
$$
por $\sigma\le T+1$. Queda justificada la alternativa.

## 5. Información de una recta

Para una recta $A$ con $a$ unitarios, $b$ dobles y $p$ triples, sean
$$
 v=u-a,\quad z=d-b,\quad e=t-p,\quad s=v+z+e,\quad
 k=v+2z+3e,\quad K=\min(k,W).
$$
Se tiene $T\le K$. Las otras rectas tienen a lo sumo $c$ unitarios, para
algún $c$ que especificaremos. Sean $i,j,h$ las cantidades de unitarios,
dobles y triples en una de ellas. Su corte $C=(i+2j+3h-4)_+$ satisface
$C\ge hj+h(h-1)$, ya que $h\le2$ y la recta contiene al menos dos puntos.
Estos términos cuentan parejas de triple y doble y parejas ordenadas
de triples. La suma de los cortes de las demás rectas es a lo sumo $K$,
por lo que la suma de los restos $C-hj-h(h-1)$ es a lo sumo
$$
                Z=K-eb-tz-t(t-1)+p(p-1)\ge0.                            \tag{5}
$$

### Cotas de $F$ y $g$

Ponga $M=v(b+p-1)+u(z+e)$. Tenemos
$$
 \begin{aligned}
 F&=M-\sum_{L\ne A}i(j+h-1)\ge M-\max(1,c/2)K,\\
 F&\ge as-\binom{s}2+v(a+b+p-1),\\
 F&\ge a(z+e)-K+v(a+b+p-1),\\
 F&\ge(a-1)k/3+v(a+b+p-1),\\
 3F&\ge uW-a(W-K)-cK .
 \end{aligned}                                                         \tag{6}
$$
En la primera igualdad se cuentan las parejas de unitario y punto de otro
peso. Si $j+h\ge2$, $i(j+h-1)\le\max(1,i/2)C$ como en NU, §5.
Las dos cotas siguientes cuentan los grupos de exteriores que cada unitario
de $A$ ve en sus otras rectas. El ahorro respecto de $as$ es a lo sumo
$\binom s2$ por unicidad de la recta de cada pareja. También es a lo sumo
$av+K$, porque un grupo con $i'$ unitarios y $j'$ puntos de otro peso
ahorra $i'+j'-1\le i'+C$. Cada unitario exterior ve al menos $a+b+p$
rectas. Por último, en un unitario $x$ se tiene
$3(f_x-1)=W-\sum_{L\ni x}(w_L-4)$. Al sumar sobre los de $A$, el término
de $A$ se mantiene con su signo y los demás cortes se descuentan a lo
sumo una vez. Al sumar sobre todos se usan $a$ para el corte de $A$ y
$c$ para los restantes. Esto prueba las dos últimas cotas.

Una cota superior para $F_3$ y una inferior para $g$ son
$$
 \begin{aligned}
 G&=ps+e(u+t+d-2),\\
 g_0&=\max(0,f+v-Z-v(2a+v-1)-(ut-ap))-G .
 \end{aligned}                                                         \tag{7}
$$
Aquí $f$ es cualquier cota inferior para $F$. La primera cuenta los grupos
de exteriores por cada triple en $A$ y usa todas las parejas posibles para
los demás. Para la segunda, las incidencias de unitarios en las demás
rectas son $F+v$. Las que tienen al menos dos unitarios gastan a lo sumo
$v(2a+v-1)$ incidencias contando parejas ordenadas. Las que contienen
algún triple gastan a lo sumo $ut-ap$ por parejas mixtas. Las restantes
con un unitario y al menos dos dobles consumen una unidad o más de (5).
Las que quedan con un unitario tienen masa tres. Use (1).

### Dos refuerzos de la primera cota

Con $B$ conocido, en la primera desigualdad de (6) el factor de $K$ se
puede sustituir por
$$
 \max\left(\{1\}\cup
   \left\{\frac{i(m_i-1)}{2m_i+i-4}:
      3\le i\le c,\quad m_i=\lfloor(B+4-i)/2\rfloor\ge2\right\}\right).
                                                                            \tag{8}
$$
En efecto $j+h\le m_i$, el denominador que se usa para acotar la razón
por arriba no excede el corte al tomar $j+h$ en vez de $m_i$ y la razón
es creciente en $j+h$ para $i\ge3$.

El segundo refuerzo usa
$$
                 P(r)=\max\{\max(1,c/2)r,\ (r+1)^2/4\}.
$$
Para un conjunto de rectas con a lo sumo un triple cada una y con suma
de restos de (5) a lo sumo $r$, la suma de $i(j+h-1)$ no supera $P(r)$.
En las rectas sin triple sirve la cota de (6). Con un triple el término
es $ij$ y el resto es $i+j-1$. Si ambos factores son positivos,
$ij\le(i+j)^2/4$. La razón $(x+1)^2/(4x)$ es no decreciente para $x\ge1$,
así que se puede aplicar la mayor razón al presupuesto entero completo.
Con $r=0$ no hay contribuciones positivas.

Si $e<2$ obtenemos $F\ge M-P(Z)$. Si $e=2$, la recta por los dos triples
es distinta de $A$. Con $i$ unitarios y $j$ dobles aporta $i(j+1)$ con
resto $i$. Se tiene $j\le\min(d,z+1)$ y si se usa $B$, también
$j\le\lfloor(B-2-i)/2\rfloor$. Se resta de $M$ el máximo de
$i(j+1)+P(Z-i)$ para $0\le i\le\min(c,Z)$ y el mayor $j$ permitido no
negativo según las cotas que se están usando.

## 6. Una retirada y los límites de los parámetros

Demostramos por inducción en $d$ la existencia de las marcas en el tablero
con cualquier corte máximo elegido a la derecha, bajo las reducciones del
§1. Fije una recta $A$ con la mayor cantidad de unitarios. Así $a\ge2$,
$c=\min(a,v+1)$ sirve en el §5 y $v+e,z+e\ge1$.

Si $v\ge17$, la última cota de (6) da $3F\ge vW$ y
$$
            F-F_3\ge 17W/3-2W\ge3W+22.
$$
Sirve la segunda alternativa del §4. En adelante $v\le16$.

**Retirada.** Si $e=0$, $W\ge46$ y $b\ge k+\binom v2$, retire un doble
de $A$ cuyas otras rectas tengan solo dos puntos. En efecto, una de sus
otras rectas con al menos dos exteriores consume al menos una unidad
de (5) o contiene una pareja de unitarios exteriores. No contiene triples.
Por tanto están afectados a lo sumo
$k-tz+\binom v2<b$ dobles, pues $z\ge1$.
La recta $A$ tiene el único corte máximo antes y después de la retirada.
Su corte reducido $a+2b+3p-6$ excede $k$, que acota la suma de los demás.

Se mantiene el mínimo de seis exteriores porque las otras rectas dejan
fuera al menos $a+b+p-2$ puntos de $A$. Los puntos de peso distinto de uno
siguen sin ser colineales, por los que quedan en $A$ y el doble exterior.
No cambian los puntos de peso distinto de dos. Los de peso distinto de tres
siguen sin ser colineales por $a\ge2$ y $z\ge1$. Se conserva $l$,
pues solo desaparecen fuera de $A$ rectas de masas tres y cuatro.
Con un triple fijo en $A$, TC, fórmula (1), da $D'=D-z$ en el reducido.
Se tiene $D'>0$ porque una recta entre un doble exterior y un doble de
$A$ que quedó no pasa por el triple y tiene masa al menos cuatro.
Además $W'=W-2\ge44$.

Restituimos el intervalo de $A$ extendiéndolo dos posiciones a la derecha.
El tablero se traslada dos filas hacia arriba y debajo se agrega un rectángulo
de altura dos y ancho $k$. Se usan $z$ cuadrados y $v$ dominós verticales,
con una sola marca en la esquina superior derecha de cada pieza.
Así $D$ aumenta en $z$ y $g$ en $v$, lo requerido por (1).
La protección de edades es la de NU, §4. Esto justifica la inducción.

**Límites.** Fuera de la retirada podemos usar
$$
 z\ge z_0=\max(\mathbf1_{e=0},6-v-e),\quad 0\le b\le b_*,
 \qquad b_*=
 \begin{cases}
 k+\binom v2+3,&e=0,\\
 \left\lfloor(k-tz-t(t-1)+p(p-1))/e\right\rfloor,&e>0 .
 \end{cases}                                                        \tag{9}
$$
Para $e>0$ sirve (5) con $K\le k$. Para $e=0$ solo hay que verificar
el caso $W\le45$. Si $b\ge k+\binom v2+4$, entonces
$d\ge v+3\max(1,6-v)+\binom v2+4\ge19$. Pero
$u+2d+3t-4\ge46$, contradicción. El extremo $b_*$ es afín en $z$,
pues cuando $e=2$ también $t=2$ y el coeficiente de $z$ se anula.

## 7. Verificación de los márgenes

El [control en C++17](control_uno_o_dos_triples.cpp) usa enteros y
aserciones activas. Véase el [registro](uno_o_dos_triples.log).

~~~sh
c++ -std=c++17 -O3 control_uno_o_dos_triples.cpp -o control_uno_o_dos_triples
./control_uno_o_dos_triples
~~~

Recorremos $t=1,2$, $0\le v\le\min(u-2,16)$, $0\le p\le t$,
$v+e>0$, con $e=t-p$. En los dos primeros tramos basta probar desigualdades
en los extremos $b=0,b_*$ de (9).

### 7.1. Desde 90 unitarios

Sea $f=a(z+e)-k+v(a+b+p-1)$ por (6).
Para $u=90$ se verifica $f-G\ge3W+22$ en $z=z_0$ y que la diferencia
no disminuye para $z=z_0+1$. En cada extremo la diferencia es afín en
$z$ y para $z$ fijo es afín en $b$. Al aumentar $u$, manteniendo
$v,t,p,z,b$, la pendiente es $s-e-3\ge1$.
Por tanto se cumple la desigualdad en todo el tramo.
Como $g\ge-G$, basta el §4.

### 7.2. De 9 a 89 unitarios con al menos 128 dobles exteriores

Se usan las cotas
$$
      f=M-\max(1,c/2)k,\qquad
      g_0=f+v-k+tz-v(2a+v-1)-(ut-ap)-G
$$
por (5)–(7). Se comprueba
$$
      f\ge W+k-2,\qquad g_0\ge0,\qquad f+3g_0\ge2W+k-7
$$
en $z=128$, permitiendo un déficit de 40 en la primera desigualdad solo
para $u=9,v=4$. Se comprueba también que ninguno de los tres márgenes
disminuya en $z=129$. De nuevo son afines en cada extremo de (9) y, con
$z$ fijo, afines en $b$.

En el caso del déficit, $c=5$. Si $B\ge40$, tenemos $k=T+B-c_A$ cuando
$w_A\ge4$, por lo que conviene precisar el margen. En este caso
$a=5$ y $c_A=1+2b+3p$. La primera cota da directamente
$$
        f-(2W-2)=4(p-1)+9e-5(4+3e)/2-2(9+3t-4)+2\ge-40 .
$$
Así $F\ge W+T-2$. Si $B<40$, la cota (8) mejora el factor $5/2$
en al menos $15/80$, pues para $i=5$ la diferencia es
$15/(2(2m_i+i-4))$ y con $i\le4$ es al menos $1/2$.
Se gana más de 40 al multiplicar por $k=K\ge256$.
En todos los casos se puede aplicar la primera alternativa del §4.

### 7.3. Tramo finito

Para $9\le u\le89$, $z_0\le z<128$ se recorre todo $0\le b\le b_*$
con $W\ge44$, $d+t\ge3$, omitiendo la retirada del §6.
Se toma la mayor cota entera inferior de $F$ que dan (6) y el segundo
refuerzo, redondeando las cotas hacia arriba. Se aplica (7).
Primero se prueban las alternativas 1 y 2 del §4 con $K$ en lugar de $T$
y sin cambiar 22 por 18.

Si no bastan, se prueban todas las opciones de recta de corte máximo.
Sean $a',b',p'$ sus cantidades de puntos de cada peso. Se usan
$0\le a'\le a$, $0\le b'\le d$, $0\le p'\le t$, suma al menos dos,
$B=a'+2b'+3p'-4\ge\max(t,W-K)$ y $T=W-B\ge7$.
Se exigen al menos seis exteriores, $u-a'+t-p'>0$, $d-b'+t-p'>0$
y (5) para la nueva recta. Si la terna es distinta de la de $A$,
se exige además
$$
         B\le k,\qquad (a'-v)_++(b'-z)_++(p'-e)_+\le1.
$$
En efecto $B$ es uno de los otros cortes y la segunda recta no puede
compartir dos puntos con $A$. Si las ternas coinciden, se conserva
la opción sin exigir estas dos pruebas.

En esta recta se aplica el §5 con $c'=\min(a,u-a'+1)$ usando ambos
refuerzos, incluido (8). Se usa el mayor de los dos valores de $f$,
el mayor de los de $g_0$ y el menor de los de $G$. Con $B,T$ conocidos,
se ensayan todos los criterios del §4.

| Triples | Extremos de los §§7.1–2 | Tuplas finitas | Requieren segunda recta | Opciones de esa recta |
|---:|---:|---:|---:|---:|
| 1 | 5232 | 40 946 916 | 9584 | 2 936 879 |
| 2 | 7930 | 30 917 449 | 5185 | 1 259 200 |

Cada extremo cuenta una elección de $u,v,p$ y de extremo de $b$.
Cada tupla finita fija $u,v,p,z,b$ con $t$ dado.
No se exige realizabilidad y se admiten parámetros de más.
En todas las opciones se verifica al menos un criterio, lo que termina
la prueba candidata. $\square$
