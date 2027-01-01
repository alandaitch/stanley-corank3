# Revisión independiente de los giros de ciclos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [GIRO_CICLOS](GIRO_CICLOS.md). Entiendo que el primer pivote se puede elegir sin imponerle una condición geométrica.

## 1. Ventanas

Después del primer borrado, el peso $b$ del próximo pivote $q$ domina todos los pesos individuales del piso. Cada recta por el pivote actual da una parte de una o dos letras. Las de dos forman un emparejamiento porque dos puntos determinan una única recta. Una arista no se repite en otro piso porque eso requeriría una recta con al menos cuatro puntos.

Si una letra se suprime y las otras mantienen su orden, todo corte entre letras del nuevo piso pasa la ventana. Para un corte anterior a la supresión se busca el próximo extremo de parte a la derecha, a distancia entre cero y $b$. Para uno posterior se vuelve a sumar $b$ y se busca el extremo a la izquierda con la misma cota. En el punto de la supresión sirve cualquiera de las lecturas válidas. Los testigos son propios para todo corte propio porque las masas totales difieren en $b$.

En el giro anterior a $q$, un corte de coordenada local $l$ en las letras que quedaron en su orden procede de $l+z$. Si esta última posición está dentro de una parte, está exactamente tras su primera letra. Volver al inicio de esa parte resta $u\le z$. El desplazamiento $z-u$ queda entre cero y $b$. En el extremo derecho del intervalo se usa su propia frontera. Si se lee desde la derecha y se obtiene desplazamiento $e$, el desplazamiento medido desde la izquierda es $b-e$. Por eso la orientación contraria no cambia el test. Los giros preservan las dos fronteras y no afectan a la parte del pivote.

## 2. Grafo y orden de los giros

En un ciclo ninguna letra puede haberse borrado antes de la primera aparición de una arista del ciclo. Sus dos aristas tendrían que haberse anotado antes. Tampoco puede ser el pivote siguiente, pues sus dos aristas tendrían que aparecer al activarse el ciclo y el piso es un emparejamiento. Por lo tanto se decide el sentido de lectura desde fuera de la componente.

La arista que se corta al abrir el ciclo en la primera letra $x$ no pertenece al primer emparejamiento. Tras el giro se corta solo la arista de ese emparejamiento incidente en $x$. Esa arista queda agotada. Las parejas solicitadas después conservan su adyacencia incluso bajo borrados posteriores. La cota para el giro solo pide comparar $x$ con las primeras letras de las parejas activas. Basta maximizar sobre los extremos de esas parejas. Las letras aisladas de mayor peso no requieren comparación.

## 3. Separaciones en el tiempo

Verifiqué la recursión con el siguiente dato adicional en cada llamada. Para cada transición cuyo pivote esté fuera del conjunto, se conoce desde qué extremo leer para ver primero ese conjunto. Al separar en componentes se fija su orden. Cada hija hereda ese dato si el pivote es exterior al padre. Si está en una hermana, el orden de las componentes define el dato. Si es interior, se usa la regla local de borrado en su parte. Los órdenes de las letras en otras componentes no intervienen.

En una división temporal por un piso sin aristas internas se restringe el dato a cada subintervalo. El ingreso en el piso vacío de aristas copia el orden después de borrar el pivote. Para salir de ese piso se puede elegir cualquier orden admisible de las letras restantes. Si el pivote está dentro, se mantiene el inicio del intervalo y se pierden $b$ unidades de longitud. Si está fuera se trabaja desde el extremo indicado y se conserva la longitud. En ambos casos, en las letras individuales de origen hay un extremo a distancia hacia delante de a lo sumo $b$. Esto permite cambiar incluso el orden relativo de las nuevas componentes. Si se agotaron todas las letras, solo quedan las fronteras. La ausencia de aristas entre intervalos garantiza que los extremos empleados son extremos de parte de la palabra global.

## 4. Alcance

El ejemplo con $5,9,8$ y $b=10$ deja el corte $9$ sin testigo. Los dos extremos relevantes son $5$ y $22$. También se puede tomar una única terna para imponer esa pareja. La obstrucción es local.

La regla de la pila real de [DOS_RAYOS](DOS_RAYOS.md), §§2 y 3, solo necesita las ventanas, los espesores correspondientes y la parada en rango dos. Esos requisitos se cumplen. El argumento no presupone que los pesos sean próximos. No demuestra que todo grafo de parejas se admita por la recursión. No usé enumeración.
