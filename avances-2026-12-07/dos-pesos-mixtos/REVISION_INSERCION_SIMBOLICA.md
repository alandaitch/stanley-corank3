# Revisión de Inserción simbólica y cambio de pesos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura a mano

Revisé [Inserción simbólica](INSERCION_SIMBOLICA.md), §§1–7, en dos vueltas.
No encontré objeciones pendientes.

En el §2 comprobé el uso de [Árbol de solapes](ARBOL_DE_SOLAPES.md), incluido el límite de un sitio por arista positiva en su §8.
El mínimo de un subárbol conexo se calcula coordenada por coordenada. Al elegir una raíz que minimice esa coordenada, cada hijo tiene valor al menos el del padre. Por tanto el máximo de las dos etiquetas en una arista es el valor del hijo. La resta de las sumas de vértices y de aristas da la etiqueta mínima, incluso si las tres raíces fueron distintas.
Esta identidad vectorial da (3) y (4). Las masas de solape se cancelan por ocurrencia, sin exigir que sus valores sean distintos.
En un contacto de borde de masa cero, cada parte tiene mínimo no nulo por crecimiento estricto al añadir vértices y ambas tienen soportes disjuntos. Cada soporte tiene por ello tamaño uno. Son exactamente las cantidades de (3) las que dan las dos coordenadas positivas.
La correspondencia con los orígenes usa la extensión canónica y la recuperación inequívoca de la pareja a partir del sitio para peso mayor que $n$.

El peso único $f=n$ sirve en el §3 por [Cilindros de inserción](CILINDROS_DE_INSERCION.md). En (6) el coeficiente de grado $2n$ de la derecha es $-h-(s-1)$. La lista del §4 con esa cardinalidad y valores no negativos no puede satisfacer (6) con repeticiones ni cajas vacías. La homotecia es biyectiva incluso para el descenso de cada solución, porque el §2 obliga a la divisibilidad de todos los orígenes. No exige que el futuro peso sea múltiplo del factor.

El listado del §4 tiene $L^{O(L)}$ posibilidades. La agrupación de términos del §5 basta porque toda igualdad lineal en la envolvente de las elegidas sigue siendo válida en el cono, y las coincidencias adicionales solo juntan grupos de suma cero. Recíprocamente, al elegir una base de todas las igualdades puntuales, se recuperan exactamente esos grupos. La versión final precisa los dominios iniciales en las cadenas. La conclusión se circunscribe a las fórmulas iniciales y los pasos permitidos.

## 2. Comprobación independiente

Escribí [control.py](revision_insercion_simbolica/control.py) antes de consultar el programa del autor. El [registro](revision_insercion_simbolica/control.log) se obtiene con Python 3.10 o posterior, ejecutando `python3 -B control.py` en esa carpeta.

Consideré cada subconjunto no vacío de sitios interiores de masa tres y cuatro, y cada partición de esa masa en al menos dos rayos. Para cada factor uno, dos y tres recorrí todos los orígenes de borde enteros posibles después de multiplicar los datos. No exigí divisibilidad durante la búsqueda. Probé todos los subconjuntos no vacíos de ejes de cada sitio y todas las elecciones de borde que dan la cardinalidad necesaria.
Usé el criterio de cilindros por cobertura, cruces y perfil en vez del numerador del §3. Basta inspeccionar hasta el grado $n-1$. Cualquier cruce de grado al menos $n-2$ tiene un divisor de grado $n-2$ también en el cruce, necesariamente fuera de todas las cajas antiguas. Una vez verificados los cruces en el tramo inspeccionado, todos tienen grado a lo sumo $n-3$. Como las transversales tienen grado a lo sumo $n-2$, el perfil acumulado de la unión permanece constante desde $n-2$.

En cada éxito reconstruí los mínimos ausentes y un árbol por el algoritmo de Prim de peso máximo. Comprobé las masas positivas como diferencias y sus multiplicidades, la cota $h$, y las dos partes de cada corte de borde, incluida la igualdad con la lista de orígenes.
Exigí entonces divisibilidad y comparé conjuntos completos de soluciones al volver a la escala inicial.

| Masa inicial | Factor | Candidatas | Soluciones |
|---:|---:|---:|---:|
|3|1|85|19|
|3|2|409|19|
|3|3|976|19|
|4|1|17121|431|
|4|2|136749|431|
|4|3|467625|431|

El ejemplo de rayos $4,4$ con origen $(0,7,1)$ se verificó además con factores uno a cuatro. En los cuatro casos se alcanzan tres aristas positivas.

## 3. Cotas del §7

Las dos cotas se deducen conservando signos de todas las ramas. En particular las elecciones tentativas que fallan en los primeros tests tampoco pueden volverse válidas. Para (7) la norma de una coordenada de borde está acotada por $1+s+2h$ usando (3) directamente. En la expresión complementaria $n$ menos (3) se cancela el propio $n$. Una suma de hasta tres coordenadas da norma a lo sumo $3B$, así que cada diferencia requerida admite $6B$. Para (8) la norma de la composición de una forma de norma $B$ con entradas de norma a lo sumo $A$ no supera $BA$. El peso añadido suma a lo sumo una unidad a esa norma. Sirve por tanto el factor $m^2+2$ en cada paso. Esto vale para las pruebas de todas las ramas de todos los órdenes.

Las desigualdades homogéneas estrictas pasan a cotas inferiores uno porque se parte de pesos enteros. La positividad y las sumas hacen acotados los subniveles de la masa. El argumento del vértice usa una base de las restricciones activas, con términos independientes cero o uno. El escalado por el valor absoluto del determinante mantiene las igualdades y todas las desigualdades. Las estimaciones de Hadamard en (7) y (8) incluyen correctamente la columna sustituida.

Como control ilustrativo independiente de esas cotas, [cotas.py](revision_insercion_simbolica/cotas.py) usa SymPy 1.14.0 y el programa anterior. El [registro](revision_insercion_simbolica/cotas.log) se reproduce con `python3 -B cotas.py`.
Para $h=1,s=2$ amplié el listado a cualquier sublista y cualquier corrección de signo arbitrario por una coordenada. Incluí todas las formas de exponentes aun si una coordenada elegida para un mínimo no resulta ser la menor.
Como alternativa a la minimización directa, avancé en direcciones de masa no creciente que conservan las restricciones activas, hasta llegar a un vértice. En cada paso el rango aumenta y el subnivel acotado garantiza que se alcance una cara nueva.
Comprobé la cota de norma, la reducción exacta por Cramer, la conservación de todos los signos y el número de fórmulas válidas.

Se usaron cinco ejemplos de un paso, cuatro sin solución, multiplicados por $1000003$. Las cuatro muestras de masa inicial a lo sumo catorce se contrastaron además con los cilindros. Una muestra de masa inicial $517$ exigió cuatro desplazamientos hasta el vértice. Para cuatro puntos con el último sobre la recta de los dos primeros, ensayé dos muestras de pesos con las seis permutaciones de la terna inicial. Esta comprobación de (8) incluye sustitución de formas en los pesos y conservación de éxitos, sin exhibir una cadena imposible.

En la segunda vuelta reproduje también el registro del autor y los dos independientes. Las pruebas de la nota son a mano y los controles no enumeran todos los conos.
