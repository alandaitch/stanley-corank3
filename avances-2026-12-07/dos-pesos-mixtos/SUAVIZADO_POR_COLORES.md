# Suavizado por colores y flujo simultáneo para los centros

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Tablas por grupos de columnas

Llamamos estado a una lista entera de $n$ valores, que empieza en cero
y cuyas diferencias consecutivas son cero o uno.
Entre dos estados $A\le B$ se piden columnas enteras no negativas.
Sumadas a $A$ dan $B$. Al sumar a $A$ cualquier prefijo se debe obtener un estado.
Ponga $d_r=B_r-A_r$ para $0\le r<n$.

Las columnas se dividen en grupos $g$ llamados colores.
Prescribimos el ancho $m_g\ge1$ y la altura $H_g\ge1$ de cada grupo.
Sea $c_{g,v}$ la cantidad pedida de entradas de valor $v$, $0\le v\le H_g$,
en todas las filas y columnas de ese grupo en conjunto.
Se suponen enteros no negativos, con
$$
 \sum_v c_{g,v}=n m_g,\qquad
 \sum_{g,v}v c_{g,v}=\sum_r d_r .
$$
Para $1\le k\le H_g$ ponga $b_{g,k}=\sum_{v\ge k}c_{g,v}$.

**Condición de masa.** Para cada elección de enteros $0\le j_g\le H_g$ pida
$$
       \sum_g\sum_{k=1}^{j_g} b_{g,k}
         \le \sum_r\min\left(d_r,\sum_g m_g j_g\right).                 \tag{1}
$$
Es necesaria incluso sin la regla de prefijos.
La izquierda suma las entradas recortadas a $j_g$ en su color.
Es también una condición de flujo verificable sin recorrer el producto de los intervalos.
En efecto, use fuentes $r$ de oferta $d_r$, destinos $(g,k)$ de demanda $b_{g,k}$
y capacidad $m_g$ entre cada fila y ese destino.
Dado un conjunto de destinos del lado del sumidero con $j_g$ destinos por grupo,
el corte mínimo sobre las posiciones de las filas paga el lado derecho de (1)
más la demanda de los demás destinos.
El mayor pedido con esas cantidades es el de los primeros $j_g$ por las demandas ordenadas.
Así (1) equivale a que pase toda la masa.
Con datos enteros el flujo se puede tomar entero.

Los resultados siguientes usan [Interpolación general](INTERPOLACION_GENERAL.md)
y [su variante por coste mínimo](REVISION_INTERPOLACION_GENERAL.md), §2.

## 2. Una construcción por suavizado

**Proposición candidata a mano.** Suponga (1).
Hay estados intermedios entre $A$ y $B$, uno por corte entre grupos,
de modo que cada tramo cumple las cotas necesarias (2) de Interpolación general
para su histograma. Se puede prescribir el orden de los grupos.
Por tanto, si
$$
                   c_{g,v}\ge n-1\qquad(1\le v<H_g)                      \tag{2}
$$
para cada grupo, hay tabla con los grupos consecutivos en ese orden.
También se puede probar la condición más débil de Interpolación general
sobre los huecos obtenidos. En alturas uno y dos se dispone de criterios exactos.

**Prueba.** Tome un flujo entero como en §1.
Para cada grupo agregue sus cantidades por fila en una columna.
Su total es $\sum_v v c_{g,v}$ y si $e_r$ son sus entradas, se tiene
$$
  0\le e_r\le m_g H_g,\qquad
  \sum_r(e_r-jm_g)^+\le\sum_{k>j} b_{g,k}
                  =\sum_v(v-j)^+ c_{g,v}.
$$
La desigualdad vale porque los primeros $j$ destinos del grupo aceptan hasta $jm_g$ por fila.

Entre todas las tablas agregadas con esos totales por grupo, esas desigualdades
y sumas por fila $d_r$, minimice la suma de cuadrados de todos los prefijos
sin incluir el estado de entrada $A$. Para deshacer empates minimice
la suma de los mismos prefijos multiplicados por coeficientes de fila
$\gamma_0=0$, $\gamma_r-\gamma_{r-1}=2(A_r-A_{r-1})-1$.
Adaptamos el argumento de [Columnas de rayos, §3](COLUMNAS_RAYOS.md).

Para filas consecutivas $r-1,r$ redistribuya lo que suman en cada grupo
en dos mitades enteras lo más parejas posible.
En las sumas impares alterne la unidad adicional empezando por la fila $r$
si $A$ no sube, y por la anterior si sube.
Se conservan las sumas de fila, pues $d_r-d_{r-1}$ está en $\{0,1\}$
o en $\{-1,0\}$ respectivamente.
No aumenta la suma de ninguna de las funciones convexas de exceso
y se conservan las cotas de entrada.
En cada prefijo antes de agregar $A$ las dos filas resultan lo más equilibradas posible. En las sumas impares la fila de menor coeficiente recibe la unidad adicional.
Por ambos mínimos, antes de agregar $A$ los saltos de los prefijos
son cero o uno donde $A$ no sube y cero o menos uno donde sube.
Al sumar $A$ se cumple la regla de estados.
Use los prefijos como estados intermedios y aplique Interpolación general a cada tramo.
La cantidad de filas de hueco positivo en un tramo es a lo sumo $n-1$.
Esto prueba la proposición.

## 3. Una cota menor mediante flujo simultáneo

Ponga $S=\sum_g H_g$. Para cada grupo sea $W_g$ la suma de las $m_g+S-2$
mayores frecuencias de **valores positivos distintos** del hueco $d$,
incluyendo el máximo si corresponde y completando con ceros.
Si $d_r=r$, entonces $W_g=\min(n-1,m_g+S-2)$.

**Teorema candidato a mano.** Suponga (1). Basta pedir
$$
                       c_{g,v}\ge W_g\qquad(1\le v<H_g).                 \tag{3}
$$
El orden de todas las columnas, incluso intercalando colores, puede prescribirse.

**Prueba.** Enumere globalmente las letras de $1$ a $M=\sum m_g$ en el orden pedido.
Cada letra $a$ del grupo $g$ tiene $H_g$ copias de índices $1,\ldots,H_g$.
Ponga $u_a=2Ma^2+a$. Como en Interpolación general, las diferencias orientadas
no nulas son enteras y todas distintas.

En el flujo de §1 reemplace la capacidad $m_g$ por una arista de capacidad uno
y coste $2u_a$ por letra $a$ de ese grupo.
Añada aristas de $(g,k)$ a $(g,k+1)$ de coste $-1$ y capacidad superior a la oferta total.
Tome un flujo entero de coste mínimo y distancias residuales $\pi$
desde un origen auxiliar con aristas de coste cero a todos los nodos.
La existencia y la selección de prefijos se justifican como en la variante por coste mínimo.
Concretamente, los precios son
$$
                         2u_a-\pi_{g,k}.
$$
Crecen al menos en uno entre copias consecutivas de cada letra.
Cada fila toma las $d_r$ copias de menor precio con algún desempate.
Ello se debe a que las seleccionadas cuestan a lo sumo $-\pi_r$
y las demás al menos ese umbral.

Sea $X_{g,j}$ el total seleccionado de índices mayores que $j$ del grupo $g$
y $F_{g,j}=X_{g,j}-\sum_{k>j}b_{g,k}$.
Se tiene $F_{g,0}=F_{g,H_g}=0$.
En un índice interior $F_{g,j}$ es el opuesto del flujo de la arista añadida correspondiente.
Si es negativo, los precios de las copias $j$ y $j+1$ de cada letra del grupo difieren en uno.

Para tal índice, considere los $m_g$ intervalos cerrados entre esos pares de precios.
Son disjuntos. Los demás índices $(g',k)$, excluidos $(g,j),(g,j+1)$, son $S-2$ en total.
Cada uno aporta a lo sumo una copia a la unión de los intervalos.
En efecto, para que la copia de la letra $b$ entre en el intervalo de $a$
se necesita que $2(u_b-u_a)$ esté en un intervalo de longitud uno
determinado sólo por los índices y los precios residuales.
No puede ser $b=a$ por la separación de grupos o el orden estricto de copias.
Las diferencias orientadas no nulas son distintas y pares.

Por tanto entre todos los desempates hay a lo sumo $m_g+S-2$ longitudes de prefijo
en que una letra del grupo tiene exactamente $j$ copias.
La contribución de un intervalo está acotada por uno más las otras copias que contiene,
pues se cuenta desde la primera posición posible de la copia $j$
hasta justo antes de la última posición posible de la siguiente.
Cada fila aporta a lo sumo una entrada de ese valor y color.
Así se observaron a lo sumo $W_g\le c_{g,j}$ apariciones.
Por segundas diferencias resulta
$$
                    2F_{g,j}\ge F_{g,j-1}+F_{g,j+1}.
$$
Un mínimo negativo en ese grupo se extendería hasta un extremo.
Luego todos los flujos añadidos son nulos y se consiguen los totales exactos por índice.

El ajuste binario del §5 de Interpolación general usa todas las letras en el orden prescrito.
Se aplica por clase de precio, incluso si reúne copias de colores distintos.
Cada clase tiene a lo sumo una copia por letra y el ajuste conserva el total por copia.
Como $d$ cambia a lo sumo en uno, entre filas vecinas puede variar la selección de a lo sumo una clase.
La prueba de los estados no cambia. Esto da la tabla.

## 4. Centros con pesos propios y un peso común en el exterior

Sea $N$ simple de rango tres con al menos dos centros de pesos enteros positivos
y $n\ge2$ exteriores de peso común entero positivo.
Ninguna recta que toque el exterior contiene dos centros.
Sobre los centros se permite rango dos.
Si tienen rango tres, se pide un certificado para el dual de su expansión
cuya proyección esté contenida en la escalera de algún orden de sus pesos.
En particular se cumple para centros todos de igual peso, por el caso simple y dilatación.

En la restricción exterior hay una recta por cada grupo de al menos dos puntos
en una recta de $N$. Así se incluyen las parejas.
Clasifique estas rectas por la base, que es el peso de su centro si existe, o cero.
Cada centro tiene una columna de su base. Para la base cero tome
una columna por recta sin centro. Se pueden reunir en una columna de base cero
varias de estas rectas si son disjuntas entre sí.

Agrupe las columnas de igual base. También puede dividir una misma base en varios grupos.
Omita para el cálculo las columnas sin rectas asociadas.
Para cada grupo $g$ se tienen $m_g$ columnas y el mayor tamaño de sus rectas es $H_g+1$.
Ponga $S=\sum_g H_g$ como antes.

**Corolario candidato a mano.**
Para cada grupo con $H_g\ge2$ suponga que al menos
$$
                       \min(n-1,m_g+S-2)
$$
de sus rectas tienen $H_g$ o más exteriores.
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.
No se exige una cota adicional de centros. El número de bases puede ser arbitrario.
Tampoco hay cota sobre los tamaños máximos de las rectas ni sobre las razones entre pesos.

**Prueba.** Pedimos una aparición de $1,\ldots,l-1$ por recta de tamaño $l$
en su propio grupo. Complete con ceros hasta $nm_g$ entradas por grupo.
Hay espacio pues en cada centro los grupos incidentes son disjuntos
y en las columnas sin centro se respetó la cota de suma.
La cantidad $c_{g,v}$ para $v\ge1$ es el número de rectas con tamaño al menos $v+1$
en el grupo. La menor de las cantidades para $1\le v<H_g$ vale entonces
$c_{g,H_g-1}$, justamente la que se acota en el enunciado.

Usamos $A_r=0$, $B_r=r$. La masa total es $\binom n2$ por unicidad de la recta de cada par.
Para la condición (1) haga un borrado real de los exteriores en cualquier orden.
En la fila con $r$ puntos restantes coloque por cada recta del pivote el número
de sus otros puntos exteriores todavía presentes.
La suma de la fila es $r$. En la columna de un centro a lo sumo una entrada es positiva.
Lo mismo vale en cada columna de base cero por disjunción.
El multiconjunto de entradas positivas es el prescrito porque cada recta se va vaciando.
Así hay una tabla de los márgenes y sumas de fila sin pedir aún prefijos.
Basta para (1). Por §3 se obtiene entonces la tabla con prefijos válidos.
Reinserte las columnas nulas omitidas y use el orden de centros de la hipótesis.

El §2 de [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md) se aplica
reemplazando la base positiva común por la propia de cada columna.
Para cada base positiva se conserva su multiconjunto global de partes
porque se respeta el número de columnas y el histograma de incrementos.
En las de base cero sólo se cuentan las partes positivas.
El total de cada fila sigue siendo la masa de los centros más $r$ veces el peso exterior.
El criterio de ventanas y la identidad de series se conservan.
Encima de la última fila se coloca el certificado dado para los centros, si corresponde,
por [Extensión de centros, §2](EXTENSION_CENTROS.md).

**Elección del ancho sin centro.**
En lugar de repartir de antemano las rectas de base cero en columnas disjuntas,
para cada uno de sus grupos se puede tomar como ancho la máxima cantidad de rectas
de ese grupo que den un aporte positivo a la vez en el borrado real escogido.
En cada fila se reparten esas entradas en columnas distintas del grupo.
La cuenta global y las sumas de filas son suficientes.
En particular siempre basta un ancho de $n-1$ para un grupo de base cero.

**Ejemplo de aplicación.**
Si todas las rectas de la restricción exterior tienen tamaño $h+1$ y todos los centros
el mismo peso, basta que cada una de las dos clases de rectas, con centro y sin centro,
sea vacía o tenga al menos $n-1$ rectas.
No hay condición de cantidad de centros aparte de $m\ge2$.
Con tamaños distintos también se aplica el criterio si cada grupo tiene
suficientes rectas de sus dos tamaños mayores posibles.

## 5. Controles

[Programa](control_suavizado_por_colores.py), [registro](suavizado_por_colores.log)
y [revisión independiente](REVISION_SUAVIZADO_POR_COLORES.md).
Se usaron Python 3.12 y NetworkX 3.6.1 con aserciones activas.
Los datos numéricos no intervienen en las pruebas.

- En 400 tablas agregadas de 7, 14, 30 y 60 filas se comprueban los estados,
  las sumas y la disminución débil de cada suma de las mayores entradas por grupo al equilibrar filas.
- En cuatro perfiles de planos afines de órdenes 5, 7 y 11 se usan dos o tres colores por grupos de direcciones.
  Hay además cuatro pruebas con huecos que recorren de cero al máximo y luego regresan.
  Se verifican la ausencia de flujo adicional, el orden de las copias, los histogramas
  por grupo y los estados de todos los prefijos de las tablas reconstruidas.
  La última columna del registro en estos ocho casos cuenta las clases de precio
  con copias de más de un color.
