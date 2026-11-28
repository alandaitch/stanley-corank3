# Cómo unir certificados ponderados por sus proyecciones

Trabajamos con las clases del dual simplificado, sin lazos y con pesos enteros positivos.
Una caja de anchuras $(X,Y,Z)$ representa exponentes $0\le x<X$, $0\le y<Y$, $0\le z<Z$.
Su esquina tiene grado $X+Y+Z-3$. Descartamos cajas con alguna anchura nula.

Una lista de partes positivas suma $A$ y tiene cortes acumulados $c_1,\ldots,c_m=A$.
Su escalera reúne los rectángulos $(c_i,A-c_i)$. Su altura en $u<A$ es
$$h(u)=A-c(u),\qquad c(u)=\min\{c_i:c_i>u\}.$$
Una proyección cabe en esa escalera cuando cada columna cumple esta cota.
Un orden individual lista una vez el peso de cada clase, incluyendo las repeticiones.

## Bloques disjuntos

**Teorema.** Sean $B_1,\ldots,B_k$ bloques disjuntos, de rango tres, que cubren todos los puntos.
Toda recta con tres o más puntos está contenida en algún bloque.
Cada bloque tiene un certificado puro $I_i$ para su polinomio dual.
Para $i<k$, su proyección $xy$ cabe en una escalera individual, leída en $x$.
Para $i>1$, su proyección $zy$ cabe en otra escalera individual, leída en $z$.
Los órdenes pueden diferir. Entonces el conjunto completo tiene un certificado puro.

**Construcción.** Sean $A_i$ las masas, $P_i=A_1+\cdots+A_i$, $P_0=0$ y $W=P_k$.
Particionamos $x$ por los bloques crecientes y $z$ por los bloques decrecientes.
En la celda $(i,j)$ escribimos $u=x-P_{i-1}$, $v=z-(W-P_j)$.
En $(i,i)$ copiamos $I_i$ en esas coordenadas locales.
Para $i>j$ dejamos la celda vacía.
Para $i<j$, ponemos en cada columna exactamente
$$h^x_i(u)+M+h^z_j(v),\qquad M=\sum_{i<d<j}A_d$$
monomios con $y$ creciente desde cero.

Las alturas decrecen dentro de cada celda.
Al cruzar a otra celda mixta, un bloque intermedio reemplaza una altura parcial.
Su masa completa domina esa altura.
Al cruzar desde una diagonal hacia una celda mixta inferior, usamos la proyección correspondiente.
En efecto, la columna vecina tiene por lo menos la altura de esa proyección.
Las celdas vacías quedan después de las diagonales al aumentar cualquiera de ambas coordenadas.
Así el conjunto es cerrado por divisibilidad.

Toda columna mixta queda dominada por la esquina de su propio rectángulo de cortes.
Las anchuras globales correspondientes son
$$(P_{i-1}+c,\ A_i-c+M+A_j-d,\ W-P_j+d),$$
donde $c,d$ son los cortes siguientes de las respectivas listas.
Suman $W$. Las esquinas diagonales también tienen suma de anchuras $W$ tras trasladarlas.
Esto prueba pureza.

**Polinomio.** Para cualquier subconjunto $S$ de clases definamos
$$u(S)=t^{W-w(S)}\prod_{p\in S}(1-t^{w_p}).$$
El numerador $(1-t)^3 H_N$ suma $u(S)$ sobre los soportes que generan rango tres.
En efecto, en la fórmula del polinomio dual por subconjuntos generadores etiquetados,
sumar las elecciones no vacías dentro de $p$ aporta $t^{-w_p}-1$.
Multiplicar por $t^W$ da la expresión.
Las elecciones libres de cualquier otra clase aportan $t^{w_p}+(1-t^{w_p})=1$.

Los soportes de un solo bloque aportan $t^{W-A_i}(1-t)^3H_{B_i}$.
Ahora fijemos $i<j$ como bloques extremos ocupados.
Escribamos $O=W-A_i-M-A_j$.
Todo soporte con esos extremos genera, salvo las parejas que sólo toman un punto por extremo.
La contribución normalizada es
$$t^O\left[(1-t^{A_i})(1-t^{A_j})-
\sum_{p\in B_i,q\in B_j}t^{A_i+M+A_j-w_p-w_q}(1-t^{w_p})(1-t^{w_q})\right].\tag{1}$$
La suma de las columnas mixtas tiene el mismo numerador.
En efecto, cada columna aporta $t^{O+u+v}(1-t^{h_i^x(u)+M+h_j^z(v)})/(1-t)$.
Para una parte de anchura $a$ que termina en $c$, se cumple
$$(1-t)\sum_{u=c-a}^{c-1}t^{u+A_i-c}=t^{A_i-a}(1-t^a).$$
Aplicando esta igualdad en ambos ejes resulta (1). Queda probado el teorema.

**Conservación de las tres proyecciones.** Supongamos que cada $I_i$ admite escaleras individuales
en $xy,zy,xz$, leídas en $x,z,x$, respectivamente.
El certificado construido vuelve a tenerlas.
Para $xy$ concatenamos sus órdenes por $i$ creciente.
La altura admisible sobre el bloque $i$ aumenta exactamente en $W-P_i$.
Esto domina las partes situadas después de $i$ en cada columna mixta.
Para $zy$ usamos los bloques en orden decreciente y el mismo cálculo.
Para $xz$ concatenamos los órdenes locales por bloque creciente.
En una celda diagonal actúa su orden trasladado.
Cada celda mixta queda dominada por el rectángulo de corte global $P_i$.
En efecto, $x<P_i$ y $z<W-P_{j-1}\le W-P_i$. $\square$

El primer resultado permite órdenes independientes en las dos proyecciones.
La [primera construcción por bloques](BLOQUES.md) utilizaba un orden común.

## Dos bloques que comparten una recta

**Teorema.** Sean $A,B$ dos restricciones de rango tres, con unión igual al espacio entero.
La intersección $D$ tiene rango a lo sumo dos. Puede contener una recta entera.
Ninguna recta con tres puntos toca ambos conjuntos exclusivos $A\setminus D$ y $B\setminus D$.
Sus masas respectivas son $U,V$, ambas positivas. Escribimos $C=w(D)$ y $W=U+V+C$.
La proyección $xy$ del certificado $I_A$ cabe en la siguiente escalera.
Primero vienen las clases individuales de $A\setminus D$ en algún orden.
La última parte reúne toda la masa $C$. Si $C=0$, se omite.
En $I_B$ exigimos lo mismo para $zy$, comenzando por las clases de $B\setminus D$.
Entonces existe un certificado puro para la unión.

**Prueba.** Todo $I_A$ satisface $x<U$. Todo $I_B$ satisface $z<V$.
Trasladamos el primero $V$ en $z$, y el segundo $U$ en $x$.
Para $x<U$, $z<V$, sean $c,d$ los siguientes cortes de sendas listas exclusivas.
Ponemos una columna de altura $W-c-d$.
Esta altura es no negativa porque $c\le U$ y $d\le V$.
La región restante queda vacía.
En $z=V-1$, la altura vale $U+C-c$ y domina cualquier columna vecina de $I_A$.
En $x=U-1$ vale $V+C-d$ y domina la de $I_B$.
La construcción queda cerrada por divisibilidad.
Las cajas mixtas tienen anchuras $(c,W-c-d,d)$. Las esquinas trasladadas también suman $W$.

Los soportes generadores contenidos en $A$ o $B$ son disjuntos como familias.
Su posible intersección estaría contenida en $D$, que carece de rango tres.
Aportan los dos términos locales $t^VH_A+t^UH_B$.
Los restantes tocan ambos exclusivos. Generan cuando tienen al menos tres clases.
Su numerador es
$$(1-t^U)(1-t^V)-
\sum_{p\in A\setminus D,q\in B\setminus D}t^{W-w_p-w_q}(1-t^{w_p})(1-t^{w_q}).$$
El mismo cálculo por intervalos empleado en (1) da el numerador de las columnas mixtas.
El factor $t^C$ aparece en sus alturas y en la exclusión de parejas. $\square$

**Criterio para obtener la proyección.** Basta una pila numérica que elimine los exclusivos hasta dejar $D$.
Usemos como $x$ la altura de la pila.
En el piso del centro actual, $c$ es la masa eliminada incluyendo ese centro.
Los extremos de cualquier escalera del piso tienen ambas anchuras a lo sumo $U+C-c$.
Los pisos posteriores respetan esta misma cota por anidamiento.
Así rige la escalera individual terminada en $C$.
Cuando el borrado termina antes, con resto colineal que contiene $D$, se añaden los exclusivos restantes
a la lista. Sus pisos vacíos preservan la cota.

**Una familia con pesos completamente libres.** Partamos de cualquier recta $D$.
En cada lado agreguemos exteriores en posición general dentro de ese lado.
Cada punto de $D$ pertenece a lo sumo a una secante exterior de cada lado.
Las intersecciones pueden diferir entre los lados. Las rectas que cruzan ambos lados son ordinarias.
El corolario de [cuatro exteriores](../local/CUATRO_EXTERIORES.md) da pilas terminadas en $D$ a cada lado.
El teorema prueba la conjetura para toda esta familia, sin limitar sus pesos ni sus tamaños.

[Control de bloques disjuntos](unir_certificados.py) · [Registro](unir_certificados.log)
· [Control de recta común](recta_comun.py) · [Registro](recta_comun.log)
· [Control independiente de bloques y articulaciones](../hall/rev_pegado_certificados.py)

[Revisión independiente con recta común](../hall/rev_nucleo_comun.py) · [Registro](../hall/rev_nucleo_comun.log)
