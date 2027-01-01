# Cualquier último punto hasta nueve con rectas arbitrarias

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Sea $N$ un matroide simple de rango tres con $n\le9$ puntos y pesos enteros positivos arbitrarios. Sea $f$ cualquier punto. Ordenamos los otros puntos por peso no decreciente $a_0\le\cdots\le a_{n-2}$ y llamamos $n-1$ a $f$, sin condición sobre su peso.

**Teorema asistido por cómputo.** Hay una pila real del borrado $Q=N\setminus f$ cuya proyección sobre dos coordenadas cabe en la escalera de los rayos de $f$. Basta el orden indicado de los pesos para elegir todas las palabras y todos los testigos de comparación, salvo en 36 sistemas rotulados de nueve puntos. En esos 36 basta añadir el signo de
$$
 a_3-a_0-a_1. \tag{1}
$$
Se permite cualquiera de las dos ramas en el empate.

Se resuelve así la inserción de cualquier $f$ de peso libre con a lo sumo un cambio del eje de apilamiento, reservado para el último paso. La [prueba geométrica para ternas](GIRO_NUEVE.md) usa únicamente las masas de los bloques y por tanto sirve con rectas arbitrarias. Basta combinar el ideal de $Q$ trasladado con una losa de la escalera de $f$. Si $Q$ tiene rango dos, su ideal es vacío.

La conclusión de Stanley hasta nueve puntos simplificados ya figura en la [raíz, Teorema 2](../../RESULTADO.md), y hasta diez en [Diez clases](../../avances-2026-11-30/diez-clases/RESULTADO.md). Aquí el punto final se prescribe libremente. La [Conjetura C sobre todo el orden y tres ejes](../../continuacion-ponderada/raiz/OBSTRUCCION_C.md) y la [hipótesis FC para un único eje](TRES_BANDAS.md) son falsas. No se deduce ninguna de ellas de esta afirmación.

## 2. El orden de los rayos se puede elegir al final

Usamos $A\preceq B$ para la dominancia en cada cola de índices como en [Giro en nueve, §2](GIRO_NUEVE.md). Para el argumento de este apartado puede usarse cualquier relación transitiva que extienda la inclusión y garantice la desigualdad de masas. En las dos ramas de (1) se puede utilizar el orden de masas válido simultáneamente para todos los pesos de la rama.

En el paso sin giro, para cada corte propio $A$ de la fila de $p$ se exige un corte $B$ de la siguiente con $A\preceq B\preceq A\cup\{p\}$. Esto incluye el paso a $f$. Con giro se mantienen todas las comparaciones internas de $Q$. Para recibir a $f$ ahora se considera en cada fila de $Q$ con al menos dos bloques el conjunto $T$ de sus letras y el último corte propio $P$. Para la proyección por espesores y prefijos se pide un prefijo de rayos de unión $C$ con
$$
 P\preceq C\preceq T . \tag{2}
$$

**Lema.** En orden de borrado basta elegir uniones de rayos que cumplan (2), con cada unión contenida en la anterior. Entre las elecciones válidas en una fila basta considerar las maximales por inclusión dentro de la unión recibida.

**Prueba.** Si se da una lista de rayos, al recorrer las filas en orden de borrado los conjuntos $T$ disminuyen. Si para una fila posterior se usa un prefijo más largo, su unión también estaba dominada por el $T$ anterior. Alargar el prefijo anterior hasta esa unión conserva además la cota inferior de (2). Podemos reemplazar cada prefijo por el más largo entre el suyo y todos los posteriores. Resulta una cadena decreciente por inclusión.

A la inversa, ante una cadena decreciente ordenamos primero los rayos de la unión más pequeña y luego las diferencias sucesivas hasta la más grande, completando con los demás. Todas las uniones elegidas son prefijos. En cada fila una unión mayor admisible dentro de la recibida deja disponibles todas las continuaciones de una unión menor. Las filas sin cortes propios no restringen la elección. Esto prueba el lema. $\square$

El lema no necesita que los rayos tengan tamaño acotado. Evita ensayar por separado todos sus órdenes. En el código las uniones candidatas se enumeran de mayor a menor cardinalidad, manteniendo solo las no contenidas en alguna ya considerada.

## 3. La única comparación adicional

Se identifican las letras con sus conjuntos unitarios. En la rama de la desigualdad $a(I)\le a(J)$ con $(I,J)=(\{3\},\{0,1\})$ o con los papeles invertidos se acepta $A\preceq B$ o bien, para toda cola $E$,
$$
 |A\cap E|+|J\cap E|\le |B\cap E|+|I\cap E| . \tag{3}
$$
Las sumas son con multiplicidades, incluso si alguna letra pertenece a ambos sumandos. De (3) se sigue
$$
 a(A)+a(J)\le a(B)+a(I),
$$
sumando contra los incrementos no negativos de los pesos. Por tanto $a(A)\le a(B)$ en esa rama. Esta regla es suficiente y no se requiere que reconozca todas las desigualdades válidas. Para la suficiencia de la búsqueda bastan los testigos encontrados. La afirmación negativa sobre dominancia se comprueba únicamente con la relación ordinaria, para la que el lema es exacto.

## 4. Cómputo y límites

[Control en C++17](control_giro_largas.cpp) y [registro](control_giro_largas.log). No se necesitan archivos de entrada.

~~~sh
clang++ -std=c++17 -O3 control_giro_largas.cpp -o giro_largas
./giro_largas
~~~

Se enumeran las familias de rectas de tamaño al menos tres y menor que $n$, sin repetir pares. Los pares restantes determinan rectas ordinarias. La lista de opciones empieza por las rectas más largas, con desempate por máscara creciente. Se agregan opciones solo después de la última usada. Se exige que la primera recta tenga al menos cuatro puntos, pues las familias restantes ya se cubren en [Giro en nueve](GIRO_NUEVE.md). Una recta que contuviera a todos los puntos daría rango dos y queda excluida.

En cada sistema, la búsqueda elige hacia atrás los centros y dentro de cada fila retira bloques del final al principio. El bloque de una letra es su recta con el centro intersectada con las letras aún disponibles. Si el par es ordinario se toma la letra sola. Se prueba una vez cada bloque mediante su letra de mayor índice. Cada corte creado se contrasta con la fila siguiente ya fijada. Se llega hasta que quedan solo dos letras. Con giro se empieza en $Q$, aplicando (2) al primer corte propio que se crea en cada fila, es decir, el último de izquierda a derecha.

Para priorizar búsquedas cortas se ensaya primero el método directo con presupuesto de 500 llamadas a la formación de filas y luego el giro con 5000. Si ambos ensayos fallan se repiten **sin presupuesto** el directo y luego el giro. Por tanto las cantidades de la segunda y tercera columna de resultados positivos dependen de esta elección de recorrido. Solo el paso a (1) indica fracaso de las dos pruebas ordinarias de dominancia. Las dos direcciones posibles del giro se equivalen por inversión de todas las filas, como en [Plano afín, §2](AG_ORDENES.md).

| Puntos | Con rectas largas | Directo elegido | Giro elegido | Requieren partición |
|---:|---:|---:|---:|---:|
| 5 | 5 | 5 | 0 | 0 |
| 6 | 81 | 80 | 1 | 0 |
| 7 | 2 793 | 2 762 | 31 | 0 |
| 8 | 201 461 | 198 951 | 2 510 | 0 |
| 9 | 28 879 413 | 27 919 073 | 960 304 | 36 |

En los 36 casos se vuelven a buscar las pilas de las dos ramas por separado. El registro lista las rectas de tres o más puntos en cada sistema excepcional y los dos testigos. Se lee «3<=01» para la primera rama y «01<=3» para la segunda. Tras el modo de solución aparecen las filas en orden de borrado. Cada fila identifica el centro antes de los dos puntos, luego los conjuntos de letras de sus cortes propios en orden creciente separados por puntos y, tras la barra cuando hay giro y cortes propios, el conjunto $C$ de (2). Los dos puntos iniciales de inserción que faltan pueden tomarse en cualquier orden. El orden de los rayos se recupera del lema.

Se cubren en total $21\,286\,940+28\,879\,413=50\,166\,353$ sistemas de nueve puntos al reunir los dos recorridos. La excepción se refiere a la existencia de testigos fijos por dominancia en estas proyecciones de una pila real de $Q$. No impide otro certificado que sirva para el orden completo de pesos.

[Revisión independiente](REVISION_GIRO_LARGAS.md). El segundo recorrido clasifica exactamente las 371 187 geometrías rotuladas de nueve puntos con rectas largas que precisan el cambio de eje entre las que admiten dominancia.
