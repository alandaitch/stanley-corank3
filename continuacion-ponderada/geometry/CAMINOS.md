# Caminos de rectas entre puntos anteriores

Todos los pesos mencionados son enteros positivos arbitrarios.
Cada par no contenido en una recta indicada genera una recta ordinaria.

Sea $Q$ un espacio lineal ponderado de rango tres.
Llamemos certificado con centro $y$ a un ideal puro para su dual.
Exigimos que su proyección horizontal sea una escalera de la contracción en $y$.
El orden de los grupos exteriores queda fijado por ese certificado.

**Lema de extensión.** Sea $L$ cualquier recta de $Q$ por $y$.
Agreguemos un punto $x$ sobre $L$.
Toda otra recta por $x$ será ordinaria.
Entonces existe un certificado con centro $x$ para el espacio ampliado.
También se permite agregar $x$ libre, con todas sus rectas ordinarias.

**Prueba.** Un corte interno $c$ de una composición de peso total $V$
da la esquina horizontal $(V-c-1,c-1)$.
Llamemos $C_1,\ldots,C_s$ a los grupos ordenados exteriores de $y$.
Algún grupo $C_j$ coincide exactamente con $L\setminus\{y\}$.
En la nueva composición reemplazamos $C_j$ por el grupo $C_j\cup\{y\}$.
Refinamos cada otro grupo en sus puntos, con cualquier orden interno.
Obtenemos los grupos de la contracción en $x$.
Cada corte anterior $c$ reaparece como $c$ o $c+w_y$.
El total crece desde $V$ hasta $V+w_y$.
La nueva esquina correspondiente domina la anterior en ambas coordenadas.
La escalera nueva contiene entonces toda la proyección anterior.

Si $x$ es libre, ponemos $y$ primero y refinamos todos los grupos siguientes.
Cada corte viejo $c$ reaparece como $c+w_y$.
Vale la misma contención.

Apilamos $w_x$ copias de la nueva escalera.
Colocamos el certificado previo encima.
La contención garantiza divisibilidad.
Los máximos previos suben hasta el nuevo grado requerido.
Cualquier máximo restante está sobre una esquina, en el último piso inferior.
Comparte ese grado porque las esquinas tienen grado $V+w_y-2$.
La identidad de eliminación ponderada verifica el polinomio completo.
La proyección del resultado coincide con la nueva escalera. $\square$

**Teorema de caminos.** Elijamos dos puntos distintos $a,b$ de un espacio con certificado centrado.
Agreguemos un camino de $s\ge2$ rectas nuevas desde $a$ hasta $b$.
Sean $h_1,\ldots,h_{s-1}$ sus intersecciones consecutivas, todas nuevas y distintas.
Escribamos $h_0=a$ y $h_s=b$.
La recta $i$ contiene $h_{i-1},h_i$ y un conjunto privado $V_i$.
Cada $V_i$ contiene al menos un punto nuevo.
Estos conjuntos son disjuntos entre sí y evitan todas las intersecciones.
Los puntos nuevos sólo participan en las rectas largas descritas.
El espacio ampliado admite otro certificado centrado, para todos sus pesos.

**Prueba.** Elijamos un ancla $t_i\in V_i$ para cada $i<s$.
Agreguemos primero esas anclas como puntos libres, en orden inverso.
Todavía no existe otro punto suficiente sobre ninguna recta nueva.
El lema produce un certificado centrado en $t_1$.

Para $i<s$, ya existen $h_{i-1}$ y $t_i$.
Extendemos su recta agregando los puntos de $V_i\setminus\{t_i\}$.
Agregamos $h_i$ al final.
Cada paso tiene su centro previo sobre la recta extendida.
En la próxima recta sólo existe, además de $h_i$, su ancla.
En el último paso ese acompañante será $b$.
Por tanto cada extensión respeta las incidencias definitivas.
La última recta ya contiene $h_{s-1}$ y $b$.
Agregamos todos sus puntos privados aplicando nuevamente el lema.
La conclusión permite repetir caminos entre cualesquiera dos puntos anteriores. $\square$

**Núcleos uniformes.** Todo $U_{3,m}$ ponderado admite certificado con cualquier centro prefijado.
En tres clases, el producto de tres intervalos da el certificado directamente.
Al agregar clases libres, el lema conserva un certificado centrado.
Agregando la clase prefijada al final conseguimos su centro.
Si solamente existen tres clases, cualquier eje del producto sirve.

**Polígonos.** También vale una vuelta cerrada de $s\ge3$ rectas largas.
Son nuevas sus intersecciones, salvo el punto base $a=b$.
Usamos la misma construcción.
Hasta la última recta, $a$ aparece solamente en la primera.
Como $s\ge3$, la última recta sigue determinada por dos puntos distintos.
El núcleo también puede ser sólo $a$ junto con las primeras $s-1$ anclas.
Tiene rango tres porque $s\ge3$.
Es uniforme y admite cualquier centro.
Así obtenemos polígonos aislados y polígonos unidos a un núcleo previo.

**Familia explícita.** Partamos de tres puntos no colineales $a,b,c$.
Agreguemos repetidamente caminos distintos con extremos $a,b$, de longitud dos.
Cada camino usa una intersección nueva y dos puntos privados.
Con tres caminos, cada recta es parte de un ciclo de incidencias.
Las multiplicidades de todas las clases son independientes y arbitrarias.

**Controles.** ciclos.py genera 28 polígonos y revisa 547.308 monomios.
caminos.py construye y comprueba sucesivas adjunciones entre extremos arbitrarios.
Ambos enumeran divisores y comparan contra el numerador matroidal por rectas.

La corrida de caminos verificó 59 etapas y 304.148 monomios.
La revisión independiente rev_caminos.py incluyó 65 caminos y 244.197 monomios.
