# Revisión de los perfiles completos de tres clases

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una laguna en [Perfiles de tres clases](PERFILES_TRES.md). Reproduje las cotas con un [programa independiente](revision_perfiles_tres.py) y dejé su [registro](revision_perfiles_tres.log). No leí el código del autor. Además de comprobar la tabla, encontré ejemplos de óptimos globales que alcanzan **cada una de sus quince cotas por separado** para perfiles abstractos. La conclusión se refiere a las ecuaciones de inventarios y al desempate indicados en la nota. No prueba que los quince ejemplos provengan de geometrías.

## 1. Argumentos a mano

Uso el orden de coordenadas $(X,L,S,P,Q,O,U,V)$ del borrador. El inventario de una fila es
$$
 I(w)=(P+Q+O,\ X+2L+P+U,\ X+2S+Q+V).
$$
Antes de restar los mínimos debe ser $(a-1,b,c)$ y después es $(A_*,B_*,C_*)$.

**Diferencias conformes.** Si dos filas $x,y$ difieren en $d$ y $v$ es conforme con $d$, las filas $x-v,y+v$ quedan coordenada a coordenada entre las dos originales. Si $I(v)=0$, mantienen sus inventarios y su suma. La caída del costo principal es $2v\cdot(d-v)$. Cada término es no negativo y basta una coordenada estrictamente parcial para que haya descenso. Por eso los sumandos conformes mínimos de una diferencia óptima tienen soportes disjuntos. La cota de cada coordenada de un sumando se transfiere íntegramente a la diferencia.

**Recorrido.** Consideré las ocurrencias de una coordenada como objetos diferentes, cada uno con su signo y una o dos incidencias. Cada enlace empareja dos incidencias opuestas en el mismo vértice. Un lazo tiene dos incidencias del mismo signo, de modo que no se puede enlazar consigo mismo. Cada componente del grafo de ocurrencias es un camino o un circuito. Una componente no vacía da un vector conforme no nulo, pues todas las ocurrencias de cada coordenada tienen el mismo signo. Un sumando mínimo tiene por tanto una única componente.

Si dos enlaces en el mismo vértice tienen igual paridad en el recorrido, el tramo entre ellos tiene un número positivo y par de ocurrencias. Las incidencias libres de los extremos son opuestas. El tramo se equilibra en cada vértice. En un camino quedan fuera las medias aristas extremas. En un circuito se numeran los enlaces una sola vez, de modo que el tramo también es propio. La contradicción muestra que cada vértice se usa a lo sumo dos veces como enlace. Puede tener hasta dos incidencias de cada signo y, para un lazo, las dos se consumen en una sola ocurrencia. Resultan amplitudes a lo sumo dos y, para $L,S$, a lo sumo uno. No hace falta unicidad del recorrido ni del emparejamiento de incidencias.

**Residuos.** Una fila de mínimo $P$ deja a lo sumo dos en cada una de $Q,O$, así que $A_*\le4$. Para $B_*$, las cuatro contribuciones son $X,2L,P,U$, todas entre cero y dos después de restar los mínimos. Una fila que realiza algún mínimo da $B_*\le6$. En caso de igualdad, las otras tres contribuciones son dos en toda fila que realiza un mínimo.

Verifiqué las dos diferencias forzadas del §3. Para $d_X=-2,d_P=2,d_U=d_L=0$, la cota de $d_O=-2-d_Q$ deja $d_Q\in\{-2,-1,0\}$. En los dos casos negativos, $d_S=1$ y $d_V=-d_Q$. Los vectores conformes que descartan $-2$ y $-1$ son respectivamente
$$
 (-1,0,0,1,-1,0,0,2),\qquad (-1,0,0,1,0,-1,0,1).
$$
Ambos tienen inventario cero y primera coordenada parcial. Para $d_X=-2,d_U=2,d_P=d_L=0$, si $d_Q>0$ sirve $(-1,0,0,0,1,-1,1,0)$ y si $d_Q<0$ sirve $(-1,0,0,0,0,0,1,1)$. En este último caso $d_V=2-d_Q-2d_S\ge1$. Al quedar $d_Q=0$ en cualquiera de los dos problemas, $d_S=0$ daría una diferencia no nula par en todas las coordenadas, imposible al promediar. Queda $d_S=1$.

Comparar la fila de mínimo $X$ con las de mínimo $P$ y de mínimo $U$ da así
$$
 (-2,0,1,2,0,-2,0,0),\qquad (-2,0,1,0,0,0,2,0).
$$
Su resta es otra diferencia de filas, no nula y par en todas las coordenadas. Esto descarta seis. La simetría sirve para $C_*$ porque hasta aquí solo se usó el costo principal, sin el desempate asimétrico.

## 2. Cómputo independiente de las cotas

El control se ejecuta con `python -B revision_perfiles_tres.py` usando Python 3 y la biblioteca estándar. La primera ronda usa el argumento de amplitudes del §1. La segunda, que certifica los ejemplos concretos, no lo necesita.

Barrí las $5^6\,3^2$ combinaciones de la caja de diferencias y conservé las de inventario cero salvo el origen. Quedaron 368. Al eliminar toda diferencia con un sumando conforme de soporte parcialmente compartido quedaron 132. Los dos problemas particulares de diferencias anteriores también devolvieron un solo resultado cada uno.

Elegí como origen la fila lexicográficamente menor de la familia, antes de restar los mínimos por coordenada. Las demás filas son diferencias lexicográficamente positivas. Quedaron 66 candidatos. Formé un grafo con una arista cuando su diferencia pertenece a la lista permitida. Hay 712 aristas. Recorrí los subconjuntos de vértices mutuamente adyacentes en orden creciente, incluido el vacío. Cada familia de perfiles distintos se considera una sola vez salvo traslación.

Para una familia parcial resté los mínimos de sus ocho coordenadas. Comprobé cada par de filas normalizadas con un método que no necesita proponer diferencias alternativas. Si la suma del par es $t$, enumeré todas las filas $x$ con $0\le x\le t$ e $I(x)=I(t)/2$. La otra es $t-x$. Comparé la suma de los dos vectores de costo
$$
 C(x)=(\|x\|^2,P^2,Q^2,X^2,O^2,U^2,V^2)
$$
en el orden lexicográfico indicado. El control permite reemplazos sin ninguna cota de amplitud. Los resultados coinciden con los de la búsqueda anunciada en la nota.

La poda es válida para cualquier extensión de la familia parcial. Si se agregan filas, los mínimos por coordenada solo pueden bajar. En consecuencia, sobre las filas viejas la nueva normalización consiste en añadirles un vector común no negativo. Un par mejor puede trasladarse por el mismo vector. Los términos cruzados de cada cuadrado dan la misma suma antes y después del reemplazo porque se conservan los totales por coordenada. El descenso lexicográfico permanece. La misma razón permite restituir los mínimos originales al final. Una sola copia de cada fila distinta basta para cada descarte.

| $A_*$ | Máximo individual | Suma $B_*+C_*$ | Tamaño máximo | Familias sin marca | Con origen marcado |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 6 | 5 | 56 | 176 |
| 1 | 5 | 8 | 9 | 2 896 | 13 972 |
| 2 | 5 | 8 | 9 | 3 020 | 15 220 |
| 3 | 4 | 7 | 7 | 212 | 1 052 |
| 4 | 2 | 4 | 6 | 8 | 36 |

Hay 6 192 familias salvo traslación. Una familia de $r$ perfiles distintos da $r$ elecciones de origen, todas diferentes, pues ningún conjunto finito no vacío es invariante por una traslación no nula. Sumando sus tamaños se recuperan las 30 456 familias de la nota. La suma triple máxima de la tabla es diez.

## 3. Ejemplos originales y comprobación global de las quince cotas

La prueba de optimalidad por pares es una condición necesaria. Para los ejemplos concretos hice una comprobación adicional con todas las filas a la vez. Fijados los inventarios y los totales $T$, se genera la lista $W$ de todas las filas no negativas $x\le T$ con inventario prescrito. Para $m$ filas y total pendiente $t$ se calcula el mínimo lexicográfico
$$
 D(m,t)=\min_{x\in W,\ x\le t}\big(C(x)+D(m-1,t-x)\big).
$$
Para $m=1$ se toma $C(t)$ si $t$ es una fila válida y se descarta el estado en otro caso. Se cuentan también las soluciones ordenadas óptimas. La recurrencia evalúa las ocho coordenadas completas, conserva las multiplicidades y no usa ninguna poda por amplitud, diferencias conformes ni optimalidad de pares. Cada candidato se compara con este mínimo exacto.

En el primer ejemplo del §5 de la nota, los totales son $(0,1,2,8,6,6,0,0)$. El costo mínimo completo es $(43,16,12,0,12,0,0)$ y hay 30 soluciones ordenadas óptimas. Como $X,U,V$ son siempre cero, $P,Q,O$ son pares y sus totales son menores que diez, cada uno tiene mínimo cero. Esto confirma que $A_*=4$ es inevitable en ese problema.

En el segundo ejemplo, tras sumar dos a cada $O$, los totales son $(3,4,4,4,4,12,5,5)$. El costo mínimo es $(63,4,4,3,30,7,7)$ y hay 240 soluciones ordenadas óptimas. Se obtiene $(A_*,B_*,C_*)=(2,4,4)$. El argumento a mano también funciona. Si las seis primeras coordenadas alcanzan sus mínimos individuales de cuadrados, las intersecciones de los unos de $X$ con los de $P$ y de $Q$ fuerzan al menos dos paridades pares en cada una de $U,V$. Se pierden al menos dos unidades de costo en cada caso respecto del valor uno constante. Toda mejora global tendría que perder exactamente dos en una de las seis primeras y hacer $U=V=1$ en las cinco filas. Eso exige $P\equiv Q\equiv1-X\pmod2$. Si cambia solo $X$, entonces $P=Q$ son binarios y $O=4-P-Q$ sería siempre par, contra sus dos treses. En los demás casos una de las intersecciones ya lo excluye.

Para verificar la agudeza de **cada columna de la tabla por separado**, busqué familias candidatas y conservé quince certificados en el diccionario `examples` del programa. Cada cadena de ocho cifras representa una fila en el orden del §1. Para cada certificado el control comprueba $a-1=P+Q+O$ con $a$ igual al número de filas, $b,c>0$, el valor del residuo, el máximo declarado y el costo exacto por la recurrencia. El registro reproduce todos los certificados y sus costos. Así se alcanzan nueve perfiles distintos tanto para $A_*=1$ como para $A_*=2$, y se alcanzan los restantes trece máximos en sus respectivos problemas abstractos.

## 4. Límites

Estos óptimos permiten empates. La existencia de un óptimo con nueve perfiles no prueba que sea imposible elegir otro con menos perfiles. Los distintos máximos de una fila de la tabla pueden requerir ejemplos distintos. Tampoco se impusieron las restricciones adicionales de la geometría. Por ejemplo, el certificado de nueve perfiles para $A_*=1$ usa $b=c=2$ y suma tres en $L$, cuando una geometría simple con rectas de hasta tres puntos dispone de un único par de puntos de $B$. Esto impide interpretar ese certificado como incidencias reales. Finalmente los residuos se miden tras sustraer todos los mínimos, antes de cualquier devolución para paridades, reservas o llegadas tardías. Las cotas por sí solas no proporcionan las ventanas de la pila.
