# Pesos arbitrarios con hasta tres puntos exteriores a una recta

**Teorema.** Supongamos que una recta contiene todos salvo hasta tres puntos simplificados.
Todas las clases pueden tener multiplicidades positivas independientes.
El vector $h$ del dual admite una realización pura.

**Caso independiente.** Sean $0,1,2$ los puntos exteriores y supongamos que forman una base.
Escribamos $a_i$ para sus pesos, $W$ para el peso total y $w_{ij}$ para el peso de $ij$.
Sea $E_i$ la escalera bidimensional de la contracción en $i$, suprimiendo sus restantes copias.
Ordenamos sus grupos poniendo los de $ij,ik$ en los extremos.
Así, junto al eje $j$ pequeño, el ancho en $k$ vale $W-w_{ij}$.
El otro extremo análogo corresponde a $ik$.

Tomemos la losa $D_i=[0,a_i)\times E_i$, usando el intervalo sobre el eje $i$.
La losa tiene todos sus maximales en grado $W-3$.
Por tanto la unión de las tres losas es pura.

Para $i\ne j$, su intersección es exactamente
$$[0,a_i)\times[0,a_j)\times[0,W-w_{ij}),$$
con los factores en los ejes $i,j,k$ respectivos.
En efecto, el grupo que contiene $j$ en $E_i$ mide al menos $a_j$.
En el tramo $j<a_j$ el perfil en $k$ tiene ancho constante $W-w_{ij}$.
Al invertir $i,j$ se obtiene idéntica restricción.
Como $k$ evita la recta $ij$, $W-w_{ij}\ge a_k$.
La intersección triple tiene por tanto lados $a_0,a_1,a_2$.

Para verificar el polinomio, usemos el numerador normalizado por $(1-t)^3$.
Cada soporte generador $F$ contribuye
$$\prod_{e\in F}(1-t^{w_e})\prod_{e\notin F}t^{w_e}.$$
Esto resulta de sumar las elecciones etiquetadas dentro de cada clase.
La losa $D_i$ cuenta exactamente los soportes generadores que incluyen $i$.
Su factor $[a_i]_t$ representa la clase $i$.
El otro factor representa los soportes que generan tras contraer $i$.
Análogamente, la intersección doble cuenta los soportes generadores que contienen $i,j$.
Las demás clases deben tocar el complemento de $ij$.
Esa condición produce $[W-w_{ij}]_t$ en el tercer eje.
La intersección triple cuenta los soportes que contienen toda la base.
Las demás clases participan libremente y aportan factor normalizado uno.
Por inclusión-exclusión la unión cuenta exactamente los soportes que tocan la base.
Todos los soportes generadores la tocan porque el núcleo restante es colineal.
Esto verifica el polinomio.

**Caso dependiente.** Si los exteriores son colineales, el espacio es unión de dos rectas.
Con hasta dos exteriores también podemos escoger una recta que los contenga.
Si comparten un punto del suelo, toda recta larga pasa por dicho punto.
En efecto, otra recta toma como máximo un punto de cada recta del recubrimiento.
Aplicamos la construcción ponderada para haces.
Si son disjuntas, tomamos las dos rectas como bloques de rango dos.
El teorema BLOQUES admite ambas multiplicidades completamente libres.
Cuando sólo hay un exterior, basta también el producto directo. ∎

marco_base.py construye las tres losas y compara todos los coeficientes.
Verificó 80 sistemas y 77.420 monomios. En 52 sistemas el núcleo no generaba.
En los restantes verifica el término residual correspondiente al núcleo.
