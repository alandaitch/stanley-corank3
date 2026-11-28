# Dos órdenes para el ideal uniforme ponderado

Sean π,τ dos listas de los mismos m puntos.
Cada punto u admite a lo sumo un punto posterior en π y anterior en τ.
Los pesos w_u son enteros positivos. Sus prefijos en ambas listas son P_i,T_i.
Denotamos por W el peso total.

**Lema.** El dual del uniforme ponderado de rango tres admite las cajas de anchuras
$$
(P_i,T_j-P_i,W-T_j),\qquad 1\le i<j<m.
$$
Todas suman W, por lo que sus ápices tienen el grado requerido W−3.

**Prueba.** Para cada par de posiciones i,k consideremos el conjunto R(i,k).
Contiene los puntos desde i en π y hasta k en τ, extremos incluidos.
Si tiene al menos tres puntos, sus extremos e=π_i y f=τ_k pertenecen a R.
En efecto, si falta e, todos los puntos de R son sucesores invertidos de e.
Si falta f, son todos sucesores invertidos de f.
Además, e y f son distintos, pues un extremo común invertiría al menos otros dos.
Ningún punto queda simultáneamente antes de i en π y después de k en τ.
Un punto semejante invertiría todo R.
Así R tiene exactamente k−i+1 elementos cuando contiene por lo menos tres.
Recíprocamente, para k≥i+2 la inclusión-exclusión da al menos k−i+1≥3 elementos.
Esto equivale por tanto a tener al menos tres puntos en R.

Tomemos el rectángulo exterior de exponentes con x en la clase e, según π.
La coordenada z recorre la clase f, según τ invertida.
Concretamente, P_(i−1)≤x<P_i, W−T_k≤z<W−T_(k−1).
Para k≥i+2, la altura máxima de ese rectángulo es T_(k−1)−P_i.
En efecto, una caja dominante usa primero un índice mayor o igual que i.
Su segundo corte usa un índice menor o igual que k−1.
La misma caja (i,k−1) alcanza esa altura.
Para k≤i+1 no existe ninguna caja dominante.

Todo soporte generador del uniforme contiene por lo menos tres clases.
Fijemos su primera clase en π y su última clase en τ.
Los soportes con extremos e,f están dentro de R(i,k).
Tocan e, f y algún punto de R diferente de ambos.
Fuera de R el peso ausente es P_(i−1)+W−T_k.
Los dos conjuntos ausentes son disjuntos, por el argumento anterior.
El peso de los interiores elegibles es T_(k−1)−P_i.
El numerador graduado por soportes contribuye exactamente
$$
t^{P_{i-1}+W-T_k}
(1-t^{w_e})(1-t^{w_f})(1-t^{T_{k-1}-P_i}).
$$
Tras dividir por $(1-t)^3$, resulta el polinomio del rectángulo tridimensional correspondiente.
La suma sobre e,f cuenta todos los soportes generadores exactamente una vez.
Esto demuestra el lema. ∎

**Auxiliares de peso cero.** La misma fórmula admite algunos pesos cero.
La clasificación combinatoria anterior permanece válida en el espacio auxiliar uniforme.
Una clase nula tocada aporta el factor cero en el numerador.
Los restantes soportes son exactamente los de la restricción a pesos positivos.
Descartamos las cajas con alguna anchura cero.
Todas las demás conservan la suma W y siguen formando un ideal puro.

**Ejemplo.** Ordenemos el núcleo de TRES_MASAS_OBSTRUCCION.md con pesos (3,2,3,2,4,4).
Numeremos sus posiciones del 0 al 5. Tomemos τ=(0,2,1,4,3,5).
Ahora los cortes XY=(7,11), YZ=(6,12), XZ=(5,10) contienen todas las proyecciones.
ensayo_dos_ordenes.py calcula las diez cajas utilizando sólo sumas parciales.
Así también se obtiene una solución directa del ejemplo con seis exteriores.
