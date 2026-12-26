# Tres flujos independientes sobre las caras de un disco

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio de cortes

Sea $N$ una matroide simple de rango tres con pesos positivos enteros $a_p$ de suma $n$.
Se usan las masas $w_L$ de las rectas y los números $f_p$ de rectas por cada punto.
Buscamos un certificado, es decir un ideal de orden puro con la serie del dual de la expansión ponderada.

Tome un disco subdividido en caras mediante un grafo plano con borde simple.
Cada cara interior es un disco delimitado por un ciclo simple.
Cada arista que no está en el borde separa dos caras distintas.
No se dan coordenadas ni ángulos.
En adelante se llama cara a cada cara interior y se llama arista interna a cada arista fuera del borde.

Asigne enteros positivos $M_F$ a las caras y $d_e$ a las aristas internas.
Pedimos
$$
 d_e<M_F\quad(e\text{ interna en }F),\qquad
 \sum_F t^{M_F}-\sum_{e\text{ interna}}t^{d_e}
       =\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}.                            \tag{1}
$$
Se permiten cancelaciones.
Divida el borde, recorrido en sentido antihorario, en tres arcos consecutivos no vacíos numerados $1,2,3$.
Dé a sus aristas pesos enteros positivos $d_e$ con suma $n$ en cada arco.

Para un conjunto $U$ de caras denote por $D(U)$ la suma de los pesos de las aristas internas con ambas caras en $U$.
Sea $B_i(U)$ la suma de los pesos de las aristas del arco $i$ cuya cara está en $U$.

**Teorema candidato a mano.**
Existe un certificado si y solo si hay un disco con esos datos que satisface
$$
         D(U)+B_i(U)\le \sum_{F\in U} M_F
             \quad\text{para todo }U\text{ y para }i=1,2,3.             \tag{2}
$$

Para un disco dado se comprueba (2) por tres flujos ordinarios.
Los tres se pueden elegir independientemente.
No se pide compatibilidad entre las soluciones.
Las aristas internas pueden dibujarse oblicuamente en la partición resultante.
El §4 muestra por qué el dibujo no tiene solapamientos.
El §5 da la recíproca y permite buscar con a lo sumo $3h$ aristas internas, donde $h=1-\#\{L\}+\sum_p(f_p-1)$.

Este criterio deja abierta la construcción del disco para cualquier $N$.
Reduce la cuestión geométrica de [Redes oblicuas](REDES_OBLICUAS.md) a un problema de grafos planos con pesos y cortes.

## 2. De los cortes a los desplazamientos

Por (1) y la incidencia de puntos y parejas con las rectas,
$$
     \sum_F M_F-\sum_{e\text{ interna}} d_e=n,\qquad
     \sum_F M_F^2-\sum_{e\text{ interna}} d_e^2=n^2.                   \tag{3}
$$

Para cada color $i$ asigne a cada arista interna una oferta $d_e$ que se reparte entre sus dos caras.
Cada arista del arco $i$ envía toda su oferta a su única cara.
Las de los otros arcos no envían nada de este color.
Cada cara $F$ debe recibir en total $M_F$.
La primera igualdad de (3) equilibra las cantidades totales.

La condición (2) es necesaria y suficiente para este reparto.
Desde una fuente dirija las ofertas a los nodos de aristas, con capacidades iguales a sus ofertas.
De cada tal nodo ponga un arco sin cota efectiva a cada cara incidente.
De cada cara $F$ al sumidero use capacidad $M_F$.
Fijadas las caras $U$ del lado de la fuente, en el corte más barato se dejan de ese lado también todas las ofertas que solo pueden llegar a ellas.
Su suma es $D(U)+B_i(U)$.
Así (2) equivale a que todo corte alcance la oferta total.
Por el teorema de flujo máximo y corte mínimo con capacidades enteras hay una solución entera.

Tome tres soluciones.
En cada incidencia de cara y arista, sea $q=(x,y,z)$ la terna de envíos a esa cara, en orden de colores.
Para una arista interna las dos ternas suman $(d_e,d_e,d_e)$.
En la cara $F$ las ternas suman $(M_F,M_F,M_F)$.

A un lado del recorrido antihorario de una cara asígnele el vector
$$
                    u(q)=(z-x,x-y).                                   \tag{4}
$$
Las caras vecinas dan desplazamientos opuestos y cada recorrido de cara es cerrado.
Existe por tanto una posición entera para cada vértice, única salvo traslación.
En efecto, la suma sobre un ciclo simple es la suma sobre las caras encerradas, y los ciclos simples generan los recorridos cerrados.
El borde tiene sucesivamente desplazamientos totales $(-n,n),(0,-n),(n,0)$.
Ubique el comienzo en $(n,0)$.
Se describe el contorno del triángulo $T_n$ en las primeras dos coordenadas, con tercera coordenada $n-X-Y$.
Aún hay que probar que el dibujo interior es una partición.

## 3. Una identidad de área por orden cíclico

Fije una cara de masa $M$.
Numere los lados en el orden de recorrido y escriba $q_l=(x_l,y_l,z_l)$.
Denote por $A$ el doble del área orientada del camino poligonal, aun si hay cruces.
Por la fórmula de determinantes,
$$
                  A=\sum_{l<r}\det(u(q_l),u(q_r)).
$$
Elija independientemente tres índices $I,J,K$ con probabilidades respectivas $x_l/M,y_l/M,z_l/M$ en la posición $l$.
Para tres índices distintos tome signo positivo si se encuentran en el orden cíclico $I,J,K$ y negativo en el inverso.
Dé signo cero en caso de empate.
Entonces
$$
                         A=M^2\,\mathbb E(\text{signo}).                \tag{5}
$$
En efecto el signo vale
$\operatorname{sgn}(J-I)+\operatorname{sgn}(K-J)+\operatorname{sgn}(I-K)$,
con signo de cero igual a cero.
Al tomar esperanzas y multiplicar por $M^2$ se obtienen los seis términos del determinante.

Escriba
$$
        c_M(q)=xy+yz+zx-\frac{2xyz}{M}.
$$
Por inclusión y exclusión la probabilidad de al menos un empate, multiplicada por $M^2$, vale $\sum_l c_M(q_l)$.
Se obtiene
$$
                 A\le M^2-\sum_l c_M(q_l),                             \tag{6}
$$
con igualdad exactamente cuando toda elección de índices distintos de probabilidad positiva tiene signo positivo.

En el borde el coste $c_M$ es cero.
Para un lado interno de peso $d$,
$$
     c_M(q)\ge c_d(q),\qquad
     c_d(q)+c_d\big((d,d,d)-q\big)=d^2.
$$
La igualdad en la primera comparación de costes requiere $xyz=0$ dado que $M>d$.
La segunda fórmula se comprueba por expansión.

La suma de los valores $A$ de las caras es $n^2$ por cancelación de los lados internos en el área orientada del borde.
Por (6) y (3) se tiene
$$
       n^2=\sum_F A_F
           \le\sum_F M_F^2-\sum_{e\text{ interna}}d_e^2=n^2 .
$$
Por tanto todas las desigualdades son igualdades.
En particular, en cada incidencia interna la terna $q$ tiene mínimo cero y máximo $d$.
El mínimo se obtiene del producto nulo en la propia cara y el máximo del producto nulo en la vecina.
Esto también se cumple en el borde por construcción.
Cada desplazamiento es distinto de cero.
Además toda elección de colores en posiciones distintas con probabilidad positiva aparece en orden cíclico positivo.

## 4. Del orden cíclico al dibujo

Cada cara tiene área positiva.
Basta encontrar tres posiciones distintas que admitan respectivamente los tres colores.
Cada color aparece pues su suma es $M>0$.
Ningún par de colores puede quedar restringido a una sola posición.
Tendría dos cantidades $M$ en ella, imposible en el borde y también en un lado interno de peso menor que $M$.
Las tres listas juntas cubren al menos tres posiciones porque cada lado tiene desplazamiento no nulo y la cara tiene al menos tres lados.
Estas condiciones dan representantes distintos por el teorema de Hall.
Ahora use (5) y la igualdad en (6).

Todos los vértices de la cara están a la izquierda o sobre la recta de cada lado orientado.
Para verlo fije una posición $l$ y, comenzando justo después, tome una suma parcial de los vectores de los otros lados.
Calcule su determinante con $u(q_l)$ en el primer lugar.
Por permutación cíclica suponga $z_l=0$, $x_l+y_l>0$.
La suma parcial se forma ahora con los términos
$$
                x_l y_r+(y_l-x_l)z_r-y_l x_r.                          \tag{7}
$$
Si solo está presente el primer color en $l$, todas las cantidades del segundo color en el resto preceden a las del tercero, permitiendo coincidencia en la misma posición.
Se sigue del signo positivo de todas las ternas distintas.
Por ello ningún término negativo precede a uno positivo.
Si solo está presente el segundo color, los del tercero preceden a los del primero y se obtiene lo mismo.

Si están presentes los dos colores, en el resto los del segundo preceden a los del tercero y éstos a los del primero.
El tercero está presente en el resto.
Los coeficientes en (7) en ese orden son $x_l,y_l-x_l,-y_l$.
Tampoco aquí puede preceder un término negativo a uno positivo.
En todos los casos la suma completa es cero por cierre, así que cada suma parcial es no negativa.
Esto prueba la afirmación de semiplano.

Cada camino de cara recorre por tanto el contorno de su envolvente convexa una o más veces en sentido positivo.
En efecto la envolvente tiene área positiva y cada segmento es de soporte con la orientación indicada.
Para cualquier punto fuera de todos los segmentos la suma de los números de vueltas de los caminos es el número de vueltas del borde, por cancelación.
Este número es uno dentro del triángulo y cero fuera.
Se sigue que cada cara recorre su contorno una vez y que sus regiones dan un recubrimiento con interiores disjuntos.

Tampoco se identifican vértices distintos ni aparece un extremo en el interior de una arista ajena.
Para precisar esto, extienda la aplicación sobre cada cara por un homeomorfismo con su polígono, lineal en cada lado.
Se puede usar un punto interior y los triángulos desde él a los lados.
En el interior de una arista interna las dos caras cubren los dos semientornos.
En un vértice interior los ángulos de las caras consecutivas son positivos y se suceden sin saltos en un giro que termina en la dirección inicial.
Cubren un múltiplo positivo de una vuelta, que solo puede ser uno por la disjunción de interiores.
Por tanto cada punto interior del disco cubre un entorno completo.
No puede enviarse al borde ni compartir imagen con otro punto interior, pues en este último caso se repetirían puntos cercanos fuera de los segmentos.
En el borde ya teníamos inyectividad.

Resta leer las masas de la partición.
Para un desplazamiento $(\Delta X,\Delta Y)=(z-x,x-y)$ con $\min q=0$ vale
$$
               x=\max(0,-\Delta X,\Delta Y).
$$
La suma de esta expresión sobre un polígono convexo antihorario es
$$
                \max(X+Y)-\min X-\min Y.
$$
En efecto, desde un mínimo de $Y$ hasta un máximo de $X+Y$ se suma $\Delta Y$.
Desde allí hasta un mínimo de $X$ se suma $-\Delta X$.
En el tramo restante se suma cero.
Las afirmaciones siguen de la rotación ordenada de las direcciones de los lados, incluyendo empates en los extremos.
La suma es pues la masa de la cara en Redes oblicuas, y vale $M_F$.
La masa de una arista es el máximo de $|\Delta X|,|\Delta Y|,|\Delta X+\Delta Y|$.
Es $\max q-\min q=d_e$.
Se cumple el criterio de Redes oblicuas y queda probada la suficiencia.

## 5. Necesidad y supresión de aristas

Dado un certificado, tome la red del §5 de Redes oblicuas sobre sus sitios.
Es no vacía en sitios porque la serie incluye el término constante.
Toda arista interna tiene al menos un extremo interior.
Guarde las tres esquinas del triángulo y todos los vértices ya elegidos en el borde.
Tome las masas de las caras y aristas del §1 de aquella nota.
Su perfil es el pedido por (1).

En una incidencia de una cara $F$ y una arista $e$ se tiene $d_e\le M_F$ por comparación de mínimos.
Si hay igualdad para una arista interna, las etiquetas son iguales coordenada a coordenada.
Suprima esa arista.

En efecto, si desde el sitio $v$ la arista suprimida daba un descenso en la coordenada $i$, su etiqueta tiene en las otras dos coordenadas los valores respectivos de $v$.
La otra arista incidente de esa cara en $v$ da también un descenso en $i$, porque su otro extremo domina la etiqueta común.
Así se conservan todos los descensos.
Como en Redes oblicuas, §5, los caminos al borde aseguran que las caras tienen contorno simple, y los tres sectores aseguran la convexidad.
La cara fusionada tiene la etiqueta de la vecina, pues esta última es menor o igual que la de la arista suprimida.
Desaparecen del perfil una cara y una arista de la misma masa.
Repita hasta tener todas las desigualdades estrictas.
Se usaron a lo sumo $3h$ aristas internas desde el comienzo.

Elija los tres arcos a partir de $(n,0)$ en el orden ya indicado.
Para cada desplazamiento de lado defina
$$
       x=\max(0,-\Delta X,\Delta Y),\qquad y=x-\Delta Y,\qquad z=x+\Delta X.
$$
Estas cantidades son enteras, tienen mínimo cero y máximo igual a la masa de la arista.
Al invertir el sentido se obtiene la terna complementaria.
Los lados del borde envían su longitud en el único color del arco correspondiente.
En cada cara la suma en cada color es la masa por el cálculo del §4 y el cierre de la cara.
Tenemos los tres repartos y por ello (2).
Esto concluye la necesidad. $\square$

## 6. Unicidad y obstrucción a los ciclos

**Corolario candidato a mano.**
Con los datos del teorema fijados, los tres repartos, si existen, son únicos aun admitiendo cantidades reales.
Las posiciones de los vértices se obtienen sin conocer las ternas de los flujos.

En efecto, fije $i$ y asigne a todas las aristas del disco las longitudes $d_e$, incluso a las del borde.
Para una solución entera, la coordenada $i$ de cualquier vértice es su distancia en el grafo al conjunto de vértices del lado $x_i=0$ del triángulo.
La correspondencia de lados y arcos está fijada por el §2.
Toda arista cambia la coordenada en a lo sumo su longitud.
Por otra parte los descensos sucesivos que garantiza Redes oblicuas alcanzan el lado y disminuyen la coordenada en la longitud exacta de cada arista.
Para un vértice del borde sirve también el recorrido por el borde hacia ese lado.
Así las posiciones están determinadas y con ellas las ternas, por el §5.

La demostración se aplica tras dilatar todos los datos por un entero común para cualquier solución racional.
Las distancias se dilatan en la misma proporción.
Si hubiera soluciones reales distintas también habría soluciones racionales distintas, pues el conjunto de soluciones es un politopo definido sobre los racionales.
Esto prueba la unicidad.

En particular para cualquier color el grafo dual de las aristas internas que envían una cantidad estrictamente positiva a ambas caras no tiene ciclos.
En un ciclo se podría transferir una misma cantidad pequeña de ese color en sentido circular sin cambiar los totales.
Tampoco puede haber un ciclo orientado si se dirige una arista de una cara a la otra siempre que la primera reciba una cantidad positiva del color elegido.
Aquí se consideran ciclos que usan aristas distintas.

## 7. Controles ilustrativos

El [programa](control_flujos_de_caras.py) requiere Python 3.10 o posterior y se ensayó con NetworkX 3.6.1.
Importa la construcción de [Redes oblicuas](control_redes_oblicuas.py).
Los resultados están en el [registro](flujos_de_caras.log).
Las pruebas de los §§1 a 6 son a mano.

- Se comprobó (5) y la cota (6) por recuento de ternas en 500 caminos cerrados, admitiendo repeticiones, aristas nulas y cruces.
- Para cada conjunto no vacío de sitios de masa de tres a seis se construyó una red, se suprimieron las aristas del §5 y se calcularon las tres soluciones por flujo máximo.
  Se compararon con las ternas de los lados y se reconstruyeron todas las coordenadas por distancias.
  Son 1094 discos con un orden de desempate por conjunto.
- Se hicieron los mismos controles para 168 ejemplos de uniformes de rango tres con tres a nueve puntos y pesos de uno a doce.
  Los sitios usan los tres intervalos no vacíos obtenidos al cortar la lista de pesos en dos posiciones.
  Se contrastó el perfil con el matroidal contando las parejas.
