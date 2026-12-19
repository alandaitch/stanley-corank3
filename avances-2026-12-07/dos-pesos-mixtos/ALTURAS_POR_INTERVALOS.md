# Alturas por los dos extremos de un intervalo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterio para cualquier geometría

Sea $N$ simple de rango tres. Ordenamos los puntos $1,\ldots,n$ de pesos enteros positivos $a_1,\ldots,a_n$. Ponemos $s_i=\sum_{j\le i}a_j$, $s_0=0$ y $W=s_n$. Para $i<j$ definimos
$$
 I_{ij}=s_{j-1}-s_i,\qquad
 d_{ij}=\sum_{\substack{i<k<j\\ k\in\overline{ij}}} a_k,\qquad
 H_{ij}=I_{ij}-d_{ij}.
$$
La barra denota la recta de los extremos. $H_{ij}$ es el peso interior **fuera** de esa recta. En intervalos de una o dos letras usamos altura cero.

**Teorema.** Si existe un orden tal que para todo $i<j$ con $d_{ij}>0$ se cumple
$$
 H_{ij}=\max(H_{i+1,j},H_{i,j-1}), \tag{1}
$$
entonces el vector $h$ del dual de la expansión es una O-sucesión pura. La condición es necesaria y suficiente para que la construcción de §2 sea un ideal de orden puro. No se exigen restricciones a los tamaños de las rectas.

Esto incluye el criterio de dos intervalos de §3 y admite también órdenes con más intervalos por recta. En §4 se pueden modificar los datos geométricos conservando un polinomio. Las pruebas son a mano.

## 2. La serie y la pureza

Denotamos por $M$ la expansión de $N$ con multiplicidades $a_i$. Escribimos $[a]_x=(x^a-1)/(x-1)$, también para $a=0$. Por la fórmula de Tutte, $(x-1)^3 T_M(1,x)$ suma $(x-1)^{|S|}$ sobre los subconjuntos generadores. Agrupamos por el primer punto $i$ y el último $j$ de su soporte. En cada extremo se elige un subconjunto no vacío de sus copias. En el interior sirve toda elección salvo las que solo usan puntos de la recta de $i,j$. Resulta
$$
 T_M(1,x)=\sum_{i<j}[a_i]_x[a_j]_x\,x^{d_{ij}}[H_{ij}]_x. \tag{2}
$$
Así, al invertir grados respecto de $W-3$ como en [el informe inicial](../../RESULTADO.md), la serie del dual es
$$
 \sum_{i<j} y^{s_{i-1}+W-s_j}[a_i]_y[a_j]_y[H_{ij}]_y .
$$
En efecto $a_i+a_j+d_{ij}+H_{ij}=s_j-s_{i-1}$. Los sumandos nulos se omiten.

Tomamos los monomios en tres variables con exponentes $(u,v,w)$ en los bloques disjuntos
$$
 s_{i-1}\le u<s_i,\qquad 0\le v<H_{ij},\qquad W-s_j\le w<W-s_{j-1}. \tag{3}
$$
Siempre dan la serie. Cuando $H_{ij}>0$ el vértice superior del bloque tiene grado $W-3-d_{ij}$.

Si $d_{ij}=0$, las dos alturas vecinas de (1) son a lo sumo $H_{ij}$ por la cota de peso interior. Si es positivo, (1) da también las dos desigualdades. Al reducir $u$ o $w$ en uno se queda en el bloque o se amplía el intervalo en un extremo. Al reducir $v$ se queda en el bloque. Esto prueba el cierre por divisores. Si el vértice superior tiene $d_{ij}>0$, por (1) se puede aumentar $u$ o $w$ en uno conservando $v$. Luego todos los máximos tienen grado $W-3$.

Recíprocamente, el cierre por divisores exige las dos desigualdades de alturas. Hay por lo menos una terna independiente. Tomemos una cuyo intervalo de extremos tenga longitud mínima. Si hubiese un punto interior de su recta de extremos, al sustituir uno de los dos extremos por él, como se detalla enseguida, se acortaría el intervalo sin perder la independencia. Más explícitamente, si el punto de la recta está antes del tercer punto de la terna se sustituye el extremo izquierdo. Si está después, el derecho. Por tanto hay un bloque positivo con $d_{ij}=0$. Su vértice tiene grado $W-3$, máximo posible. Para tener pureza, un bloque de altura positiva y $d_{ij}>0$ debe permitir el aumento de alguna coordenada de su vértice. Esto exige igualdad con una de las alturas vecinas. Para altura cero basta el cierre por divisores. Se obtiene (1). $\square$

## 3. Rectas en dos intervalos

**Corolario.** Supongamos que cada recta de al menos tres puntos aparece en uno o dos intervalos de la palabra. Para las de dos intervalos escribamos los bloques consecutivos como
$$
 L,\ G,\ R
$$
con $L,R$ las dos partes de la recta y $G$ el hueco no vacío. Basta pedir, en cada una,
$$
 a_{\rm primero\ de\ G}\ge\operatorname{masa}(R\setminus\{\text{último de }R\}),\qquad
 a_{\rm último\ de\ G}\ge\operatorname{masa}(L\setminus\{\text{primero de }L\}).
 \tag{4}
$$
Las dos cotas se refieren a la misma letra si el hueco tiene longitud uno.

**Prueba.** Si los extremos de un intervalo pertenecen al mismo bloque de la recta y hay puntos interiores de ella, las tres alturas de (1) son cero. Si los extremos están en bloques distintos, su altura es la masa de $G$. Cuando $d_{ij}>0$, por lo menos uno de ellos puede avanzar una posición hacia el interior sin salir de su bloque de la recta. La altura correspondiente sigue siendo la masa de $G$. Al avanzar el extremo izquierdo desde el final de $L$ al primer punto de $G$, el peso interior restante es a lo sumo la masa de $G$ por la primera cota de (4). Desde el lado derecho se usa la segunda. Ambas alturas vecinas quedan acotadas, y una da igualdad. Vale (1). $\square$

Por ejemplo, en una palabra con $r$ bloques disjuntos de $k\ge3$ puntos de peso uno, separá cada bloque del siguiente por una letra de peso $2k$. Hacé que cada bloque junto con una letra adicional situada al final de toda la palabra forme una recta. Se usa una letra adicional distinta por bloque. Poné también una letra de peso $2k$ tras el último bloque y antes de las adicionales. Para que valga la segunda cota de (4) en **cada** recta, poné otra letra de peso $2k$ inmediatamente antes de cada adicional. Las demás rectas son pares. Se admiten pesos arbitrarios en las adicionales. El mismo argumento funciona con bloques ponderados cambiando la cota de sus separadores.

## 4. La variante numérica

Podemos usar otros enteros $D_{ij}\in[0,I_{ij}]$ en vez de $d_{ij}$. Se requiere (1) para las nuevas alturas $I_{ij}-D_{ij}$ cuando $D_{ij}>0$. Para conservar la serie basta la identidad
$$
 \sum_{i<j}[a_i]_x[a_j]_x[D_{ij}]_x
 =
 \sum_{i<j}[a_i]_x[a_j]_x[d_{ij}]_x . \tag{5}
$$
En efecto para cada intervalo $[I_{ij}]_x=[D_{ij}]_x+x^{D_{ij}}[I_{ij}-D_{ij}]_x$. Al restar del caso uniforme se obtiene (2) por (5). El argumento de suficiencia de §2 no cambia.

Para elegir las pérdidas $D_{ij}$ por longitudes crecientes se puede dejar cero o tomar
$$
 D_{ij}=\min\{a_{i+1}+D_{i+1,j},\ a_{j-1}+D_{i,j-1}\}
 \qquad(j\ge i+2). \tag{6}
$$
Para dos letras se usa cero. Es (1) al restar las alturas de $I_{ij}$. Esta reducción no afirma que siempre pueda obtenerse (5).

## 5. Obstrucciones al orden dado

Con los cuatro puntos de pesos $4,1,5,3$ y única terna $1,2,4$, el intervalo completo tiene altura 5. Al retirar el extremo izquierdo queda altura 5. Al retirar el derecho queda altura 1. El orden sirve. Si se intercambian solo los pesos interiores, la altura completa baja a 1 y al retirar el extremo derecho se obtiene 5. El conjunto de (3) ya no es cerrado por divisores.

Con cinco puntos de peso uno y única terna $1,3,5$, la altura completa es 2 y las dos vecinas también son 2. Se admite así una recta en tres intervalos. Si el peso de 3 baja a uno desde una situación con pesos interiores $2,2,2$ y se mantienen en dos los de 2 y 4, la altura completa es 4 y ambas vecinas son 3. Hay cierre por divisores pero queda un máximo de grado inferior. No basta tener las desigualdades sin la igualdad de (1).

[Revisión independiente](REVISION_ALTURAS_POR_INTERVALOS.md).
