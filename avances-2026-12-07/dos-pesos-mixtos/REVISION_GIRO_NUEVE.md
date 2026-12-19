# Revisión independiente del cambio de eje hasta nueve puntos

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable sobre GIRO_NUEVE.md. No leí programas ni registros del autor ni de otros revisores. Usé como datos previos los tres listados fallas7.txt, fallas8.txt y fallas9.txt del 17 de diciembre, con el significado y las cantidades de [G2 con pesos, §5](G2_CON_PESOS.md). Repetí la parte nueva con un [programa independiente](rev_giro_nueve.cpp) y guardé [el registro y los 84 testigos](rev_giro_nueve.log).

### Qué se ha comprobado

Los tres listados contienen, por hipótesis de esta revisión, todas las fallas del orden de inserción numérico creciente, con los rótulos por peso no decreciente. El último punto se puede rotular $n-1$ incluso cuando no sea el de mayor peso, pues su peso no entra en ninguna palabra o ventana anterior. Si un sistema no aparece en esa lista, el orden numérico ya da la pila con $f$ al final. Esta reducción evita repetir el recorrido de los más de veintiún millones de sistemas. **La exhaustividad de los listados de entrada proviene del cálculo previo**, no de una nueva generación de todos los sistemas de siete a nueve puntos.

De tres a seis puntos generé las listas completas agregando ternas en orden lexicográfico sin repetir pares. Todos admiten directamente el orden creciente. Esto incluye la terna única en tres puntos, inocua por rango bajo. Para cada archivo de siete a nueve comprobé que todos los sistemas fuesen distintos, que los rótulos estuviesen dentro del rango y que no se repitieran pares. También comprobé por programa el primer prefijo malo que indica cada línea. Hay pila en el prefijo inmediatamente anterior y no la hay en el indicado, con inserción creciente en ambos casos. Un prefijo de una pila de inserción sigue siendo pila, lo que justifica identificar así el primero.

### Independencia de la búsqueda

El programa usa conjuntos como máscaras y compara sus cantidades sobre cada cola. Para pesos positivos no decrecientes, escribir cada peso como suma de incrementos da la comparación de masas siempre que se cumplan las comparaciones de colas. Si falla una, se puede aumentar solo el incremento correspondiente. No se hace ningún muestreo de vectores de pesos.

Para cada orden de la fila final se consideran todos los centros penúltimos posibles. En cada fila por construir se escoge el siguiente bloque de todas las maneras posibles, tomando como representante la menor letra que quede en ese bloque. Al formar un corte propio se comprueba su ventana contra la fila siguiente ya fijada. Una violación persiste al completar la palabra y permite podar esa rama. Una vez fijada la palabra se repite con un centro menos. En esta implementación se continúa hasta el conjunto vacío. En particular no se presupone que los centros pesen menos o más que los anteriores. Los cortes extremos sirven siempre y ningún corte propio puede necesitar como testigo un extremo de la fila siguiente.

Cuando no hay pila directa, se recorre de nuevo la fila de $f$ y todos los posibles centros. Se omite la transición final directa y se comprueba el test de proyección para **cada corte propio** de cada fila de $Q$. Las demás transiciones se conservan. Tras hallar un testigo se lee en orden de inserción, se vuelven a formar sus bloques y se verifican las ventanas. El registro usa en cada línea de giro el tamaño, número de línea del archivo original, cantidad de ternas, orden de inserción y palabras también en orden de inserción. Un punto separa bloques. Un guion representa la palabra vacía. La última palabra corresponde a $f$.

### Proyección y pegado

En una fila con conjunto previo $T$, la última altura del espesor es $D-w(T)-1$, incluidos el espesor de esa fila y todos los posteriores. El corte propio final $P$ alcanza simultáneamente el extremo $w(P)-1$ en la dirección de prefijos porque su sufijo tiene peso positivo. Para que un único rectángulo de la escalera de rayos, determinado por $C$, cubra la proyección de esta caja se requiere $w(P)\le w(C)$ y $D-w(T)\le D-w(C)$. Son exactamente las dos comparaciones del criterio (1). Si sirven para $P$ sirven para cualquier corte propio anterior. Las filas sin corte propio no contribuyen.

Manteniendo el eje original, la proyección está contenida en la escalera de la última fila de $Q$ por las ventanas. La incluye porque esa fila aparece con espesor positivo. Comparar dicha escalera con la final por dominancia equivale a extender la pila real directamente al punto $f$. Al cambiar de eje, la proyección verificada permite trasladar el ideal sobre la nueva losa. El grado de sus posibles maximales se obtiene sumando el espesor al grado anterior o tomando la esquina de la losa en su última altura. La serie viene de separar los soportes según usen $f$. Para $Q$ colineal basta la losa, pues no hay soportes de rango tres en $Q$. En todo momento se trata de un testigo fijo por corte para el orden de pesos, sin consecuencias negativas automáticas para pesos concretos.

### Recuento

| Puntos | Revisados en esta ronda | Directos | Con giro |
|---:|---:|---:|---:|
| 3 | 2 | 2 | 0 |
| 4 | 5 | 5 | 0 |
| 5 | 26 | 26 | 0 |
| 6 | 271 | 271 | 0 |
| 7 | 14 | 14 | 0 |
| 8 | 97 | 97 | 0 |
| 9 | 12 651 | 12 567 | 84 |

Las cuentas de los primeros prefijos malos son 14 para tamaño siete en el primer archivo, 32 y 65 para tamaños siete y ocho en el segundo, y 508, 1032 y 11 111 en el tercero. Las 84 excepciones se reparten en 14 con diez ternas, 35 con once y 35 con doce. Todas admiten giro. Los correspondientes totales de sistemas se obtienen al reincorporar los que no fallan en orden creciente.

El control comprueba además que cada excepción de once ternas se completa a una y solo una de las 35 excepciones de doce. En las de diez el grafo de los seis pares no cubiertos es conexo, tiene seis vértices no aislados y todos tienen grado dos. Es un ciclo de longitud seis, sin triángulo, y no se puede agregar ninguna terna. Estos casos no se deducen por simple supresión de ternas de un sistema completo sobre los mismos nueve puntos.

Para reproducir el control, compilar el programa con C++17 y ejecutar el binario con los tres archivos de entrada como argumentos en orden de siete, ocho y nueve puntos. No se necesita el programa del autor.

Los archivos de entrada se pueden generar con [el recorrido de dominancia](control_dominancia_ternas.py) pasando como argumentos el tamaño, los procesos, 2000 y el nombre del archivo de fallas.
