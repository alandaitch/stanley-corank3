# Margen de los dobles en la caída final

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Resultado candidato a mano.**
Sea $N$ una matroide sin lazos de rango tres.
Sea $M=N^*$ de rango $r\ge1$.
Tome el vector $h$ del complejo de independencia de $M$, con $h_{-1}=0$.
Si $h_{r-1}\ge h_{r-2}$, entonces $h$ es una O-sucesión pura.

Damos otra prueba del [teorema de la caída final](CAIDA_FINAL.md).
Solo usamos su cobertura tricolor, §3, y las fórmulas de conteo.
Omitimos las dos reducciones por cómputo.
La prueba no usa la Hipótesis U.

Trabaje sobre los puntos de la simplificación de $N$.
Llame peso de un punto al tamaño de su clase paralela.
Llame masa de una recta a la suma de sus pesos.
Por [Diferencias](DIFERENCIAS.md), §§2, 3 y 4.2, podemos suponer dos condiciones.

- La única caída ocurre en el grado $r$.
- Todos los pesos son uno o dos.

Llamemos unitarios y dobles a los puntos correspondientes.
Sean $u$ y $b$ sus cantidades, respectivamente.
Pongamos $s=u+b$, $n=u+2b$ y $m=r=n-3$.

## 2. Dos construcciones previas a mano

**Hasta tres puntos exteriores.**
Si alguna recta deja hasta tres puntos fuera, use [el marco sin interior](../../continuacion-ponderada/local/MARCO_SIN_INTERIOR.md).
Para tres exteriores independientes basta su unión de tres losas.
Recordemos directamente el caso restante.

Los exteriores están sobre otra recta.
Agregue los exteriores uno por uno, comenzando con la primera recta.
El primero da un producto directo con su clase.
Después use la [identidad por contracción](../../continuacion-ponderada/raiz/MARCAS.md).
Cada incorporación apila tantas escaleras inferiores como copias del punto agregado.
Cada escalera corresponde a las masas de los grupos de su contracción.
Para masa total $V$, un corte interno $c$ da la esquina $(V-c-1,c-1)$.

Ponga primero el grupo de la recta exterior, si existe.
Los demás son los puntos restantes de la primera recta, en orden fijo.
Al cambiar de centro, el grupo inicial gana el peso $a$ del centro anterior.
Si faltaba, aparece con ese peso.
Cada corte previo $c$ pasa a $c+a$.
El total también aumenta en $a$.
Cada esquina previa queda dominada por la nueva esquina correspondiente.
La proyección del ideal anterior cabe así en la escalera nueva.
Esto garantiza el pegado y la pureza por la identidad citada.

Desde ahora cada recta deja al menos cuatro puntos fuera.
En particular, $s\ge6$.

**Núcleo de dobles.**
Suponga que los dobles no son colineales.
Usaremos dos construcciones si se cumple alguno de estos supuestos.

- $b=4$ y $u\le3$.
- $b=5$, $u=3$ y ninguna recta contiene tres dobles.

En el primer supuesto, cada recta contiene a lo sumo $s-4\le3$ puntos.
En ambos, cada recta que toca un unitario contiene a lo sumo dos dobles.
Si los unitarios son independientes, use [el cubo](../../continuacion-ponderada/raiz/CUBO.md).
Si son colineales, use [la primera condición para excepciones colineales](../../continuacion-ponderada/geometry/COLINEALES.md).
En esa referencia el peso común vale dos.
Los grupos exteriores tienen hasta dos puntos.
Por eso basta la inclusión directa de las proyecciones y la transición por refinamientos.

Ambas construcciones parten de un ideal para el núcleo simple de los dobles.
Aquí ese ideal es inmediato.
Si no hay ternas colineales de dobles, use todos los monomios hasta grado $b-3$.
El núcleo simple es uniforme, con dual uniforme de corrango tres.
Si hay una terna colineal, entonces $b=4$.
El dual del núcleo simple tiene rango uno con tres elementos no lazos.
Sirve el ideal de orden $\{1,X,Y\}$.
La dilatación por dos es la del cubo.
Así no se requiere ningún resultado por enumeración.

## 3. Dos cotas geométricas del tablero

Sean $K$ la masa máxima y $e=n-K$.
Ya tenemos $e\ge4$.
Si $K=2$, la fórmula (1) de Diferencias da $h_r-h_{r-1}=n-2>0$.
Supongamos $K\ge3$.

Sea $\lambda_L=(w_L-3)_+$ para la masa $w_L$ de la recta $L$.
Pongamos
$$
 X=K-3=m-e,\qquad D=\sum_L\binom{\lambda_L}{2},
 \qquad H=h_{r-1},\qquad J=2h_r-H .
$$
Por el §2 de la caída final,
$$
 \sum_L\lambda_L\le m,\qquad
 H=\binom{m+1}{2}-\sum_L\binom{\lambda_L+1}{2}
 \ge\binom m2-D.                                                     \tag{1}
$$
El §3 de esa nota pide solamente
$$
 h_r\ge\left\lfloor\frac{H+e+m}3\right\rfloor.
$$
Basta probar
$$
 L=H+3J-2(e+m)>-6.                                                  \tag{2}
$$
En efecto, $L$ es par.
La cota equivalente $L\ge-4$ da el piso requerido.

Tenemos $2H\ge em$, pues $\lambda_L+1\le X+1$ en (1).
Resulta
$$
 L\ge\frac{(e-4)(m-4)}2-8+3J.                                     \tag{3}
$$
Para otra cota, retire una parte máxima.
Las restantes suman a lo sumo $e$.
Ninguna supera $e-1$.
En efecto, dos rectas comparten a lo sumo un punto de peso hasta dos.
Sus masas suman a lo sumo $n+2$.
Así, dos partes positivas suman a lo sumo $m-1$.

Por convexidad, las restantes aportan a $D$ a lo sumo $\binom{e-1}2$.
Basta concentrar las unidades hasta llenar una parte, con otra unidad sobrante como máximo.
Por (1),
$$
 H\ge\binom m2-\binom X2-\binom{e-1}2=eX+e-1.
$$
Entonces
$$
 L\ge(e-2)X-3e-1+3J.                                               \tag{4}
$$

Anotemos tres consecuencias.

- Si $J\ge1$, basta (3).
- Si $J\ge0$ y $m\ge8$, basta (4) para $X\ge4$.
  Para $X\le3$, tenemos $e\ge5$.
  En (3) solo falta $m=8$, $e=5$.
  La igualdad $2H=em$ exigiría sumar ocho usando solo treses.
- Si $J\ge-1$ y $m\ge10$, basta (3) para $e\ge6$.
  Para $e=4,5$, reemplace $X$ por $10-e$ en (4).

## 4. Conteo sobre dobles y unitarios

Sea $P$ la cantidad de rectas sin dobles.
Escriba $j_A$ para la cantidad de dobles de cada recta $A$.
Defina
$$
 R=\sum_{j_A\ge2}(j_A-1)-(b-1),\qquad
 E=\sum_{j_A\ge2}(2j_A-3),\qquad q=m-E.
$$
Por (5) de Diferencias y por (1),
$$
 J=P-R,\qquad q\ge0.                                               \tag{5}
$$
El valor $q$ acota la suma de incrementos sobre las partes iniciales $2j_A-3$.
Tomamos parte inicial cero cuando $j_A<2$.

Si $b=0$, tenemos $J=P-1\ge2$ por rango tres.
Si $b=1$, una recta entre dos grupos distintos del doble evita el doble.
Así $J=P\ge1$.
Supongamos $b\ge2$.
Ponga $k=\max_A j_A$.

- Para $k=b$, tenemos $R=0$ y $E=2b-3$.
- Para $k=2$, tenemos $E=\binom b2$ y $R=E-b+1$.
- Para $k\ge3$ y $t=b-k\ge1$, tenemos
  $$
   E\ge 2k-3+kt=3b-6+(k-3)(t-1).
  $$
  En efecto, fije una recta con $k$ dobles.
  Los $kt$ pares cruzados están en otras rectas.
  Cada otra recta con $j_A\ge2$ cubre a lo sumo $j_A-1\le2j_A-3$ pares cruzados.

Así $E\ge2b-3$ siempre.
Con dobles no colineales, $E\ge3b-6$.
Entonces $q\le u$, con la mejora $q\le u-b+3$ en el caso no colineal.

**Existencia de una recta sin dobles.**
Afirmamos $P\ge1$ si $b\le3$ o si los dobles no son colineales.
Suponga $P=0$.
Toda recta con $v\ge2$ unitarios contiene algún doble.
Su incremento sobre la parte inicial vale al menos $v-1$.

Si los unitarios no son colineales, sea $a$ su cantidad máxima por recta.
Una recta con $a$ unitarios y los pares cruzados exigen
$$
 q\ge a-1+a(u-a)\ge2u-3.
$$
Cada otra recta con $v$ unitarios cubre hasta $v-1$ pares cruzados.
La última desigualdad usa $(a-2)(u-1-a)\ge0$.
Si los unitarios son colineales y $u\ge2$, se necesita $q\ge u-1$.

Para $b\le3$ tenemos $u\ge3$, pues $s\ge6$.
No pueden ser colineales, pues dejarían hasta tres exteriores.
Con $u\ge4$ tenemos $2u-3>u$.
Con $u=3$ queda $s=6$, donde cada recta contiene solo dos puntos.
También hay una recta sin dobles.

Para $b\ge4$ con dobles no colineales, $q\le u-b+3\le u-1$.
Tenemos $u\ge2$ por $s\ge6$ si $b=4$, o por $q\ge0$ si $b\ge5$.
El caso no colineal de los unitarios exigiría $2u-3>u-1$.
El caso colineal exige $b=4$.
La recta de los unitarios contendría un doble y dejaría hasta tres exteriores.
Esto prueba la afirmación.

## 5. Dobles colineales y tres dobles independientes

El §4 ya cubre $b\le1$.
Suponga primero $b\ge2$, con dobles colineales.
Entonces $J=P\ge0$.
Si $b\le3$, tenemos $P\ge1$ por el §4.
Si $b\ge4$, quedan al menos cuatro unitarios fuera de su recta.
Entonces $m\ge9$.
En ambos casos basta el §3.

Con tres dobles independientes, $R=1$ y $J=P-1\ge0$.
Suponga $m\le7$, pues el §3 cubre $m\ge8$.
Como $u\ge3$, tenemos $m\ge6$.
Con $m=6$ todas las rectas son pares y $P=3$.

Con $m=7$ hay cuatro unitarios y cada recta contiene hasta tres puntos.
Así $X\le2$.
Para $X=1$, use $D=0$ y $H\ge21$ en (2).
Para $X=2$, tenemos $D\le3$ por (1).
Si $D\le2$, entonces $H\ge19$ y (2) vale.
Si $D=3$, hay tres rectas de masa cinco.
Cada una contiene dos dobles y un unitario.
Queda una unidad disponible en (1).
A lo sumo una recta con un doble contiene dos unitarios.
Quedan al menos cinco pares de unitarios para las rectas sin dobles.
Como cada una cubre hasta tres pares, $P\ge2$.
Basta $J\ge1$.

## 6. Cuatro o más dobles no colineales

Supongamos $b\ge4$ y $k<b$.
En todo este apartado $P\ge1$.
Usaremos varias veces la siguiente cuenta.
Si la mayor parte inicial es $c$, entonces
$$
 D\le D_{\rm inicial}+\binom{c+q}2-\binom c2.                      \tag{6}
$$
Cada unidad nueva incrementa $D$ en el valor anterior de la parte.
La unidad número $i$ lo incrementa a lo sumo en $c+i-1$.

### 6.1. Ninguna terna de dobles colineal

Sea $k=2$.
Entonces $E=\binom b2$.
Por (6), $D\le\binom{m-E+1}2$.
Así $H\ge(E-1)m-\binom E2$.
Usando $X\ge1$ y $J\ge b-E$,
$$
 L\ge(E-5)m-\binom E2+3b-3E+2.                                   \tag{7}
$$
Si $b\ge6$, use $m\ge E\ge15$.
El lado derecho vale al menos $E(E-15)/2+3b+2$.
Si $b=5$, tenemos $m\ge10$.
Para $m\ge11$, (7) da $L\ge-3$.
Para $m=10$, quedan tres unitarios y sirve el núcleo del §2.

Queda $b=4$.
Con $m\le8$ hay hasta tres unitarios y sirve el §2.
Suponga $m\ge9$.
Tenemos $J\ge-2$ y $H\ge5m-15$.

- Si $X\ge3$, sale $L\ge m-15\ge-6$.
- Si $X=2$, tenemos $D\le q=m-6$, pues cada parte dos requiere un incremento.
  Sale $L\ge\binom m2-5m+4\ge-5$.
- Si $X=1$, tenemos $D=0$.
  Sale $L\ge\binom m2-4m-4\ge-4$.

En la primera viñeta solo falta $m=9$, $X=3$.
Para igualar $D=\binom{m-5}2=6$, los tres incrementos deben tocar una misma parte inicial.
Eso exigiría $X=4$.
Así $L>-6$.

### 6.2. Tres dobles en una recta y uno o dos fuera

Sea $k=3$.
Si $b=4$, tenemos $R=2$ y $J\ge-1$.
El §2 cubre $m\le8$ y el §3 cubre $m\ge10$.
Para $m=9$ hay al menos cuatro partes positivas.
En efecto, hay una terna de dobles y tres pares restantes.
Por ello $3\le X\le5$.
Si $X=5,4,3$, respectivamente, tenemos $D\le11,9,7$.
Para verlo, concentre la suma restante en al menos tres partes de tamaño máximo $X$.
Los máximos respectivos se alcanzan con $(5,2,1,1)$, $(4,3,1,1)$ y $(3,3,2,1)$.
Resulta $L\ge36-D-3-36+2X\ge-4$.

Si $b=5$, hay una o dos ternas de dobles.
La pareja exterior a la primera terna determina si existe la segunda.
Cada terna sustituye tres pares por una parte inicial de tamaño tres.
Por tanto $E=10$.
Si hay $z$ ternas, $R=6-z$ y $D_{\rm inicial}=3z$.
Por (6),
$$
 D\le\binom{m-7}2+3(z-1),\qquad J\ge z-5.
$$
Como $X\ge3$ y $m\ge10$, se obtiene
$$
 L\ge7m-28-3(z-1)+3(z-5)-4m+6=3m-34\ge-4.
$$

### 6.3. Al menos cuatro dobles en una recta y uno fuera

Sea $k\ge4$ y $b=k+1$.
Las partes iniciales positivas son $c=2k-3$ y $k$ unos.
Tenemos $E=3k-3$ y $R=k-1$.
Podemos precisar (6) como
$$
 D-2X\le\binom{c+q}2-2(c+q).
$$
En efecto, sean $v_i$ los incrementos sobre cada parte inicial $c_i$.
Complete los incrementos hasta sumar $q$, si hace falta.
Para evitar disminuir $D-2X$, agregue cada unidad faltante a una parte máxima.
Esta parte mide al menos $c\ge5$.
Sea $v_1$ el incremento de la parte inicial $c$.
Como $X\ge c+v_1$ tras completar, tenemos
$$
 D-2X\le\binom c2-2c+\binom q2+(c-2)v_1+(q-v_1)
 \le\binom{c+q}2-2(c+q).
$$
Aquí usamos $\sum_i\binom{v_i}2\le\binom q2$ y $c_i\le1$ para $i\ne1$.

Sustituya $c+q=m-k$ y $J\ge2-k$.
Resulta
$$
 L\ge(k-2)m-\binom{k+1}2-5k+6.
$$
Para $k=4$, tenemos $m\ge10$ por los cuatro puntos exteriores.
La cota da $L\ge-4$.
Para $k\ge5$, sustituya $m\ge3k-3$.
Queda $L\ge(k-1)(5k-24)/2>0$.

### 6.4. Al menos seis dobles y dos fuera

Solo resta $k\ge3$, $b\ge6$, $t=b-k\ge2$.
Tenemos $m\ge E\ge3b-6\ge12$.
Toda parte vale a lo sumo $2k-3+q$.
Por ello $e=m-X\ge kt\ge8$.

Cada término $j_A-1$ positivo no supera $\lceil\lambda_A/2\rceil$.
Además, $\binom{\lambda_A}2\le X\lfloor\lambda_A/2\rfloor$.
Entonces
$$
 J\ge b-1-m+D/X.
$$
Combine esta cota con (1).
El coeficiente de $D$ en la cota inferior es $3/X-1\le0$.
Como $2D\le m(X-1)$, se obtiene
$$
 L\ge(e-7-3/X)m/2-2e+3(b-1).
$$
Tenemos $X\ge3$ y $e\ge8$.
Reemplace $3/X$ por uno y $m$ por doce.
Queda $L\ge4e-33\ge-1$.
Esto completa la prueba. $\square$

## 7. Control finito

El [programa](control_margen_dobles.py) produjo este [registro](margen_dobles.log).
Use Python 3.10 o posterior con las aserciones activas.

~~~sh
python3 -B control_margen_dobles.py
~~~

**Dato aritmético.**
Para $4\le m\le22$, recorrimos las particiones de suma hasta $m$.
La parte mayor vale hasta $m-4$.
Las dos primeras suman hasta $m-1$.
Son 18654 pares de tamaño y partición, incluyendo las listas vacías.
Probamos las cotas del §3.
También probamos las partes iniciales y cotas inferiores de $J$ de los §§5 y 6.
Quedaron 194761 casos, incluso combinaciones incompatibles con las incidencias reales.
El mínimo de la cota de $L$ fue $-5$, sin redondear por paridad.

**Dato geométrico.**
Para seis y siete puntos, exigimos cuatro puntos exteriores por recta.
Solo puede haber pares y ternas.
Agregamos ternas sin repetir pares.
Guardamos un representante por órbita bajo las permutaciones de los puntos.
Toda ampliación de otro representante se transporta mediante una permutación.
Por inducción sobre la cantidad de ternas, esto cubre todas las órbitas.
Los pares restantes determinan las demás rectas.

Obtuvimos un sistema de seis puntos y catorce de siete puntos.
Probamos todos los pesos uno y dos en cada representante.
Para cada soporte generador de $p$ puntos con $d$ dobles, sumamos
$$
 y^{n-p-d}(1-y)^{p-3}(1+y)^d.
$$
Esta contribución resulta de agrupar los subconjuntos por soporte en el numerador de Diferencias.
Bastan los últimos tres coeficientes.
Entre las 1856 asignaciones, 1015 presentaron una única caída final.
En 31 falló (2).
Todas cumplían las condiciones del núcleo del §2.
No se usó el control en la prueba.
