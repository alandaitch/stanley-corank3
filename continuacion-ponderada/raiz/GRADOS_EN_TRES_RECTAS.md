# Tres rectas testigo para tres clases dobles

**Teorema.** Sean tres clases dobles y todas las demás unitarias.
Basta que la segunda mayor masa de recta alcance catorce.
También basta tener al menos 110 unitarios, sin restringir las masas de recta.
Se admiten dilataciones comunes positivas de todas las multiplicidades.

En la reducción previa alcanzaban quince y 125, respectivamente.
Retomamos sus [desigualdades y enumeración](PREFIJOS_Y_PARES_TRES_DOBLES.md).
Escribimos $V$ para los unitarios, $K$ para la masa máxima y $J+2$ para la segunda.
Sean $k=V+6-K$, $e$ la cantidad de rectas sin dobles y $H$ su longitud máxima.
Si $e=0$ ponemos $H=0$. Llamamos puras a esas $e$ rectas.
Sea $d(x)$ el número de puras incidentes en el unitario $x$.

## Grados necesarios y testigos

Elegimos rectas distintas $A,B$ de masas $K,J+2$.
Si alguna es pura de longitud $H$, sirve como testigo de esa longitud.
Esto siempre sucede si alguna de ambas es pura.
En efecto, si $A$ es pura tiene longitud máxima entre todas las rectas.
Si sólo $B$ es pura, ninguna otra pura supera su masa.
Cuando ambas contienen dobles y $e>0$, elegimos una tercera recta pura de longitud $H$.

Para cada testigo $L$ fijamos el subconjunto de los tres dobles contenidos en él.
Sean $m_L$ su tamaño y $g_L$ los unitarios contenidos.
Dos rectas comparten hasta un punto, sea simple o doble.
Las intersecciones unitarias se enumeran entre cero y uno por pareja.
Con tres testigos, distinguimos tres intersecciones separadas de una sola triple.
Restamos las intersecciones para obtener cada población exclusiva y la exterior a todos.
Descartamos poblaciones negativas.

Sea $S$ la colección de testigos que contienen a $x$.
Por cada $L\notin S$, las conexiones a sus $g_L$ unitarios son rectas distintas.
Una conexión con doble incluye algún doble de fuera de $L$.
Cada uno de esos dobles puede impedir una sola conexión pura por $x$.
Por tanto $d(x)\ge g_L+m_L-3$.

Para los testigos en $S$ ya contamos $\sum_{L\in S}(g_L-1)$ vecinos unitarios.
Sus conjuntos de dobles son disjuntos porque comparten $x$.
Quedan hasta $3-\sum_{L\in S}m_L$ rectas incidentes con dobles fuera de esos testigos.
Cada una contiene hasta $J-1$ otros unitarios.
En efecto, es distinta de $A$ y pierde al menos dos unidades de masa por doble.
Las puras adicionales contienen hasta $H-1$ otros unitarios.
Pongamos
$$u(S)=\max\left(0,V-1-\sum_{L\in S}(g_L-1)
-\left(3-\sum_{L\in S}m_L\right)\max(0,J-1)\right).$$
Cuando $e>0$, obtenemos
$$d(x)\ge\#\{L\in S:m_L=0\}+\left\lceil\frac{u(S)}{H-1}\right\rceil.$$
Si $e=0$, exigimos $u(S)=0$. En ese caso siempre $d(x)=0$.
Tomemos $b(x)$ como el máximo de las cotas correspondientes y cero.

Cada pareja de puras se intersecta en a lo sumo un unitario. Así
$$\sum_x\binom{b(x)}2\le\binom e2.$$
Además, $b(x)\le e$ y $\sum_x b(x)\le H+(e-1)\min(H,J+2)$ si $e>0$.
La última cota suma las longitudes de las puras.
Cuando $H>J+2$, sólo $A$ puede superar el segundo máximo.

Cada pura distinta de $L$ toca $L$ en hasta un punto. Resulta
$$\sum_{x\in L\text{ unitario}} b(x)\le e+(g_L-1)\mathbf1_{m_L=0}.$$

Finalmente tomemos dos testigos. Denotemos por $u,v$ sus cantidades exclusivas de unitarios respecto del otro.
Las $uv$ conexiones son distintas. Ninguna contiene un doble situado en aquellos testigos.
Cada doble exterior impide hasta $\min(u,v)$ conexiones puras.
En efecto, sus rectas emparejan ambos lados, sin repetir extremos.
Sumamos también los propios testigos puros, distintos de todas esas conexiones.
Así obtenemos otra cota inferior para $e$.

## Enumeración finita

Un posible caso pendiente debe estar en la tabla de los [prefijos anteriores](PREFIJOS_Y_PARES_TRES_DOBLES.md).
Se generó esa tabla con el argumento adicional que escribe los registros individuales.
Para reproducir el paso, se compila `rondas_anidadas.cpp` en C++17.
Se ejecuta con `tres_dobles_alturas.dat` y un segundo argumento cualquiera.
Los registros individuales empiezan con la letra `r`.
Luego `grados_sin_dobles.py` recibe el archivo de salida como único argumento.

Se retienen únicamente registros con alguna elección compatible de testigos.
Sus poblaciones deben satisfacer todas las desigualdades anteriores.
Sin aplicar ningún nuevo filtro algorítmico obtenemos los siguientes resultados.

| $J$ | Alturas previas | Compatibles por grados | Máximo $V$ compatible |
|---:|---:|---:|---:|
| 10 | 3141 | 576 | 90 |
| 11 | 1302 | 93 | 109 |
| 12 | 300 | 0 | — |

Para $J\le9$, la [prueba anterior](PREFIJOS_Y_PARES_TRES_DOBLES.md) ya daba $V\le80$ en cualquier registro pendiente.
Para $J\ge13$ no había registros. Así demostramos ambas condiciones del teorema.
La dilatación común sustituye cada monomio por un cubo del mismo lado. $\square$

El [primer filtro](grados_sin_dobles.py) usa enteros Python.
El [control de espacios efectivos](grados_reales.py) comprobó 480 configuraciones y 105.409 parejas.
[Registro del filtro](grados_sin_dobles.log) · [Registro de incidencias](grados_reales.log)
La [segunda implementación](../geometry/rev_grados_tres.cpp) enumera directamente subconjuntos de tres dobles.
Comparó las 4.743 macrotuplas con $J\ge10$, en cuatro etapas. [Registro](../geometry/rev_grados_tres.log)
