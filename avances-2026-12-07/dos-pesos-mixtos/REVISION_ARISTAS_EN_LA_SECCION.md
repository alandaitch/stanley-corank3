# Revisión de Ternas de dos centros en la sección de pegado

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable sobre [Aristas en la sección](ARISTAS_EN_LA_SECCION.md). Revisión en papel, sin consulta de código ni registros de autor. Tomé como resultados previos las afirmaciones matemáticas citadas de [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), [Giro con rectas largas](GIRO_LARGAS.md), [Reducción de pesos](REDUCCION_PESOS.md) y [Cara completa](CARA_COMPLETA.md), incluidas las demostraciones asistidas por cómputo de Giro con rectas largas y Cara completa. No reproduje dichos cómputos.

### Índices, grupos y casos extremos

El orden de $T$ sirve tanto para indexar las listas como para leer la sección en sentido inverso sobre el eje $x$. Una terna mixta de dos centros da un único índice $i\in\{2,\ldots,n\}$. Su letra de $Q$ queda suelta en las dos listas locales por unicidad de la recta de un par. Las marcas pueden repetirse en aristas disjuntas. En aristas incidentes no pueden hacerlo. Las rectas de un centro se leen como bloques de la lista correspondiente y no interfieren con esa observación.

Si $|Q|=1$, cada $M_i$ tiene una sola parte de masa $D$, la proyección de la base es vacía y las alturas sin rebaja son $P_i$. La cuenta por soportes de abajo sigue siendo válida. Si $T$ tiene rango menor que tres se usa el vacío. No puede ocurrir allí una condición (2) efectiva porque dos aristas consecutivas involucrarían tres centros colineales y la primera pareja pertenecería también a una terna mixta, contrario a las hipótesis. Para $n=1$ se tiene $I$ vacío, la franja única es la escalera de la primera lista y no hay condición de paso entre listas.

### Fórmula (3) y cierre

En $[S_{i+1},S_i)$ se lee el espesor $a_i$ y la abscisa crece hacia índices menores. Si $z$ está bajo una frontera de la lista, la altura sin rebaja es $P_i+D-e_i(z)$, incluido el caso de altura cero. Los cortes extremos se admiten en las comparaciones. Para $i\ge2$ el primer corte viejo estrictamente mayor que $z$ tiene en la lista nueva un testigo no menor y a distancia a lo sumo $a_{i-1}$. Esto basta para $e_i(z)\le e_{i-1}(z)+a_{i-1}$. Fuera de la rebaja nueva, una antigua rebaja solo facilita la desigualdad de alturas.

En $i\in I$, el umbral $D-u_i$ es el comienzo de la última parte de $M_i$. Esa última parte tiene exactamente el tamaño de la marca. La última parte de $M_{i-1}$ tiene tamaño al menos $u_i$, así que a partir del umbral ambos extremos sucesores son $D$, también en la igualdad. La altura nueva rebajada es $P_i-a_{i-1}=P_{i-1}\ge0$. La antigua no supera $P_{i-1}$. La altura no crece al aumentar $z$ y la rebaja ocupa toda una parte, sin partirla. En $i=2$ la rebaja puede vaciar esa parte y no causa altura negativa.

Para cruzar desde $x\ge A$ la pared de la pieza trasladada de $Q$ se proyecta en $(z,y)$ en $E(M_1)$. Es exactamente la sección de $x=A-1$, sin rebaja. Para cruzar desde $z\ge D$ basta la proyección de $T$ en $(x,y)$ de (1), pues $z=D-1$ da precisamente esa altura en cada franja. Por el grado de $Q$ antes de trasladar y la cota $x<A$ en $T$, las tres piezas son disjuntas. No aparece una esquina adicional que exija proyección en ambas paredes a la vez.

### Pureza y serie

En una parte sin rebaja, prolongar $z$ hasta $e_i(z)-1$ no atraviesa la rebaja, ya que esta coincide con la última parte completa. Completando las tres anchuras se llega al grado $A+D-3$. En una parte rebajada no vacía, $P_{i-1}>0$ implica $i\ge3$. Su esquina tiene anchuras $(S_i,P_{i-1},D)$. Si $i-1\notin I$, la prolongación a $(S_{i-1},P_{i-1},D)$ añade exactamente $a_{i-1}$ en $x$. En el caso contrario el punto de (2) trasladado añade exactamente $a_{i-1}$ en $z$. En ambos casos se alcanza el mismo grado. Las piezas trasladadas conservan su grado de pureza después de sumar el correspondiente desplazamiento.

La serie sin rebajas se puede verificar con tres grupos de soportes. Los que evitan $Q$ o evitan $T$ producen las series trasladadas. Los que tocan ambos y tienen al menos dos centros generan siempre al suprimir las ternas mixtas de dos centros. Su contribución corresponde a la altura $P_i$ en cada franja, o sea la escalera de pesos individuales de $T$ multiplicada por $[D]$. Los que tienen un solo centro $t_i$ requieren dos grupos distintos de $M_i$. Su contribución es la de la escalera local multiplicada por $[a_i]$ y trasladada en grado $S_{i+1}+P_i=A-a_i$. Esto justifica la fórmula incluso con un solo punto en $Q$.

Restaurar las ternas mixtas de dos centros resta precisamente los soportes que tocan los tres puntos de una terna y ningún otro. Quitar una terna de tamaño tres en una geometría simple deja sus tres pares ordinarios y conserva el rango tres. El desplazamiento inicial de cada caja perdida es $S_{i+1}+P_{i-1}+D-u_i=A+D-a_i-a_{i-1}-u_i$. Los lados son $a_i,a_{i-1},u_i$. Aunque dos ternas compartan un punto, sus soportes perdidos son distintos y las cajas están separadas en $x$.

### Aplicaciones

Para índices no consecutivos la fusión de dos pesos vecinos en el orden inverso iguala sus dos alturas a la del final del segundo bloque. Esto coincide con (1). El punto auxiliar de la primera aplicación se puede añadir porque los pares son disjuntos y no están en rectas internas no ordinarias. Con ocho centros se usan a lo sumo nueve puntos en el resultado de giro. La inversión al abrir los rayos da parejas consecutivas, con libertad para invertir cada pareja.

La cota de anchura $K$ en el eje omitido implica $x+y\le A-K-2$ en todo el ideal. Los bloques fusionados, como los individuales, tienen masa a lo sumo $K$ bajo la cota de sumas. El primer corte mayor que $x$ es a lo sumo $x+K\le A-2-y$, por lo que es propio y suficiente. La referencia para hasta tres pesos da la anchura requerida bajo la condición indicada sobre las rectas largas.

En el uniforme, una caja $(S_i,P_j,\sum_{r=j}^{i-1}a_r)$ tiene su franja de máxima abscisa en $i$ y $j\le i-1$. Las demás franjas que toca tienen índices mayores y cota al menos $P_{i-1}$. Escoger $j=i-1$ da la esquina de (2), pues allí $i\ge3$. Para un camino, el orden de marcas no creciente garantiza el tamaño de la última parte anterior cuando se encadenan dos rebajas. Al iniciar otro camino se puede preparar la marca en la fila precedente. El tramo fijo de letras no usadas en las aristas admite el testigo del mismo corte y los saltos del resto no exceden la ventana. Con rectas de un centro, la condición de masa de los bloques de llegada da la ventana aun cuando el tramo fijo desaparece. La proyección para $Q$ uniforme se obtiene abriendo bloques de dos letras en la lista elegida, conforme a Reducción de pesos, §5.

Para centros de peso común $a$, una abscisa en la franja $i$ proviene de la abscisa entera $n-i$ antes de dilatar. Para $i<3$ no hay puntos allí. En las demás franjas la altura después de dilatar es a lo sumo $(i-2)a$. El punto unitario $(n-i,i-3,0)$ pertenece a la cara completa y su caja dilatada alcanza exactamente la esquina de (2). No hallé restricciones adicionales.
