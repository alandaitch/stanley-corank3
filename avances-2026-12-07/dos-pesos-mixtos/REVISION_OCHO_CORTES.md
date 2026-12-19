# Revisión independiente del criterio de ocho puntos

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Revisé primero el enunciado remitido por el autor, antes de abrir el borrador de la prueba. Consulté FANO_CORTES para los casos de siete puntos. No leí programas del autor ni de otros revisores. Luego revisé por separado la prueba de las tres últimas palabras y sus tablas.

## 1. Comprobación independiente del enunciado

**Veredicto.** Coinciden los 97 casos, incluidos los empates.

Volví a generar los sistemas rotulados en ocho puntos. Para cada centro creciente elegí un emparejamiento parcial de los puntos anteriores. Una pareja añade la terna con ese centro. Se rechaza toda elección que repita un par de una terna ya tomada. La terna más alta queda en un único centro, por lo que el recorrido da cada sistema una sola vez. Para la dominancia bilateral recorrí las disposiciones desde el último centro al primero. Al construir cada prefijo propio $P$ en un centro $i$, pedí un corte $A$ de la disposición ya fijada en $i+1$ con $P\preceq A\preceq P\cup\{i\}$. Comparé por recuento sobre cada umbral de rótulos. Entre 231 577 sistemas, encontré exactamente 97 sin tal pila. Comprobé la igualdad de conjuntos con la lista previa.

Para el control numérico dividí esos 97 casos en tres clases.

- 15 tienen una de las seis filas de FANO_CORTES en los siete primeros puntos. En cada uno la predicción es (1) de esa nota. La última palabra tiene a lo sumo una pareja, pues la fila de siete cubre todos los pares o deja solo los tres de una terna. La prolongación resulta del Hecho 8 del puente.
- 15 tienen una de esas seis filas en los siete últimos puntos. En cada uno la predicción es la disyunción de las seis condiciones del lema local.
- 67 no están en esas clases. La predicción es existencia para todo vector. Ningún caso pertenece a ambas clases de 15.

Codifiqué los pesos como $a_i=b_0+\cdots+b_i$ con $b_0>0$ y los otros incrementos no negativos. El peso final no aparece. Consideré el último centro que cierra dos o más ternas porque el Hecho 8 permite prolongar siempre por los demás. Para cada disposición en ese centro, la condición de continuación es verdadera. Retrocedí un centro por vez. Un bloque de dos letras $Q$ en una disposición posterior, precedido por $D$, excluye todo corte actual $a(P)$ del intervalo abierto

$$
 (a(D),a(D\cup Q)-a_i).
$$

Las letras sueltas no excluyen nada porque todas pesan a lo sumo $a_i$. Para cada disposición actual tomé la disyunción sobre las siguientes que admiten continuación y evitan todos esos intervalos. La inversión simultánea preserva la respuesta, así que basta calcular un sentido por cada par reflejado. En la palabra de dos letras se pide que alguna disposición pueda continuar. El paso desde la palabra de una letra siempre sirve. La diferencia lógica entre esta condición y la predicción resultó insatisfacible con z3 sobre reales, en los 97 sistemas. Es un control del enunciado, independiente de la prueba a mano.

## 2. Prueba a mano del lema local

**Veredicto.** No hallé fallas en la necesidad ni en las dos tablas. Conviene indicar $P=x+s$, $R=d+r$ según las tres filas de FANO_CORTES. Se necesita la distribución de las letras y no basta la sola identidad $P+R=C+H$.

Cuando fallan las primeras cuatro condiciones, de $q<S$ sale $g<C$. De $q+u<H$ sale $P,R>C+u$, de donde $l>u$. Esto implica que las tres parejas finales pesan más que $g+u$. Además $l+u<r$ por $T+u<H$ y $x+r<S$ por $x+r\le P$. En particular $d>u$. El descarte de $H$ y de $u,H$ al comienzo de la segunda palabra también se aplica al final por inversión. Así $C$ y $l$ quedan en lados distintos. La primera palabra tiene masa $C+r+l+u>G+r$, así que debe saltar el intervalo abierto. Los extremos sí están permitidos. El bloque $u$ no basta. El bloque $x$ solo alcanza si empata con $r$. Un salto con $r$ pide el punto inicial $G$, que solo puede ser $B+u=C$. Un salto con $B$ exige que su comienzo incluya $r$ y omita $x$ por $d+u<r$. Con $r$ solo no alcanza. Con $r+u$ se requiere $G=C$, $x\le l+u$ y $r+u\le C$. Esto da las condiciones 5 o 6.

Verifiqué los servidores de la tabla a mano y con un segundo control simbólico de cada diferencia entre el corte servidor y el servido. Se usaron solo $0<u\le l\le x\le r\le s\le g$ y $u\le d\le r$, además de la condición correspondiente y la elección de parejas de cada fila. Incluí las seis permutaciones de las parejas para las dos primeras filas cuando sus hipótesis se cumplen. No se necesita desempatar de forma especial.

- Fila 1. Las diferencias en el primer paso son $s,s-x,s-l$. En el segundo son $u+q-H,T+u-F,T-F$. Para la primera diferencia de ese paso se usa $q\le C+g-u\le H+g-u$.
- Fila 2. Son $s,s-u,s+l-x$, y luego $S+g-q,C+g-q,C+g-u-q$.
- Fila 3. Son $0,s,s-x$, y luego $P-C,0,0$.
- Fila 4. Son $C-r,d+u-r,s+u-l$, y luego $u+P-C,P-C,0$.
- Fila 5. Son $u,0,s$, y luego $P-C,0,0$.
- Fila 6. Son $C-r,C-r-u,s+x-l-u$, y luego $P-C,0,0$.

Las seis alternativas tienen efecto propio. En orden de columnas $(u,l,x,d,r,s,g)$, los vectores siguientes cumplen solo la condición de su número. En todos se puede usar la primera fila de FANO_CORTES salvo en los dos primeros, donde se usa la tercera.

| Condición | Pesos |
|---|---|
| 1 | $(1,3,5,3,5,5,5)$ |
| 2 | $(2,2,3,2,6,6,6)$ |
| 3 | $(2,4,4,4,7,7,7)$ |
| 4 | $(1,3,5,6,7,8,10)$ |
| 5 | $(1,3,4,4,6,6,6)$ |
| 6 | $(2,4,5,5,8,8,8)$ |

## 3. Paso desde las palabras anteriores

Confirmé los dos órdenes previos indicados por el autor cuando la fila está completa, y la apertura cuando se omite la terna y $u$ queda aislada.

Para cubrir también las filas con $u$ no aislada propuse esta extensión a mano. Las seis ternas de una fila incompleta dejan libres solo los pares entre las letras $l,x,r$. Así la única terna nueva por $u$, si existe, usa dos de ellas. En todos los casos las tres últimas palabras siguen intactas.

Si la terna agregada usa $u,l,x$, la palabra del centro de peso $r$ es libre. Se obtiene abriendo los bloques de la primera palabra de la tabla y borrando $r$. La transición desde la palabra anterior es automática porque los saltos de la palabra libre no superan la ventana. Si $x$ es la tercera letra tras $u$ en el orden de inserción, la palabra previa puede ser $d\ [u\,l]$, con $u$ primero en la palabra de dos letras. Si $x$ es la segunda, la palabra de dos letras es una pareja y no tiene cortes propios.

Si la terna usa $u,z,r$, con $z\in\{l,x\}$, llamamos $y$ a la otra letra de $\{l,x\}$. En la palabra del centro de peso $r$ se debe mantener la pareja $[u\,z]$. Las anteriores son libres y se obtienen abriendo y borrando como antes. Para la transición de ancho $r$ a la primera palabra de la tabla, el corte $d$ se sirve siempre con el primer bloque.

- Cuando $u$ está al final de la primera palabra, tomamos $d\ y\ [u\,z]$. En $r\ x\ B\ u$, el segundo corte $d+y$ no supera $r+x$ y todos los saltos hasta allí son a lo sumo $r$. En $B\ r\ x\ u$ está entre $B$ y $B+r$.
- Cuando $u$ está segunda, tomamos $d\ [u\,z]\ y$. En $r\ u\ x\ B$, el segundo corte $d+z+u$ no supera $r+u+x$ y los saltos hasta allí son a lo sumo $r$. En $B\ u\ r\ x$ está entre $B+u$ y $B+u+r$. En $r\ u\ B\ x$ queda servido por $r+u+B$ con diferencia $r+l-z\in[0,r]$.

También controlé simbólicamente estas transiciones. La extensión no aporta una construcción para los 67 sistemas restantes. Para ellos vale el control exacto de §1.
