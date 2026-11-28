# Contraer un punto y marcar una escalera

Fijemos un punto $p$ del dual sin lazos, de rango tres.
Denotemos por $Q$ la eliminación de toda su clase.
Suponemos que $Q$ conserva rango tres.
El caso de rango dos resulta de una suma directa.
Sea $P$ la contracción de un representante, eliminando sus copias restantes.
Escribimos $W$ para el peso exterior y $a$ para el peso de $p$.
$H_X$ denota el polinomio $h$ del **dual** de $X$.

## Incremento positivo

Escribamos $[a]_y=1+y+\cdots+y^{a-1}$.
Por eliminación y contracción repetidas,
$$H_{N(a)}=y^aH_Q+[a]_yH_P.$$
En cada contracción, las copias restantes de $p$ se vuelven lazos.
Su factor en $T(1,x)$ es $x$ por copia.
Sumando esas contribuciones y sustituyendo $x=1/y$ resulta la identidad.
La rama final de eliminación conserva rango tres.

Definamos $T=H_P-(1-y)H_Q$. Entonces
$$T(y)=\sum_{L\not\ni p} y^{W-w_L}H_{N|L}(y).\tag{1}$$
Sumamos todas las rectas que evitan $p$, incluidas las ordinarias.

**Prueba.** Para una matroide $X$ de peso $v$ y rango $s$,
$$H_X(y)=y^{v-s}\sum_{A\text{ genera }X}(1/y-1)^{|A|-s}.$$
Esto resulta tomando complementos en la definición del vector $h$.
Sacamos el factor $y^{W-2}$ de la diferencia que define $T$.
Con $x=1/y$, restamos $(x-1)T_Q(1,x)$ de $T_P(1,x)$.
Cada subconjunto generador de $Q$ también genera $P$, con contribuciones idénticas.
Los restantes generan una recta de $Q$, cuya clausura original evita $p$.
En efecto, generar $P$ equivale a generar rango tres agregando $p$.
Cada subconjunto restante determina una única recta $L$.
Su contribución tiene exponente $|A|-2$, el correspondiente a $N|L$.
Reemplazar $y^{W-2}$ por el factor propio de $L$ produce (1). $\square$

En particular $H_{N(a+1)}-H_{N(a)}=y^aT(y)$ tiene coeficientes no negativos.

## Criterio exacto para un pegado

Ordenemos las clases de $P$ y llamemos $g_1,\ldots,g_s$ a sus pesos.
Para cada suma parcial interna $l$ marcamos la esquina $(W-l-1,l-1)$.
Sea $E$ el conjunto de divisores de esas esquinas en dos variables.
Sus esquinas tienen grado $W-2$.
Las franjas entre cortes consecutivos tienen anchura $W-l$ y altura $g_i$.
Sumando sus series geométricas obtenemos
$$(1-y)^2 H_E=1-\sum_i y^{W-g_i}+(s-1)y^W.$$
La misma identidad resulta contando subconjuntos generadores de $P$.
En consecuencia $H_E=H_P$.

Elijamos marcas $U\subseteq E$, incluyendo cada esquina.
Para $x=(x_1,x_2)$, pongamos $|x|=x_1+x_2$.
Escribamos $u\ge x$ para dominación coordenada a coordenada.
Definamos $d(x)=\min_{u\in U,\ u\ge x}(|u|-|x|)$.

**Proposición.** Existe un ideal puro para $H_Q$ con proyección contenida en $E$
si y sólo si alguna elección de marcas satisface
$$\sum_{x\in E} t^{d(x)}
     =\sum_{L\not\ni p} t^{w_L-2}H_{N|L}(1/t).\tag{2}$$
Con esas marcas, toda multiplicidad positiva $a$ admite un certificado.

**Prueba.** Demos a cada columna $x$ exactamente
$$h(x)=W-2-|x|-d(x)$$
monomios, con alturas desde cero hasta $h(x)-1$.
Su altura es el máximo de $W-2-|u|$ sobre marcas dominantes.
Cada marca aporta una caja, salvo las esquinas de altura cero.
Cada caja positiva tiene esquina tridimensional de grado $W-3$.
Su unión es un ideal puro cuando contiene al menos una caja.
Al sumar las columnas obtenemos
$$(1-y)H_{\Gamma}=H_P-\sum_{x\in E}y^{W-2-d(x)}.$$
Usando (1), esta igualdad da $H_\Gamma=H_Q$ exactamente bajo (2).
$H_Q$ tiene término constante positivo, garantizando una caja en ese caso.

Recíprocamente, tomemos cualquier ideal puro para $H_Q$ cuya proyección quepa en $E$.
Los maximales tienen grado $W-3$.
En efecto, $[y^{W-3}]H_Q=T_Q(1,0)>0$ para $Q$ sin lazos.
También se deduce de la fórmula por rectas del informe semilineal.
Marquemos las proyecciones de esos maximales y todas las esquinas de $E$.
Las alturas recuperan exactamente las cajas originales. Por tanto vale (2).

Finalmente apilemos $a$ copias de $E$, colocando $\Gamma$ por encima.
La inclusión de proyecciones garantiza cierre por divisores.
Los maximales superiores tienen grado $W+a-3$.
Los restantes maximales pertenecen al último piso, sobre esquinas del mismo grado total.
La identidad de eliminación y contracción da su polinomio. $\square$

## Alcance

Es un criterio necesario y suficiente para ese pegado, con ese orden elegido.
Falta demostrar que siempre existan un centro, un orden y marcas apropiadas.
El control SAT adjunto encontró marcas para varios Fano con pesos heterogéneos.
La asignación por parejas consecutivas puede fallar incluso con pesos unitarios.
