# Postorden con ternas de un centro

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Hipótesis

Sea $N$ simple de rango tres con pesos enteros positivos sobre dos conjuntos no vacíos $T,Q$. Los puntos de $T$ se llaman centros. Ninguna recta contiene tres centros. Supongamos uniforme la restricción a $Q$ y que toda recta mixta de al menos tres puntos es una terna. Una terna con dos centros determina una arista entre ellos cuya marca es el tercer punto, en $Q$. Una terna con un solo centro determina una pareja ordinaria de puntos de $Q$ en la fila de ese centro. Las parejas de una misma fila son disjuntas.

Sea $K$ la mayor masa de una pareja ordinaria en cualquier fila, con $K=1$ si no hay ninguna. Llamemos paquetes a las componentes del grafo sobre $Q$ formado por **todas** las parejas ordinarias. Pueden tener cualquier tamaño. Un punto que no se usa en estas parejas forma un paquete individual, y su peso no se cuenta para $K$.

**Teorema.** Supongamos que el grafo de centros es un bosque y que podemos elegir en cada componente una raíz tal que, para cada progenitor, las marcas de las aristas hacia sus hijos estén en paquetes distintos. Si todos los centros pesan al menos $K-1$, el vector $h$ del dual de la expansión es una O-sucesión pura. El centro que se coloca último en todo el recorrido puede tener peso libre.

La marca de la arista entrante al progenitor desde su propio padre puede estar en el mismo paquete que una de las salientes. No se exige cota sobre la masa total de un paquete. En particular, si ninguna marca ocurre en parejas ordinarias, se admiten todos los bosques con la cota determinada solo por esas parejas. Sin parejas ordinarias se recupera [Bosques por postorden](POSTORDEN_BOSQUES.md).

## 2. Orden y preparación

Fijemos cualquier orden de los paquetes. Aplicamos el postorden de la referencia, con un último hijo de peso máximo en cada grupo de hermanos. Un progenitor paga en su propia fila todas las aristas hacia sus hijos. Los únicos vecinos anteriores de cada centro son sus hijos. El recorrido es componente por componente. Los centros de las componentes anteriores permanecen como letras individuales.

En la lista local de cada centro, dentro de cada paquete se agrupan las parejas ordinarias de la fila y los demás puntos se escriben sueltos. El único punto que puede deber un pago en el paquete es la marca $q$ de un hijo $x$. Esa marca es suelta en la lista local, por unicidad de la recta del par formado por el progenitor y $q$. Se pondrá $q$ en uno de los dos extremos del paquete y se fusionará con $x$.

Preparamos cada pago ya en la fila anterior. Sean $H$ su paquete y $u=w(q)$. Ponemos el bloque local viejo que contiene a $q$ en un extremo de $H$. Su masa es al menos $u$. En la fila nueva $q$ se pone en ese mismo extremo, antes de fusionarla con su hijo. Esto se puede hacer sucesivamente, empezando en la primera fila. Si el bloque que hay que preparar ya se usa para un pago actual en ese paquete, se toma el mismo extremo. Si hay otro bloque ocupado por el pago actual, se usa el extremo opuesto. Sin pago actual en ese paquete se elige libremente. Al comparar palabras podemos abrir en el origen los pagos con hijos, agregando solo cortes por servir. Las parejas ordinarias se mantienen en su lista real.

Una vez abiertos esos pagos, los centros quedan intercalados entre paquetes. Si se cerró un pago habiendo movido la letra del hijo al extremo opuesto de su paquete, al abrirlo esa letra queda del lado en que se pagó. Ya no tiene pagos pendientes. Ningún centro que espera su propio pago cambia de hueco entre paquetes.

## 3. Comparaciones

Sea $W$ el peso del centro que pasa de la fila vieja a la lista de la fila nueva. La ventana para los avances es $[0,W]$. En un paquete de más de un punto toda letra pertenece a alguna pareja ordinaria en alguna fila. Por ello en cualquier lista local de ese paquete cada bloque pesa a lo sumo $K$.

**Redondeo.** Supongamos que el tramo nuevo de cortes locales contiene los dos extremos de un intervalo $[a,b]$, y dentro de él la separación entre cortes no supera $K$. Para enteros $t\in[a,b]$ y $0\le d\le W$ existe un corte nuevo $t'$ del intervalo con
$$
 0\le t'+d-t\le W.
$$
En efecto $[t-d,t+W-d]$ contiene a $t$ y abarca $W+1\ge K$ posiciones enteras. Si no alcanza ningún extremo, no cabe estrictamente entre dos cortes consecutivos. En los paquetes individuales se usa directamente el mismo corte, sin necesidad de la cota.

Si la fila nueva es una hoja, se agrega el centro anterior en un hueco entre paquetes o en un extremo. Los paquetes sin pago reciben desplazamiento cero o $W$ y admiten el redondeo. Como en la referencia, cada hijo $x$ distinto del último de su grupo se introduce precisamente en un paso de este tipo. Si su paquete de pago $H$ está antes del paquete del último hijo, se estaciona $x$ en el hueco inmediatamente a la derecha de $H$. Si está después, se lo estaciona en el hueco inmediatamente a la izquierda. Las raíces de componentes anteriores pueden introducirse en cualquier extremo. La primera fila no lleva centros.

Consideremos la llegada a la fila de un progenitor $p$. El centro que pasa es su último hijo $v$, de peso $W$. Sea $H_*$ el paquete de su marca. Lo insertaremos en ese paquete, fusionado con su marca. A la izquierda del paquete $H_*$ los tramos sin cambios exteriores tienen desplazamiento cero. A la derecha tienen desplazamiento $W$. En ambos lados los paquetes sin pago admiten el redondeo.

**Paquete con pago antes de $H_*$.** Sea $M$ su masa local, $x$ la letra de centro que paga en él y $P=w(x)\le W$. Su tramo viejo es $H\ I\ x$ con $I$ formado por letras de centros, tal vez vacío. La palabra nueva contiene en ese tramo la nueva lista de $H$ con $x$ fusionado a su marca $q$, seguida de $I$. Cada corte del tramo $I$, incluidos los extremos, avanza en $P$. El final de $x$ viejo se conserva usando el final del tramo nuevo.

- Si $q$ se preparó a la derecha, todo corte local viejo $t<M$ satisface $t\le M-u$. Se redondea en $[0,M-u]$ con $d=0$, pues $M-u$ es el comienzo de la pareja nueva. El final local antiguo usa el final de la pareja con avance $P$.
- Si $q$ se preparó a la izquierda, el inicio local se conserva. Todo corte local viejo positivo $t$ satisface $t\ge u$. En la lista local nueva sin el centro, $u$ es el final de $q$. Se redondea en $[u,M]$ con $d=P$. Al insertar $x$ todos esos cortes permanecen, trasladados en $P$.

Esto permite pagar en cualquiera de los dos extremos, incluso cuando $x$ atraviesa las demás letras del paquete. En paquetes individuales solo se comparan el inicio y el final. Para un paquete situado después de $H_*$ se aplica la reflexión. Al invertir ambas palabras, el avance $s$ se vuelve $W-s$.

**Paquete $H_*$.** Se aplica la misma comprobación local que en el lado izquierdo con $P=W$, sin $I$ ni letra $x$ en el origen. Se agrega $v$ en la pareja de su marca y el final del paquete avanza en $W$, como se requería.

Las operaciones sobre paquetes con pagos son simultáneas. Los de la izquierda solo usan su propio paquete y parte del hueco siguiente. Los de la derecha solo usan su propio paquete y parte del hueco precedente. Ninguno toca $H_*$ y los testigos de los extremos se conservan. Solo los centros que pagan cambian de posición respecto de los paquetes. Se mantienen así todos los huecos de los centros aún pendientes.

## 4. Entrada y conclusión

La primera fila tiene los paquetes en el orden fijado y dentro de ellos las parejas ordinarias y las sueltas, con las reservas que se hayan preparado. Para $Q$ uniforme se obtiene la proyección en la escalera de ese orden de bloques abriendo sus parejas por [Reducción de pesos, §5](REDUCCION_PESOS.md). En rango menor que tres se usa el vacío. El [Teorema 1 de la raíz](../../RESULTADO.md) da entonces la serie y la pureza mediante las ventanas. Cada palabra representa los rayos reales de la fila. Esto prueba el resultado.

[Revisión independiente](REVISION_POSTORDEN_PAQUETES.md).
