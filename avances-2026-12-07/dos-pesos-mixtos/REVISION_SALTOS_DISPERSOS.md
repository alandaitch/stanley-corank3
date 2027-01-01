# Revisión independiente de las columnas con saltos dispersos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [SALTOS_DISPERSOS](SALTOS_DISPERSOS.md) como extensión de [PICOS_Y_PARES](PICOS_Y_PARES.md), abreviado PP. Usé la construcción de PP para la segunda familia restante, las paredes y los bloques grandes.

## 1. Separar las columnas

Con $D_2=o(n^2)$ se tiene $\delta_n=o(1)$ y se retiran de la segunda familia a lo sumo $\sqrt{D_2}=o(n)$ columnas. Si $D_2=0$ no se hace traslado. Las restantes cumplen las dos condiciones de tamaño de PP, incluida la cota sobre el máximo. En las trasladadas se cumple $s_{h-1}\ge2$. Una cantidad adicional $o(n)$ de columnas de altura acotada cuesta en total $o(n^2)$ y no disminuye el fondo libre o excepcional exigido por el teorema.

## 2. Inicio y final de los saltos

El nivel $j<h$ aparece una vez en la subida y $s_j-1$ en la bajada. La hipótesis garantiza que la segunda cantidad sea positiva. La meseta máxima tiene $s_h\ge1$ filas. Así cada uno de los $2h$ cambios ocurre en un instante distinto y tiene magnitud uno. Las filas de valor positivo son las $\sum s_j$ que requiere la bolsa. El número de ceros es el número de grupos, al menos $n/(H+1)$.

El último descenso hasta cero está a distancia $\sum s_j$ del primer ascenso. Si el ascenso comienza a más tardar en $4\sigma n$, termina a más tardar en $(1-6\sigma)n$. Ninguno de esos instantes cae en el intervalo inicial $I$ de largo $o(n)$. Una posición prohibida descarta a lo sumo $2H$ comienzos. Después de cualquier subconjunto de las columnas adicionales todavía se excluyen solo $o(n)$ valores. Hay un intervalo de elecciones de longitud proporcional a $n$.

La diferencia de conteos acumulados de subidas y bajadas es la entrada buscada en cada fila. Los conjuntos de instantes elegidos son disjuntos. Cambiar bajadas por subidas en cada columna da estados válidos en todos los prefijos, aunque coincidan las filas de valor positivo. La suma de las diferencias es $c(V)-c(U)=E_*$.

## 3. Ajuste y unión

Los instantes de $U,V$ son $o(n)$ y están fuera de los intervalos reservados de los bordes. En PP, §4.2, los desplazamientos son de largo a lo sumo $\lfloor n/2\rfloor$ y el instante mayor de cada pareja es al menos $3n/4$. Sus extremos están por tanto fuera de $[\sigma n/2,\sigma n]$. Siguen cabiendo las elecciones de parejas al excluir además $U,V$. Dentro de ese intervalo quedan dos tramos disponibles de longitud proporcional a $n$ después de excluir las posiciones de $P,Q$, de cardinal acotado.

El ajuste por $c(U)$ es a lo sumo $n|U|$. Se absorbe con el nuevo número de posiciones reservadas en PP, §2.2, tanto en la versión de un color como en la de dos colores con cardinal prescrito. $X'$ e $Y$ usan ambos $V$ y evitan $U$. Por ello esas posiciones no cambian la diferencia de estados para el flujo binario. Los prefijos internos solo deben conservar los instantes de $I$ de la tabla de transporte.

La identidad de costes nueva da al primer bloque grande coste $E_1$ y al segundo $E_2$. Las perturbaciones de las sumas de fila son uniformemente $o(n)$ por el número de instantes adicionales y por $E_*/n=o(n)$. Las prescripciones en los bordes se mantienen. Las paredes de reinserción quedan intactas.

Para $H=3$ todo centro no excepcional cumple la cota individual necesaria de PP. El corolario usa esa observación y la nueva eliminación de la cota del máximo. Siguen vigentes las condiciones sobre el coste libre o excepcional y la suma de $s_2$ de la segunda familia. No usé enumeración.
