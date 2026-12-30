# Coeficientes de cortes para cuatro caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ de rango tres sin lazos con pesos uno y dos en su
simplificación. Sean $u$ la cantidad de puntos de peso uno,
$n$ el peso total, $\rho=n-3$ y $\mathbf h$ el vector del
complejo de independencia de $N^*$. Suponemos
$$
        \mathbf h_{\rho-5}\le\mathbf h_{\rho-4}>
        \mathbf h_{\rho-3}.
$$

**Teorema CFCT1, candidato asistido por cómputo.**
Si $u$ es par y $u\ge8$, o si $u$ es impar y $u\ge19$,
entonces $\mathbf h$ es una O-sucesión pura.

Por [Cortes de masa seis](CORTES_DE_MASA_SEIS.md), CMSX1,
basta tratar
$$
                    u\in\{8,10,12,14,16,18,19,20,21\}.
$$
Usamos la notación de CMSX. Recordamos
$$
 W=n-6,\quad c_L=(w_L-6)_+,\quad r=\max c_L,\quad
 s=W-r,\quad \delta=W-\sum c_L=2\lambda+\Delta,\quad
 \Delta\in\{0,1\},
$$
donde $w_L$ es la masa de la recta $L$. Las rectas grandes
tienen $c_L>0$. Su cantidad es $p$. Sea $k$ la cantidad de
cortes impares. Incluimos las rectas de dos puntos.

Por [Permutar las diagonales](PERMUTAR_DIAGONALES.md),
PDIA1, suponemos que hay al menos dos rectas grandes sin
un punto común a todas. Tenemos $s\ge8$.
En efecto, por el argumento inicial de CMSX solo hay que
revisar para $s\le7$ la unión de dos rectas grandes disjuntas,
una de masa siete. En tal caso $\delta=6$ y las demás rectas
tienen masa a lo sumo cuatro. Así $N_6+p-1-\delta<0$, contrario
a CMSX, (1).

## 2. Ajuste de la lista

Conservamos el tablero y el histograma (4) de CMSX y usamos
su lista del §3 con un solo cambio. Para $W$ par y $\Delta=1$
tomamos el camino hasta cero del **menor** corte impar después
de las parejas de impares, en vez del camino del mayor antes
de esas parejas. El orden de los demás cortes impares sigue
siendo decreciente, así como el de los pares. Si $r$ es
impar y hay un solo impar, este sigue yendo primero.

Sigue valiendo la cuenta de desniveles $h$ de CMSX, (7).
Escribimos $o$ para la cantidad de parejas de columnas con
altura común impar y $L=h+2o$ para la pérdida.
Para una recta $F$, denotamos por $i_F$ su cantidad de
unitarios y ponemos
$$
 p_F=\lfloor i_F/2\rfloor+2{\bf1}_{w_F\in\{3,5\}},\qquad
 R=\sum_F p_F-\lfloor u/2\rfloor .
$$
Los parámetros $B,J,S$ son los de CMSX. Buscamos $B\ge L$.

### $u$ par

Si $k=0$, la pérdida es cero y no se necesita estimación.
Si $k>0$ llamemos $v$ al corte impar mayor. Basta
$$
                              R\ge v-1 .                            \tag{1}
$$
Para $\Delta=0$ tenemos $B-h=R$, y $2o$ es la suma de las
diferencias en las parejas sucesivas de impares, a lo sumo
$v-1$. Para $\Delta=1$ se tiene $B-h=R+2$, y a las diferencias
se agrega el menor impar más uno. Resulta $2o\le v+1$ por el
orden decreciente.

### $u$ impar

Basta
$$
                  R+\sum_{F:\,c_F\text{ impar}}(c_F-1)\ge W-1 .    \tag{2}
$$
En efecto, por (3) y (7) de CMSX tenemos $B-h\ge R$.
De las columnas procedentes de un corte impar, las $c_F-1$
de su camino hasta dos pertenecen a parejas de altura común
par. Además una columna final queda sola, con altura común
cero al completar la pareja. Así
$2o\le W-1-\sum_{c_F\text{ impar}}(c_F-1)$.

## 3. Certificados de las cotas de incidencia

Si $u$ es par y $k>0$, tomemos una recta $A_1$ de corte $v$
del §2. Si $u$ es impar, elijamos $A_1$ con la mayor cantidad
de unitarios, sin exigir que sea grande.
Usemos $t,d$ para los unitarios y dobles de $A_1$ y
$z=u-t,y$ para los unitarios y dobles exteriores.
Se tiene $z+2y\ge s\ge8$.
Cuando $u$ es par se tiene $t$ impar, $1\le t<u$.
Cuando $u$ es impar vale $2\le t\le u$.

Para cada recta $F\ne A_1$ escribamos $a$ para el peso del
punto de $A_1$ que contiene, o cero si no lo tiene.
Sean $i,j$ sus cantidades de unitarios y de dobles exteriores.
Tenemos $i_F=i+{\bf1}_{a=1}$ y $w_F=i+2j+a$.
Escribamos $\pi=u\bmod2$ y definamos
$$
   g_F=p_F+\pi\,{\bf1}_{c_F\text{ impar}}(c_F-1),
   \qquad
   b=\begin{cases} 2/z&z\text{ impar},\\0&z\text{ par}.\end{cases}
$$

La [tabla](racionales_coeficientes_de_cortes.txt) da por cada par
$(u,t)$ cinco racionales $a_1,\ldots,a_5$, con $a_5\ge0$.
Cada fila empieza por $u,t$ y un denominador común positivo,
seguido por los cinco numeradores.
Estos números certifican
$$
 g_F\ge
 {\bf1}_{a=1}(a_1 i+a_2 j)+{\bf1}_{a=2}\,b i
             +a_3\binom i2+a_4ij-a_5c_F .                           \tag{3}
$$

Sumemos. Las rectas con $a=1$ reúnen $tz$ parejas
entre los dos conjuntos de unitarios y $ty$ entre unitarios
de $A_1$ y dobles exteriores. Las de $a=2$ reúnen $dz$
entre dobles de $A_1$ y unitarios exteriores.
Los pares exteriores se cuentan una vez.
Los cortes suman a lo sumo $z+2y$ al quitar el de $A_1$,
incluso si este es cero, pues $c_{A_1}\ge w_{A_1}-6$.
Por tanto, con $\epsilon=z\bmod2$,
$$
 \begin{aligned}
 \sum_{F\ne A_1}g_F &\ge 2d\epsilon+U+Vy,\\
 U&=a_1tz+a_3\binom z2-a_5 z,\qquad
 V=a_2t+a_4z-2a_5 .
 \end{aligned}                                                      \tag{4}
$$

Sea $y_0=\max(0,\lceil(8-z)/2\rceil)$. Los mismos certificados
dan $V\ge2\pi$ y
$$
 U+(V-2\pi)y_0>
 \begin{cases}
   t-7+\lceil z/2\rceil-1 & u\text{ par},\\
   u-7+\lfloor z/2\rfloor-1 & u\text{ impar},\ z\text{ impar},\\
   z+z/2-1 & u\text{ impar},\ z\text{ par}.
 \end{cases}                                                       \tag{5}
$$

Como $y\ge y_0$ y la suma del lado izquierdo de (4) es entera,
se puede tomar la cota de (5) sin la resta final de uno al
aplicarla en (4), ahora en sentido amplio.
Para $u$ par se tiene $z$ impar y $v=t+2d-6$.
Al sumar además $\lfloor t/2\rfloor-\lfloor u/2\rfloor
=-\lceil z/2\rceil$ obtenemos (1).
Para $u$ impar la resta de partes enteras es
$-\lfloor z/2\rfloor$. Con $z$ impar se obtiene
$u+2d+2y-7=W-1$ como pide (2).
Con $z$ par se obtiene $z+2y$. La recta $A_1$ tiene entonces
masa impar. Si excede seis agrega en (2) el término
$w_{A_1}-7$, y si no, ya se tenía $z+2y\ge W-1$.
Queda demostrado $B\ge L$.

### Alcance de las verificaciones

Los 87 certificados se comprueban con aritmética entera.
Para (3) recorremos $0\le a\le2$, $0\le i\le z$, $0\le j\le8$
con $i+j+{\bf1}_{a>0}\ge2$, imponiendo $i_F\le t$ cuando
$u$ es impar. Desde $j=7$ ambas expresiones son afines en
$j$, pues el corte es positivo y su paridad no varía.
Además de (3) se comprueba que al pasar de siete a ocho el
margen no disminuya. Esto incluye todos los $j$.
Se verifica también (5) y el signo requerido para $V-2\pi$.

## 4. El número de sueltas

El argumento inicial de CMSX, §4, hasta la mejora
$\Lambda\ge\lfloor u/2\rfloor+u-3$ para unitarios no
colineales, sirve ya para $u\ge8$.
Si los unitarios no son colineales da $S\ge h+u-3$ para $u$
par y $S\ge h+u-5$ para $u$ impar.
Por paridad de $S-h$ se sigue
$$
            J\ge h+6\quad(u\text{ par}),\qquad
            J\ge h+8\quad(u\text{ impar}).                          \tag{6}
$$

Si los unitarios son colineales, su recta $A_2$ tiene
masa al menos ocho y, para $u$ impar, corte impar.
Por CMSX, (3) y (7), resulta $S=h$.
Sea $Y$ la cantidad de dobles exteriores a $A_2$.
Se tiene $2Y\ge8$. Para cada unitario agrupemos los dobles
exteriores por recta. En total hay $uY$ incidencias.
Los grupos de tamaño uno cuentan para $M=N_3$.
Cada grupo de $j\ge2$ ocupa $\binom j2\ge j/2$ parejas
de dobles que no se pueden repetir. Por tanto
$$
                         M\ge Y(u+1-Y).
$$
Para $Y\le u$ esta cota da $M\ge u$ y vale (6).
Esto sucede si $u$ es par y $W\le18$, o si $u$ es impar
y $W\le24$, pues $2Y\le W+6-u$.

En la rama par con $Y>u$, cada grupo de tamaño dos da
una recta de masa cinco y cada grupo de $j\ge3$ una recta
de corte $2j-5\ge j/3$. La suma de los cortes fuera de
$A_2$ es a lo sumo $2Y$. Luego
$$
                    M\ge uY-2N_5-6Y\ge2Y-2\beta .
$$
Si $\beta<8$, resulta $M\ge4$ pues $Y\ge9$.

En todos los casos $S\ge h$.
Hemos justificado además (6) para $W\le24$ con una sola
salvedad posible, cuando $u$ es par, $W>18$ y $\beta\ge8$.

## 5. Capacidad

Usamos el criterio CMSX, §5, ahora con la pérdida del §2.
Los desniveles son cero o uno y no hay prescripciones de
marcas en el borde. La compatibilidad de paridad se sigue
del área como en CMSX. Se mantienen (6) y (7) de esa nota,
$B\ge L$ y $J\ge h$. Todo el caso de área suficiente se
aplica directamente. También vale el de $W\ge110$ y
$8\le s\le16$, porque la lista sigue empezando con un
camino de al menos $W-2s$ entradas. Si el corte mayor es
impar y ahora se empareja con otro impar, este último no
supera $s$.

En el caso restante repetimos el barrido de CMSX, §6,
con $8\le s\le49$, $W\le109$, $r=W-s>0$.
Exigimos $W\ge13$ en la rama impar por $u\ge19$.
Recorremos todas las particiones de $s-\delta$
en partes a lo sumo $\min(r,s-4)$ con $0\le\delta<s$.
Se omiten los casos de (13) de CMSX.

Para $W\le24$ impar usamos $J_*=h+8$.
Para $W\le18$ par usamos $J_*=h+6$.
En los demás casos usamos $J_*=h$.
Con esta cota se recorre $\alpha$ y se acota $\beta$ por
$\beta_*$ como en CMSX. Para $W$ par entre 20 y 24, si
$\beta_*<8$, podemos mejorar a $J_*=h+6$ en ese valor de
$\alpha$ por el §4. En tal caso se recalculan las cotas
para $\beta$ y $x$, descartando si $12\alpha+J_*>A$
donde $A$ es el área del tablero.

La comprobación de (12) de CMSX da resultado positivo
en todos los casos. Así se obtienen las marcas requeridas
y el §2 de CMSX termina la prueba de CFCT1. $\square$

## 6. Reproducción


El [control](control_coeficientes_de_cortes.cpp) lee los
[racionales](racionales_coeficientes_de_cortes.txt), obtenidos
por programación lineal. Para aceptar esos certificados solo
se requiere aritmética entera. El
[registro](coeficientes_de_cortes.log) informa 17 126
comparaciones de (3), además de las pendientes y de (5).
En el §5 hubo 1 494 888 listas y 65 990 161 valores de
$\alpha$ en total. El cotejo se reproduce en esta carpeta.

```sh
c++ -O3 -std=c++17 control_coeficientes_de_cortes.cpp -o control_coeficientes_de_cortes
./control_coeficientes_de_cortes | diff - coeficientes_de_cortes.log
```
