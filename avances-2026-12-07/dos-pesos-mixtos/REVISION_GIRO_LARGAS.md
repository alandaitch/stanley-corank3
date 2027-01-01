# Revisión independiente de cualquier último punto con rectas arbitrarias

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

**Dictamen favorable** para [Giro con rectas largas](GIRO_LARGAS.md). Trabajé a partir de [Giro en nueve](GIRO_NUEVE.md) y del enunciado a contrastar. No leí programas ni registros de sus autores. Escribí un [control independiente](rev_giro_largas.cpp) y guardé el [registro de esta revisión](rev_giro_largas.log).

## Primera ronda. Criterio geométrico y comparaciones

Rehice la proyección al elegir como coordenadas los espesores y los prefijos, en una fila cuyas letras anteriores forman $T$. Su último corte propio $P$ mide el prefijo máximo y el espesor superior llega hasta la masa de $Q\setminus T$, excluida. Ambos límites pertenecen a la misma caja de la escalera. Un prefijo $C$ de rayos de $f$ cubre por tanto la esquina cuando $P\preceq C\preceq T$. Solo se suman pesos de bloques. Las rectas largas no cambian el argumento. Una fila de un bloque no impone condición y el borrado de rango dos da una pieza vacía. Invertir todas las palabras intercambia las proyecciones por prefijo y por sufijo, pues el desplazamiento de una comparación se complementa dentro de la misma ventana.

La dominancia ordinaria compara los pesos para cualquier elección no decreciente. En la rama $a(I)\le a(J)$ el control adicional suma por separado los contadores de $A$ y $J$, y los de $B$ e $I$. Es indispensable mantener la multiplicidad de eventuales coincidencias. Si vale el segundo control, entonces $a(A)-a(B)\le a(I)-a(J)\le0$. Basta esta implicación en las ramas particulares y ninguna exclusión se fundamenta en la completitud de esa regla. El empate pertenece a ambas ramas. En ningún contador entra el peso de $f$.

## Segunda ronda. Control por familias de cortes

Se compila el control con C++17. Sin parámetros recorre de cuatro a nueve puntos.

~~~sh
clang++ -std=c++17 -O3 rev_giro_largas.cpp -o rev_giro_largas
./rev_giro_largas
~~~

Cada conjunto de letras de $Q$ tiene una máscara de ocho bits y cada familia de tales conjuntos se representa con 256 bits. Los rayos de $f$ admiten como uniones exactamente las máscaras que contienen o evitan por completo cada bloque no trivial por $f$. Se actualiza la familia de uniones al agregar rectas a la geometría. Se usan todas las listas estrictamente crecientes de opciones compatibles, ordenadas por tamaño decreciente y después por máscara creciente. Se excluye la recta de todos los puntos y la opción inicial debe tener al menos cuatro puntos. Así no se repite una familia de rectas y no se omite ninguna del rango pedido. Los puntos de las restantes rectas de dos se tratan como letras individuales.

Para formar la pila se eligen centros en orden de borrado. Dentro de cada fila se construyen los prefijos **de izquierda a derecha**, probando cada bloque disponible por su menor letra. La intersección de la recta con las letras aún disponibles da exactamente el bloque, porque los bloques que se retiraron eran disjuntos de él. En las comparaciones internas se almacenan todos los cortes propios de la fila siguiente. Para un corte propio de la fila actual ningún extremo de esa fila siguiente puede servir por positividad de los pesos.

El control evita fijar el orden de los rayos incluso en la prueba directa. Se usa una familia de elecciones disponibles que inicialmente comprende todas las uniones de rayos.

- En la prueba directa, ante cada prefijo propio $A$ de la última fila de $Q$ de centro $p$, se intersecta la familia disponible con las uniones $C$ que satisfacen $A\preceq C\preceq A\cup\{p\}$. Para el siguiente prefijo se admiten los superconjuntos de alguna de estas uniones que estén en la familia disponible. Una familia vacía corta la rama.
- En el giro, al terminar una fila no vacía de $Q$ se intersecta la familia disponible con las uniones $C$ en $[P,T]$ por dominancia. Para la fila anterior se admiten los subconjuntos de alguna de esas uniones dentro de la familia disponible.

Cada actualización conserva exactamente las elecciones que prolongan una cadena válida de los testigos anteriores. Toda cadena se convierte en el conjunto de prefijos buscado ordenando rayos por diferencias sucesivas. Para ver la necesidad bajo dominancia ordinaria, en la prueba directa se puede tomar en cada paso el mayor prefijo de rayos usado hasta ese paso. La cota superior se conserva porque los $A\cup\{p\}$ aumentan por inclusión y la inferior se conserva al agrandar el testigo. Para el giro se toma el mayor prefijo usado desde esa fila hasta el final del orden de borrado. La cota superior se conserva porque los $T$ decrecen por inclusión. Aquí sí se usa transitividad. En las dos ramas reforzadas solo se certifican resultados positivos.

## Tercera ronda. Totales y alcance de las exclusiones

En cada sistema agoté la prueba directa antes de intentar el giro, sin presupuesto de nodos en ninguno de los dos recorridos. La columna «Giro» cuenta los que fallan por dominancia directa y admiten giro por dominancia. La última columna de casos cuenta los que fallan por dominancia en ambas búsquedas. Los segundos de CPU son los del registro de la última corrida de esta revisión en un proceso, sin incluir la preparación de tablas.

| Puntos | Sistemas con recta larga | Directo | Giro | Dos ramas | CPU en segundos |
|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 | 0,000 |
| 5 | 5 | 5 | 0 | 0 | 0,000 |
| 6 | 81 | 80 | 1 | 0 | 0,000 |
| 7 | 2 793 | 2 762 | 31 | 0 | 0,000 |
| 8 | 201 461 | 199 118 | 2 343 | 0 | 0,044 |
| 9 | 28 879 413 | 28 508 190 | 371 187 | 36 | 14,725 |

En los 36 sistemas, para $a_3\le a_0+a_1$ encontré 36 soluciones con giro. Para $a_3\ge a_0+a_1$ encontré 12 directas y 24 con giro. En el registro cada línea de caso indica el tamaño, las máscaras decimales de sus rectas no ordinarias y los modos obtenidos en esas dos ramas en ese orden. La letra D significa directo y G, giro. Una repetición completa dio los mismos recuentos y las mismas listas de excepciones.

El reparto entre directo y giro en ocho y nueve puntos difiere del recorrido de la nota porque allí se permite aceptar un giro antes de agotar la prueba directa. Coinciden los totales y la cantidad que requiere la comparación adicional. Las negativas aquí indicadas conciernen solamente a las pruebas de dominancia con testigos fijos. No excluyen pilas numéricas, elecciones adaptadas ni otras construcciones de ideales.
