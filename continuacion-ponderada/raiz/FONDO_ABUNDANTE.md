# Pesos arbitrarios sobre un conjunto en posición general y un fondo abundante

Sea un espacio de rango tres cuyas rectas largas son triples.
Particionemos sus clases en $t$ especiales y $l$ clases de peso común $b$.
Los especiales tienen pesos arbitrarios. Pueden ser inferiores a $b$.
No hay tres especiales colineales.
Sea $T$ la cantidad de triples enteramente del fondo.
Para cada especial $e$, llamemos $s_e$ al número de sus triples con dos fondos.
Escribamos $k=l-t$.

**Teorema.** Basta $k\ge2$, $\max_e s_e\le k-1$ y $T\le\lfloor(k-1)^2/4\rfloor$.
En particular, $l\ge6(t+1)$ siempre alcanza, sin restricciones adicionales sobre las incidencias.

**Prueba.** En el orden uniforme, elijamos $t$ testigos distintos del fondo.
Escribamos cada especial seguido de su testigo. Después van los $k$ fondos restantes.
Numeremos las posiciones desde cero.
Un sitio cuyos extremos son $i<j$, con $j-i\ge2$, representa el ápice de cortes $(i,j-1)$.
Cada sitio borrado afectará exclusivamente a sus columnas, según [la fórmula de pérdidas](../hall/PRIVADAS.md).

Para cada triple con dos especiales, borremos el sitio entre esos especiales.
Cada pareja aparece como máximo una vez.
Ambos vecinos interiores inmediatos tienen peso $b$ por construcción.
El primer punto interior es el testigo del especial izquierdo.

Para cada especial $e$, elijamos $s_e$ fondos distintos del tramo final, excluyendo el primero.
Borremos sus sitios con $e$. Ambos vecinos interiores vuelven a pesar $b$.
El primer punto interior es otra vez el testigo de $e$.
En ambos procedimientos, al retirar ese testigo del intervalo interior queda un subintervalo retenido.
En términos de sitios, el hijo que cambia el extremo izquierdo al testigo permanece retenido.
En efecto, nunca borramos un sitio cuyo extremo izquierdo sea uno de los testigos.
Si sólo había un punto interior, su altura completa era $b$.

Finalmente, usemos únicamente sitios enteros del tramo final para las $T$ triples del fondo.
Permitamos extremos izquierdos de índice local par, con el derecho al menos dos posiciones después.
Con $k=2h$ se obtienen $h(h-1)$ sitios.
Con $k=2h+1$ se obtienen $h^2$.
Ambas cantidades equivalen a $\lfloor(k-1)^2/4\rfloor$.
Borremos cualquier $T$ sitios así.
Ambos vecinos interiores pesan $b$. El hijo izquierdo, cuando existe, tiene índice local impar.
Por tanto se conserva.

Para todos los sitios borrados, cualquier acortamiento interior pierde primero un punto de peso $b$.
En cada sitio existe un acortamiento que pierde exactamente $b$, o queda vacío tras perder $b$.
La pérdida de altura es entonces exactamente $b$, incluso con especiales más livianos.
En el grado invertido, cada pérdida aporta el producto de los tres intervalos de su triple.
La [identidad por relajación](../geometry/RELAJACION.md) pide precisamente esa suma.
Los ápices retenidos tienen todos el mismo grado. Esto da el ideal puro requerido.

Al contar parejas del fondo, $s_e\le\lfloor l/2\rfloor$ y $T\le l(l-1)/6$.
Con $l\ge6(t+1)$ se tiene $k-1\ge5l/6$.
Entonces $(k-1)^2/4\ge25l^2/144\ge l(l-1)/6$. También $k-1\ge l/2$.
Se verifican las tres hipótesis. $\square$

El criterio admite cualquier cantidad y cualquier valor de los pesos especiales.
La condición sobre sus triples es esencial para esta demostración.

[Control por columnas](fondo_abundante.py) · [Registro](fondo_abundante.log) · [Control independiente](../local/rev_fondo_abundante.py) · [Registro](../local/rev_fondo_abundante.log)
