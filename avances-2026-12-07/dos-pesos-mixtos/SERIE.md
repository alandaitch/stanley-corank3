# Revisión independiente de la serie y las juntas

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Revisé [RESULTADO](RESULTADO.md). La identidad por soportes, la distribución de rebajas y las dos caras trasladadas dan el ideal puro enunciado, incluso cuando una restricción monocroma tiene rango uno o dos.

## Serie

Escribamos W=nw, A=ma y M=W+A. Sea N₀ el espacio lineal que conserva todas las rectas monocromas y divide cada terna mixta en tres rectas de dos puntos. Cada par sigue en una sola recta. N₀ tiene rango tres porque toda base de N sigue siendo base.

En la variable u, escribamos [b] para la serie 1+u+…+u^(b−1), con [0]=0. La suma por subconjuntos generadores de la expansión de N₀ se multiplica por u^M/(1−u)^3. Cualquier soporte que genera solo en Q o solo en T da la serie de su ideal monocromo con el desplazamiento A o W. Para un soporte mixto que genera, al menos uno de sus colores aporta dos puntos. Las dos familias disjuntas son las que aportan al menos dos Q y al menos un T, y las que aportan exactamente un Q y al menos dos T. Sean S_Q y S_T las series de las truncaciones de los dos colores a rango dos, realizadas por las escaleras de individuales. La primera familia aporta [A]S_Q. En la segunda, sumar selecciones no vacías de copias de un único Q da n(u^(−w)−1). Así la contribución es n u^(W−w)[w]S_T. Esto incluye S_Q=0 para n=1 y S_T=0 para m=1.

La altura inicial de celda es la suma F_j+L_i de las alturas F_j=(n−1−j)w y L_i=(m−1−i)a. Descomponemos cada sección en la parte de altura F_j y la parte de altura L_i que empieza en y=F_j. La primera da [A]S_Q. En la segunda jw+F_j=W−w para toda j y se obtiene n u^(W−w)[w]S_T. Esto verifica directamente la serie inicial con ambas piezas monocromas.

Al restaurar las ternas mixtas, el complemento entre los generadores de N₀ y de N se descompone por soporte simplificado. Cada término es el soporte de una terna completa. Los soportes de dos puntos ya tenían rango dos y los que contienen una terna mixta y otro punto no caben en una recta mixta de tamaño a lo sumo tres. Para una terna de pesos b,c,d, la pérdida en la serie es
$$
\frac{u^M}{(1-u)^3}(u^{-b}-1)(u^{-c}-1)(u^{-d}-1)
=u^{M-b-c-d}[b][c][d].
$$
Una rebaja de tamaño d en una celda cambia la serie en u^(M−w−a−d)[w][a][d]. La caja eliminada tiene esa serie cualquiera sea su posición. Como las rebajas están en celdas disjuntas, basta que haya H de ancho w y V de ancho a.

## Colocación y juntas

Los tres presupuestos siguen contando pares. Una terna consume dos pares mixtos y por cada centro del otro color los pares de un color forman un matching. En un par de columnas con r>0 horizontales abajo a la izquierda, el prefijo de m−r filas ofrece piso((m−r)/2) verticales a la izquierda y techo((m−r)/2) a la derecha. En el caso impar, la última vertical de la derecha puede apuntar al primer destino de una horizontal. Ese destino queda intacto aun con dos flechas entrantes. Si r=0, el par ofrece dos veces piso(m/2), y la columna suelta ofrece piso(m/2). Para m par esto da nm/2−H. Para m impar se maximiza el número de pares no vacíos hasta min(H,piso(n/2)), dando el mínimo entre n piso(m/2) y piso(nm/2)−H. Retirar verticales conserva las restricciones.

Horizontalmente, la caída inicial w absorbe cualquier diferencia de rebajas. Verticalmente, una rebaja a es absorbida por la caída inicial a. Una horizontal de tamaño w>a sigue con otra horizontal si queda alguna fila debajo. La altura es no negativa porque en la dirección de cada flecha hay una vecina con la altura rebajada. Toda celda marcada de altura positiva se extiende a esa vecina y carece de maximales. En una intacta de altura positiva basta considerar su esquina derecha superior. Su grado es M−3.

En la última fila las únicas rebajas son horizontales. Si G_Q existe, su versión unitaria tiene grado máximo n−3. Para la proyección de un punto dilatado, con j=piso(x/w), esto implica y<(n−2−j)w. La altura de la última fila es al menos (n−2−j)w. Por tanto la pieza que empieza en z=A entra por toda su cara. En la última columna solo pueden aparecer verticales, y el argumento con piso(z/a) y m−3 da la otra junta. Por grado se tiene x<W en G_Q y z<A en G_T, de modo que ambas piezas trasladadas quedan disjuntas. Si alguna falta por rango bajo, la correspondencia por soportes le da serie cero y su junta queda vacía. Si un color está vacío, se usa directamente la dilatación uniforme. Si uno tiene un solo punto, los presupuestos permiten únicamente flechas del tipo que lo usa como centro y el cálculo de la capacidad incluye ese borde.

La cara heredada en z,y queda bajo la escalera que coloca T antes de Q. En z<A la altura de esa escalera es W+L_i y domina tanto el centro como la pieza G_T. En z≥A la escalera tiene la altura de los individuales de Q y la proyección de G_Q entra por la cota unitaria de grado. Intercambiar los ejes verifica la otra cara.
