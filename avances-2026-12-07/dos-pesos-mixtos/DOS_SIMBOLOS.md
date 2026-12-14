# Dos símbolos de peso excepcional en cualquier cuadrado latino

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos los emparejamientos perfectos de [ROTACION_CUADRADOS](ROTACION_CUADRADOS.md), §4.1. Sean $P,X,Y$ clases disjuntas de un matroide simple de rango tres con rectas de hasta tres puntos. Suponemos $|X|=|Y|=t\ge2$. Cada terna tiene un punto de cada clase. Para cada $p\in P$ las ternas que lo contienen emparejan perfectamente $X$ con $Y$. Se admiten otros puntos sin ternas. Todos los pesos son enteros positivos.

**Teorema.** Supongamos que los símbolos de $Y$ pesan $w$ salvo dos símbolos distintos de pesos $w+u,w+v$. Se permite que alguna desviación sea nula. Si
$$
 a_p\ge |u|+|v|\qquad (p\in P),
$$
el vector $h$ del dual de la expansión es una O-sucesión pura. Los pesos de $X$ son arbitrarios. La prueba es a mano.

Esto incluye cualquier cuadrado latino, tomando las filas para $P$, las columnas para $X$ y los símbolos para $Y$. Las dos desviaciones pueden tener signos opuestos.

## 2. Ordenar las columnas y las filas

Basta $P$ no vacío, pues sin ternas sirve el orden fijo de las letras omitiendo las borradas. Llamemos $\alpha,\beta$ a las dos desviaciones en orden de valor absoluto decreciente. Podemos trabajar con el signo común que haga $\alpha\ge0$. Si cambiamos el signo de las dos, al final invertiremos el orden de las filas. En efecto, los cambios entre prefijos sucesivos quedan iguales bajo la inversión conjunta del signo y del orden de los pasos. El umbral pedido a todos los pivotes se conserva. Ponemos $C=\alpha+\beta\ge0$.

Para cada fila de $P$ dibujamos sobre $X$ una flecha desde la columna del símbolo de desviación $\alpha$ hasta la del símbolo de desviación $\beta$. Mantenemos fijas las identidades de los dos símbolos aun si hay empates. Cada columna tiene grado de salida e ingreso a lo sumo uno. Si dos filas pusieran el mismo símbolo en la misma columna se repetiría un par de puntos. No hay lazos.

Ordenamos las componentes de este grafo una después de otra. En cada camino dirigido ordenamos las columnas por el recorrido. En cada ciclo dirigido elegimos una columna inicial y recorremos el ciclo desde ella. Se incluyen los ciclos de dos columnas y los aislados.

Cada flecha va ahora de una columna $j$ a la siguiente $j+1$, salvo la de cierre de cada ciclo, que va de su última columna a la primera. Usamos este orden de filas.

1. Primero van las de cierre, de derecha a izquierda según sus componentes.
2. Después van las demás, de izquierda a derecha según la columna de origen.

Las parejas de cada fila se ordenan por la lista común de $X$. Añadimos detrás los puntos sin ternas ajenos a las tres clases, en orden constante.

## 3. Cambios de prefijos

Al comparar los primeros $k$ términos de dos filas se cancelan los pesos de las columnas y el término común $kw$, para $0\le k\le t$. Solo quedan las sumas de desviaciones. Para una flecha ordinaria $j\to j+1$ las sumas son cero antes de $j$, $\alpha$ en $j$ y $C$ después de $j$. Para una de cierre son cero antes de su componente, $\beta$ desde la primera columna de ella hasta la penúltima y $C$ después.

Comprobamos que en cada paso las diferencias, nueva menos anterior, son no positivas hasta algún lugar y no negativas desde allí. En las listas siguientes se pueden suprimir tramos vacíos y repetir entradas.

- **De ordinaria a ordinaria.** Para orígenes $i<j$ las diferencias siguen la lista
$$
 0,\ -\alpha,\ -C,\ -\beta,\ 0.
$$
- **De cierre a cierre.** La componente nueva precede a la anterior. Las diferencias siguen la lista
$$
 0,\ \beta,\ C,\ \alpha,\ 0.
$$
- **Del último cierre a la primera ordinaria.** El ciclo del último cierre contiene al menos una flecha ordinaria. Por tanto la primera ordinaria está en ese ciclo o en una componente anterior. Si está antes del ciclo las diferencias siguen la lista
$$
 0,\ \alpha,\ C,\ \alpha,\ 0 .
$$
Si está en el propio ciclo siguen la lista
$$
 0,\ -\beta,\ \alpha-\beta,\ \alpha,\ 0.
$$

Todas las listas tienen el signo requerido porque $\alpha\ge|\beta|$ y $C\ge0$. Todas las entradas tienen valor absoluto a lo sumo $|\alpha|+|\beta|$. Al invertir el signo y el orden, si correspondía, estas mismas diferencias verifican las cotas para los pesos reales. Se aplica el lema de ROTACION_CUADRADOS, §2, insertando cada pivote futuro en el espacio del cambio de signo de su paso. Esto prueba el teorema. $\square$

## 4. Dos pesos con cualquier multiplicidad en el cuadrado cíclico

En el cuadrado cíclico de ROTACION_CUADRADOS, §1, basta que los pesos $v_j$ de los símbolos tomen dos valores $L\le H$, sin condición sobre el orden, y que $a_{p_{i+1}}\ge H-L$ para $1\le i<t$.

En efecto el cambio del prefijo $j$ en ese paso es $v_{i+j}-v_i$. Si $v_i=H$ todos los cambios son no positivos y el último es cero. Se inserta el pivote tras la última pareja. Si $v_i=L$ todos son no negativos y se inserta antes de la primera. Cada cambio tiene módulo a lo sumo $H-L$. El mismo lema prueba la conclusión.

## 5. Límite del argumento por flechas

Con tres símbolos excepcionales las posiciones de esos símbolos ya no se representan por una flecha entre dos columnas. Dibujar dos flechas desde la primera columna hacia las otras puede dar dos salidas desde una misma columna en una sola fila. Se pierde la descomposición en caminos y ciclos usada en §2. La prueba no decide ese caso.

[Revisión independiente](REVISION_DOS_SIMBOLOS.md).
