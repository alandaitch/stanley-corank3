# Revisión del criterio de tipos en todo rango

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión por IA. Ningún humano revisó este texto.
No hay prueba general de Stanley.

## 1. Primera vuelta

Resultado favorable a [TTRGX1 y TTRGX2](TIPOS_EN_TODO_RANGO.md).
La necesidad de TTRGX1 y la igualdad de cardinales en cada restricción
proceden de ICOLX4 e ICOLX2, respectivamente. Revisé esos resultados
en la [nota de independencia](REVISION_INDEPENDENCIA_DE_COLORACIONES.md).

**TTRGX2.** La frontera de un producto faltante de dimensión mínima
tiene todas sus caras propias, porque todos sus vértices están presentes.
En la restricción a sus listas no cabe ninguna otra celda.
Su dimensión es positiva y la característica de su frontera difiere de uno.
Así es correcto usar todas las primeras partes no vacías de $M_B$.
El umbral se conserva al pasar a una cara de $B$ porque $M_B$
solo puede aumentar.

La inversión del §2 también se puede verificar agrupando por el conjunto
exacto de letras admitidas. Después de fijar las listas en las demás
filas ponga
$$
 d_V=\sum_{B:\ M_B=V}(-1)^{\dim B},\qquad V\ne\varnothing .
$$
Para una lista inicial $A$, la característica de Euler da
$$
   \sum_{V:\ V\cap A\ne\varnothing}d_V={\bf 1}\{M\cap A\ne\varnothing\},
   \qquad M=\bigcup_B M_B.
$$
En efecto, cada $B$ que admite alguna letra de $A$ aporta todas las
sublistas no vacías de $A\cap M_B$, con suma de signos uno.
Si $M\ne\varnothing$, al restar del total la ecuación para el complemento
de $X$ queda
$\sum_{\varnothing\ne V\subseteq X}d_V={\bf1}\{M\subseteq X\}$.
Esto da $d_V={\bf1}\{V=M\}$ y en cada umbral $k$ la característica
requerida $\sum_{|V|>k}d_V={\bf1}\{k<|M|\}$.
Si $M$ es vacío, todos los complejos considerados son vacíos.
El paso de inducción en el número de filas cuenta cada exponente
admitido exactamente una vez.

**TTRGX1.** En el complejo de productos, las celdas de soporte $S$
son exactamente las restricciones sobreyectivas a $S$ sin repetir.
La dimensión de esas celdas es $d=|S|-r$.
Las de soporte propio forman la unión $L$ cubierta por borrados.
En el doble complejo de la cubierta, cada celda tiene un conjunto
no vacío de índices de pertenencia, que da un símplice completo.
La otra filtración deja el nervio porque las intersecciones
no vacías son acíclicas. Los borrados vacíos no son vértices del nervio.
La contribución de la cara vacía está incluida en la característica
reducida de ese complejo de independientes. Para $d>0$ el nervio no es vacío
porque existe una base que evita al menos un punto.

En la dimensión superior, las incidencias de una celda con sus facetas
son unidades sobre cualquier cuerpo. Si una cadena no nula fuera un ciclo,
para cada faceta de un término no nulo habría otro término con esa faceta.
Los dos términos difieren solo en el punto eliminado. El camino de ICOLX1
aplicado a estos términos da una contradicción.
La aplicación de borde relativa es por ello inyectiva, y el cómputo
por el nervio le da la misma dimensión en fuente y destino.
Pedí precisar que se emplea la sucesión exacta reducida, sobre todo para $d=1$.

Para el paso de las restricciones iguales en todas las filas a listas
arbitrarias se usa la división en la lista y su complemento en un punto.
Propuse ese argumento de Mayer y Vietoris durante la preparación de la nota.
La unión cubre todas las celdas porque un punto no figura en dos filas
de ninguna de ellas. La intersección prohíbe el punto, y la inducción
aplica tanto a ella como a la unión.
Al especializar las variables, la suma en los superconjuntos de cada
conjunto generador $A$ da $t^{|E|-|A|}$ después de sacar
$(1-t)^{|A|-r}$. La expansión paralela conserva los tres requisitos
de TTRGX1, inclusive las clases de tamaño uno.

## 2. Segunda vuelta

La versión con el §5 incorporó la precisión sobre el destino
$\widetilde H_{d-1}(L)$ y aclaró que en la demostración por contracción
se toma el enlace del elemento. En rango cero del nervio auxiliar
de independientes se emplea correctamente la cadena reducida
correspondiente a la cara vacía.
También verifiqué la operación de serie usada en los ejemplos.
Las bases que contienen al compañero nuevo proceden de bases antiguas.
Las que no lo contienen añaden el punto original a una base antigua que
lo evita. Las dos extensiones de las listas dan precisamente transversales
de estas formas. Los cambios del color nuevo tienen una única dirección
porque su compañero lo conserva y solo el punto original puede cambiar
a ese color o desde él.
Sin observaciones pendientes. El resultado caracteriza la existencia
de una lista fija válida para todos los pesos, que puede fallar.

## 3. Control propio

Antes de consultar el programa o el registro del autor preparé el
[control](revision_tipos_en_todo_rango/revision.py) reutilizando el
generador de mi control de ICOLX.
Enumera todos los matroides etiquetados sin lazos con uno a cinco
puntos y rango positivo, y todas sus familias admisibles saturadas.
En cada complejo de productos comprueba, al reducir una fila,
que se obtienen todos los subconjuntos no vacíos de la mayor lista
posible por cara de las filas restantes. Verifica los signos agrupados
por esa lista y recorre todos los umbrales. Se contrasta el soporte
obtenido con la unión directa de cajas y el cardinal total con el número
de bases.

El [registro](revision_tipos_en_todo_rango/revision.log) reúne
19 257 familias, 387 973 celdas iniciales y 289 325 umbrales.
En 480 casos se comprueban además los numeradores para pesos
$1,2,\ldots,m$ mediante los conjuntos generadores.
En una muestra de 4157 complejos iniciales o intermedios se comprueba
la condición de Euler por listas, con 72 754 listas de recorridos exhaustivos
y 5871 listas de recorridos parciales.
Después leí el programa y el registro de la nota, que tratan también
productos abstractos y rangos mayores.

~~~sh
cd revision_tipos_en_todo_rango
python3 -B revision.py | diff - revision.log
~~~
