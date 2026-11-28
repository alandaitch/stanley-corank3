# Tres proyecciones controladas por pesos de puntos pendientes

Sean tres centros independientes y un núcleo uniforme de rango tres.
Cada recta no ordinaria contiene un único centro y puntos del núcleo.
Para este enunciado pedimos además que las rectas del núcleo sigan siendo ordinarias.
Así cada centro agrupa los exteriores en puntos individuales y parejas.
Los tres centros tienen pesos enteros positivos independientes.

Fijemos un orden exterior, con pesos $w_1,\ldots,w_m$ y sumas parciales $P_i$.
Sea $A_i$ el peso posterior de los grupos que ya comenzaron al terminar la posición $i$.
Para cada pared calculamos ese peso usando solamente los grupos de su centro.
Numeremos los centros según los tres planos $XZ,XY,ZY$, respectivamente.

**Teorema.** Las siguientes tres condiciones permiten todos los pesos dados.

1. Para $XZ$, las parejas son consecutivas en el orden.
2. Para $XY$, se cumple $A_i\le w_m$ en cada posición $1\le i\le m-2$.
3. Para $ZY$, invertimos el orden y exigimos $A_i\le w_1$ en esas posiciones.

**Prueba.** El núcleo tiene cajas $(P_i,P_j-P_i,W-P_j)$, con $1\le i<j<m$.
Las demuestra el [conteo del uniforme](BLOQUES.md).
Para $XZ$ basta un corte entre $P_i$ y $P_j$, incluyendo ambos.
Agrupando parejas consecutivas sólo se omiten cortes aislados.
Por tanto siempre hay alguno en esa ventana.

Para $XY$ ordenamos los grupos según su primera aparición.
Tras incluir todos los grupos que comenzaron hasta $i$, resulta el corte $P_i+A_i$.
Es positivo. También es propio.
En efecto, si fuera $W$, el pendiente incluiría al último punto y otro punto posterior.
Su peso sería mayor que $w_m$.
Como $W-P_j\ge w_m$, el corte cae entre $P_i$ y $P_i+W-P_j$.
Su rectángulo contiene la proyección $XY$ de la caja.
Al invertir los puntos se intercambian los ejes $X,Z$ del núcleo.
El mismo razonamiento demuestra la tercera proyección.
Las intersecciones dobles tienen longitud completa $W$ porque las rectas entre centros son ordinarias.
[El pegado sobre tres paredes](PAREDES_PONDERADAS.md) realiza el vector pedido. $\square$

**Consecuencia.** En el segundo y tercer emparejamiento supongamos disjuntos los intervalos de cada color.
Coloquemos los dos mayores pesos exteriores en los extremos, admitiendo empates.
Cada pendiente consiste entonces en un único punto o es vacío.
Su peso no supera el del extremo exigido.
En efecto, el extremo inicial del orden correspondiente nunca figura entre los puntos pendientes.
Esto da familias de tres centros con arbitrariamente muchos pesos interiores distintos.
Además, [la extensión principal simultánea](EXTENDER_TRES_RECTAS.md) admite puntos en los tres lados.

[Control de incidencias y reconstrucción del ideal completo](tres_rectas_libres.py)
