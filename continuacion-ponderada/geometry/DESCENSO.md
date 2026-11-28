# Tres obstáculos al descenso por dilatación

El ejemplo principal admite una realización racional explícita.
Tomemos siete puntos distintos sobre la parábola racional $y=x^2$.
Dupliquemos uno, formando una clase paralela de tamaño dos.
Sean $w=(2,1,1,1,1,1,1)$ sus multiplicidades.
Escribamos $h_w$ para el h-vector de la matroide dual.

**Proposición.** Una realización pura de $h_{2w}$ puede impedir todo redondeo local de cajas.
El redondeo divide cada ancho por dos, eligiendo piso o techo independientemente.
Cada caja debe conservar la suma objetivo de sus anchos.

**Demostración.** Para $w$, los subconjuntos complementarios generan si alcanzan tres clases distintas.
La misma regla sirve para $2w$.
Sea $f_j$ la cantidad de subconjuntos independientes de tamaño $j$ del dual.
Para $n$ elementos, cada coeficiente satisface
$$h_i=\sum_{j=0}^i(-1)^{i-j}\binom{n-3-j}{i-j}f_j.$$
Enumerando subconjuntos obtenemos
$$h_w=(1,3,6,10,15,15),$$
$$h_{2w}=(1,3,6,10,15,21,28,36,45,55,60,60,45,15).$$

Usamos once exponentes superiores iniciales.
$$
(1,4,8),(2,2,9),(2,5,6),(3,6,4),(4,1,8),(4,4,5),
(4,7,2),(5,2,6),(6,3,4),(6,6,1),(7,4,2).
$$
Completamos con cuatro exponentes.
$$
(1,1,11),(1,11,1),(3,3,7),(9,3,1).
$$
Todos suman trece.
La unión de sus divisores tiene exactamente el histograma $h_{2w}$.
El control adjunto enumera los divisores directamente.

Cada ancho es su exponente aumentado en uno.
Los anchos redondeados deben sumar ocho.
Las once primeras cajas sólo admiten diez ternas de anchos.
$$
(1,2,5),(1,3,4),(2,1,5),(2,3,3),(2,4,2),
(3,1,4),(3,2,3),(3,4,1),(4,2,2),(4,3,1).
$$
Hay una colisión en cualquier elección local.
Quedan como máximo catorce máximos distintos.
El h-vector original exige quince.
Esto concluye la prueba. $\square$

**Límite.** Sigue abierta la posibilidad de construir otro ideal desde las multiplicidades originales.
Este ejemplo solamente refuta la regla local aplicada a un testigo dado.

**Controles.** El archivo panal_matroidal.py comprueba cada dato por enumeración.
El archivo panal.py busca completaciones del conjunto inicial.
El barrido del grado cinco verificó 20.808 conjuntos.
Encontró 576 con el patrón polinomial de una dilatación.
La revisión independiente rev_descenso.py reproduce el testigo principal.

**Dos variantes menores.** residuos_reales.py descarta extraer una sola clase de residuos.
corte_comun.py descarta redondear simultáneamente cortes consecutivos con un traslado común.
Cada caso usa una matroide genuina ponderada.
Los respectivos registros dan los exponentes y vectores exactos.
La misma revisión independiente confirmó ambos ejemplos.
