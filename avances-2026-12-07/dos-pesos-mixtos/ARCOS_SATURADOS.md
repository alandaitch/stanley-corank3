# Tres arcos saturados sin fijar las salidas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio sin datos en el borde

Use un multigrafo plano conexo, sin lazos, con una cara exterior elegida.
Sus vértices se llamarán nodos, de masas enteras positivas $M_F<n$.
Las aristas de este grafo se llamarán internas.
Sus pesos enteros positivos satisfacen $d_e<M_F$ en los dos extremos.
Ponga
$$
                  W(Y)=\sum_{F\in Y}M_F-\sum_{e\text{ dentro de }Y}d_e .
$$
Exija $W(Y)\ge0$ para todo conjunto de nodos y ambos momentos
$$
               W(V)=n,\qquad \sum_F M_F^2-\sum_e d_e^2=n^2.           \tag{1}
$$
Aquí $V$ es el conjunto de todos los nodos.

Escriba la palabra circular de los nodos en el paseo de la cara exterior.
Se conserva cada aparición, incluso si un nodo ocurre más de una vez.
Cada posición se llama puerto.
Un intervalo va de un puerto a otro en el sentido elegido, con ambos extremos incluidos.
Para un intervalo $I$ de puertos escriba $S(I)$ para los nodos que aparecen en él y ponga
$$
                    R(I)=\min_{Y\supseteq S(I)} W(Y).
$$
Llame saturado a $I$ si $R(I)=n$.
En una división de la palabra las partes consecutivas comparten el puerto de separación.
Así una división en $k$ arcos usa $k$ puertos distintos y recorre exactamente una vuelta.
Un puerto aislado no puede saturar, pues $M_F<n$.

**Teorema candidato a mano.**

1. Hay certificado con este grafo interior en [Flujos débiles](FLUJOS_DEBILES.md), §§1–4, si y solo si el paseo se puede dividir en tres arcos saturados.
2. Nunca se puede dividir en cuatro arcos saturados.

Para Stanley se prescribe el perfil
$$
           \sum_F t^{M_F}-\sum_e t^{d_e}
                   =\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}.             \tag{2}
$$
La existencia de un grafo como arriba con (2) y tres arcos saturados equivale a la existencia de un certificado del dual de la expansión.
Se admiten cancelaciones entre nodos y aristas.
El resultado elimina todas las elecciones de pesos y posiciones de salidas una vez fijados el grafo interior, sus pesos y la cara exterior.
No proporciona ese grafo para cada geometría.

## 2. Recuperación de las salidas

Las funciones de conjuntos se evalúan sobre nodos.
La función $W$ es submodular, pues la contribución de cada arista es el negativo de una constante positiva por el indicador de contener ambos extremos.
Entonces
$$
                       R(S)=\min_{Y\supseteq S} W(Y)
$$
es no decreciente y submodular.
Para la segunda propiedad basta usar la unión y la intersección de dos conjuntos minimizantes.
Se tiene $R(\varnothing)=0$.

En un arco saturado enumere los nodos distintos por primera aparición.
Asigne a cada uno la diferencia de $R$ entre el prefijo que lo incluye y el anterior.
Son enteros no negativos de suma $n$.
La suma de los asignados a un conjunto $U$ no excede $R(U)$, pues al retener solo los pasos de $U$ los incrementos no disminuyen por submodularidad.
En particular no excede $W(U)$.
Ponga una salida de la cantidad asignada en la primera aparición de cada nodo, omitiendo las cantidades nulas.
Hágalo en cada arco por separado.

Las salidas van a un vértice exterior $*$.
Se pueden trazar sin cruces en el orden circular de los puertos, poniendo antes en una separación la salida del arco que termina.
Esto se ve tomando un entorno regular pequeño del grafo y usando el disco complementario exterior.
Por las desigualdades anteriores cada arco admite su reparto del §1 de Flujos débiles.
Tres arcos bastan por ese teorema.

Recíprocamente, si se dan salidas de suma $n$ por color con esos cortes, cada intervalo que contiene las salidas de un color es saturado.
En efecto, para $Y$ que contiene todos sus nodos, $W(Y)\ge n$, y basta comparar con $V$.
El orden de las salidas permite separar los colores en puertos, compartiendo un puerto si es preciso.
Por ejemplo, use el primer puerto con salida de cada color para iniciar su propio arco y terminar el anterior.
No puede estar un color completo en un solo puerto.

Finalmente, para un certificado de Stanley use el disco de [Flujos de caras](FLUJOS_DE_CARAS.md), §5.
El grafo de caras por adyacencia interna es conexo, se dibuja en el plano y tiene las salidas en la cara exterior.
Su mayor masa de nodo es menor que $n$ porque ninguna arista puede cancelar esa masa y el segundo miembro de (2) solo tiene exponentes menores que $n$.
Se tienen ambos momentos por la cuenta de puntos y parejas y se cumple $W\ge0$ por los cortes.
Esto demuestra la equivalencia. $\square$

## 3. Por qué cuatro son imposibles

Suponga que hay cuatro arcos saturados.
Use los repartos del §2, con a lo sumo una salida de cada color en cada nodo.
En una incidencia interna de peso $d$ escriba las cuatro cantidades recibidas.
En una salida solo figura su propio color.

**Restricción local.**
Al retener tres colores cualesquiera y borrar las salidas del cuarto, estamos en el caso de igualdad del lema de área de [Flujos débiles](FLUJOS_DEBILES.md), §2.
La conexidad se mantiene.
Por la desigualdad estricta $d<M_F$ y por complementariedad, en cada terna interna el mínimo es cero y el máximo es $d$.
Además, toda elección de tres incidencias distintas en un nodo con cantidades positivas de tres colores distintos respeta el orden circular de los colores.
Usamos el sentido de recorrido en el nodo correspondiente al de los colores, que es opuesto al del giro en $*$.

Por tanto, de las cuatro cantidades internas dos son $d$ y dos son cero.
En efecto, al omitir cualquier posición debe quedar al menos un cero y al menos un $d$.
Los dos colores recibidos forman el tipo de la incidencia.
Solo son posibles $12,23,34,41$.
Si por ejemplo el tipo fuera $13$, se podrían elegir incidencias distintas que reciban $2$ y $4$.
Existen porque ninguna incidencia interna aporta $M_F$ y cada salida es de un único color.
Usar ahora $1$ o $3$ en la primera incidencia daría sentidos cíclicos incompatibles.
Tampoco puede repetirse un tipo en el mismo nodo.
Se podrían permutar sus dos colores entre esas incidencias y completar con un tercer color fuera de ellas.

Para cada color oriente las aristas internas hacia el nodo que recibe su peso.
La orientación no tiene ciclos dirigidos.
Si hubiera uno, en cada arista de ese ciclo pase una misma cantidad positiva menor que el menor peso del ciclo al extremo contrario.
Los balances se conservan y aparece un valor intermedio, imposible por la restricción local.
La desigualdad de área también vale para repartos reales, o se puede trabajar con cantidades racionales y dilatar.

**Las salidas.**
En un nodo escriba $b_i$ para lo recibido por salida de color $i$, cero si falta.
Se cumple $b_1+b_3=b_2+b_4$ porque cada incidencia interna aporta lo mismo a esos dos pares.
Cada nodo con alguna salida tiene por tanto dos colores vecinos.

Si un nodo $F$ tiene salidas de colores $1,2$, son consecutivas en el contorno global de salidas.
En efecto, en el sector de $F$ de la salida $1$ a la $2$ no puede haber incidencia con color $3$ ni $4$, por el sentido cíclico.
Solo podría haber una interna de tipo $12$.
Recíprocamente, si existe ese tipo debe estar en el sector.
Para verlo, fije una incidencia de color $3$ y abra el orden local justo después de ella.
Todo aporte de $1$ debe preceder a todo aporte de $2$ en posiciones distintas, por lo que el tipo compartido debe caer entre las dos salidas.

Las dos salidas entre $F$ y $*$ delimitan en ese sector una región en la que solo pueden entrar salidas de colores $1,2$ desde $*$, por el orden opuesto en $*$.
Si hubiera la arista interna de tipo $12$, el conjunto de nodos interiores de esa región sería no vacío, pues no hay lazos.
Solo esa arista los une internamente con el resto del grafo.
En la orientación del color $3$ tome un nodo fuente de la restricción a ese conjunto.
No tiene salida de color $3$.
Solo puede recibir de fuera, por una arista de peso estrictamente menor que su masa.
Es imposible.
Por tanto no hay arista interna en el sector.
Tampoco hay otros nodos en la región por conexidad del grafo interior.
Esto demuestra la consecutividad y excluye el tipo $12$ en $F$.
La misma prueba vale en los cuatro giros de colores.

Cada pareja vecina de colores puede pues darse en las salidas de a lo sumo un nodo, por la única separación correspondiente en el contorno.
Si un nodo recibe por salidas $s$ colores distintos y entre ellos hay $t$ parejas vecinas, se tiene $s\le 2t$.
Para $s=2$ se usó la igualdad entre las dos sumas de colores y para $s=3,4$ la desigualdad es estricta.
Como cada color necesita al menos dos nodos por $M_F<n$, resulta
$$
                         8\le\sum s\le2\sum t\le8.
$$
Hay exactamente cuatro nodos con salidas, uno por pareja vecina.

**Dos caminos que visitan todos los nodos.**
Este cierre y el argumento con fuentes proceden de la revisión independiente.
En un nodo sin salidas, las cantidades de tipos opuestos son iguales por balance, poniendo cero para el tipo ausente.
Son positivas, pues la ausencia de una pareja opuesta exigiría peso $M_F$ en una incidencia de cada uno de los otros dos tipos.
En un nodo de salidas $12$, sus dos salidas aportan la misma masa $a>0$.
Falta el tipo $12$.
Los tipos $23,34,41$ llevan respectivamente $M_F-a,a,M_F-a$.
Son todos positivos, pues la incidencia de tipo $34$ pesa menos de $M_F$.
Valen también los tres giros.

Tome las aristas de tipos $12$ y $34$, complementarios en sus dos extremos.
Todos los nodos tienen grado dos salvo los dos nodos de salidas $12$ y $34$, con grado uno.
No hay ciclo, pues en cada nodo de grado dos una arista entra y otra sale en la orientación del color $1$.
Queda un único camino por todos los nodos y sus aristas tienen un mismo peso $d$ por la igualdad entre tipos opuestos en los nodos de paso.
Análogamente los tipos $23$ y $41$ forman otro camino por todos los nodos de peso constante $e$.
En cada nodo la masa es $d+e$, incluso en los extremos por las cuentas anteriores.
El primer momento da
$$
              n=|V|(d+e)-(|V|-1)(d+e)=d+e ,
$$
en contra de $M_F<n$.
Esto termina la prueba. $\square$

## 4. Cómo decidir los tres arcos

Para evaluar $R(S)$ se puede usar un corte mínimo.
Ponga un nodo auxiliar por arista interna, con un arco desde la fuente de capacidad $d_e$ y dos arcos hacia sus extremos de capacidad infinita.
Agregue un arco de cada nodo original al sumidero de capacidad $M_F$.
Fuerce los nodos de $S$ al lado de la fuente mediante arcos de capacidad infinita desde ella.
Puede usarse como infinito uno más que la suma de todas las capacidades finitas.
Con los nodos originales $Y$ del lado de la fuente, el mejor corte cuesta $W(Y)+\sum_e d_e$ porque se incluyen todos los auxiliares con ambos extremos en $Y$.
Sin nodos forzados esto comprueba también la condición $W\ge0$.

En la palabra periódica denote por $j(i)$ el primer índice $j>i$ tal que $[i,j]$ está saturado.
Basta probar hasta una vuelta.
Si falla para toda la palabra no hay división.
En otro caso $j(i)$ es no decreciente por inclusión y respeta el período $p$ por traslación.
Para una división en tres basta y hace falta que
$$
                           j(j(j(i)))\le i+p
$$
para algún $i$.
La necesidad resulta de la monotonía al comparar los tres pasos con los de una división.
Para la suficiencia prolongue el último tramo hasta completar la vuelta.
Para cuatro pasos siempre se excede el período por el §3.
Una vez elegido el primer extremo mínimo, al recorrer los inicios de una vuelta basta avanzar el extremo final sin retroceder.
Así se necesitan solo $O(p)$ cortes mínimos.

**Qué conjuntos impiden un arco.**
Si un intervalo no vacío tiene $R(I)<n$, hay un conjunto $Y$ con $W(Y)<n$ que contiene sus nodos y tal que tanto $Y$ como $V\setminus Y$ inducen subgrafos conexos.
En efecto los nodos del intervalo son conexos por el paseo.
Retenga la componente de $Y$ que los contiene.
Las demás tienen $W$ no negativo.
Para las componentes $X$ del complemento, ponga
$$
                 \Delta(X)=W(X)-\sum_{e\text{ entre }X\text{ e }Y}d_e .
$$
La suma de esas cantidades es $n-W(Y)>0$.
Elija una positiva y añada a $Y$ todas las otras componentes.
El nuevo conjunto es conexo y tiene valor $n-\Delta(X)<n$.

Si ambos conjuntos son conexos, sus puertos no se alternan en cuatro posiciones.
De lo contrario se conectarían dos pares alternos por caminos disjuntos en un disco.
Para ver el disco tome el grafo con sus puertos prolongados hasta la frontera exterior de un entorno regular y rellene las otras componentes del complemento.
Así los puertos de $Y$ forman un solo intervalo circular, acaso toda la palabra.
Todo intervalo contenido en ese tramo falla.
Estos tramos describen todas las fallas.

El [control](control_arcos_saturados.py) y el [registro](arcos_saturados.log) comparan los criterios.
Véase la [revisión independiente](REVISION_ARCOS_SATURADOS.md).
