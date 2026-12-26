# Revisión de la inserción por tres caminos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Inserción por tres caminos](INSERCION_POR_TRES_CAMINOS.md) con el modelo de [Polígonos truncados](POLIGONOS_TRUNCADOS.md).
La primera vuelta se hizo con programa propio antes de leer el programa del autor.
En la segunda revisé este último y reproduje ambos registros.
No encontré errores.

## 1. Primera lectura

**Perfil y elecciones.**
Para cada rayo hay una sola masa antigua que se sustituye.
Con un punto viejo esa masa procede del nuevo descuento en el punto.
Para un rayo con varios puntos se sustituye la masa de una recta.
Los descuentos por el nuevo punto dan el término $-(h-1)[a]$.
En cada camino se gasta exactamente $b_i$.
Un paso por pieza gasta $M_D$, pues el extremo alto tiene coordenada $b_i(D)+M_D$.
Ese extremo parte de las dos mínimas transversales de $D$.
De ahí que la pieza atravesada entera permanezca en la región en que solo puede estar por debajo del centro su coordenada de descenso.
Los interiores de las piezas atravesadas en pasos por una pieza son disjuntos por franjas o por el eje de la coordenada baja.
Esta afirmación se refiere a las piezas del segundo tipo de paso.

**Cobertura.**
La suma central aumenta sus tres máximos en $a$ y deja fijos los mínimos.
Puede verificarse sumando las caras expuestas de ambas figuras en las seis normales posibles, pues la suma de polígonos no introduce direcciones de lado adicionales.
En los pasos de índice $i$, el sumando $J_i$ deja fija la coordenada de la sección y agrega un intervalo de longitud $a$ en cada sección.
Si el paso atraviesa una pieza incluso sobre su lado, la sección nueva es el intervalo entre el extremo bajo trasladado hacia un extremo de $J_i$ y el extremo alto trasladado hacia el otro.
Si se usa el primer tipo de paso, solo se intercala el intervalo nuevo.
En un punto fuera del centro, las piezas atravesadas y los caminos, los traslados descritos son localmente constantes.
Esto sigue en las fronteras artificiales por el orden del punto de corte entre los dos extremos de cada sección.
La conexidad del interior de cada pieza ajena al recorrido da una traslación única en ella.
Las secciones regulares se cubren sin duplicar áreas.
Se completa la cobertura por finitud y clausura.

**Contactos y borde.**
Un punto del interior relativo de un lado superior positivo tiene las tres coordenadas positivas.
La coordenada fija es positiva y las dos variables son estrictamente mayores que sus respectivos mínimos.
Por tanto aceptar todos los puntos enteros del borde exterior como vértices auxiliares no divide ningún lado superior antiguo.
Si el camino discurre sobre ese borde, en la sección transversal falta una de las porciones que se traducen, pero el intervalo insertado sigue íntegro.
El lado inferior del paralelogramo que mira hacia fuera queda sobre el nuevo borde.
El superior que mira hacia dentro se apoya en la única pieza dueña del lado inferior antiguo elegido.

En un contacto interior que recibe un paso por lados, todo lado superior antiguo que participe se usa completo.
El extremo del paso no puede caer en medio de él.
La ampliación de un lado inferior en el encuentro de dos pasos se produce solo en el vértice de encuentro, que tampoco puede partir un lado superior antiguo.
Incluso si dicho lado inferior tenía longitud cero se obtiene el intervalo completo de longitud $a$.
Al atravesar una pieza por su propio lado, el traslado de ese lado coincide con el de la pieza que queda al exterior de la sección.
En efecto, el lado recorrido contiene el extremo transversal de todas las secciones de esa pieza y se desplaza precisamente en la dirección de ese extremo.
Esto distingue el paso que usa la pieza entera del que intercala un paralelogramo.
No queda un contacto interior sin cubrir.

## 2. Control independiente

El [programa propio](revision_insercion_por_tres_caminos/celdas.py) y el [registro](revision_insercion_por_tres_caminos/celdas.log) usan Python 3.10 o posterior.
Las piezas se codifican por cotas inferiores y superiores.
Para comprobar el traslado único de cada pieza no visitada se calculan las traslaciones de **todos** sus baricentros de triángulos unitarios, multiplicados por tres para trabajar sobre enteros.
Se comprueban perfiles, parámetros, cobertura exacta y ausencia de subdivisiones en lados superiores.

Enumeré las opciones desde el triángulo completo y desde la malla de triángulos unitarios, en tamaños dos a cuatro y pesos uno y tres.
Son 15 206 elecciones con peso, con 8860 resultados distintos.
Desde una muestra reproducible de estos resultados se probaron 180 cadenas de cuatro crecimientos.
En total hubo 15 926 crecimientos en este control, incluidos 8894 pasos por lados del borde y 552 por lados con vértices intermedios.
Las etapas iniciales de tamaño dos prueban solo la operación geométrica.

Para Fano se verificaron las trayectorias de la nota con $(w,a)=(1,1),(1,3),(2,5),(3,2)$.
En cada caso se obtuvieron doce piezas y ocho sitios.
Comprobé independientemente la serie mediante los soportes que generan el matroide.
Para pesos $A_i$ la suma que se divide por $(1-t)^3$ es
$$
 \sum_{U\text{ no contenido en una recta}}
 t^{n-\sum_{i\in U} A_i}\prod_{i\in U}(1-t^{A_i}).
$$
Esta expresión agrupa por soporte la fórmula de Tutte para los subconjuntos generadores.
El resultado coincide con contar directamente los divisores de los sitios.
La dilatación entera respeta los contactos y multiplica por $w$ los grupos de los caminos.
La nueva masa $a$ queda libre en la última operación.

## 3. Segunda lectura

Revisé el [programa del autor](control_insercion_por_tres_caminos.py) y su [registro](insercion_por_tres_caminos.log).
Su prueba de cobertura en sumas $n-1,n-2$ identifica las dos orientaciones de las celdas unitarias por su vector de pisos.
El cálculo del traslado en el promedio de los vértices coincide con la regla de las secciones, incluso en la altura común de dos pasos consecutivos.
El muestreo conserva hasta cinco opciones entre las primeras 3001 de una etapa.
Reproduje los dos registros sin diferencias.
El caso de Fano, las cifras y el alcance indicado en el §6 son correctos.
