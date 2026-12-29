# Revisión de los conflictos de cancelación

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen en dos vueltas

Revisé [Conflictos de cancelación](CONFLICTOS_DE_CANCELACION.md) y la parte usada de [Obstrucción de árboles](OBSTRUCCION_DE_ARBOLES.md), [Flujos de caras](FLUJOS_DE_CARAS.md) y [Flujos débiles](FLUJOS_DEBILES.md). En la primera vuelta no encontré una brecha matemática. Pedí aclarar que el disco de la plantilla universal sin cancelaciones puede ser otro. Propuse el refuerzo de orden tres del §4. En la segunda vuelta comprobé ambos cambios y volví a ejecutar los programas. El argumento queda como prueba candidata a mano.

Al comparar dos ensayos se identifican las aristas paralelas individualmente. Solo para la cota con borde se mantiene el mismo disco y los tres arcos. El caso de las masas coincidentes exige de modo explícito que existan los marcados completos. La conclusión es una restricción sobre ensayos compatibles, sin implicar inexistencia de certificados individuales.

## 2. Verificación de la prueba

Para un solo ensayo de $p$, las aristas que representan puntos distintos de $p$ son pequeñas. Las cancelaciones grandes suman cero a la diferencia entre nodos y aristas, y también a la diferencia de las masas. Así, en la parte grande hay un nodo más que aristas y la masa neta es $a_p+r_p$. Cada componente consume por lo menos $a_p$ por el §3 de Obstrucción de árboles. Esto sigue valiendo si se omiten aristas pequeñas entre sus nodos. La desigualdad estricta $r_p<a_p$ impide que haya dos componentes. Se obtiene un árbol incluso con la posibilidad inicial de aristas paralelas.

Si hubiera nodos pequeños de masa mayor que $r_p$, uno de masa máxima entre los pequeños necesariamente se cancelaría. Los dos extremos de la arista emparejada serían grandes por la desigualdad estricta de incidencias. Al computar el corte sobre los grandes se descontaría más de $r_p$ adicional, contradiciendo la misma cota de Obstrucción de árboles. El corte de un solo nodo acota lo recibido en un color. Esto justifica el argumento de las salidas cuando $a_p>D r_p$.

En dos ensayos sin conflicto todo nodo común tiene la misma etiqueta grande, recta o arista. Solo $pq$ puede ser una recta común. Una cancelación común de masa máxima en el primer ensayo exigiría dos extremos comunes de masa estrictamente mayor en ese ensayo. Ninguno podría ser de cancelación, pero hay a lo sumo un nodo de recta. Se excluyen así todas las cancelaciones comunes. La primera cláusula de conflicto garantiza el encuentro en $pq$ incluso si cambian los dibujos planos. Con disco y arcos fijos, la separación por un árbol mínimo con tres salidas garantiza el encuentro por sí sola. Si se usa una misma salida se pueden dibujar terminales vecinos sobre ella desde su nodo común.

Al contraer dentro de cada árbol solo se eliminan nodos exclusivos. La operación no une dos nodos compartidos. Cada arista queda en un único árbol, pues dos árboles se tocan solo en un nodo. Dos árboles tampoco pueden producir aristas paralelas. La unión es conexa y simple. Esto da la desigualdad de Euler y, manteniendo el borde, la del §5 de Obstrucción de árboles. El último paso hacia una plantilla universal usa su §4 y puede modificar el disco.

Para la cota de conflictos, seleccionar un mínimo local en un orden total no selecciona vecinos entre sí. La esperanza es la suma de los recíprocos de los grados aumentados en uno. Cauchy da la segunda cota. Si las posiciones de rectas son fijas, todas las apariciones de conflictos se cuentan por los cambios de pareja de un nodo grande común. Contar más de un testigo de la misma pareja solo aumenta el total. Esto comprueba el sentido de (7).

## 3. Refuerzo para órdenes tres y cuatro

Con los tres arcos fijos y el supuesto fuerte de pesos, si hay $k=3q+1$ puntos sin conflictos, la desigualdad de borde implica
$$
 3\rho\le 3m-q(3q+1)-2v_1=2q+3-2v_1.
$$
Para $q=3,4$ se sigue $\rho\le3$. Dos rectas cubren a lo sumo $2q+1$ puntos. Tres cubren $3q+1$ solo cuando son concurrentes. En ese caso los restantes $q-2$ miembros del haz tienen un único punto de la selección. De la cota anterior resulta $9\le2q+3-2(q-2)=7$, imposible. Todo subconjunto mayor también contiene un subconjunto de ese tamaño. Por tanto se puede usar $K=3q$ en esos dos órdenes. Quitando un extremo elegido por arista en el grafo de conflictos se eliminan todos los conflictos. Esto da $C\ge m-K$, de donde $C\ge4$ para $q=3$ y $C\ge9$ para $q=4$.

## 4. Control independiente

Escribí [prueba.py](revision_conflictos_de_cancelacion/prueba.py) antes de abrir el programa del autor. Usé Python 3.12.16 sin dependencias externas. El [registro](revision_conflictos_de_cancelacion/prueba.log) se reproduce con las aserciones activas.

~~~sh
python3 -B revision_conflictos_de_cancelacion/prueba.py
~~~

El control genera los planos de órdenes dos y tres con conjuntos de diferencias cíclicos. Reconstruye las rectas de cada restricción desde sus parejas y calcula la cobertura mínima exacta por búsqueda en anchura. Las cantidades de la tabla que pasan las desigualdades son solo filtros necesarios.

| Orden | Restricciones de rango tres | Pasan (2) | Pasan (4) | Tamaño máximo que pasa (4) |
|---:|---:|---:|---:|---:|
| 2 | 92 | 92 | 91 | 6 |
| 3 | 8035 | 8021 | 7657 | 9 |

Se verificaron asimismo los valores de las cotas numéricas originales para $2\le q\le10000$ como cuentas enteras, sin suponer la existencia de todos esos planos.

En el ejemplo de Fano, rotulé las filas de Flujos débiles por $X,BC,DEF,GH,IJK,LMN$. Las identificaciones son $D=G$, $F=H$ e $I=L$. Escribí directamente el grafo de once nodos y dieciocho aristas. El control verifica la lista orientada de caras, el orden de las salidas, los cortes de los tres colores y la cota por el nodo mayor en los 2048 subconjuntos. Todo corte no trivial con el exterior tiene al menos tres aristas. Construye siete marcados completos con el mismo grafo, incluidas las cuatro cancelaciones. De las 21 parejas, en las 21 hay discrepancias de etiquetas y en ocho cambia también la posición de la recta compartida con el orden elegido.

Después de cerrar el control independiente ejecuté el programa del autor. Su salida coincide con el registro entregado. Los dos controles usan construcciones distintas de los planos y del grafo de Fano.
