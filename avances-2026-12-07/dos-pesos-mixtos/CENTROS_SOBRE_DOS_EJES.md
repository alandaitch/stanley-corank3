# Sustituir la geometría de todos los centros después de un cambio de eje

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultados

Sea $N$ simple de rango tres con pesos enteros positivos en la unión disjunta de una base $Q$ y unos centros $T$. Llamamos base al conjunto inicial, que puede tener más de tres puntos. Toda recta de tres o más puntos que corte ambos conjuntos contiene un solo centro. Escribimos $D$ para la masa de $Q$ y $A$ para la de $T$. Nos interesa el vector $h$ del dual de la expansión.

Diremos que $T$ cumple la **condición de proyección** si para cualquier orden de sus pesos individuales admite un ideal puro de su serie cuya proyección en dos coordenadas cabe en la escalera de ese orden. En rango inferior a tres usamos el vacío. Es la hipótesis de [Extensión de centros, §1](EXTENSION_CENTROS.md).

**Teorema.** Si $T$ cumple la condición de proyección, se obtiene una O-sucesión pura en los tres casos siguientes. En todos ellos las rectas mixtas de tres o más puntos son ternas.

1. Se mantienen las hipótesis sobre $Q$, las parejas y los pesos de [Dos grupos de ciclos](DOS_GRUPOS_DE_CICLOS.md), permitiendo ahora rectas arbitrarias dentro de $T$ sujetas solo a la condición de proyección.
2. En [Cuatro centros sin condiciones de componentes](CUATRO_SIN_COMPONENTES.md) se permite **cualquier geometría interna** de los cuatro centros. Esto incluye los cuatro centros colineales. Con emparejamientos perfectos se mantiene el umbral de la amplitud de pesos de $Q$ para solo dos de los centros. En los demás casos basta que dos centros alcancen el peso máximo de $Q$.
3. En [Exteriores con pesos propios](EXTERIORES_PESOS.md) tomamos $Q=B\cup C$ con pesos $\beta\ge\gamma$, tamaños positivos cualesquiera y rectas de cuatro o más puntos dentro de $Q$ contenidas en $C$. Todos los centros pesan al menos $\beta$. Se permite cualquier geometría interna de $T$ con la condición de proyección. Se puede exceptuar del umbral a un centro cuya cantidad de ternas con una letra de cada color de $Q$ sea máxima o mínima entre todos los centros.

Respetando los umbrales de cada aplicación, la condición de proyección se verifica **a mano** para cualquier cantidad de centros en una recta con pesos arbitrarios, y también si $T$ tiene hasta tres pesos distintos y las rectas de cuatro o más centros están en la clase mínima de $T$. En el tercer caso se admiten así cinco pesos y cantidades arbitrarias de puntos en cada clase. No se limita la cantidad de ternas mixtas salvo por las condiciones geométricas. Se obtiene también la conclusión **asistida por cómputo** para toda geometría interna con hasta nueve centros y pesos arbitrarios. Para cuatro centros damos abajo una justificación directa sin cómputo.

El argumento de sustituir una recta por un ideal trasladado está en [Extensión de centros, §2](EXTENSION_CENTROS.md). [Dos listas en una recta](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md) permite dos direcciones con escaleras de la base. Aquí identificamos en esas dos direcciones una sola escalera de pesos individuales en el nivel donde se coloca el nuevo ideal. En la tercera aplicación se usa una dirección. En [Rectas internas](A_INTERNA.md) se permiten varios grupos de centros, cada uno monocromo o colineal. Se conserva ese resultado por separado.

## 2. Una sola escalera para todos los centros

Sustituimos las rectas internas de $T$ por una sola recta que los contiene a todos, con la convención natural para uno o dos centros. Esto da una geometría válida por la hipótesis sobre las rectas mixtas. Suponemos para la construcción que $Q$ tiene masa positiva y da un ideal de la serie correcta, vacío si no genera rango tres. Todas las aplicaciones de §1 tienen al menos dos puntos en $Q$.

Partimos los centros en listas $I,J$ de pesos $a_1,\ldots,a_r$ y $b_1,\ldots,b_s$. Permitimos una lista vacía. Sean $a=\sum a_i$, $b=\sum b_j$. Para cada centro se dispone de una palabra sobre los grupos que determina en $Q$, de masa $D$. Las palabras pueden ser virtuales si representan los mismos pesos de bloques y la misma contribución a la serie. Usamos la convención de que el primer eje indicado mide los prefijos y el segundo los sufijos.

- Para $I$ las palabras son $M_i$. La proyección de la base en $(z,y)$ cabe en $E(M_1)$. Cada corte de $M_i$ tiene uno en $M_{i+1}$ con aumento en $[0,a_i]$.
- Para $J$ las palabras son $N_j$. La proyección de la base en $(x,z)$ cabe en $E(N_1)$. Cada corte de $N_j$ tiene uno en $N_{j+1}$ con aumento en $[-b_j,0]$.

Se omiten las condiciones de una lista vacía. Cuando hay dos, se pide un mismo ideal de la base para ambas. Se incluyen los cortes extremos en las ventanas.

Insertamos en $x$ los centros de $I$. A $M_i$ se añade un único bloque final de masa $\sum_{h<i}a_h$, omitido si es cero. La ventana recibe a la escalera anterior por hipótesis en los cortes del núcleo y por el aumento total en el último extremo. La proyección de cada losa sobre $z$ tiene anchura a lo sumo $D$. El ideal de la base también tiene $z<D$, por su grado.

A continuación insertamos en $y$ los centros de $J$. A $N_j$ se antepone el bloque único de masa $a+\sum_{h<j}b_h$, si es positivo. El primer paso cubre todas las franjas de $I$ con el rectángulo de anchuras $(a,D)$, cuando $a>0$. La proyección de la base entra a partir de $x=a$. En pasos posteriores la ventana negativa se traduce en una positiva al aumentar el bloque inicial en $b_j$. Todas las losas tienen $z<D$. La serie y la pureza siguen de [la raíz, §6](../../RESULTADO.md).

**Lema.** La sección $z=D-1$ del resultado es exactamente la escalera en $(x,y)$ de la palabra
$$
 U=(a_r,\ldots,a_1,b_1,\ldots,b_s).
$$

**Prueba.** La base no aporta puntos a esa sección por el grado. En una losa de $I$ se alcanza $z=D-1$ solo con el corte de masa $D$ en la palabra local. Antes de insertar $J$ la altura disponible en $y$ es entonces $\sum_{h<i}a_h$, posiblemente cero. En una losa de $J$ se alcanza ese nivel solo por el corte al final de su bloque inicial, con anchura en $x$ igual a $a+\sum_{h<j}b_h$. En particular, para $x<a$ esas losas aportan toda la altura $b$. Así la sección es exactamente la unión de las franjas
$$
\begin{array}{ll}
 \sum_{h>i}a_h\le x<\sum_{h\ge i}a_h,&0\le y<b+\sum_{h<i}a_h,\\
 \sum_{h>j}b_h\le y<\sum_{h\ge j}b_h,&0\le x<a+\sum_{h<j}b_h .
\end{array}
$$
Aquí la primera línea incluye también el relleno debajo de las losas desplazadas de $I$. Son las franjas de $E(U)$, leídas por $x$ en la parte de $I$ y por $y$ en la de $J$. Si falta una lista se conserva solo la otra fórmula. $\square$

Tomamos ahora para la geometría original de $T$ un ideal puro de la serie correcta contenido por proyección en $E(U)$. Basta la condición para esa palabra concreta. Lo trasladamos en $D$ en la dirección $z$ y lo unimos al resultado anterior. El lema garantiza el cierre por divisores. Todas las esquinas maximales de ambas piezas tienen grado $D+A-3$. Los soportes que tocan $Q$ generan exactamente en los mismos casos antes y después de cambiar las rectas de $T$. En efecto, si hay dos centros ya se genera en ambos y si hay menos solo intervienen las rectas conservadas. El aporte nuevo es el de los soportes generadores contenidos en $T$, con desplazamiento $D$ por las copias omitidas. Esto da precisamente la serie agregada. La cuenta es la de [Extensión de centros, §2](EXTENSION_CENTROS.md).

## 3. Las aplicaciones

Para 1 y 2 tomamos exactamente las listas locales construidas en las pruebas citadas. Antes de añadirles letras de centros, tienen las proyecciones y signos de §2, con sus respectivos umbrales de peso. Al reunir los centros anteriores en una sola parte se mantiene la ventana.

Para 3 ponemos a todos los centros en $I$ ordenados por cantidad no creciente de sus ternas mixtas de tipo $aBC$. [Exteriores con pesos propios, §§3–5](EXTERIORES_PESOS.md) da las palabras y la base virtual con la primera proyección. Sus comparaciones son todas de signo positivo, incluido el caso de empate. El peso del último centro es libre. Si hay una excepción de cantidad máxima usamos en cambio solo $J$ en orden no decreciente, con las mismas listas leídas en $(x,z)$. La base virtual se orienta para la única proyección requerida y las comparaciones locales admiten todas el signo negativo. En ambos casos cada palabra local usa el número exacto de parejas de cada tipo en esa fila.

Finalmente, si un ideal de los centros de masa total $A$ tiene para todo maximal su tercera coordenada al menos $K-1$, con $K$ el mayor peso de $T$, entonces en la proyección $x+y\le A-K-2$. En cualquier orden de los pesos, el primer corte que supera $x$ mide a lo sumo $x+K$ y sirve. Basta para ello que en una construcción por losas se pueda dejar para el final un centro de peso máximo, con ese eje como espesor final. Todo maximal de su losa alcanza el final del espesor y la otra pieza se trasladó por $K$.

Para tres pesos y las rectas indicadas usamos [Tres pesos, §2](TRES_PESOS_TODAS_LAS_TERNAS.md), cuya inserción va por clases de menor a mayor. En la base monocroma sola se aplica la dilatación de [D′](../../continuacion-2026-11-27/informe.md), con todas las anchuras maximales al menos el peso común. Para hasta nueve centros de rango tres se aplica [Giro con rectas largas](GIRO_LARGAS.md) al máximo. Con solo cuatro centros de rango tres también se puede ver a mano. Si los otros tres son colineales no hay ideal previo que encajar. Si son independientes su ideal es la caja con esas tres anchuras, en cualquier orden. Los rayos del máximo tienen al menos dos bloques. Elegimos una letra en cada uno de dos bloques distintos y orientamos la caja para que esas dos anchuras queden en la proyección. Un corte que separa los dos bloques da el rectángulo que las contiene. Esto permite la última losa pedida. $\square$

[Revisión independiente](REVISION_CENTROS_SOBRE_DOS_EJES.md) y [control](rev_centros_sobre_dos_ejes.py) con su [registro](rev_centros_sobre_dos_ejes.log). Se precisó el alcance de los umbrales de peso de las aplicaciones.
