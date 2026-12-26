# Revisión de los tres flujos sobre las caras de un disco

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Flujos de caras](FLUJOS_DE_CARAS.md).
Leí los §§1–5 y programé el control independiente antes de ver el programa del autor.
En la segunda vuelta incluí los §§6–7, el programa del autor y la reproducción de ambos registros.
No encontré errores pendientes.

## 1. Cortes y área

Para un color, los nodos de oferta de las aristas no tienen contacto con los de otro color, de modo que se pueden usar soluciones de tres problemas separados.
La oferta total es $\sum_F M_F$ por el primer momento y el peso del arco.
Si se fijan las caras $U$ del lado de la fuente en un corte, minimizar equivale a mantener de ese lado todas las ofertas cuyos vecinos están en $U$.
La capacidad mínima así fijada es $\sum_F M_F-D(U)-B_i(U)+\sum_{F\in U}M_F$.
Esto da el sentido correcto de la desigualdad (2).
La integralidad usual del flujo basta para obtener tres soluciones enteras.

Verifiqué la orientación de los vectores de borde y la cancelación de los desplazamientos en cada arista común.
Como los ciclos del grafo del disco son sumas orientadas de contornos de las caras, el resultado se integra en los vértices.
En el plano de las dos primeras coordenadas, el determinante entre los vectores de dos colores sucesivos es uno.
Al reemplazar cada terna por una combinación de estos tres vectores y sumar los determinantes en orden, queda exactamente la identidad de signo de (5).
El factor $M^2$ viene de las dos elecciones de cada término, pues la tercera suma a probabilidad uno.

Las coincidencias dobles de posición se descuentan por parejas y cada coincidencia triple requiere devolver dos copias.
La comparación de $c_M$ con $c_d$ usa el signo de $2xyz(1/d-1/M)$.
Se necesita la desigualdad estricta de las masas para deducir que algún color recibe cero.
En la arista inversa la misma conclusión da el máximo $d$ en el primer lado.
El segundo momento coincide con la suma de las cotas de área, de modo que todos los términos de error se anulan por separado.

## 2. Dibujo y eliminación

Las condiciones de Hall para tres colores se cumplen incluso si un arco del contorno aporta todo un color en un solo lado.
Una posición de borde no sirve a dos colores y una interior aporta menos de $M$ a cualquiera de ellos.
Cada lado aporta a algún color y hay al menos tres posiciones.
Se obtiene entonces una terna distinta de signo positivo y área orientada positiva.

El determinante parcial de (7) tiene todos sus términos positivos antes de los negativos.
Si se usan dos colores en el lado fijado, los colores restantes en el recorrido tienen orden segundo, tercero, primero.
El tercero aparece porque no estaba en el lado fijado.
Los tres coeficientes en ese orden pueden cambiar de signo a lo sumo una vez, de positivo a negativo.
Agrupar contribuciones que coinciden en una posición conserva esa propiedad.
Esto también cubre las caras con ángulos llanos.
Cada lado es por tanto un segmento de soporte con la envolvente a su izquierda.

El número de vueltas de cada cara en el interior de su envolvente es un entero positivo.
La suma da uno dentro del contorno y cero fuera, lejos de los segmentos.
No se puede rodear dos veces una región de área positiva.
Para excluir incidencias espurias de vértices se usa además que el dibujo cubre un entorno completo de cada punto interior.
En los vértices esa cobertura sigue del orden de los sectores de ángulo positivo que cierran uno o varios giros.
Nunca pueden sumar más de una vuelta por la ausencia de superposición de interiores.
Con esto también quedan descartados contactos con vértices interiores proyectados al borde.

La identidad de $\sum\max(0,-\Delta X,\Delta Y)$ se obtiene separando los recorridos entre un mínimo de $Y$, un máximo de $X+Y$ y un mínimo de $X$.
En el primero dominan $\Delta Y\ge0$ y $\Delta X+\Delta Y\ge0$.
En el segundo se tienen $\Delta X\le0$ y $\Delta X+\Delta Y\le0$.
En el último se tienen $\Delta X\ge0$ y $\Delta Y\le0$.
Las direcciones de empate no modifican la suma.
El valor es $n-\sum_i\min x_i$ como se exige.

En el sentido inverso, la igualdad $M_F=d_e$ implica igualdad de las etiquetas porque los mínimos de $F$ no superan los de la arista en ninguna coordenada.
Tras suprimir la arista se sigue disponiendo de un descenso por el lado contiguo de $F$ desde cada sitio que usaba esa arista para descender.
Así la construcción de [Redes oblicuas](REDES_OBLICUAS.md) sigue dando polígonos convexos con bordes simples.
La cara fusionada tiene la etiqueta de la otra cara, y los dos términos suprimidos se cancelan.
Esto prueba la recíproca con desigualdades estrictas y la cota de $3h$.

## 3. Controles y segunda lectura

El [programa propio](revision_flujos_de_caras/flujos.py) y el [registro](revision_flujos_de_caras/flujos.log) usan Python 3.10 o posterior e importan [el control de redes](revision_redes_oblicuas/redes.py) de la revisión anterior.

Para cada conjunto de uno a tres sitios entre masas tres y siete tomé una red de descensos mínimos.
Tras cada supresión se reconstruyeron las caras por el orden angular.
De los 799 discos se obtuvieron 2359 asignaciones, con repeticiones, mediante rotaciones de los arcos de borde y permutaciones de las listas de masas.
Solo se probaron las que mantenían la desigualdad estricta.
Se enumeraron directamente todos los subconjuntos de caras y, por separado, todos los repartos enteros por cada color.
Los resultados de los cortes y de la existencia de repartos coincidieron.
En 1286 ensayos falló algún color.
En 197 de ellos otro color tenía soluciones múltiples.

En los otros 1073 ensayos, con éxito simultáneo, cada color dio una solución única.
Se recuperaron los vértices por integración y, de forma independiente, por las distancias mínimas hasta cada lado.
También se verificaron la convexidad, las masas, el área total y la serie de los divisores.
Hubo 229 casos en que se movió al menos un vértice respecto del disco usado como punto de partida.
Se ensayó la afirmación geométrica con ambos momentos, sin exigir procedencia matroidal.

El argumento del §6 prueba precisamente la unicidad simultánea.
Para cada eje el cambio de coordenada en una arista está acotado por la longitud.
El descenso alcanza la longitud completa, pues las variaciones en los otros dos ejes son no negativas.
En el contorno se puede ir por un arco al lado de valor cero con el mismo coste.
Esto fija las ternas de los tres repartos.
La dilatación y la racionalidad del politopo justifican la extensión a soluciones reales.
Un ciclo dirigido permitiría transferir una cantidad positiva en sentido circular.
La restricción a aristas distintas evita usar dos veces en direcciones opuestas una única arista dividida.

Leí también el [programa del autor](control_flujos_de_caras.py) y su [registro](flujos_de_caras.log).
Las concatenaciones de ciclos al podar omiten exactamente los dos pasos opuestos por el lado común.
Los nodos de arista interior conservan ambas salidas y los de borde aportan solo su color.
Reproduje ambos registros sin diferencias.
