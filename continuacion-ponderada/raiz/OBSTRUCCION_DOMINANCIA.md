# Un contraejemplo de diez puntos a la Conjetura B

**Teorema asistido por computadora.** La Conjetura B de RESULTADO.md, sección 8, es falsa.
Un ejemplo tiene diez puntos. Otro usa todo el plano proyectivo ternario.

**Configuración.** Numeremos desde cero los vectores proyectivos de tres coordenadas sobre $\mathbf F_3$.
Usamos orden lexicográfico con $0<1<2$ y primera coordenada no nula igual a uno.
Las rectas son los núcleos de las formas lineales no nulas.
Dos puntos distintos determinan un plano vectorial, por lo tanto una única recta proyectiva.
Retengamos los puntos de la primera fila.
La segunda fila da otro ejemplo, con todos los puntos.
Cada fila ordena sus propios puntos desde el más pesado.

| Espacio | Etiquetas en orden descendente |
|---|---|
| Restricción | 12, 2, 8, 11, 1, 6, 10, 9, 5, 3 |
| Plano completo | 12, 2, 0, 8, 11, 1, 6, 10, 7, 9, 5, 4, 3 |

**Prueba.** Un corte anterior divide el conjunto actual $Q$ en $a$ y $Q\setminus a$.
El próximo centro $q$ deja el conjunto $R=Q\setminus\{q\}$.
Un corte nuevo lo divide en $b$ y $R\setminus b$.
Para cada prefijo $P$ del orden exigimos las dos dominancias de la definición original.
Para los cortes inferiores exigimos $|a\cap P|\ge |b\cap P|$.
Para sus complementos exigimos $|(Q\setminus a)\cap P|\ge |(R\setminus b)\cap P|$.
Estas dos condiciones equivalen a
$$0\le |a\cap P|-|b\cap P|\le {\bf1}_{q\in P}.$$

Un estado guarda el conjunto restante y todos los cortes de la última fila.
Inicialmente permitimos cualquier centro y cualquier permutación de sus grupos de rectas.
Después ensayamos todas las elecciones análogas dentro del conjunto restante.
Aceptamos una elección cuando cada corte nuevo admite algún corte anterior compatible.
El corte anterior elegido puede depender del corte nuevo.
La condición sólo utiliza el estado actual. Por inducción quedan exactamente todos los estados alcanzables.
Si alguna eliminación deja un conjunto colineal, existe una pila completa.
En estas instancias ninguna eliminación aceptada llega a dejar cuatro puntos o menos.
Toda recta tiene como máximo cuatro puntos.

| Espacio | Un centro | Dos centros | Tres centros | Cuatro centros |
|---|---:|---:|---:|---:|
| Diez puntos | 240 | 56 | 14 | 0 |
| Trece puntos | 312 | 54 | 14 | 0 |

Las cuentas agrupan estados idénticos. La columna final vacía prueba ambos contraejemplos. □

**Control.** [El enumerador por niveles](obstruccion_dominancia.py) imprime también las incidencias de ambas restricciones.
[Su registro](obstruccion_dominancia.log) distingue transiciones y estados.
[Otra implementación](../geometry/rev_conjetura_b.py) separa los posibles centros iniciales del plano completo.
[Su registro](../geometry/rev_conjetura_b.log) contiene también una pila para pesos concretos $13,12,\ldots,1$.
[La búsqueda independiente en C++](../hall/ordenes_menores.cpp) compara directamente ambos lados del corte.
[El registro para diez puntos](../hall/orden_menor_10.log) reproduce el mismo ejemplo.

**Alcance.** B pedía una pila con dominancia para cada orden.
La Conjetura A permite elegir una pila según los valores numéricos.
La conjetura de Stanley permite cualquier ideal puro que reproduzca el vector.
La obstrucción encontrada afecta únicamente la condición adicional de B.

Once pilas cubren todos los pesos del orden indicado para trece puntos. [Certificado entero](../geometry/CONO_PG13.md)
