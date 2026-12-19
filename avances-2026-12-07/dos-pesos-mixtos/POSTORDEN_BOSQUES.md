# Bosques de centros con pesos libres por postorden

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea $N$ simple de rango tres sobre dos conjuntos no vacíos $T,Q$, llamados centros y base. Todos los pesos son enteros positivos. Supongamos que ninguna recta contiene tres centros, que la restricción a $Q$ es uniforme y que todas las rectas de al menos tres puntos que tocan ambos conjuntos son ternas con dos centros. Cada una de estas ternas da una arista entre sus centros, cuya marca es el tercer punto, en $Q$.

**Teorema.** Si el grafo de centros es un bosque, el vector $h$ del dual de la expansión es una O-sucesión pura. Todos los pesos de los centros y de la base son libres.

Se permiten aislados, grados arbitrarios y repeticiones de una marca en aristas sin extremos comunes. Las marcas de las aristas incidentes a un mismo centro son necesariamente distintas, por unicidad de la recta del par formado por ese centro y una marca. No se impone ninguna relación entre los pesos de marcas diferentes.

En [Paquetes móviles](PAQUETES_MOVILES.md) se reciben las aristas en la fila de cada hijo, admitiendo también ternas de un solo centro bajo cotas de peso. Aquí se reciben todas las aristas de los hijos a la vez en la fila de su progenitor. Se conserva el orden de los puntos de $Q$ y se permite mover una letra de centro dentro de un hueco entre puntos consecutivos de $Q$.

## 2. Recorrido

Fijemos cualquier orden de $Q$ y una raíz en cada árbol. En cada vértice con hijos elegimos como último hijo uno de peso máximo entre **sus hijos directos**. Los demás se ordenan libremente. Recorremos cada árbol en postorden, concatenando los árboles. Es decir, para emitir un vértice recorremos primero, completos y por orden, los subárboles de sus hijos y después emitimos el vértice. Llamamos hoja a todo vértice sin hijos, incluida una raíz aislada.

En la fila de un centro aparecen los puntos de $Q$ y todos los centros anteriores. Sus únicos vecinos anteriores son sus hijos. La palabra debe cerrar una pareja formada por cada hijo y la marca de su arista. Todas las demás letras son individuales. Esta es la lista de rayos reales por el centro. Los puntos de $Q$ se leen siempre en el orden fijado.

Para cada paso usamos la ventana del [Teorema 1 de la raíz](../../RESULTADO.md). Si el centro de la fila vieja pesa $W$, su letra aparece por primera vez en la palabra nueva y cada corte antiguo debe tener un corte nuevo con avance entre cero y $W$. Se incluyen el inicio y el final. Podemos abrir todas las parejas de la palabra vieja al comprobar la comparación porque esto solo agrega cortes que servir.

Para un progenitor $p$ llamemos $v$ a su último hijo y $q_*$ a la marca de la arista $pv$. En cuanto a cada otro hijo $x$, de marca $q$, se aplica la regla siguiente.

- Si $q$ está antes de $q_*$ en el orden de la base, al introducir la letra de $x$ se coloca en el hueco inmediatamente a la derecha de $q$, entre $q$ y el siguiente punto de $Q$.
- Si $q$ está después de $q_*$, se coloca en el hueco inmediatamente a la izquierda de $q$.

Ambos huecos existen por la posición de $q_*$. Solo exigimos que $x$ esté dentro del hueco indicado, sin prescribir su posición entre las letras de centros que ya estén en él.

**Por qué se puede introducir así a $x$.** La fila que sigue a la emisión de $x$ es la primera del subárbol del hermano siguiente y por tanto es una hoja. No hay cierre nuevo en esa fila. Tras abrir los pagos viejos se inserta $x$ donde se ha indicado, con avances cero o $w(x)$. Si la fila de una hoja abre una nueva componente, el centro anterior es raíz y puede insertarse donde se quiera. La primera fila de todo el bosque usa solo el orden fijado de $Q$.

## 3. Cierres simultáneos

Al llegar a la fila de un progenitor $p$, el centro que pasa es precisamente $v$, su último hijo, de peso $W=w(v)$. Por construcción, $w(x)\le W$ para cada otro hijo $x$. Vamos a mover cada uno de estos $x$ únicamente dentro del hueco señalado en §2. Así, por inducción, ninguno de los pasos intermedios ha podido sacar a una letra pendiente del hueco que le corresponde.

Para cada marca $q$ anterior a $q_*$ sea $I$ el tramo de centros entre $q$ y su hijo $x$, en la palabra abierta. Hacemos
$$
 q\ I\ x\quad\longrightarrow\quad [q\ x]\ I .
$$
Cada corte antiguo desde el final de $q$ hasta justo antes de $x$ se sirve agregando $w(x)$, usando el mismo prefijo de $I$ después de la pareja. El inicio y el final del tramo se mantienen. Para cada marca $q$ posterior a $q_*$ se hace el cambio reflejado
$$
 x\ I\ q\quad\longrightarrow\quad I\ [x\ q].
$$
Cada corte antiguo desde el final de $x$ hasta justo antes de $q$ se sirve restando $w(x)$, por ahora en coordenadas locales. El inicio y el final se mantienen. En ninguno de los dos casos se usa cota alguna sobre las masas de las letras interpuestas, ni sobre la de $q$. El tramo $I$ puede estar vacío.

Todos los tramos anteriores a $q_*$ son disjuntos. Cada uno usa su propia marca y solo letras del hueco inmediatamente siguiente, sin llegar a la marca siguiente. Lo mismo vale a la derecha por reflexión. Los dos grupos quedan separados por $q_*$. Reemplazamos esta última letra por $[v\ q_*]$. Así, el inicio de $q_*$ se sirve con el inicio de la pareja y su final con el final de la pareja. Todos los cortes a la derecha reciben el desplazamiento adicional $W$.

En total, los avances son cero o $w(x)$ a la izquierda y $W$ o $W-w(x)$ a la derecha. Todos pertenecen a $[0,W]$. Los extremos comunes de tramos contiguos tienen un mismo testigo por ambas reglas. Las únicas parejas nuevas son las de las aristas de $p$ con sus hijos. En particular ninguna letra pendiente para otro progenitor cambia de hueco, aun cuando se use ahora la misma marca que esa letra necesitará después.

Esto prueba las ventanas para toda la pila. No se exige que un centro pese más que sus descendientes, que las marcas o que los centros emitidos anteriormente.

## 4. Entrada y conclusión

En la primera fila del bosque no se paga ninguna arista. Para $Q$ uniforme se dispone de la proyección en la escalera de cualquier orden individual de $Q$ por las cajas de tres segmentos de [Reducción de pesos, §5](REDUCCION_PESOS.md). En rango menor que tres se usa el ideal vacío. Si hay que iniciar la pila con menos de tres puntos se conserva la cuenta por soportes hasta alcanzar rango tres. Las ventanas permiten agregar las losas sucesivamente, con la serie y la pureza del Teorema 1 citado. Cada terna mixta se cuenta una vez, en la fila de su progenitor. Esto prueba el resultado.

También basta para $Q$ una restricción que admita un ideal puro de la serie pedida de grado $w(Q)-3$ cuya proyección esté contenida en la escalera de **algún** orden de sus puntos individuales. Se fija ese orden en §2 y el resto de la prueba es el mismo.

[Revisión independiente](REVISION_POSTORDEN_BOSQUES.md).
