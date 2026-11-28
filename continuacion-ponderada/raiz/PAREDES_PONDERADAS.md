# Tres paredes para un núcleo de pesos arbitrarios

Retengamos la notación del [pegado cúbico](CUBO.md).
El núcleo $Q$ tiene rango tres y sus pesos son enteros positivos arbitrarios.
Sea $B$ una base exterior al núcleo. Denotemos por $g_{ij}$ el peso del núcleo sobre $ij$.
Sea $E_i$ una escalera de la contracción por $i$ en los puntos del núcleo.
En $E_i$, llamemos $c_{ij}$ al peso del grupo extremo que limita el eje restante $k$.
Precisamente, el mayor exponente del eje $k$ es $W-c_{ij}-1$.

**Lema.** Para toda pareja, supongamos $c_{ij},c_{ji}\ge g_{ij}$.
Cuando $g_{ij}>0$, pidamos además $\min(c_{ij},c_{ji})=g_{ij}$.
Sea $I$ un ideal puro del núcleo que cabe simultáneamente en las tres paredes por proyección.
Entonces los tres puntos de $B$ admiten multiplicidades positivas independientes y arbitrarias.

**Prueba.** En la descomposición cúbica usemos $I$, las tres escaleras y los tres intervalos.
El intervalo sobre el eje $k$ tiene longitud $W-g_{ij}$.
La primera desigualdad garantiza la inclusión de las dos proyecciones unidimensionales.
Si $g_{ij}>0$, una escalera alcanza exactamente el extremo de ese intervalo.
Su punto terminal deja entonces de ser maximal al pasar a esa escalera.
Si $g_{ij}=0$, el candidato maximal ya tiene el grado requerido.
Las restantes inclusiones y grados son los del pegado cúbico.
Su identidad polinómica vale para pesos arbitrarios del núcleo, contando soportes generadores.
La unión es por tanto un ideal puro con el polinomio requerido. □

En particular, un grupo extremo puede proceder de otra recta que dé el mismo peso.
También puede pesar estrictamente más cuando su vecina proporciona la igualdad necesaria.

**Tres familias concretas.** En $PG(2,3)$ tomemos $B=(0,1,4)$ con la numeración proyectiva lexicográfica.
Las tres líneas del registro paredes_arbitrarias.log contienen listas distintas de pesos para el núcleo.
En cada una aparecen 18 maximales del núcleo y las tres composiciones.
Los pesos anotados en $B$ son marcadores; pueden reemplazarse por cualquier valor positivo.
El control independiente rev_paredes_pg.py verifica los pesos extremos, las proyecciones y cada coeficiente requerido.
La validez para todos los reemplazos sigue del lema.
Una familia más amplia aparece en [las plantillas para cuatro puntos](../geometry/CUATRO_PG3.md).

**Obstrucción a fijar los extremos.** En Fano, para una base prescrita, fijarlos por incidencia puede impedir el pegado.
El programa cubo_fano.py comprueba las 66 parejas posibles en un ejemplo.
Ninguna alcanza el volumen requerido. Otro programa confirmó la cuenta sin SAT.
El mismo ejemplo satisface el lema relajado. extremos_libres.py construye el núcleo como un producto.
La [prueba geométrica independiente](../local/OBSTRUCCION_BASE_FANO.md) extiende la obstrucción a un cono abierto.
