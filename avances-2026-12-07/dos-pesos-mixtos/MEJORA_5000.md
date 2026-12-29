# Dos caídas con cinco mil clases unitarias en el dual

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** El teorema del §1 de [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), abreviado TC, vale con $u\ge5000$ en lugar de $u\ge10^{15}$.

**Corolario candidato asistido por cómputo por los resultados previos.** Sea $M$ una matroide de corrango tres. Quite sus colazos y llame $M_0$ al resultado, $r$ a su rango y $h$ al vector de sus independientes. Si $M_0^*$ tiene al menos 5000 clases paralelas de un solo elemento y
$$
                              h_{r-2}\ge h_{r-3},
$$
entonces $h$ es una O-sucesión pura. Se permiten todas las demás multiplicidades y cualquier cantidad de exteriores por recta. Al reponer los colazos solo se agregan ceros finales y se mantiene el polinomio realizado.

En efecto, se aplica el argumento del §5 de [Seis o siete exteriores](SEIS_Y_SIETE_EXTERIORES_DOS_CAIDAS.md) con dos sustituciones. Para triples de rango tres se usa el refuerzo a 5000 de la [revisión de Tres pesos](REVISION_TRES_PESOS_DOS_CAIDAS.md), §§2–3. Para uno o más triples de rango a lo sumo dos con ocho o más exteriores por recta se usa el presente teorema. Los demás casos de aquel argumento ya admiten 5000 o menos. Las dependencias por cómputo del corolario siguen vigentes.

## 2. Datos y criterios

Para el teorema trabajamos en rango tres sin lazos, con $u$ unitarios, $b$ dobles y $t\ge1$ triples de rango a lo sumo dos. Cada recta deja al menos ocho puntos fuera. Se mantiene la hipótesis $h_{r-2}\ge h_{r-3}$ de TC. Usaremos su notación
$$
 W=u+2b+3t-4,\quad T=h_r,\quad D=h_{r-2}-h_{r-1},\quad
 J=h_{r-1}-h_r,\quad \Lambda=T-D,\quad g=J-2D.
$$
El número de unitarios, dobles y triples de una recta $L$ se denota por $u_L,b_L,t_L$. Escribimos $c_L=(w_L-4)_+$ para su longitud de corte. Sea $A$ una recta con el máximo número $a$ de unitarios y $v=u-a$. Cuando se trabaja junto a una recta de masa $w$, el ancho que se quiere usar es $k=n-w$. Para los criterios independientes del orden se usa $K=\min(W,n-\max w_L)$.

### Mejora del §2.2 de TC

Cuando $t\ge2$, bastan $K\ge120$ y $\Lambda\ge34W$ con los intervalos en cualquier orden. Para $g\ge0$ se sigue de $F_1\ge\Lambda-(W+u)/2\ge4W$. Supongamos $g<0$. En TC elegimos
$$
          L_0=\min\big(\lceil4D/K\rceil,\lfloor W/3\rfloor\big).
$$
El cambio no dificulta distribuir las franjas. Si se elige el segundo término se admiten todos los grupos de tres filas disponibles. Cuando se elige el primero se usa la cota anterior sobre la capacidad media. Al tomar $p=(L_0-R)_+$ con $R=J-D\ge0$, el margen exigido en (6) de TC satisface
$$
               29p+4L_0+23W\le34W .
$$
Para $p=0$ sigue valiendo $y=2D-J+L_0>0$. Para $p>0$, por (2) de TC se tiene $D\ge K$ y de ahí
$$
                   24p\le96D/K+24\le120D/K\le D .
$$
Así se mantiene la prueba del criterio.

## 3. Uno o dos triples

En el §3 de TC conservamos la rama inicial $\Lambda\ge80W$ y $K\ge200$ y su prueba original. Cuando $F_1<163W$, se mantiene $v\le488$ y obtenemos
$$
                k<489W/(u-489)<W/8.
$$
Aquí usamos $A$ y el mismo conteo de incidencias del §3 citado. Si $\Lambda\ge80W$ pero $K<200$, se elige una recta de masa máxima, también con $k<W/8$. En las demás ramas, $F_1\le2\Lambda+F_3<163W$ porque $F_3\le2W$.

Para $F_1\ge7W$ se aplican de nuevo (3) o (4) de TC, según el signo de $g$. En efecto $\Lambda\ge5W/2$, y para $g<0$ se tiene
$$
               3\lceil -g/k\rceil\le3W/4+3<W-k.
$$

Si $F_1<7W$, siguen valiendo $v\le20$ y $(a-1)k<21W$. Para usar la retirada basta (8) de TC y que todos los triples estén en $A$. En caso contrario se tendría $b_A\le k+190$ por el argumento allí dado. De $W\le u+3k+382$ se sigue
$$
          k<21(u+382)/(u-84)<24.
$$
La cuenta de pares exteriores da $F_1\ge8(u-20)-\binom{23}2>7W$, contradicción. Se puede aplicar entonces la retirada y la inducción de TC. La cota $k<W/8$ basta para que la recta de la retirada siga siendo la de masa máxima tras quitar un doble, pues las restantes pesan a lo sumo $k+3$. Esto cierra los casos $t=1,2$.

## 4. Cotas nuevas para $t\ge3$

Sea $P$ la recta de los triples, $c=u-u_P$ y $\alpha=b-b_P$. Denotemos por $E,Q$ las cantidades de TC, §4. Por (9)–(11) de esa nota se tiene
$$
 (t-2)\alpha\le\min(c,v+4),\quad E+Q\le u,\quad
 \Lambda\ge\max\left(\frac{u(v-16)}6,\frac{c(b_P+u_P-4)}2\right).       \tag{1}
$$

En la retirada de triples del §4.1 de TC podemos bajar la cota hasta
$$
                              t\le v+10.                             \tag{2}
$$
Si $t>v+10$, entonces $\alpha=0$. A lo sumo $v+4$ unidades de presupuesto en cortes quedan fuera de $A$ y $P$, y si son distintas $A$ contiene a lo sumo un triple. Hay un triple que se puede retirar por la misma regla de TC. Una recta distinta de $P$ deja aún fuera al menos $t-2\ge9$ triples. La restitución del intervalo de $P$ en el extremo derecho no cambia.

Por convexidad en $3\le t\le v+10$, usando (1),
$$
    2\alpha+3t\le \frac{2(v+4)}{t-2}+3t\le3v+32,\qquad
    W\le u+2b_P+3v+28.                                              \tag{3}
$$

### Parejas de unitarios a ambos lados de $A$

Se cumple además
$$
             \Lambda\ge \frac{2v(u-v)}3-\frac{8u}3.                   \tag{4}
$$
Tomemos una recta $L$ y sean $h,i$ sus unitarios dentro y fuera de $A$, respectivamente. Si tiene triples, $hi\le(u_L-1)_+$ pues $h\le1$ o $i=0$. Si no,
$$
                 hi\le \tfrac32(2-b_L-[w_L=2])+c_L.
$$
En efecto para masa dos o tres se verifica directamente. Para masa al menos cuatro el lado derecho se reduce a $u_L-1+b_L/2$. Cuando $h=1$ alcanza $i$. Cuando $hi=0$ es no negativo, incluso para $u_L=0$ porque entonces $b_L\ge2$.

Al sumar, el lado izquierdo da $v(u-v)$. La identidad de los pares de TP, §5, con $\tau=0$ da $\sum_{t_L=0}(2-b_L-[w_L=2])=\Lambda+(t-1)\alpha$. Así
$$
             v(u-v)\le \tfrac32\big(\Lambda+(t-1)\alpha\big)+E+Q .
$$
Por (1), $(t-1)\alpha\le2u$. Esto prueba (4).

## 5. Cuando quedan muchos unitarios fuera

Si $v\ge1000$, tenemos $K\ge v$ porque toda recta deja al menos $v$ unitarios fuera. Por (1), $\Lambda\ge164u$. Si fuera $\Lambda<34W$, usando $c\ge v$ resultaría $b_P<4+68W/v$. Por (3),
$$
                W<4u+36+0{,}136W,\qquad W<4{,}65u .
$$
Esto contradice $164u\le\Lambda<34W$. Basta el criterio del §2.

En adelante $v<1000$. Suponga primero $A=P$. Tenemos $c=v\ge4$, $s=v+\alpha\le2v$ puntos exteriores, $s\ge8$ y $k=v+2\alpha\le3v$. Por los conteos de TC,
$$
 F_1\ge (u-v)s-\binom s2+v(u-v+b_P+t-1),\qquad F_3\le t s .
$$
Por (2) se deduce
$$
 \begin{aligned}
 F_1-F_3&\ge s(u-3v-10)+v(u-v-1+b_P)\\
        &\ge 0{,}39u s+v(0{,}79u+b_P)\\
        &\ge 2u+4b_P+30v+56\ge 2W+8k .
 \end{aligned}
$$
Esto da (3) de TC para $g\ge0$ y la cota de $\Lambda$ de (4) de TC para $g<0$. En esta última rama, $3\lceil-g/k\rceil\le3t<W-k$ porque $W-k=u-v+2b_P+3t-4$.

Supongamos ahora $A\ne P$. Entonces $c\ge u-v-1\ge0{,}8u$. Si $120\le v<1000$, por (4) obtenemos $\Lambda\ge61u$. Si $\Lambda<34W$, por (1) se tendría $b_P<4+68W/(0{,}8u)$, y por (3),
$$
                W<1{,}61u+136W/(0{,}8u)<1{,}67u .
$$
En esta expresión la última cota se obtiene despejando $W$ de la primera. Es incompatible con $\Lambda\ge61u$. Usamos de nuevo el §2 con $K\ge v\ge120$.

Si $v\le119$ y $b_P\ge100$, se tiene
$$
         \Lambda\ge0{,}48u(b_P-4)\ge34(1{,}08u+2b_P)\ge34W.
$$
La primera cota usa $c\ge u-120$ y la segunda se comprueba en $b_P=100$ y por pendientes. Además $K\ge\min(c,2(b_P-1))\ge120$, por los unitarios fuera de $P$ y los dobles de $P$ fuera de cada otra recta. Concluimos por el mismo criterio.

## 6. Pocos puntos fuera de $A$

Solo resta $A\ne P$, $v\le119$, $b_P\le99$. Sea $h$ la cantidad de dobles fuera de $A$, $j$ la de triples fuera de ella y $e=b_A+t_A$. Definamos
$$
         s=v+h+j,\quad k=v+2h+3j,\quad z=2v+h.
$$
Dejamos el intervalo de $P$ en el extremo derecho y el de $A$ en el izquierdo. Para usar el ancho $k$ transponemos el tablero. Por (1), (2) y la intersección de las rectas,
$$
 \alpha\le v+4,\quad j\le v+10,\quad e\le v+6,\quad
 z\le460,\quad s\le z+10,\quad k\le3s<W.
$$

### Si $3\le z\le460$

Usamos
$$
 F_1\ge (u-v)s-\binom s2+v(u-v-1),\qquad F_3\le j(u+\alpha)+s.
$$
En efecto, cada triple exterior a $A$ agrupa los puntos que no están en $P$. Si hay un triple en $A$, este agrupa las $s$ posiciones exteriores a $A$. Resulta
$$
 F_1-F_3\ge zu-vs-s^2/2-v(v+1)-j\alpha-s.
$$
Como $W\le u+3e+3s$ y $k\le3s$, para tener $F_1-F_3\ge2W+8k$ basta
$$
 u(z-2)\ge vs+s^2/2+v(v+1)+j\alpha+31s+6e .
$$
El lado derecho es a lo sumo $2z^2+60z+500$, usando $v\le z/2$ y las cotas iniciales del §6. Por concavidad de la diferencia, $5000(z-2)$ lo domina en todo el intervalo. Basta evaluarla en $3$ y $460$.

Para la altura comprobemos $3F_3+3k\le k(W-k)$. Como $W-k\ge u-v-4$ y $k-3j=v+2h$, basta
$$
 (v+2h)u\ge k(v+7)+3j\alpha+3s .
$$
El lado derecho es a lo sumo $3z^2+60z+400$ por las mismas sustituciones. Se cumple $2500z\ge3z^2+60z+400$ verificando los extremos. Como $v+2h\ge z/2$, se obtiene la altura requerida. Aplicamos entonces (3) de TC para $g\ge0$ y (4) de TC para $g<0$.

### Si $z=1,2$

Aquí $v=0$ y $h=1,2$, o bien $v=1$ y $h=0$. Así $s\le12$, $e\le7$, $d=s+e\le19$ y $k\le36$. Usamos (13) de TC,
$$
 T-J\ge v(u-d-1)-2d^2.
$$
Para $v=1$ alcanza por sí sola la cota de (5) de TC. Para $v=0$ hay un doble exterior y al menos dos triples exteriores. Las parejas ordinarias de uno de esos triples con unitarios de $A$ dan $D\ge u-s$ por (1) de TC, eligiendo otro triple en esa fórmula. Las parejas ordinarias del doble dan $R\ge u-s$. Por tanto
$$
 T-J+\min(D,R)/2\ge-722+4988/2=1772\ge k^2+7k .
$$
Se cumple de nuevo (5) de TC.

### Si $z=0$

Tenemos $v=h=0$, luego los exteriores son todos triples. El §4.4 de TC se aplica directamente, sin cambios de tamaño. Esto concluye la prueba candidata. $\square$

## 7. Control de las estimaciones

[Programa](control_mejora_5000.py) y [registro](mejora_5000.log). Se usó Python 3.12.16, sin dependencias adicionales.

~~~sh
python3 -B control_mejora_5000.py
~~~

El control comprueba los márgenes en 507 500 pares $(v,t)$ y 19 616 pares $(z,v)$. Además calcula por conteo de incidencias los parámetros de 4902 ejemplos con $t\ge3$, $u\in\{5000,5001,12000\}$ y hasta mil millones de dobles en $P$. Se eligen iguales o disjuntas la recta de los triples y la que concentra los unitarios. Las demás rectas son parejas. Se verifican las condiciones numéricas de las construcciones sin expandir las clases paralelas ni generar tableros de ese tamaño. La prueba a mano del refuerzo no utiliza estas comprobaciones.
