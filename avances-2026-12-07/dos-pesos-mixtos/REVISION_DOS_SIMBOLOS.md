# Revisión de dos símbolos excepcionales

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [DOS_SIMBOLOS](DOS_SIMBOLOS.md) y la aplicación del lema de [ROTACION_CUADRADOS](ROTACION_CUADRADOS.md), §2.

## 1. Signos y orden

Fijadas las identidades de los símbolos, cada columna tiene a lo sumo una flecha entrante y una saliente por la unicidad de los pares columna y símbolo. Las componentes dirigidas son caminos, ciclos o vértices aislados. El orden de recorrido deja flechas consecutivas salvo los cierres. La conclusión vale también para un ciclo de dos columnas.

Si los prefijos de desviaciones de dos filas reales son $A,B$, los de desviaciones cambiadas de signo son $-A,-B$. El cambio en ese orden es $A-B$, el mismo que en las filas reales leídas de $B$ a $A$. Solo se invierte el orden de las filas para recuperar los pesos reales. El orden de columnas queda fijo y en cada paso se cancelan sus pesos y el término común $kw$. La cota de todos los pivotes es uniforme, así que no importa cuál de los dos pivotes sea el segundo en el orden final. No se necesitan pesos positivos para los signos auxiliares, pues solo se trabaja con diferencias.

## 2. Listas de cambios

Una flecha ordinaria tiene prefijos en las tres etapas $0,\alpha,C$ y una de cierre tiene $0,\beta,C$. Se restan los valores de las etapas que coinciden en cada tramo.

- Entre ordinarias, en el origen más a la derecha se obtiene $\alpha-C=-\beta$. Hasta allí los cambios son $0,-\alpha,-C$, salvo tramos vacíos.
- Entre cierres, la componente que se añade está antes de la antigua. Los cambios internos son $\beta,C,C-\beta=\alpha$.
- Si la primera ordinaria precede a la componente del último cierre se obtienen $\alpha,C,C-\beta=\alpha$. Si queda dentro de esa componente se obtienen posibles cambios $-\beta,\alpha-\beta,C-\beta=\alpha$. Para la primera flecha del ciclo el tramo $-\beta$ está vacío. En un ciclo de dos columnas se omite también el tramo final $\alpha$.

En todos los casos se empieza y termina en cero. Como $\alpha\ge|\beta|$, los términos de signo variable están al final del tramo negativo o al principio del no negativo. Se cumple el cambio único de signo pedido, admitiendo tramos vacíos. Los módulos están acotados por $|\alpha|+|\beta|$ incluso en los empates y cuando una o las dos desviaciones son cero. La inserción de pivotes del lema se aplica a las listas reales.

## 3. Corolario y alcance

Para el cuadrado cíclico con dos pesos, el término $v_{i+j}-v_i$ tiene signo fijo al variar $j$ y se anula al completar la vuelta. El espacio antes de la primera pareja o después de la última sirve según ese signo. No se impone un orden por tamaño sobre los símbolos.

No se requiere que haya filas de cierre. Si falta toda fila de pivote solo se usa la pila sin ternas. La prueba no proporciona un orden para tres símbolos excepcionales en un cuadrado latino cualquiera. No hice enumeración.
