# Revisión de Canje de rayos entre centros de pesos distintos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El canje y su alcance

Revisé [Canje de rayos](CANJE_DE_RAYOS.md), abreviado CR. Escribí el [control independiente](revision_canje_de_rayos/prueba.py) antes de consultar el del autor.

La sustitución conserva las masas totales de las partes en cada grupo de centros. En el peso $a$ se sustituye una masa en puntos de $2k-2$ por otra igual, manteniendo el número de partes. En el peso $a+b$ se conservan $k-1$ puntos y desaparecen $k-2$ partes. Es la disminución necesaria para compensar las $k-2$ rectas menos de masa $a+b$. Las incidencias con los ordinarios solo se necesitan en total porque tienen un mismo peso. El recuento aditivo sigue siendo correcto con coincidencias entre el peso de $p$, el de algún otro centro y el de los ordinarios.

La primera desigualdad de (1) da espacio para todas las partes no triviales del grupo de peso $a+b$ en una sola fila, usando $k\le2(k-1)$ para $k\ge2$ y $k-1\le2(k-2)$ para $k\ge3$. La segunda es la capacidad para completar las $u$ filas de tamaños uno y dos. Los unos necesarios quedan determinados por la suma de los tamaños. Si $u=0$ basta la primera desigualdad.

Para la consecuencia de las caídas, $z=2b+a$ no supera $n-1$ bajo las hipótesis sobre $a_p$ y los demás centros. Con los pesos truncados, $A$ alcanza $z$. El coste exterior por $p$ es $bs$ si alcanza $z$, y $bs-s+d_p$ si queda en $z-1$. Quedan a lo sumo $s-d_p$ unidades de coste, suficientes para deducir $d_p+bD+bR_1+R_0\le s$ por los costes exactos de los otros centros y $b(j-2)-a\ge j-2$ para $j\ge3$.

## 2. Núcleo y proyecciones

En los ordinarios mismos se pueden realizar las rectas del núcleo nuevo. Para cada recta de tamaño $k$ que deba acortarse, quite de esa recta uno de sus puntos, conservándolo en el conjunto ordinario. Añada las $k-1$ parejas de ese punto con los demás de la recta como rectas de dos. Cada pareja del conjunto sigue cubierta exactamente una vez, aun con varios cambios, porque las rectas de partida no compartían parejas. Queda una geometría simple de rango tres salvo los casos de rango bajo.

Esto no implica que las nuevas particiones se puedan asociar simultáneamente a los centros. Por ejemplo tome $s=4,g=0,u=2,t=1$, una parte de cuatro en la primera fila de peso $a$ y solo unos en todas las demás. La geometría original tiene las rectas largas $A$ y esa recta de cinco puntos. En el canje las tres parejas que quedan fuera de la terna acortada forman una estrella. Dos de ellas tendrían que ir juntas en una fila de peso $a$, lo cual exigiría que fueran disjuntas. Este caso está incluido en el control.

Comprobé por separado la utilización numérica de [Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), §3, y de [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md), §§4–5. La desigualdad (2) de CR aporta la primera cota de Dos cadenas con $e=0$ y ancho libre $R_0$. Es estricta cuando hay una parte larga visible. La segunda cota se deduce al cargar a cada cara activa dos veces su ancho máximo más uno. El fracaso de ambas alternativas de separación junto al vértice común exigiría igualdad en la primera cota con las dos caras activas, así que no es necesario cambiar las filas. Los conos de grupos libres usan solo sus anchos y la suma máxima $d+1$ de dos longitudes. En el caso extremo de $d$ anchos uno se tienen $3d$ parejas en las $d$ ternas, luego $d\ge7$. La separación de los generadores especiales en ese caso está garantizada. El control lo prueba con los siete ordinarios del plano de Fano y sin partes largas visibles.

En una cara visible, una ventana sin corte caería dentro de un grupo largo y el generador correspondiente dividiría el monomio. Esto da las dos proyecciones requeridas. Las primeras inserciones siguen el §4 de [Formas de cuatro](FORMAS_DE_CUATRO.md) con factor $b$. Las capas añadidas por $p$ tienen $X<a_p$ y $Z<bs$, cubiertas por el primer corte $bg+a_p$ al empezar en $Y$. En los refinamientos se conserva cada corte exterior en las unidades de la lista original. Al pasar de $a+b$ a $a$, un corte propio de salida determina un $j<s$. Para el $j'$ de CR se tiene $j'=j$ o $j'=j-1$, así que el avance del corte es $a+b$ o $a$. El corte es propio incluso para $j'=0$, porque $bg+v+a+b>0$ y $s>0$.

## 3. Masas pequeñas y verificación algebraica

Si $d=1$, la lista de rectas del núcleo es vacía y se toma $\alpha=-1,\ \beta=0$ en (3). Si $d=2$, la única pareja cancela el término $X^d$ y quedan $\alpha=\beta=0$. Si $d\ge3$ y hay una recta de tamaño $d$ cancela asimismo el término inicial y agota las parejas. La fórmula del coeficiente cuadrático $-\#\{K=2\}$ para $d\ge3$ se obtiene de la segunda derivada en uno y la suma de parejas. Para $d=2$ el coeficiente es cero al contar también el término inicial.

El núcleo vacío permite las primeras proyecciones. Si la primera escalera se vacía porque hay un solo grupo, su contribución en (4) es cero. Al comenzar el eje $Y$ ya se dispone del grupo inicial de masa positiva y del exterior de masa $bs>0$. Por eso el ideal final no es vacío. Para los datos originales, en cualquier paso de adición, los conjuntos generadores que usan el centro nuevo se cuentan tomando ese centro y un conjunto que corte dos grupos distintos de su contracción. Si todavía no se llega a rango tres no hay tal conjunto. Esto explica por qué (4) no requiere que la restricción anterior tenga rango tres.

En un canje la suma de $X^j-1$ del grupo de peso $a$ varía en
$$
   (k-1)(X^2-1)-(X^k-1)-(k-2)(X-1)=-XF.
$$
En el otro grupo varía en $F$. La parte de (4) que depende de estas sumas aporta entonces $-(X-1)F$. En el núcleo la diferencia completa es
$$
 X^k-X^{k-1}-(k-1)X^2+(2k-3)X+2-k=(X-1)F .
$$
Se cancelan también las partes de grado uno y cero. Esto comprueba la sustitución para todos los pesos admitidos.

## 4. Control y segunda lectura

El programa independiente verifica 832 identidades de polinomios y 42 480 cortes de transición. Construye 324 ideales, 45 con núcleo vacío y 279 con núcleo no vacío. Representa sus monomios por alturas de columnas en $Z$. Verifica las inclusiones de proyecciones, el cierre y la pureza en cada etapa y compara 13 083 coeficientes de las series finales con los numeradores de las geometrías originales. Se incluyen centros de peso igual al de los ordinarios y centros $p$ cuyo peso coincide con el de otro grupo.

El [registro](revision_canje_de_rayos/prueba.log) se reproduce desde su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

En la segunda lectura verifiqué en CR la precisión de que la fórmula para el coeficiente cuadrático se da para $d\ge3$. Reproduje también el registro del autor con 1 701 ternas de parámetros, 96 ideales y 5 616 coeficientes. No quedaron objeciones.
