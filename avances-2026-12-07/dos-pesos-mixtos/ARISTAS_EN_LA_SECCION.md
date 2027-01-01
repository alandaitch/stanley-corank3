# Ternas de dos centros en la sección de pegado

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Un caso sin restricción en el número de pesos

Sea $N$ simple de rango tres con pesos enteros positivos, sobre dos conjuntos disjuntos no vacíos $T,Q$. Llamamos centros a los puntos de $T$. Una recta mixta es una recta de al menos tres puntos que toca ambos conjuntos. El vector considerado es el del dual de la expansión.

**Teorema.** Supongamos que todas las rectas mixtas son ternas con dos centros, que ningún centro participa dos veces y que se cumplen las condiciones siguientes.

1. $Q$ tiene la condición de proyección de [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), incluida la posibilidad de rango menor que tres. Basta, por ejemplo, que $Q$ sea uniforme, sin límite de puntos ni de pesos. Otras opciones son las de §3 de esa nota.
2. Los centros pesan al menos el mayor peso de los puntos de $Q$ usados en las ternas mixtas, con valor cero si no las hay.
3. Vale una de las opciones siguientes para $T$.
   - Hay a lo sumo ocho centros con cualquier geometría y pesos.
   - Los centros son uniformes de rango tres.
   - El conjunto de centros cumple la condición de proyección mediante un ideal cuyos maximales tienen en la coordenada omitida anchura al menos el peso máximo $K$ de $T$. Los dos centros de cada terna mixta suman a lo sumo $K$.

Entonces el vector es una O-sucesión pura. La primera opción de 3 usa asistencia de cómputo. La tercera se aplica en particular a los centros con hasta tres pesos y rectas largas en la clase mínima de $T$, bajo la cota de suma. En la segunda opción se pueden permitir además caminos en lugar de un emparejamiento si los pesos de las marcas en cada camino se pueden leer en orden no creciente. Las marcas son las letras de $Q$ en las ternas mixtas.

La prueba transforma la necesidad de recibir las ternas entre ambos conjuntos en una sola condición de proyección sobre los centros, con las parejas indicadas **fusionadas**. Admite también rectas de un centro en los términos de §4. [Emparejamientos de centros](MATCHING_EXTERIORES.md) da una construcción para dos clases en $Q$ y sin ternas internas en $T$. [Inducción universal](INDUCCION_UNIVERSAL.md) usa una clase superior monocroma y columnas para las incidencias de tipo $(2,1)$. Usamos la sección de [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md) con un eje de inserción y suprimimos cajas justo debajo del pegado.

## 2. Criterio general

Ordenamos $T$ como $t_1,\ldots,t_n$ de pesos $a_1,\ldots,a_n$ y ponemos
$$
 P_i=\sum_{j<i}a_j,\qquad S_i=\sum_{j\ge i}a_j,\qquad A=P_i+S_i,\qquad D=w(Q).
$$
En las fórmulas que lo requieran tomamos $P_0=0$ y $S_{n+1}=0$. Se permiten rectas mixtas de un centro con cualquier número de puntos de $Q$. Las que tengan al menos dos centros deben ser ternas $t_{i-1}t_i q_i$ con $q_i\in Q$. Sea $I$ el conjunto de los índices $i$ que dan tales ternas. Para $i\in I$ usamos $u_i=w(q_i)$.

Sea $M_i$ una lista de las masas de los grupos de $Q$ por el centro $t_i$, incluidas las sueltas. La letra $q_i$ es suelta en $M_i$ y en $M_{i-1}$. Sea $e_i(z)$ el primer corte de $M_i$ estrictamente mayor que $z$, para $0\le z<D$, incluido el corte total. Usamos el siguiente criterio.

- Hay un ideal puro de la serie pedida para $Q$ cuya proyección en $(z,y)$ cabe en $E(M_1)$.
- Entre $M_{i-1}$ y $M_i$ cada corte anterior tiene uno nuevo con aumento entre cero y $a_{i-1}$. Además para $i\in I$ se pone $q_i$ al final de $M_i$ y se pide que la última parte de $M_{i-1}$ pese al menos $u_i$.
- Hay un ideal puro para $T$ de la serie pedida cuya proyección en $(x,y)$ cumple en cada franja
$$
 S_{i+1}\le x<S_i\quad\Longrightarrow\quad
 y<P_i-\mathbf1_{i\in I}a_{i-1}, \tag{1}
$$
con $a_0=0$. Se pide también $x<A$. Cuando $i-1,i\in I$, el ideal debe contener
$$
 (S_i-1,P_{i-1}-1,a_{i-1}-1). \tag{2}
$$

En rango menor que tres el ideal correspondiente es vacío. En rango tres los grados de pureza son la masa respectiva menos tres. Como siempre, $E(M)$ usa los rectángulos de anchuras dadas por cada corte y su complemento en ese orden.

**Lema.** Estas condiciones bastan para obtener la O-sucesión pura de $N$.

**Prueba.** En la franja $S_{i+1}\le x<S_i$ y $0\le z<D$ tomemos las columnas $0\le y<H_i(z)$ con
$$
 H_i(z)=P_i+D-e_i(z)-
 \begin{cases}
 a_{i-1},&i\in I\text{ y }z\ge D-u_i,\\
 0,&\text{en otro caso}.
 \end{cases} \tag{3}
$$
Agregamos el ideal de $Q$ trasladado en $A$ por $x$ y el de $T$ trasladado en $D$ por $z$. Las tres piezas son disjuntas por las cotas y los grados.

En cada franja la altura no aumenta con $z$ y nunca es negativa. Fuera de la rebaja en la franja $i$, la comparación $H_i(z)\ge H_{i-1}(z)$ para $i\ge2$ se sigue de $e_i(z)\le e_{i-1}(z)+a_{i-1}$ por la ventana de cortes. En la zona rebajada, $e_i(z)=e_{i-1}(z)=D$ por la condición de las últimas partes. Allí $H_i(z)=P_{i-1}\ge H_{i-1}(z)$. Se obtiene el cierre interno. Al cruzar desde la pieza de $Q$ basta la primera proyección y desde la de $T$ basta (1), que es exactamente la altura en $z=D-1$.

Para la pureza, en cada franja una columna sin rebaja se puede prolongar hasta el final de su bloque en $z$, el final del espesor en $x$ y su último exponente en $y$. Las anchuras suman $S_i+e_i(z)+P_i+D-e_i(z)=A+D$. En una parte rebajada no vacía podemos llegar a la esquina de anchuras $(S_i,P_{i-1},D)$ en $(x,y,z)$. Si $i-1\notin I$, la franja $i-1$ tiene al final la misma altura y permite avanzar en $x$ hasta anchura $S_{i-1}$. Si $i-1\in I$, el punto (2) trasladado domina la esquina. En ambos casos se alcanza el grado pedido. Los puntos de las piezas trasladadas ya llegan a ese grado por su pureza.

Para verificar la serie, primero olvidamos las ternas de dos centros, convirtiéndolas en pares ordinarios. El resultado sigue siendo un matroide simple de rango tres. Sin las rebajas, las tres piezas cuentan exactamente esa serie por el §2 de Centros sobre dos ejes con todos los centros en la primera lista. Esa cuenta por soportes es válida como identidad de series incluso si ignoramos las condiciones de cierre. Aquí (1) implica la proyección necesaria aun antes de rebajar. En detalle, los soportes que usan un solo centro dan su escalera local con espesor $a_i$ y desplazamiento total $A-a_i$. Los que usan al menos dos centros y tocan $Q$ dan la escalera de los pesos individuales de $T$ con espesor $D$. Los que están en una sola de las dos partes dan los ideales trasladados. Con $|Q|=1$ las escaleras locales son vacías y la misma cuenta se aplica.

En la franja $i\in I$ se quita una caja de lados $a_i,a_{i-1},u_i$ desde $(S_{i+1},P_{i-1},D-u_i)$. Por tanto su serie con variable $v$ es
$$
 v^{A+D-a_i-a_{i-1}-u_i}
 [a_i]_v[a_{i-1}]_v[u_i]_v,\qquad [d]_v=1+v+\cdots+v^{d-1}.
$$
Es exactamente la pérdida por la terna, pues los soportes que dejan de generar son los que usan los tres puntos de esa terna y ningún otro. Las cajas están en franjas distintas. Esto prueba el lema. $\square$

## 3. Cuando las aristas forman un emparejamiento

Con índices de $I$ no consecutivos desaparece (2). La condición (1) significa que la proyección cabe en la escalera del orden $t_n,\ldots,t_1$ al fusionar cada pareja indicada. En efecto, sobre los intervalos contiguos de esas dos letras se exige la misma altura, la correspondiente al final de la segunda.

Si $|T|\le8$ y $T$ tiene rango tres, agregamos un punto auxiliar $f$ por todas las parejas indicadas. Son disjuntas y ninguna pertenece a una recta interna de tres o más puntos por las hipótesis sobre las ternas mixtas. Esto define una extensión simple de rango tres con las restantes rectas por $f$ ordinarias. Aplicamos [Giro hasta nueve](GIRO_LARGAS.md) con ese punto reservado. Obtenemos un ideal para $T$ y un orden de los rayos que dan la proyección buscada. Abrimos los rayos en letras e invertimos la lista para definir el orden de los centros. En rango menor que tres sirve cualquier orden con las parejas consecutivas.

Si la proyección viene de la cota de anchura $K$ y ninguna pareja excede $K$, cualquier orden de los bloques sirve. En efecto, $x+y\le A-K-2$ y el primer corte que supera $x$ está a lo sumo en $x+K$. El razonamiento también permite usar directamente una proyección apta para algún orden de los bloques sin la cota de suma.

Para $T$ uniforme podemos usar caminos de varias aristas, orientados como en §1 y concatenados como se quiera. Usamos el ideal de la [lista del uniforme](REDUCCION_PESOS.md) con todas las cajas maximales de anchuras
$$
 (S_i,P_j,\sum_{h=j}^{i-1}a_h)\qquad(2\le j<i\le n).
$$
Son sus tres segmentos consecutivos no vacíos. La cota más exigente en la franja $i$ es $P_{i-1}$ y se cumple porque $j\le i-1$. Las franjas de menor abscisa permiten alturas mayores o iguales. La elección $j=i-1$ da (2) siempre que se exige.

Ahora no hay rectas mixtas de un centro. Todos los $M_i$ tienen sueltas. Ponemos al principio todos los puntos de $Q$ ajenos a las marcas de aristas, en un orden fijo. En el resto de $M_i$ terminamos en $q_i$ si $i\in I$, o en $q_{i+1}$ si $i\notin I$ e $i+1\in I$. En los otros casos el orden es libre dentro del resto. Si dos aristas son consecutivas sirve la monotonía de las marcas, y si no, la preparación en la fila previa. La ventana existe porque un corte dentro del tramo fijo se conserva y en el resto todo salto está acotado por el peso del centro anterior. La base se elige para la primera palabra así obtenida. Esto prueba el teorema. $\square$

## 4. Rectas de un centro en el mismo sistema

Para las mismas opciones de centros y de orden anteriores, admitamos además rectas de un solo centro. Basta ahora que los bloques de $M_i$ tengan masa a lo sumo $a_{i-1}$ para todo $i\ge2$ y que la primera proyección del lema esté disponible en el orden elegido. Para formar las listas usamos la misma regla de últimas letras y el resto se ordena libremente. Se obtiene la ventana tomando el primer corte que alcance al antiguo.

En particular, con $Q$ uniforme y solo ternas de un centro además de las de dos, la proyección inicial está disponible para todo orden de bloques por [Reducción de pesos, §5](REDUCCION_PESOS.md). Con $T$ uniforme se admiten entonces simultáneamente los caminos indicados de dos centros y emparejamientos arbitrarios de un centro en cada fila, si los centros alcanzan la mayor masa de un bloque de la base.

**Otra fuente para (1) y (2).** Si los centros pesan todos lo mismo y la restricción a ellos tiene rango tres, se admite cualquier geometría interna incluso con caminos. Usamos la dilatación del ideal de [Cara completa](CARA_COMPLETA.md), resultado asistido por cómputo. Para peso común $a$, en la franja $i$ la abscisa antes de dilatar es $n-i$. El grado $n-3$ da ordenada a lo sumo $i-3$, es decir, anchura dilatada a lo sumo $(i-2)a$ para $i\ge2$. Esto verifica (1), y (2) corresponde al punto $(n-i,i-3,0)$ de la cara completa antes de dilatar. Se conservan las demás condiciones del lema.

[Revisión independiente](REVISION_ARISTAS_EN_LA_SECCION.md).
