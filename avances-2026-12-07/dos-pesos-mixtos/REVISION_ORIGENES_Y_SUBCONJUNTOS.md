# Revisión de orígenes y subconjuntos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Dos lecturas

Revisé [Orígenes de las cajas y reparto de los subconjuntos generadores](ORIGENES_Y_SUBCONJUNTOS.md)
dos veces. No encontré brechas.

En tres variables la anulación de (1) en exponentes ocupados obliga
a una aparición positiva de cada origen no nulo. Como la suma del
origen es a lo sumo $n-3$, ningún sitio puede dar esa aparición.
Se puede escoger una flecha entrante en cada origen no nulo sin reutilizar
ninguna posición porque los orígenes son distintos. La suma de coordenadas
crece en las flechas, de donde el árbol. Esto no usa prefijos. La
cancelación de enlaces da (2) con la contribución positiva de las hojas.

Si un lado no es un peso individual, el saldo (3) obliga a una hoja
de igual masa. Los dos lados que la dan son menores. La inducción en
el largo y luego la unicidad de la representación del total implican
la partición de puntos en cada nodo. En (6) se cancelan exactamente
las etiquetas de los hijos internos. Las variables desplazadas permiten
leer el coeficiente de cada subconjunto y recuperar el balance inverso.
En particular, para la unión de dos colores de la raíz no hay posible
receptor distinto del hijo correspondiente.

En el §5 los tramos positivos preservan tanto la ocupación como los
índices de las cajas que los cubren. Al llegar a una pared los tramos
colapsados se suprimen en cada eje. No se introducen intersecciones y
un índice menor en las listas reducidas ya era menor antes. El argumento
aplica a cada prefijo. Los menores con signos de cada rayo se acotan
por Hadamard y la suma de los rayos independientes es interior, incluso
si el cono no es simplicial. La perturbación por dígitos mantiene los
órdenes estrictos. El cociente del total por el peso mínimo es menor
que la base, así que no hay acarreos al leer los dígitos de cualquier
representación del total.

En la segunda lectura comprobé la justificación de positividad del
coeficiente final por eliminación y contracción del §6. Contraer un
elemento ordinario en una matroide sin colazos no genera colazos,
pues en la dual se elimina en ausencia de lazos. La inversión de la
serie y la agrupación de soportes dan ambos productos de (9) con sus
signos. El menor lado no representable no admitiría cancelación.
La fibra que fija las otras coordenadas en el origen de la caja corta
todos los intervalos que preceden a su tramo, y la suma de esos largos
da la coordenada del origen. Al aplicar (4), cada caja reparte los
puntos entre los orígenes y los lados. En los productos recuperados los
soportes de lados son disjuntos dentro de cada caja, lo que justifica
el reemplazo por los $Y_S$. Esto da el criterio en cualquier corrango
para M-particiones, con o sin prefijos. El argumento no permite suprimir
la hipótesis de M-partición.

## 2. Comprobaciones independientes

Escribí [el programa de revisión](revision_origenes_y_subconjuntos/prueba.py)
antes de leer el programa del autor. Usé uniformes de rangos uno a ocho
y sumas directas de un uniforme y un colazo. Para un uniforme se agrupan
los conjuntos generadores por sus primeros $q-1$ puntos en orden creciente.
Las partes son esos puntos como unitarios y el conjunto de todos los
puntos posteriores. Los orígenes en los primeros $q-1$ ejes suman los
pesos de los intervalos omitidos antes de cada punto elegido.
Verifiqué en 66 casos el cierre por caras, la disjunción, los prefijos,
el reparto de todos los subconjuntos y los coeficientes completos de los
dos productos de (9). Los pesos de ensayo usan los dígitos del §5.
Recuperé las partes y los orígenes por sus masas y comprobé también el
cambio a pesos con empates en la clausura cuando hay al menos dos puntos.

Para rango tres verifiqué además (5) recuperando las flechas por igualdad
de orígenes. Comprobé por separado la existencia de las flechas en el
ejemplo sin prefijos de [Dos ideales de grado catorce](DOS_IDEALES_DE_GRADO_CATORCE.md).
También reproduje el registro del autor sin diferencias.

El [registro independiente](revision_origenes_y_subconjuntos/prueba.log)
se reproduce con Python 3.10 o posterior y las aserciones activas.

~~~sh
cd revision_origenes_y_subconjuntos
python3 -B prueba.py | diff - prueba.log
~~~
