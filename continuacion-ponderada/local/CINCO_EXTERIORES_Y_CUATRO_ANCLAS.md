# Cinco clases exteriores y hasta cuatro anclas sobre una recta

**Teorema.** Sea $A$ una recta del dual simplificado.
Fuera de $A$ hay cinco clases, con incidencias y pesos arbitrarios.
Un ancla efectiva pertenece a $A$ y a una recta determinada por dos exteriores.
Supongamos que existen hasta cuatro anclas efectivas.
Las demás clases de $A$ pueden ser arbitrariamente numerosas.
Todas las multiplicidades positivas son independientes.
Entonces el dual ponderado admite una realización pura.

**Demostración.** Si $|A|<4$, hay hasta ocho clases simplificadas.
Aplica el [corolario para hasta nueve clases](NUEVE_CON_CUATRO_COLINEALES.md).
En adelante, conservemos cuatro clases de $A$, incluyendo todas las anclas efectivas.
Llamemos $A_0$ a esas cuatro y $F$ a las clases retiradas.
Cada punto retirado solamente forma rectas ordinarias con los cinco exteriores.
En particular, las únicas rectas largas que pueden contenerlo están en $A$.

Numeremos los exteriores por pesos no crecientes.
El mismo catálogo de 12.338 incidencias describe el núcleo con $A_0$.
Usamos tres posibilidades de prolongación.

**Primera posibilidad.** La pila del núcleo empieza con la recta $A_0$.
Añadimos $F$ directamente a esa semilla colineal.
En todas las contracciones siguientes, las nuevas clases forman grupos individuales.
Los situamos al principio, en el mismo orden, en todas las filas.
Todo corte nuevo de ese tramo coincide en ambas filas consecutivas.
Los anteriores se trasladan por la misma masa $w(F)$.
La nueva frontera de ambos tramos coincide también.
Por tanto, las ventanas certificadas siguen siendo válidas.

**Segunda posibilidad.** El último centro incorporado pertenece a $A_0$.
Agreguemos un punto $f\in F$.
Su grupo sobre $A$ reúne todos los puntos anteriores de $A$.
Los grupos sobre los exteriores son individuales.
En la última fila anterior aumentamos el grupo sobre $A$ con el centro recién incorporado.
Dicho grupo existe, pues $A_0$ tenía cuatro puntos.
Refinamos todos los grupos exteriores en puntos individuales.
Cada corte antiguo permanece fijo o aumenta exactamente por el peso del centro anterior.
Por tanto, las ventanas necesarias vuelven a cumplirse.
La nueva última clase pertenece a $A$.
Podemos repetir la operación para los demás puntos de $F$.

**Tercera posibilidad.** Tomemos una pila del núcleo, en dirección $Z$.
Sea $W$ el peso total de sus nueve clases.
Necesitamos colocar el primer $f$ en una dirección transversal.
Su contracción tiene seis grupos conocidos.
Uno es $A_0$ y los otros cinco son los exteriores individuales.

Consideremos cualquier fila histórica, con conjunto previo $S$.
Escribamos $c$ para su último corte propio.
Su mayor ancho horizontal en la primera coordenada vale $w(c)$.
Al finalizar la pila, la losa de esa fila alcanza altura $W-w(S)$.
En efecto, su espesor propio y los posteriores suman exactamente esa cantidad.
Su proyección en el plano correspondiente cabe en el rectángulo
$$[0,w(c))\times[0,W-w(S)).$$
Para contenerlo basta un corte $d$ de los seis grupos con
$$w(c)\le w(d)\le w(S).$$
Las cajas generadas por todas las filas agotan el ideal.
Luego esas condiciones para cada fila permiten incorporar $f$ en el otro eje.
Su peso es libre porque sólo fija el espesor añadido.

Ahora la proyección del ideal queda dentro de la escalera de $f$.
Para el siguiente punto de $F$, aumentamos únicamente el grupo sobre $A$.
Conservamos todo el orden de grupos.
Cada corte antiguo sigue fijo o se traslada por el peso de $f$.
Así podemos incorporar los restantes en la misma dirección transversal.

**Certificación finita.** El [catálogo ampliado](recta_nueve_prolongable.cert.gz) incluye estas tres posibilidades.
En cada fila `S` o `T`, el verificador exige la primera o segunda posibilidad.
Las filas `P` registran además los cinco cortes propios de la contracción transversal.
Se comprueba que sus diferencias formen precisamente los seis grupos prescritos.
Para cada fila histórica exige también la ventana $[w(c),w(S)]$.
La comparación usa los indicadores de prefijos de los pesos ordenados.
La prueba de suficiencia figura en el [teorema de nueve clases](NUEVE_CON_CUATRO_COLINEALES.md).

Los 24 certificados transversales distintos cubren los 62 conos que faltaban.
Los pesos de $F$ nunca intervienen en esos controles.
Quedan probadas todas las multiplicidades. □

**Control independiente.** El lector reconstruyó las incidencias y las 26.309 pilas.
Comprobó 358.421 ventanas y 37.310.112 combinaciones de incidencia y orden total.
[Verificador](../geometry/rev_nueve_colineales.cpp) y [registro](../geometry/rev_nueve_prolongable.log).

Desde este directorio, ejecutar

```sh
g++ -O3 -std=c++17 ../geometry/rev_nueve_colineales.cpp -o /tmp/verificar-recta-prolongable
gzip -dc recta_nueve_prolongable.cert.gz | /tmp/verificar-recta-prolongable extend
```

Para regenerar candidatos desde los archivos fuente, ejecutar `bash reproducir_recta_prolongable.sh`.
