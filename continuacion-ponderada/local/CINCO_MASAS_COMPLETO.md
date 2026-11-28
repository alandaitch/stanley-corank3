# Cinco valores para las masas exteriores de tres centros

**Teorema.** La [familia de tres centros](CUATRO_MASAS_COMPLETO.md) admite hasta cinco pesos exteriores distintos.
Los pesos centrales pueden elegirse independientemente y la cantidad exterior es arbitraria.

Usamos la misma construcción, incluyendo las reducciones iniciales y la clase nula opcional.
Las cinco masas positivas, ordenadas, reciben etiquetas $1,2,3,4,5$.
Estas etiquetas describen el orden, sin exigir valores equiespaciados.
El cero denota una única clase auxiliar.
Los ciclos se dividen hasta que cada etiqueta aparece a lo sumo una vez por paridad.
Cada ciclo tiene longitud a lo sumo diez.

El inicio es una clase $f$ de tercer mayor peso, reservando las guardas $M,N$.
Si $M,N$ están separados y podemos situar $f$ fuera del ciclo de $M$, usamos los barridos de guardas.
Si están juntos y distan un número par de aristas, también sirven los barridos.
Si están juntos y $f$ pertenece a un ciclo libre, recorramos primero todos los ciclos libres desde $f$.
Queda un único ciclo de longitud hasta diez, cubierto por el [control de hasta doce](rev_pila_doce.cpp).
Identidades del mismo peso pueden intercambiarse en cada pared.

Con al menos tres máximos siempre se da uno de los casos anteriores, como ya demostramos.
Supongamos un máximo único y al menos dos submáximos.
Si hay dos submáximos fuera del ciclo de $M$, son $N,f$.
Si hay un submáximo dentro y otro fuera, elijamos $N$ dentro y $f$ fuera.
Si todos están dentro, hay dos y ocupan paridades diferentes.
Uno tiene la paridad de $M$: elijámoslo como $N$.
Si todos están fuera, elegimos dos de ellos.
Esto resuelve cada multiplicidad submáxima repetida con máximo único.

Por tanto, sólo deben examinarse los siguientes perfiles.
Los números menores pueden aparecer arbitrariamente en sus ciclos, respetando la división por paridad.

- Dos máximos juntos. Todos los submáximos comparten ese ciclo: hay uno o dos.
  Los ciclos libres sólo contienen los valores $1,2,3$ y posiblemente el cero.
- Máximo y submáximo únicos, juntos a distancia impar. Todo punto de tercer peso está en ese ciclo.
  Hay uno o dos puntos del tercer peso. Afuera sólo se usan $1,2$ y posiblemente cero.
- Máximo y submáximo únicos, separados. Todo punto del tercer peso está en el ciclo de $M$.
  Hay uno o dos tales puntos. El segundo ciclo contiene $N$ y únicamente valores menores de tercero.
  Afuera de ambos ciclos sólo quedan $1,2$ y posiblemente cero.

En el primer perfil, si los máximos están separados se pueden intercambiar sus nombres.
Esto deja $f$ fuera del ciclo de $M$ y explica la condición de estar juntos.
Los perfiles con menos de cinco valores ya se trataron, aunque el cálculo también cubre algunos.

## Núcleo finito y testigo de la frontera

Tomemos como núcleo el ciclo o los dos ciclos que contienen las guardas.
Si hay ciclos libres, adjuntemos uno cuya masa puntual máxima $L$ alcance todos los demás.
Si no los hay, se prueba el núcleo directamente, sin exigir frontera extensible.
Generamos las palabras de los ciclos hasta el máximo de dos por etiqueta y una por paridad.
La elección de orientación de cada ciclo relativo al primero también se enumera.
Podemos identificar rotaciones y reflexiones por permitir ambos alineamientos.
El control finito no presupone que un emparejamiento deba usar el margen mayor.

En cada sistema se exploran las dos guardas y las sucesivas parejas puntuales.
Se agrega una arista de cada pared por pareja. Los mayores puntuales van primero.
Se verifican por conteos las ventanas
$$P_{2j}\preceq G_{ij}\preceq P_{2j-1}+g_i.$$
Si hay muestra libre, se exige algún $j$ común a ambas paredes con
$$G_{ij}+L\preceq P_{2j}+g_i.$$
Este mismo corte permite [insertar todos los ciclos restantes](CUATRO_MASAS_COMPLETO.md).
Todas las desigualdades valen para cualquier elección ordenada de los pesos positivos.
Así, el pegado cúbico da el ideal puro requerido.

La [enumeración completa](cinco_masas.cpp) examinó 397.967 casos de un ciclo principal y 19.592 de dos.
Las 417.559 formas tienen solución; el tamaño máximo con su muestra es dieciséis.
El [registro](cinco_masas.log) conserva los conteos.
Un [control sobre incidencias efectivas](cinco_masas_espacios.py) reconstruye las palabras y comprueba las dos paredes originales.
Sus [416 sistemas](cinco_masas_espacios.log) incluyen las cuatro formas de construir la pila. $\square$

[Revisión independiente](../geometry/rev_cinco_masas.cpp) · [Registro](../geometry/rev_cinco_masas.log)
