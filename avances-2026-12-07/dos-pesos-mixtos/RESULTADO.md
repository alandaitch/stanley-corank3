# Stanley con dos pesos y rectas mixtas de hasta tres puntos

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema.** Sea N un matroide simple de rango tres. Particioná sus puntos en dos conjuntos Q y T. Los de Q tienen peso w y los de T peso a, con w y a enteros positivos cualesquiera. Supongamos que toda recta que encuentra ambos conjuntos tiene a lo sumo tres puntos. Entonces el vector h del dual de la expansión es una O-sucesión pura. Las rectas contenidas en un solo conjunto pueden tener cualquier tamaño.

En particular, esto prueba Stanley con **dos pesos cualesquiera en todos los matroides simples de rango tres con rectas de a lo sumo tres puntos**, incluidos todos los sistemas triples de Steiner. La construcción usa tres ejes. Las únicas cantidades mixtas que necesita son los números de ternas de cada tipo.

## 1. Las piezas de partida

Podemos intercambiar Q y T para que $w\ge a$. Si uno es vacío basta [D′](../../continuacion-2026-11-27/informe.md) y la [dilatación](../h-salto/ASINTOTICO.md). Usamos
$$n=|Q|,\quad m=|T|,\quad W=nw,\quad A=ma,\quad M=W+A.$$
Denotamos por H la cantidad de rectas con dos puntos de Q y uno de T. Por V denotamos la cantidad con uno de Q y dos de T. Por disjunción de pares,
$$H\le m\lfloor n/2\rfloor,\qquad V\le n\lfloor m/2\rfloor,\qquad H+V\le\lfloor nm/2\rfloor.\tag{1}$$
En efecto, las ternas por cada centro del otro color usan pares disjuntos, y cada terna consume dos pares mixtos.

Para Q y T tomá los ideales unitarios de D′ y dilatalos por w y a respectivamente. Llamamos $G_Q,G_T$ a los ideales resultantes. Si una restricción tiene rango menor que tres usamos el conjunto vacío y serie cero. Las dos piezas exteriores son
$$G_Q+A e_z,\qquad G_T+W e_x.$$
La región central usa $0\le x<W,\ 0\le z<A$. Dividila en una cuadrícula de n columnas y m filas. En la celda $(j,i)$ tenemos
$$jw\le x<(j+1)w,\qquad ia\le z<(i+1)a,\qquad 0\le y<b_{ji},$$
donde de partida
$$b_{ji}=(n-1-j)w+(m-1-i)a.$$
Los índices comienzan en cero. Todas las coordenadas son exponentes enteros no negativos.

## 2. Por qué alcanza con bajar H y V celdas

Para comenzar, reemplazá cada terna mixta por tres rectas de dos puntos. Se obtiene otro espacio lineal. El ideal de partida tiene la serie del dual de esa expansión. Es el [pegado central](../h-salto/SUBSISTEMA.md) con escaleras de puntos en ambos ejes. La [identidad por soportes](../h-salto/REVISION_SUBSISTEMA.md) incluye el caso de rango bajo, tomando serie cero cuando una pieza no genera su rango requerido.

En detalle, en la variable u escribí $[b]=1+\cdots+u^{b-1}$, con $[0]=0$. La serie que se busca se obtiene multiplicando por $u^M/(1-u)^3$ la suma de $(u^{-1}-1)^{|S|}$ sobre los subconjuntos de copias que generan rango tres. Al restaurar una terna de masas $b,c,d$, dejan de generar exactamente aquellos conjuntos cuyo soporte simplificado es esa terna. El aporte que se debe restar es
$$u^{M-b-c-d}[b][c][d].$$
Los soportes perdidos son disjuntos entre sí. La hipótesis sobre las rectas mixtas garantiza que no hay más pérdidas.

Ahora marcá H celdas con una flecha a la derecha y V con una flecha hacia la fila siguiente. Cada celda lleva a lo sumo una flecha. Las primeras pierden w de altura y las segundas pierden a. Para una rebaja de tamaño d, la caja eliminada tiene serie
$$u^{jw+ia+b_{ji}-d}[w][a][d]=u^{M-w-a-d}[w][a][d].$$
Por eso sólo importan las cantidades de flechas. Falta situarlas de modo que la unión sea un ideal puro.

## 3. Una distribución que siempre alcanza

Exigimos que cada flecha apunte a una celda vecina **sin flecha**. Dos flechas pueden apuntar a la misma celda. Exigimos además que desde una flecha horizontal hasta el final de su columna todas las flechas sean horizontales, sin huecos.

Formá $p=\lfloor n/2\rfloor$ pares de columnas consecutivas, dejando la última sola si n es impar. Distribuí las H flechas horizontales entre los p pares con cantidades $r_1,\ldots,r_p$ entre cero y m. Dale una a cada par hasta agotar las flechas o alcanzar todos los pares. Distribuí las que queden sin exceder m por par. Esto alcanza por (1). En cada par marcá las r celdas finales de la izquierda con flechas horizontales. Dejá libres las r celdas correspondientes de la derecha.

- Si $r=0$, se pueden poner $2\lfloor m/2\rfloor$ flechas verticales alternando una marcada y una intacta, desde la primera fila de cada columna.
- Si $r>0$, en la columna izquierda caben $\lfloor(m-r)/2\rfloor$ verticales en el prefijo. En la derecha caben $\lceil(m-r)/2\rceil$. Para una longitud impar, la última flecha vertical del prefijo apunta a la primera celda libre de la derecha que recibe una horizontal. En total caben $m-r$.
- Una columna suelta admite $\lfloor m/2\rfloor$ verticales.

Si m es par, la capacidad vertical es $nm/2-H$. Si m es impar, los pares vacíos aportan $m-1$ y los demás $m-r$. Como hay $\min(H,p)$ pares no vacíos, la capacidad es
$$n\lfloor m/2\rfloor+\min(H,p)-H
=\min\left(n\lfloor m/2\rfloor,\ \lfloor nm/2\rfloor-H\right).$$
En ambos casos alcanza por (1). Conservá exactamente V de las flechas verticales disponibles. Quitar las sobrantes mantiene todos los requisitos. Esta cuenta incluye una sola fila o columna.

## 4. Cierre y pureza

Llamamos $d_{ji}\in\{0,a,w\}$ a cada rebaja y $h_{ji}=b_{ji}-d_{ji}$ a la altura final. Toda rebaja deja altura no negativa porque hay una vecina en la dirección de la flecha.

Al avanzar una columna la altura inicial baja w. Como toda rebaja es a lo sumo w, la altura final es no creciente en x. Al avanzar una fila la altura inicial baja a. Si la rebaja actual es mayor que a, la flecha es horizontal y la celda siguiente lleva la misma rebaja. En los demás casos basta que la rebaja actual sea a lo sumo a. Por tanto la altura es no creciente en z.

En la última fila sólo hay rebajas de cero o w. La altura en la columna j es al menos $(n-2-j)w$. Si $(x,y,z)$ pertenece a $G_Q$, por el grado unitario antes de dilatar se cumple
$$\lfloor x/w\rfloor+\lfloor y/w\rfloor\le n-3.$$
Así la pieza que empieza en $z=A$ tiene toda su cara dentro de la última fila. En la última columna sólo hay rebajas de cero o a. La misma cuenta con $G_T$ permite el cruce en $x=W$. Las piezas exteriores son disjuntas y la unión es un ideal.

En una celda marcada la altura final coincide con la altura de su vecina intacta en la dirección de la flecha. Por eso allí no hay maximales. En una celda intacta con altura positiva, el único candidato es la esquina superior derecha de las tres coordenadas. Tiene grado
$$((j+1)w-1)+((i+1)a-1)+(b_{ji}-1)=M-3.$$
Los maximales de los ideales exteriores trasladados tienen ese mismo grado. La serie ya verificada es no nula porque N tiene rango tres. Queda probado el teorema. $\square$

## 5. Cara heredada

La proyección sobre $z,y$ cabe en la escalera de puntos que coloca primero los m puntos de T y luego los n de Q. En la región central la altura es a lo sumo $W+(m-1-i)a$. Por encima de $z=A$ sirve la cota de grado de $G_Q$. La pieza $G_T$ desplazada en x cumple la misma cota central por su grado antes de dilatar. Por simetría de esta comprobación, en $x,y$ sirve el orden de Q seguido de T. Esto permite usar el resultado como núcleo del [pegado de subsistemas](../h-salto/SUBSISTEMA.md).

## 6. Revisión de la prueba

Dos autores de IA revisaron por separado la capacidad, la serie y las caras. El [primer control](REVISION.md) cuenta primero los soportes con al menos dos puntos de T. El [segundo](SERIE.md) comienza por los que tienen al menos dos de Q. Los dos verifican el caso en que dos flechas usan la misma celda de destino.
