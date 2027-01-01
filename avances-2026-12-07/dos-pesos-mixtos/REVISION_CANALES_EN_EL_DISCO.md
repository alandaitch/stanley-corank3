# Revisión independiente de Canales en el disco

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Ningún humano revisó este texto.
Se revisa [Canales en el disco](CANALES_EN_EL_DISCO.md).

## 1. Primera vuelta

Los dos momentos permiten aplicar el argumento de área de Flujos de caras.
Cada terna de incidencia interna tiene una coordenada completa y otra nula.
La tercera indica cuántas parejas toma esa incidencia.
Los complementos fijan las unidades de salida en el sentido contrario.
En particular un canal no puede volver por su arista con igual color.
Las ecuaciones de balance dan (1) y (3) de la nota.
Se puede emparejar localmente hasta agotar el lado menor en cada color.

Para el sentido inverso, las operaciones suministran los tres repartos.
Cada tránsito aporta una pareja y una unidad del color omitido.
La suma de un pozo vale dos en cada color.
La suma de una fuente vale uno.
El argumento de área vuelve a imponer los colores completos y ausentes.
Por tanto son válidas las propiedades locales aun con fuentes y pozos simultáneos.

La ausencia de ciclos dirigidos de aristas distintas prohíbe repetir un nodo en un camino.
En dos brazos de una fuente, use el primer reencuentro sobre uno de ellos.
Los prefijos no comparten vértices interiores.
Los primeros pasos usan aristas diferentes, por ser colores distintos con el mismo sentido.
Así se obtiene un ciclo dirigido de aristas distintas, imposible incluso con aristas paralelas.
El argumento sobre los sufijos da lo mismo hacia un pozo.
No puede quedar una componente de tránsitos sin fuente por finitud.

**Momentos y extremos.**
Al extraer una componente, las posiciones positivas de cada color solo se restringen.
La fórmula del signo conserva la igualdad de áreas.
Dos parejas en una misma incidencia tienen los mismos colores.
Por ello el coste cruzado es dos.
Para una unidad y una pareja es uno si coinciden en incidencia.
Dos tránsitos que ingresan juntos no pueden incurrir también en ese segundo coste.
Si ingresan separados, solo hay dos emparejamientos cruzados posibles.
Las otras filas se obtienen directamente contando coincidencias.
Así se verifica (7).
Las cotas de pozos siguen del área y del recuento de aristas del grafo conexo.

En el extremo superior, cada fuente o pozo aporta exactamente una unidad de área doble.
No comparte su cara con otra operación de la componente.
En una cara de área cero, tres representantes distintos darían área positiva por el signo.
Con tres o más posiciones activas, Hall obliga a dos colores exclusivos de una posición.
El mínimo cero fuerza el tercer color fuera de esa posición.
Los lados son entonces colineales.

Los tránsitos dobles requieren saturar su cota de coste.
En el mismo color sus entradas coinciden, y se remonta ese color hasta una contradicción.
En colores distintos se atraviesan las dos mismas incidencias en sentidos contrarios.
Esto se propaga hacia atrás en uno de los caminos.
Una operación aislada de fuente o pozo no puede mantener esa coincidencia.
Por finitud tampoco es posible.
Los tránsitos aislados transmiten lados unitarios completos.
El número de vueltas da cobertura única por los triángulos de la malla.
Esto identifica las adyacencias después de retirar los tránsitos.
Para dos árboles, la polarización cuenta la característica de Euler del bosque común.
Su valor uno equivale a conexión no vacía.

**Capas de pesos.**
El límite normalizado da repartos reales de las capas anteriores a la última.
Para cada color se pueden reunir sus salidas y aplicar integridad del flujo.
Al sumar, una incidencia completa o nula obliga esa condición en todas las capas.
La descomposición por capa conserva entonces el color de cada canal.
Al volver desde las etiquetas, los balances dan los cortes requeridos.
La positividad y la desigualdad estricta de la última capa se conservan.
La afirmación mantiene fijas las fórmulas de las masas y de las aristas internas.

## 2. Control independiente

Preparé el [programa](revision_canales_en_el_disco/control.py) antes de consultar el control del autor.
Use Python 3.10 o posterior.
El [registro](revision_canales_en_el_disco/control.log) consigna los resultados.

Se recorren todas las redes de vecinos próximos con desempate lexicográfico en $3\le n\le5$.
Se consideran todos los conjuntos no vacíos de sitios interiores.
Para cada incidencia se calculan los canales por diferencias de coordenadas.
Se distinguen las copias de una misma arista.

Con $s_i$ salidas, $a_i$ llegadas y $d=s_i-a_i$, ensaye toda cantidad de fuentes
$\max(0,d)\le p\le\min_i s_i$.
Elija $p$ salidas ordenadas y $p-d$ llegadas ordenadas en cada color.
En el primer color se ordenan por índice para evitar permutaciones de las operaciones.
Las selecciones definen las fuentes y los pozos.
Recorra luego todas las biyecciones entre llegadas y salidas restantes de cada color.
Así se recorren todas las organizaciones locales y sus productos.

En las 71 redes se revisaron 69 208 organizaciones completas.
Se comprobaron los caminos, sus encuentros prohibidos, los momentos, la polarización y la cota local.
En las componentes extremas se propagaron coordenadas desde una fuente.
Al llegar a un pozo se resta el vector unitario de su color.
En sentido contrario se suma.
Tras normalizar por los mínimos se recuperaron todas las posiciones de las dos orientaciones.
Se comprobó también que las salidas corresponden exactamente a lados del borde.

Se agregaron redes para $n=6,9,\ldots,24$.
Los sitios elegidos cumplen $x_1\not\equiv x_2\bmod 3$.
Se maximizó la cantidad de fuentes en cada cara con un desempate fijo.
Para $n=24$ se obtuvieron dos árboles y componentes de tipos $(h,b)$
iguales a $(6,15),(7,21),(9,28)$.
Las dos primeras de esas tres alcanzan la cota superior.

## 3. Segunda vuelta

Releí los seis apartados y el programa del autor.
Verifiqué el control de mallas por isomorfismo y las 72 pruebas de capas.
Reproduje ambos registros sin diferencias.
No quedan objeciones.
