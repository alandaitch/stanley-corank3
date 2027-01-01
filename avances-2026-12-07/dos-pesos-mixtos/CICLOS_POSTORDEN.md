# Centros de pesos libres en ciclos y árboles

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En las hipótesis geométricas y de pesos de [Bosques por postorden](POSTORDEN_BOSQUES.md), cada componente del grafo de centros puede ser un árbol **o un ciclo simple**. Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. No se exige cota de pesos, ni que las marcas sean distintas en todo el ciclo. Una componente que tenga un ciclo y además ramas sujetas a él queda fuera de este enunciado.

Recordemos las hipótesis. El matroide es simple de rango tres, con pesos enteros positivos sobre dos conjuntos no vacíos $T,Q$. Ninguna recta contiene tres centros de $T$, la restricción a $Q$ es uniforme y toda recta mixta de al menos tres puntos contiene exactamente dos centros y una marca de $Q$. Esas rectas dan las aristas del grafo de centros. Como en la referencia, basta para $Q$ la condición de proyección en la escalera de algún orden de sus puntos individuales.

Fijamos una vez el orden de las marcas según el orden de $Q$ en la primera fila. Las comparaciones entre marcas en esta nota son de posición en ese orden, no de peso. En cualquier componente lo conservamos, intercalando entre los puntos de $Q$ las letras de centros que van apareciendo. Las letras de las componentes ya terminadas pueden estar en cualquier lugar. En el origen de cada transición abrimos las parejas, lo cual solo añade cortes por servir.

## 2. Un centro que se usa dos veces

Sea un ciclo de longitud $k\ge3$ recorrido como $v_1,\ldots,v_k$. Escribimos $x=v_1$, $a=w(x)$ y denotamos por $q_i$ la marca de $v_iv_{i+1}$, con $v_{k+1}=v_1$. Las dos marcas incidentes en cualquier vértice son distintas. La fila de $v_1$ no tiene pagos, como al comenzar un árbol. En la de $v_2$ introducimos $x$ fusionado con $q_1$. Cada corte anterior se conserva o avanza en $a$, según esté antes o después de $q_1$. Podemos leer la pareja, al abrirla, con $x$ a cualquiera de los dos lados de $q_1$.

En las transiciones intermedias de $v_i$ a $v_{i+1}$ con $2\le i\le k-2$ basta, en general, insertar a $v_i$ fusionado con $q_i$. Las demás letras conservan el orden. El último paso necesita los pagos de $x$ y de $v_{k-1}$. Para él basta haber dejado a $x$ en cualquier posición **entre** $q_{k-1}$ y $q_k$ y tener $a\le W=w(v_{k-1})$.

En efecto, por reflexión supongamos $q_k<q_{k-1}$. En la palabra abierta cambiamos
$$
 q_k\ I\ x\ J\ q_{k-1}
 \quad\longrightarrow\quad
 [q_k\ x]\ I\ J\ [v_{k-1}\ q_{k-1}].
$$
Aquí $I,J$ pueden contener centros y puntos de $Q$. Los cortes desde el final de $q_k$ hasta justo antes de $x$ avanzan en $a$. Desde después de $x$ hasta el comienzo de $q_{k-1}$ no se mueven. Tras $q_{k-1}$ avanzan en $W$. Todo corte previo a $q_k$ se mantiene. Invertir ambas palabras reemplaza los avances por sus complementos respecto de $W$.

## 3. Cómo alcanzar el intervalo

Si $q_1$ pertenece al intervalo cerrado entre las dos marcas finales, colocamos a $x$ en la fila de $v_2$ del lado de $q_1$ que lo deja entre ellas. Basta no moverlo hasta el último paso. Se permite $q_1=q_{k-1}$.

Si $q_1$ está estrictamente antes de las dos finales y hay una marca $q_i\le q_1$ con $2\le i\le k-2$, colocamos $x$ justo a la derecha de $q_1$. Si $w(v_i)\ge a$, en el paso de $v_i$ a $v_{i+1}$ podemos dejar a $x$ entre las dos marcas finales. Para ello, con $V=w(v_i)$, hacemos
$$
 q_i\ I\ x\ J
 \quad\longrightarrow\quad
 [v_i\ q_i]\ I\ J\ x ,
$$
donde el tramo $J$ termina en cualquier lugar entre las dos finales. Incluso si $q_i=q_1$, la letra $x$ estaba después de $q_i$. Los cortes previos a $q_i$ se conservan. Los cortes que ya contienen $q_i$ avanzan en $V$, salvo los que estaban después de $x$ hasta el final de $J$ inclusive, que avanzan en $V-a$. Se admiten todas las masas interpuestas. Si $q_1$ está estrictamente después de las dos finales sirve la construcción reflejada con $q_i\ge q_1$. Hacemos a lo sumo una recolocación.

Para asegurar una de estas alternativas elegimos un vértice $r$ de peso mínimo en el ciclo.

- Si una de sus marcas incidentes no es mínimo estricto ni máximo estricto entre las $k$ marcas del ciclo, empezamos en $x=r$ usando esa marca como $q_1$. Si queda fuera del intervalo de las finales, la condición de extremo no estricto da una marca del lado requerido distinta de esa ocurrencia. No puede ser una de las dos finales, de modo que corresponde a uno de los pasos intermedios. Todas las desigualdades de pesos necesarias se cumplen porque $r$ es mínimo.
- Si las dos incidentes son extremos estrictos, una es mínimo y la otra máximo. Terminamos en $v_k=r$ y empezamos por el de sus dos vecinos que pese menos, con empate libre. Así $a\le w(v_{k-1})$ y $q_1$ está entre las dos marcas finales. No hace falta comparar $a$ con ningún peso intermedio.

La elección incluye triángulos, donde no hay pasos intermedios. Incluye también una marca mínima o máxima repetida, que no es un extremo estricto.

## 4. Enlaces

Las componentes se concatenan en cualquier orden. La primera fila de cada una no pide parejas, por lo que se abre la palabra anterior y se agrega el último centro de la componente terminada en cualquier lugar. Cada árbol se resuelve por postorden y cada ciclo por §§2 y 3. Se han obtenido las ventanas para los rayos reales, con una sola aparición de cada arista en la fila de su último extremo. La entrada, la serie y la pureza se siguen como en [Bosques por postorden, §4](POSTORDEN_BOSQUES.md). Esto demuestra el enunciado.

[Revisión independiente](REVISION_CICLOS_POSTORDEN.md).
