# Tres caídas y pesos hasta tres con umbral absoluto de masa exterior

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema candidato.** Sea $N$ de rango tres sin lazos. Los pesos son
los tamaños de las clases paralelas. Suponga que hay $u$ puntos de
peso uno, $b$ de peso dos y $t\ge1$ de peso tres en la simplificación,
sin otros pesos. Escriba $r=u+2b+3t-3$ y sea $h$ el vector del
complejo de independencia de $N^*$. Para cada recta $L$ sea $w_L$ su
masa, contando también las rectas de dos puntos. Sean
$$
 W=r-2,\qquad c_L=(w_L-5)_+,\qquad B=\max_L c_L,\qquad K=W-B.
$$
Si
$$
                 h_{r-3}\ge h_{r-4},\qquad K\ge10^{55},
$$
entonces $h$ es una O-sucesión pura.

El interés del umbral es que no depende de ninguna de las tres
cantidades de puntos. No se ha intentado optimizar el valor. Se
utilizan resultados anteriores, algunos asistidos por cómputo.
La reducción de esta nota es a mano.

Usamos [Diagonales con unitarios](DIAGONALES_CON_UNITARIOS.md), DU,
y [Reserva de edades](RESERVA_DE_EDADES.md), RE. Por DU y por
[Dos caídas](DOS_CAIDAS_EN_CORRANGO_TRES.md) podemos suponer
$$
         t>K/30000-1\ge K/31000,\qquad k=h_{r-3}-h_{r-2}>0 .
$$
Para cada recta denotamos por $i_L,h_L$ sus cantidades de unitarios
y triples. Como en DU,
$$
 \begin{aligned}
  \delta&=W-\sum c_L=h_{r-3}-h_{r-4}\ge0,\qquad
  \tau=1-t+\sum(h_L-1)_+,\qquad 0\le\tau\le K,\\
  F&=\sum i_L-u,\qquad k=\#\{L:w_L\ge5\}-1-\delta.
 \end{aligned}
$$
Sea $s$ el número de rectas de masa cuatro con triple. Sea $L_0$
el número de rectas de masa tres más el de rectas de masa cinco
sin triple. Definimos
$$
     P=1+\delta+\#\{L:c_L>0\}+\tau,\qquad X=F-s-L_0 .
$$
Tenemos $1\le P\le 3K+2\le4K$ al excluir un corte máximo.

Por RE basta tratar el caso
$$
                           k<10^{12}K.                                \tag{1}
$$
Demostraremos que entonces $s\ge10^{20}P$ y $F\ge20W$. Por RE podremos suponer
además $X<10^{20}P$. Estas dos limitaciones fuerzan una geometría
incompatible con $k>0$.

## 2. Concentración de los triples

Sea $A$ una recta con el máximo número $m$ de triples y $e=t-m$.
Sea $A_*$ una recta de corte máximo, que no tiene que ser $A$.
Cada recta con $h_L\ge2$ triples tiene $c_L\ge h_L-1$. Contando
parejas dentro de $A_*$ y en las demás rectas resulta
$$
         t(t-1)\le m(m-1)+mK,\qquad
         m\ge\frac{t(t-1)}{t+K}\ge t/62002 .
$$
Para cada triple exterior a $A$ hay $m$ parejas con los de $A$.
Como mucho una por exterior cae en $A_*$ pues si $A_*\ne A$ se
intersecan a lo sumo en un punto. Cada recta que sirve a estas
parejas tiene un solo triple en $A$ y sirve a lo sumo a $h_L-1$
parejas. Por tanto
$$
                              (m-1)e\le K .
$$
De la primera cota de $m$ se deduce $e\le3\cdot10^9$, así que
$m\ge t/2$ y $m-1\ge K/100000$. En particular $e\le100000$.

Sean $z,v$ las cantidades de dobles y unitarios fuera de $A$.
Al contar las parejas de un triple de $A$ y un doble exterior,
a lo sumo $z$ caen en $A_*$. Cada recta que sirve a tales parejas
tiene masa al menos cinco y sirve a lo sumo a $1+c_L$ parejas
pues la masa disponible además del triple es $2+c_L$. Luego
$$
             (m-1)z\le k+1+\delta+K,\qquad z\le10^{18}
$$
por (1). La masa exterior de $A$ es al menos $K$, luego
$v\ge K-3e-2z\ge K/2$.

Por último, al contar las parejas de un triple de $A$ con un
unitario exterior quedan al menos $(m-1)v$ fuera de $A_*$.
O bien dan una recta de las contadas por $s$, o bien se agrupan
de a lo sumo $2+c_L$ por recta de masa al menos cinco. Así
$$
          s\ge (m-1)v-2(k+1+\delta)-K\ge K^2/10^6\ge10^{20}P .
$$
También $F\ge20W$. Cada unitario exterior a $A$ ve los $|A|$
puntos de la recta en rectas distintas, así que $F\ge v(|A|-1)$.
Como $|A|\ge m\ge K/100000$, $v\ge K/2$ y
$W\le3|A|+v+3e+2z\le3|A|+2v$, se obtiene la afirmación.
Por RE queda solo el caso
$$
                             k<10^{12}P,\qquad X<10^{20}P .                             \tag{2}
$$

## 3. Concentración de los unitarios

Toda recta contada por $s+L_0$ tiene al menos un unitario. Por tanto
$$
           Z=\sum_L(i_L-1)_+\le u+X\le 10^{21}u,
$$
pues $u\ge v\ge K/2$. Se elige una recta $E$ con el máximo número
$n$ de unitarios y se cuentan todas las parejas de unitarios y luego
las parejas que cruzan la recta. Se tiene
$$
             u(u-1)\le nZ,\qquad n(u-n)\le Z .
$$
En la segunda cuenta cada recta distinta de $E$ que sirve a una
pareja tiene exactamente un unitario de $E$ y da $i_L-1$ parejas.
Se obtiene $n\ge u/(2\cdot10^{21})$ y $u-n\le2\cdot10^{42}$.
En particular $n\ge u/2$ y, al sustituir de nuevo, $u-n\le2\cdot10^{21}$.

Las rectas $A,E$ son distintas porque $v>2\cdot10^{21}$. Ambas
tienen corte positivo. Descontadas las dos, por el §2 queda
$$
     \delta+\sum_{L\notin\{A,E\}} c_L
       =W-c_A-c_E\le 3e+2z+(u-n)+5\le3\cdot10^{21}.                 \tag{3}
$$
En efecto, la masa fuera de la unión es a lo sumo $3e+2z+u-n$
y, si las rectas se cortan, se descuenta además la masa común.

No puede quedar un triple exterior a $A$ porque generaría con
los de $A$ al menos $m-1$ rectas distintas de corte positivo
fuera de las dos elegidas. Esto contradice (3). Por tanto $e=0$
y $\tau=0$, con lo cual (3) da $P\le4\cdot10^{21}$.
Tampoco queda un doble exterior a $A$, pues daría $m$ rectas
distintas de masa al menos cinco y por tanto $k\ge m-1-\delta$,
contradiciendo (2). Finalmente
$$
                     Z\ge n-1+n(u-n)
$$
al incluir la recta $E$ en el conteo de cruces de unitarios. Si
$u>n$ tendríamos $X\ge Z-u\ge(n-1)(u-n)-1\ge n-2$, en contradicción
con (2). Así todos los unitarios están en $E$.

Quedan fuera de $A$ solo unitarios y son colineales. Como observó
la instancia revisora, esto contradice directamente $k>0$. En efecto
toda recta distinta de $A,E$ contiene a lo sumo un punto de cada
una y tiene masa a lo sumo cuatro. Así
$$
      \delta=W-c_A-c_E=5-w(A\cap E)\ge2,\qquad k=1-\delta<0 ,
$$
donde $w(A\cap E)$ es la masa común, cero si no se intersecan.
Esto termina la prueba. $\square$

## 4. Control auxiliar

[Programa](control_umbral_absoluto_para_triples.py) y
[registro](umbral_absoluto_para_triples.log), Python 3 con aserciones.
Se comprueban trece márgenes por coeficientes al restar el umbral a $K$.
Además se ensayan los conteos de incidencias en geometrías pequeñas.
En la ejecución registrada hubo 6923 ejemplos aleatorios con semilla
fija y $\delta\ge0$ y 1200 uniones de dos rectas, con repeticiones.
La demostración no depende del muestreo.
