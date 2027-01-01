# Revisión de Puntos omitidos por un eje y caminos de los rayos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](PUNTOS_OMITIDOS_POR_UN_EJE.md), con el
§5 y el programa de control en la segunda. No encontré brechas.
El punto 3 se refiere al reparto obtenido mediante los caminos.
La limitación del §4 sí se aplica a todos los repartos que
satisfagan la igualdad de vectores cuando $F=L$ y $d=r+1$.

## Etiquetas de las capas

Por el árbol de Orígenes y subconjuntos las etiquetas de los
extremos inferiores en cada eje se obtienen sumando partes
excluidas a lo largo de un camino. En particular son disjuntas
de las de los otros dos ejes, aun cuando en estos se utilicen
los extremos superiores. Los monomios que sobreviven en $K$
proceden de por lo menos una caja, de modo que al sustituir se
obtiene un polinomio multiafín. La hipótesis sobre la suma de
los pesos evita colisiones entre sus monomios de subconjuntos.
La igualdad bajo la especialización a una variable da (2).

La diferencia $K_{i+1}-K_i$ es el coeficiente de $X^{H_i}$.
Las disjunciones con $S_i$ valen para sus términos. Sumar hasta
un índice dado permite recuperar la disjunción entre las dos
coordenadas de cada término de $K_i$. Esta última aplica a todos
los vértices cóncavos de la escalera porque antes de cambiar las
variables en (3) sus monomios son distintos de los demás. Así,
si un omitido pertenece a $B_{j-1}$ no puede volver a $C_j$ y
queda un solo salto, incluso para un salto en un extremo.

## Caminos y una altura adicional

En el paso a $z_p=0$ se conserva solo la parte de los generadores
que contienen $p$. Los generadores restantes en la contracción
son los conjuntos que tocan dos rayos o más. En la expansión por
capas se pueden cancelar primero las contribuciones interiores de
los tramos con $A_i$ constante. Esto evita tener que suponer que
$A_i$ es disjunto de las dos alturas de toda capa interior. Los
extremos del tramo sí son disjuntos de su etiqueta. La flecha
auxiliar agrega $z^{S_d}-z^U$ y da exactamente el balance de
fuentes y sumidero. La masa crece en todas las flechas, de modo
que cada una pertenece a uno de los caminos.

Si $|F|\ge2$, una base en $F$ contradiría el reparto de los
generadores. El camino correspondiente a $L$ es el único que
comienza fuera de $F$ y debe usar la flecha auxiliar. Las demás
flechas conservan la intersección con $F$. En consecuencia, el
grupo de puntos omitidos que salta simultáneamente con $p$ es
todo $F$ o solo $\{p\}$. Cuando $F=L$, la suma de los espesores
reales en ese camino no puede ser positiva, y la positividad
individual fuerza que todos ellos queden en los demás caminos.

En el §4 las etiquetas de alturas generan el mismo retículo
que los lados por el árbol. Tomar diferencias sucesivas también
lo conserva. Elección de un lado da rango pleno en el exterior.
Con una altura adicional cualquier diferencia no nula de dos
columnas de reparto es primitiva. Al estar en un núcleo de rango
uno, tiene un soporte fijo y solo puede cambiar de signo. En
cualquier posición de ese soporte hay un único rayo que pierde
la capa y otro que la gana, de modo que solo cambian dos rayos.
Los pesos positivos impiden que el generador primitivo sea de
un único signo. Los dos signos juntos identifican el intercambio
desde el primer reparto, probando la cota de dos.

## Controles

Preparé un [programa independiente](revision_puntos_omitidos_por_un_eje/prueba.py)
antes de leer el del autor. Para $m=4$ usé los pesos $5^4+5^i$
para $0\le i\le3$. Generé los sitios por particiones ordenadas,
comparé los numeradores por inclusión y exclusión, y busqué
M-particiones mediante disjunción y volumen de cajas. En las cinco
geometrías obtuve 672 familias, 658 con omitidos en el primer eje.
De estas, 370 presentan alturas sin cadena de inclusión. El
[registro](revision_puntos_omitidos_por_un_eje/prueba.log) incluye
3 000 caminos. En un ensayo separado recorrí las particiones de
capas para listas de $r+1$ alturas en $r=2,3,4$ puntos con un
orden binario fijo de las sumas. Hubo 1, 20 y 908 listas de rango
pleno. Ninguna admitió más de dos repartos para una partición
dada del exterior. Cuando hubo dos comprobé la unicidad de los
dos subconjuntos intercambiables para la lista entera.

Reproduje después ambos registros. Para el del autor usé la
carpeta de los controles de Orígenes y subconjuntos en la ruta
de importación. Obtuve los 65 136 caminos y 4 184 ensayos con
dos posibilidades del §5. Ninguna de las dos verificaciones
interviene en la prueba general.
