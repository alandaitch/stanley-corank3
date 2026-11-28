# Una clase de multiplicidad cinco

**Teorema.** Una matroide de rango tres tiene una clase de multiplicidad cinco.
Todas las demás clases tienen multiplicidad uno.
El vector $h$ del dual es una O-sucesión pura.
También se admite cualquier dilatación entera común de las multiplicidades.

Escribimos $W$ para la cantidad de puntos exteriores al centro quíntuple.
Sus rayos tienen tamaños $A\ge B\ge g\ge\cdots$ y son $s$ en total.
Hay $e$ rectas exteriores y la mayor longitud exterior vale $H$.
Las dos rectas principales del espacio ponderado pesan $K,J+2$, respectivamente, contando empates.
Definimos $k=W+5-K$.

## Las vidas de D″

Usamos la [reducción firmada](UN_PESO_Y_MUCHOS_PUNTOS.md), ahora con $a=5$.
Para $e\le W+1$ o $g\le2$ sirve la [pared geométrica](RECTAS_QUE_EVITAN_EL_CENTRO.md).
Cuando hay hasta dos rayos también sirve esa pared.
Si $J\ge k$, las dos rectas más pesadas contienen el centro.
En efecto, de lo contrario su intersección pesa hasta uno y $J+2\le k+1$.
Fuera de ambas quedan $k-J+3\le3$ puntos.
Si $g\ge3$, los tres puntos forman un único rayo y $H\le3$.
Este caso está cubierto por el [teorema hasta siete](../hall/SIETE_EXTERIORES.md).
En adelante $J<k$, $g\ge3$ y $e\ge W+2$.

Los niveles $i\ge5$ cumplen la vida por incidencia, según la reducción firmada.
Para $i=2,3,4$ fijemos $\delta=\#\{L\text{ exterior}:|L|\ge i+1\}$.
En el nivel dos podemos suponer $\delta\ge4$.
Con hasta tres exteriores largas sirve el [resultado de pocas rectas](../local/TABLERO_RAYOS_DOS_RONDAS.md).
En el nivel tres podemos suponer $\delta\ge3$.
Con hasta dos exteriores de tamaño cuatro o mayor sirven los [triángulos consecutivos](../raiz/TRIANGULOS_CENTRO.md).
En el nivel cuatro podemos suponer $\delta\ge2$.
Una única exterior de tamaño cinco o mayor permite el [criterio con reserva](../local/EXCEPCION_CUATRO.md).

Supongamos violada la vida antigua, con $\delta$ rondas submáximas y necesidad todavía positiva.
Si la principal contiene el centro, la reducción firmada da
$$ (i+1)\delta+i\binom\delta2<k\le\binom\delta2+5.$$
Esto es imposible en los tres rangos indicados.
Si la principal es exterior, $k+i-1\ge(i+1)\delta$, así que $k-\delta-4>0$.
Sean $t$ las rondas anteriores a la primera submáxima del nivel.
Para $t\ge2$, la desigualdad (E) de la reducción implica
$$i\binom\delta2+(i-1)\delta+5\le10.$$
Para $t=1$, combinar (C) y (D) mediante $K\le2\delta+7$ implica
$$(i-1)\binom{\delta+1}2+i\delta+7-2i\le15.$$
Ambas son imposibles ya para $(i,\delta)=(2,4),(3,3),(4,2)$.
Los miembros izquierdos crecen con $\delta$.
Con esto queda justificada la vida de todos los niveles.

## Un descuento adicional para los prefijos cortos

Sea $T$ la cantidad de rondas con prefijo regular positivo y $u_0>u_1$.
Sea $d_j=\#\{L\text{ exterior}:|L|\ge j+2\}$ para $1\le j\le3$.
Antes de cada ronda, la diferencia entre necesidades consecutivas no aumentó.
Inicialmente vale $d_j$ entre los niveles $j$ y $j+1$.
Esta identidad usa $j+2\le5$ en la corrección firmada del centro.
Si el nivel $j+1$ termina, la necesidad posterior en $j$ es a lo sumo $d_j$.
Si ambos son regulares sus pagos difieren hasta uno, siendo mayor el del nivel superior.
Si $j+1$ sale, su necesidad es menor que su oferta y que el pago superior.
Al desaparecer ambos niveles la afirmación es inmediata.

Los prefijos con exactamente $j$ regulares ocurren consecutivamente.
Contemos entre ellos únicamente las rondas con $u_0>u_1$.
Aparte de la primera, la necesidad en $j$ empezó con hasta $d_j$ unidades.
Cuando faltan $v$ rondas contadas, existen al menos $(j+1)v$ filas.
Además quedan hasta $j+u_j$ filas, por el argumento de vida.
Sumando los pagos resulta $v+(j+1)\binom v2\le d_j$ para esas rondas restantes.
Sea $h_j$ el mayor entero que satisface esa desigualdad.
Hay hasta $1+h_j$ rondas contadas con prefijo $j$.

Desde la primera ronda contada subsisten hasta $k$ filas.
Un prefijo de longitud $j$ gasta al menos $j+1$.
Para $m=3,4,5$ se obtiene
$$ mT\le k+\sum_{j=1}^{m-2}(m-j-1)(1+h_j). $$
También valen $2T\le k$ y $3T\le k+1+\lfloor\sqrt{d_1}\rfloor$.
Se utiliza la menor de esas cinco cotas enteras.
El presupuesto suficiente sigue siendo
$$ e\ge T+\binom J2-\binom{J-q}2, $$
donde $q$ es el prefijo regular de la primera ronda.
Este descuento se demostró en la [reducción general](UN_PESO_Y_MUCHOS_PUNTOS.md).

## Reducción de los parámetros

Por las dos rectas principales se tiene $e\ge(J-3)^2$ para $J\ge4$.
Además $e\ge k+J-1$ pues $e\ge W+2$ y $K\ge J+2$.
Si $J\ge20$, escribamos $f(e)=2e+J-2-\sqrt e-3\binom J2$.
Esta función crece para $e\ge1$ y $f((J-3)^2)=(J^2-21J+38)/2$.
Es positiva desde $J=20$. Así $3e\ge k+1+\sqrt e+3\binom J2$.
Esto paga el presupuesto sin descuento. En adelante $J\le19$.
Descartamos $H\le7$ por el resultado anterior.
También descartamos $W-H\le10$ por la [prolongación de una máxima](../local/PROLONGAR_MAXIMA.md).

El [enumerador de parámetros](sonda_cinco.cpp) fija, en ese orden, $J,e,k,K,A,B,g,H,s$.
Usa $e\ge AB\ge9$ y $e<2\binom J2+4$ en cualquier fallo, por $2T\le k$.
Recorre $J<k\le e-J+1$ y $J+2\le K\le e-k+3$.
La segunda masa de rayo cumple $B+5\le J+2$.
Además $A+5\le K$, $H\le K$, $\max(H,A+5)=K$ y $\min(H,A+5)\le J+2$.
Si hay una única masa máxima, todas las otras quedan bajo $J+2$.
El programa exige también que la segunda mayor masa sea posible.
Se usa $e\ge(A-1)(H-1)+1$ contando pares entre un rayo y una exterior máxima.
Vale $H\le s$, pues cada exterior toma hasta un punto por rayo.
Fijados tres rayos, las partes restantes están entre uno y $g$ y suman $W-A-B-g$.

Sea $I=\sum_L |L|$, sumado sólo sobre exteriores.
Siempre $I\ge AB+A(W-A)$ por las incidencias de los puntos.
También $I\ge(H-1)(W-H)+e+s-1$.
En efecto, fijemos una exterior máxima $L_0$.
Cada punto fuera de ella mira $H-1$ secantes exteriores o bien $H$.
La segunda opción sucede en todos los rayos que evitan $L_0$, con al menos $s-H$ puntos.
Por tanto $\sum_{L\ne L_0}(|L|-1)\ge(H-1)(W-H)+s-H$.
Agregar $H+e-1$ prueba la nueva cota.
Si $I-Wg\ge(e-W-1)(g-1)$ sirve el [criterio por grados](RECTAS_QUE_EVITAN_EL_CENTRO.md).

## Los filtros sobre histogramas

Pongamos $Q=\max(A,H)$. El primer ladrillo de D para el núcleo simple tiene demandas
$$D_x=\sum_L(|L|-x+1)^++\sum_u(g_u-x+1)^+-(Q-x+1)^+.$$
Ordenamos decrecientemente todos los rayos, situando el mayor al final.
El [criterio del primer ladrillo](RECTAS_QUE_EVITAN_EL_CENTRO.md) acepta el último rayo automáticamente.
Para un rayo anterior de tamaño $x\ge3$, alcanza su posición inicial siempre que ésta no exceda $W-Q$.
La última posición inicial entre rayos anteriores de tamaño $x$ es
$$ 1+\sum_{g_u\ge x}g_u-A-x.$$
El primer rayo anterior siempre funciona por el aporte unitario de su propia recta.
Por tanto, un fallo requiere algún tamaño presente $3\le x\le g$ tal que
$$ D_x\le W-Q-1,\qquad D_x\le\sum_{g_u\ge x}g_u-A-x.\tag{1}$$
Además $D_g\le W-Q-1$ necesariamente, pues $D_x$ decrece con $x$.

Las variables de histograma cuentan rayos adicionales de tamaños $1,\ldots,g$.
También cuentan exteriores adicionales de longitudes $2,\ldots,H'$.
Ya reservamos las partes $A,B,g$ y una exterior $H$.
Tomamos $H'=J+2$ cuando $H=K>J+2$ y $H'=H$ de otro modo.
La identidad de parejas es
$$ \sum_L\binom{|L|}2+\sum_u\binom{g_u}2=\binom W2.$$
Al borrar los $j$ mayores rayos, para $j=1,2,3$, cada exterior pierde hasta $j$ puntos.
Por ello la demanda inferior $\sum_L\binom{(|L|-j)^+}2$ cabe entre los rayos restantes.
Su capacidad es $\binom{W-\sum_{u\le j}g_u}2-\sum_{u>j}\binom{g_u}2$.

El primer pago regular del nivel $t$ exige
$$ R_t=\sum_L(|L|-t-1)^++\sum_u(g_u+4-t)^+-(K-t-1)^+-(s-1)(4-t)^+\ge k.$$
Dada una cota $T_0$ de $T$, se define $D=T_0+\binom J2-e$.
Si $D\le0$, el presupuesto alcanza.
Si $D>0$, sea $z$ máximo con $\binom z2<D$ y exijamos $R_{J-z}\ge k$.
En efecto, cualquier prefijo menor ya pagaría el presupuesto descontado.

El enumerador aplica consecuencias escalares de estas restricciones antes de construir los histogramas.
Se calculan extremos de $\sum\binom{g_u}2$ concentrando o equilibrando los rayos restantes.
La misma concentración maximiza la suma de sus bisagras $(g_u+4-t)^+$.
Con $n$ exteriores restantes y masa mínima $M$, equilibrarlas minimiza su demanda de parejas.
Si la pared deja capacidad $V$ para $\sum(\ell-g+1)^+$ en esas $n$ exteriores,
su masa es hasta $n(g-1)+V$ y sus parejas son hasta
$$ n\binom{g-1}2+(H'+g-2)V/2.$$
Esto sigue de $2[\binom\ell2-\binom{g-1}2]=(\ell-g+1)(\ell+g-2)$ cuando $\ell\ge g$.
Para cada $d_j$ se reservan las parejas obligatorias de $H$ y una por otra exterior.
Una exterior adicional de longitud al menos $j+2$ necesita $\binom{j+2}2-1$ parejas extras.
Cuando $j+2\ge g$ necesita también $j+3-g$ unidades de $V$.
Estas cotas superiores refinan $T_0$ mediante el presupuesto anterior.

## La decisión finita

Pasaron 2.245 conjuntos de parámetros. [Registro del enumerador](sonda_cinco.log)
El [control racional exacto](cinco_exacto.py) exige cantidades no negativas.
Usa las ecuaciones de número de rayos, masa, rectas y parejas.
Añade las cotas de $I$, $D_g$, $R_{J-z}$ y las tres sombras por rayos borrados.
Son relaciones lineales sobre los histogramas. La aritmética racional de Z3 decide su factibilidad.
En 2.031 conjuntos los requisitos ya son incompatibles.
Para los restantes se prueba (1) en cada cardinalidad posible $x$.
Fueron incompatibles otras 1.120 ramas. Subsistieron nueve relajaciones racionales.

El [último enumerador entero](cinco_residual.cpp) recorre los histogramas de esas nueve ramas.
Construye las particiones de rayos en orden decreciente, con suma y cantidad fijadas.
Elige después la multiplicidad de cada longitud exterior, desde $H'$ hasta dos.
Verifica parejas, incidencia mínima, ambos techos de pared y necesidad mínima $R_{J-z}$.
Puede omitir las tres sombras, conservando así un conjunto mayor.
Para cada resultado ejecuta D″ sobre sus filas explícitas y comprueba cada cadena.
Quedan dos histogramas y ambos admiten cadenas. [Registro completo](cinco_exacto.log)
Con la conversión firmada y la dilatación se concluye la demostración. $\square$

**Reproducción.** Compilar ambos programas C++17 con las aserciones activas.
Ejecutar `python3 cinco_exacto.py /ruta/al/enumerador /ruta/al/ultimo` con `z3-solver` instalado.

**Controles adicionales.** El segundo histograma proviene de ocho direcciones del plano afín sobre siete elementos.
Conservamos seis grupos completos, dos puntos del séptimo y uno del octavo.
El [constructor](quinta_transversal.py) verifica la incidencia de cada pareja.
También reconstruye los coeficientes del dual quíntuple y los de los 16.988 monomios.
[Registro de la realización](quinta_transversal.log)

La [auditoría independiente](../hall/rev_presupuesto_cinco.py) comprobó las nuevas cotas en 180 geometrías.
Contrastó 841 rondas contadas y 111 paredes iniciales. [Registro independiente](../hall/rev_presupuesto_cinco.log)

La [segunda enumeración](../local/rev_cinco_entero.cpp) prescindió de programación lineal y SMT.
Recorrió directamente 1.275.949 particiones de rayos mediante aritmética entera.
Obtuvo los mismos dos histogramas y construyó ambas cadenas. [Registro independiente](../local/rev_cinco_entero.log)
