# Una cantidad arbitraria de centros y un núcleo de pesos cercanos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $Q$ uniforme de rango tres con pesos enteros positivos, de mínimo $l$, máximo $B$ y masa $D$. Hay además una cantidad arbitraria de puntos llamados centros. Cada recta de al menos tres puntos es una terna con un centro y dos puntos de $Q$. El centro $p$ da así un emparejamiento $M_p$ sobre $Q$. El peso de $p$ es $a_p$. Escribimos $\Delta=B-l$.

**Teorema.** La serie del dual de la expansión se realiza por un ideal puro en tres variables en cualquiera de los siguientes casos.

1. Todos los emparejamientos son perfectos y $a_p\ge4\Delta$ para cada centro.
2. La cantidad de puntos de $Q$ es par y $a_p\ge B+4\Delta$ para cada centro.
3. La cantidad de puntos de $Q$ es impar y $a_p\ge B+5\Delta$ para cada centro.

Los pesos individuales en $Q$ y en los centros pueden ser todos distintos. Se permiten emparejamientos vacíos en los casos 2 y 3. En los casos 1 y 2 se puede exceptuar un centro arbitrario de la cota de peso. En §4 damos otras variantes.

Por ejemplo, se pueden usar todos los pares de un núcleo par, repartidos en emparejamientos perfectos. Si los pesos del núcleo están entre $100$ y $110$, basta peso $40$ en cada centro salvo uno. No hace falta que los centros sean más pesados que el núcleo.

La prueba trabaja sobre un solo eje. Cada centro ya insertado queda en uno de los dos extremos de la lista de grupos del núcleo. El lado se alterna. Esto permite comparar filas consecutivas usando solo desviaciones en un sentido por fila.

## 2. Ordenar las masas alrededor de la media

Si $k$ números reales tienen media $\mu$ y la diferencia entre el mayor y el menor es $h$, se pueden ordenar de modo que todas sus sumas parciales $S_j$ satisfagan
$$
 0\le S_j-j\mu\le h .
$$
En efecto, restamos $\mu$ a los números. Si hay positivos y negativos pendientes, tomamos un positivo que quepa sin superar $h$. Si ninguno cabe, podemos tomar un negativo. Un positivo $d$ que desborde desde la suma $s$ cumple $d>h-s$, de modo que todo negativo es mayor que $-s$. Cuando solo queda un signo basta cualquier orden porque se termina en cero. Los ceros se ponen donde se quiera. Al invertir la lista original obtenemos también la variante con $-h\le S_j-j\mu\le0$. Usaremos las dos variantes y llamaremos alta a la primera y baja a la segunda.

Ordenamos los centros para que el primero use una lista baja, el segundo una alta y así sucesivamente. Para cada centro se hará una lista sobre $Q$, primero con parejas adicionales y después con las reales.

**Cantidad par.** Completamos cada emparejamiento a uno perfecto emparejando las letras sueltas como se quiera. El número $k=|Q|/2$ de parejas es el mismo en todas las listas, y la media es $D/k$. Sus pesos están en $[2l,2B]$. Por el argumento anterior se pueden ordenar independientemente. Sean $L_j,A_j$ los cortes después de $j$ parejas en una lista baja y una alta, respectivamente. Para cualquier comparación entre ambas se tiene
$$
 0\le A_j-L_j\le4\Delta\qquad(0\le j\le k).
 \tag{1}
$$

**Cantidad impar.** En cada centro distinguimos una letra suelta y completamos en las demás letras un emparejamiento perfecto. Llamamos $s_p$ al peso de la letra distinguida. Para $r$ centros, asignamos los $\lceil r/2\rceil$ pesos $s_p$ menores a las posiciones bajas y los restantes a las altas. Así la letra distinguida de una lista alta pesa al menos lo que la de cualquier lista baja. Va al principio de su lista.

Ponemos $k=(|Q|-1)/2$ y usamos el orden de §2 sobre las $k$ parejas, con la media que corresponda. Los cortes $L_j,A_j$ se toman después de la letra distinguida y $j$ parejas. Si los pesos distinguidos son $s_L,s_A$, las referencias para esos dos cortes son respectivamente
$$
 s_L+j(D-s_L)/k,\qquad s_A+j(D-s_A)/k .
$$
La diferencia de las referencias es $(1-j/k)(s_A-s_L)$, entre cero y $\Delta$. Por tanto
$$
 0\le A_j-L_j\le5\Delta\qquad(0\le j\le k).
 \tag{2}
$$
Se puede incluir por separado el corte cero, común a ambas listas.

## 3. Recuperar las parejas reales y apilar

Deshacemos todas las parejas añadidas. Se conservan los cortes anteriores y cada corte nuevo está dentro de una pareja que se abrió. Sea $F$ la lista baja real y $G$ la alta real de dos centros consecutivos. Escribamos $C=4\Delta$ en (1) y $C=5\Delta$ en (2).

Para cada corte de $F$ hay uno de $G$ entre él y él más $C+B$. Si es un corte ya presente antes de abrir las parejas, basta el de igual índice con aumento de a lo sumo $C$. Para un corte interior nuevo usamos el final de su pareja completada y después el corte de igual índice en $G$. El primer aumento es de a lo sumo $B$.

A la inversa, para cada corte de $G$ hay uno de $F$ entre él menos $C+B$ y él. Si es un corte interior nuevo usamos el comienzo de su pareja completada y después el corte correspondiente en $F$. Sin aperturas en ninguna lista alcanza $C$ en ambos sentidos.

Insertamos ahora los centros en el orden indicado. Al insertar un punto de peso $a$, hacemos una losa de espesor $a$ con la escalera de su contracción sobre los puntos anteriores. Trasladamos en $a$ por el mismo eje el ideal anterior. Basta que la proyección del ideal anterior quepa en esa escalera. La fórmula por soportes da la serie y las esquinas al final de cada espesor tienen el grado total requerido, como en [CUATRO_CENTROS_PONDERADOS, §3](CUATRO_CENTROS_PONDERADOS.md). Después de insertar el punto su escalera es exactamente la proyección del nuevo ideal.

Para el primer centro usamos su lista real sobre $Q$. Hay un ideal del uniforme con la proyección necesaria. Abrimos todas las parejas reales para obtener una palabra y aplicamos [REDUCCION_PESOS, §5](REDUCCION_PESOS.md). En efecto, una caja de esa construcción requiere un corte entre dos cortes distintos de la palabra. Las parejas disjuntas no borran dos cortes consecutivos.

En cada paso posterior la lista del centro anterior es de la forma
$$
 (P,\ F_{\rm anterior},\ S),
$$
donde $P,S$ son listas de centros aun más antiguos y $F_{\rm anterior}$ su lista sobre el núcleo. El peso del centro anterior es $a$. Para la transición de baja a alta usamos la nueva lista
$$
 (P,\ G,\ a,\ S).
$$
En la transición de alta a baja usamos
$$
 (P,\ a,\ F,\ S).
$$
Todas las letras de centros son sueltas porque una recta de dos centros no contiene otro punto. En ambas transiciones los cortes del prefijo $P$ siguen en su lugar. Los del sufijo $S$ aparecen aumentados en $a$.

Para el núcleo en el paso de baja a alta se requiere un corte de $G$ entre el de $F$ y él más $a$. En el paso de alta a baja, el nuevo núcleo ya se desplazó en $a$. Se requiere un corte de $F$ entre el de $G$ menos $a$ y el de $G$. Son precisamente las dos comparaciones anteriores con $a\ge C+B$, o con $a\ge C$ en el caso perfecto. Cada testigo de un corte propio es propio porque la masa total aumenta en $a$. Esto prueba las inclusiones y concluye el teorema.

En los dos casos pares, el orden de los centros es libre. Podemos dejar para el final cualquiera de ellos. Su peso no se usa en las comparaciones.

## 4. Variantes y límites

Con $|Q|$ impar basta la cota de peso para todos los centros excepto el último del orden elegido en §2. Si cada emparejamiento deja suelta exactamente una letra, nunca hay aperturas y alcanza $5\Delta$ para los pesos que intervienen. Más generalmente, en una transición se necesita la suma adicional $B$ solo si la lista del **centro anterior** tiene aperturas. Los testigos siempre pertenecen a los cortes que ya existían en la lista siguiente antes de recuperar las parejas reales.

También se admite un núcleo de rango tres con la misma propiedad de proyección para el primer centro usado. En esta variante las rectas de al menos tres puntos contenidas en el núcleo pueden ser arbitrarias. Se supone dado un ideal puro de su serie que quepa en la escalera de esa primera lista real ya ordenada. Los demás pasos no usan la uniformidad.

El primer intento ponía el centro anterior siempre después del núcleo. En ese orden, un prefijo de la lista alta puede sobrepasar el correspondiente de la baja y no se llega hacia atrás al corte anterior. Por ejemplo, con pesos del núcleo $10,11,12,13$, una lista alta puede ser $(25,21)$ y la baja siguiente $(23,23)$, con emparejamientos sin parejas comunes. Si el centro anterior pesa 12 y se agrega al final, el corte 25 necesita un corte entre 25 y 37. El único corte interior de la baja es 23 y el final del núcleo es 46. Al poner 12 antes se obtiene 35. Esto descarta esa orientación fija para las listas indicadas.

El teorema presupone ternas que usan un único centro y pesos dentro de las cotas. No cubre todos los sistemas de ternas con pesos arbitrarios.

[Revisión independiente](REVISION_CENTROS_ALTERNADOS.md).

[Revisión independiente](REVISION_CENTROS_ALTERNADOS.md).

[Segunda revisión independiente](REVISION_CENTROS_ALTERNADOS_B.md).
