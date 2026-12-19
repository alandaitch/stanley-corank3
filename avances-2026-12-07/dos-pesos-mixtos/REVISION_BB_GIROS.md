# Revisión independiente de Giros para el enlace BB

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Caras, ejes y proyecciones

Leí la prueba y las referencias sin consultar el código de su autor. En los dos primeros giros revisé las caras antes de la tercera inserción contra la condición (2) de Árboles sin privado. La cota de $z$ procede del bloque de $R_1$ que contiene la letra $B$. Esa cota y el hecho de que toda dimensión positiva de cada caja es al menos $\gamma$ permiten usar el siguiente múltiplo de $\gamma$ en la palabra de la cara. Las traslaciones siguientes anteponen exactamente los pesos indicados.

Para el giro $x,x,z$ el desplazamiento de la base en la proyección es $2\beta$ en $x$. Para el giro $x,y,z$ es $\beta$ en cada coordenada. Al sustituir las anchuras de una caja de la base de índices $i,j$ con $i+j\le c-3$ se recuperan los intervalos de (1) y (2). En el primer giro, si $R_1$ termina con $S$, se permite $C^c L$ porque $\beta\le2\gamma$. Si el cierre final está en $R_0$, el corte tras $C^{c-2}L$ supera el extremo inferior del intervalo de $R_1$ en $\beta-\gamma$ y queda por debajo del superior en $2\gamma-\beta$. La ausencia de $R_0$ cuando $c=1$ no añade exigencias.

En el giro $z,y,x,z$ de §6, antes de $P$ el tramo de $R_1$ exige anchuras $\beta,c\gamma+2\beta-\gamma$ en $y,x$ tras el traslado. El primer bloque de $P$ de masa $\beta$ o $\beta+\gamma$ alcanza para ambas. Para $R_2$ se intercambian los papeles en el extremo derecho de la lista. Las cajas de $R_0$ piden cortes entre $\beta+j\gamma$ y $2\beta+j\gamma$. El final de la segunda $X$ para $s=3$ da exactamente el extremo superior del último intervalo. La cara previa por $z$ usa solo cortes propios de $C^c L$, disponibles en $C^c B$.

## Ronda 2. Empalmes y cantidades

En §3 la igualdad $J=2b-3$ da $k=2$ y $h_2=2$. Por encima se mantienen al menos dos mixtas en todas las filas desde $R_2$. Contrasté con Revisión de Dos primeras, §§4–5, que en $k>s\ge2$ se puede conservar el prefijo común al deshacer la última $X$. En $s=1$ se conserva la común y queda una mixta extrema al alcanzar $R_2$ en la parte reducida.

En $s=0$ comprobé las palabras de $k\ge3$ separando la posible $X$ inicial sin pareja, que llega a $L$ con aumento $\beta-\gamma$. Tras las potencias centrales la ventaja es $\beta$, lo que permite $XX$ a $SL$. Con $k=3$ se puede separar una letra $C$ al deshacer una de las dos mixtas finales. La pérdida en caso de paridad desfavorable es a lo sumo una pareja en cada una de las $b-2$ filas desde $R_2$. El margen vale precisamente $b-2$ por $h_j\in\{2,3\}$ allí. La misma cuenta cubre la separación de $C$ en $k=2$ cuando $q$ es par. Con $p>0$ y $q=0$ la demanda $2b-3$ excedería $2\lfloor b/2\rfloor$.

En §4, tras quitar una mixta común a partir de $R_2$, el caso $J=b-2$ deja cero mixtas en todas esas partes reducidas. Cuando $J\ge b-1$ el índice residual es $J-b+1$ y el número de filas de dos mixtas es ese mismo valor. En la rama de BC completo, para $c$ par la diferencia de la oferta conservadora con la cota por pares es $J-n_2-b/2$, no negativa para $J\ge b$. En los otros dos casos $n_2=0$ y basta la cota por emparejamientos. Para $c$ impar la pérdida está acotada por $n_1+n_2\le J$. No hay pérdida de $BB$ por la reducción.

En §5 comprobé el transporte de Máximos libres y las dos últimas letras intermedias antes de la $C$ final en BC completo al quedar $p\ge3$. Al excluir $R_2$ se obtiene la oferta de $BB$ de la nota. Para $b=4,5$ los límites de una y dos ternas se alcanzan con esa oferta. Para $b\ge6$ incluso la diferencia mínima $-1$ tras triplicar es suficiente por integralidad. Con $b=3,F=1$ el cierre se impone en $R_2$. Si $Y>0$ puede asignarse una pareja al extremo de $R_0$ o $R_1$ pedido en §6 sin afectar los demás pagos. La excepción de §7 con $b=2$ permanece fuera del enunciado. El ejemplo de la caja exige dos anchuras $\beta$ en la proyección y no cabe cuando uno de los dos rayos mide $\gamma$.

## Ronda 3. Control independiente

El [control de cajas](rev_bb_giros.py) trabaja con anchuras y obtiene las proyecciones directamente sin usar como criterio los intervalos propuestos. Sobrestima la base dilatada por todas las cajas de la cota por grado. Recorre las agrupaciones de las letras consecutivas de $C$ en los dos giros, con la restricción del último cierre cuando corresponde. Revisa también el giro de cuatro losas y compara de forma directa las palabras de §3 con $s=0$ y la de §6 con $s=3$.

Con $(\beta,\gamma)=(3,2),(4,3),(5,4),(6,4)$ se comprobaron 2636 destinos de proyección y 920 ventanas. La cuenta de oferta de §5 se repitió en los tamaños pequeños. Estas comprobaciones locales complementan la revisión a mano. Dictamen favorable dentro del alcance declarado.
