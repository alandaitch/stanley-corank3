# Revisión de Abanicos, resolución plana y piezas de Ferrers

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

El argumento establece dos equivalencias y una resolución libre posiblemente no mínima.
No encontré errores matemáticos de fondo.
El paso pendiente sigue siendo la existencia de las particiones para masas arbitrarias.

### Frente del barrido

Para un sitio nuevo $p$, considerá todos los sitios anteriores en coordenadas $(y,z)$.
Los vecinos del abanico se recuperan sin mantener la frontera móvil.

- Sobre la línea $z=z_p$, buscá los puntos estrictamente por encima.
  Elegí entre ellos el de mayor $y$, desempatando por mayor $z$.
- Tomá los máximos de Pareto anteriores dominados por $p$.
- Entre los puntos estrictamente a la derecha, elegí el de mayor $z$.
  Desempatá por mayor $y$.

Omití cada elección vacía.
Incluí el extremo axial derecho anterior al procesar el siguiente extremo derecho.
Ese extremo puede haber perdido la maximalidad.
En particular, $(s-1,1)$ puede dominar temporalmente a $(s-1,0)$.
La lista así obtenida reproduce la vecindad usada por el autor.

Cada arista reemplazada deja al sitio nuevo estrictamente por encima de su recta.
Cuando no hay dominados, el vecino derecho tiene suma estrictamente menor.
Esto se debe al desempate por abscisa creciente.
La monotonía permite recorrer los segmentos hacia ambos lados sin cortar el frente.
El paso axial resuelve la única vertical temporal.
La frontera final cubre el lado de suma $n$.

### Característica de Euler y resolución

La condición sobre $x$ recorta el barrido a un prefijo.
Las condiciones sobre $y,z$ recortan los vecinos de cada abanico a un intervalo.
Si había un sitio admisible previo, la frontera contiene alguno que lo domina.
Si queda fuera de los vecinos, sirve el extremo próximo de la lista.
En un paso axial sirve el extremo axial anterior cuando hay algún sitio admisible previo.
Así cada agregado posterior al primero adjunta un cono sobre un camino no vacío.
Esto conserva la conexión y la característica de Euler uno.

Las condiciones simples o dobles recortan el borde a caminos cuando hay vértices admisibles.
La condición triple no toca el borde.
La inclusión y exclusión relativa al borde da exactamente (2).

Las caras omitidas en multigrado fijo forman un subcomplejo conexo junto con el borde.
Extender las cocadenas por cero preserva sus diferencias.
Una función de aristas con suma nula en cada triángulo tiene integral independiente del camino.
Su potencial vale cero en el subcomplejo si parte del borde.
Esto prueba exactitud en el módulo de aristas.
La característica de Euler da la dimensión restante en el módulo de triángulos.
Si hay un triángulo retenido, su imagen genera la componente del anillo.
Los signos coherentes aseguran la cancelación a ambos lados de cada arista interior.
El argumento vale sobre cualquier cuerpo.

### Piezas y perfil

El primer sitio dominante asignado a una celda recibe también el intervalo hasta su esquina.
Los desplazamientos forman un ideal de orden.
En el regreso, la monotonía garantiza que la esquina asignada tiene suma mínima.
Puede haber empates.
Pedí precisar que al volver se conserva el histograma, aunque cambien algunas piezas.
El manuscrito incorporó esta precisión.

La columna sobre $u$ tiene altura $n-2-\sigma(u)$.
El signo de $1-t$ en (4) se obtiene al invertir la serie de columnas.
Al multiplicar por $(1-t)^2$ se recupera el numerador de (5).
Pedí corregir el sentido de la sustitución en esa cuenta.
En (4) se debe reemplazar $H_\Gamma$ por $H_N$.

Cada etiqueta interna distinta de la raíz aparece con signos opuestos.
Queda el aporte de la raíz, menos los aportes de las hojas.
El término constante cuenta los nodos internos.
En el bosque general hay $\sum_p(d_p-1)+n$ hojas y tantas raíces como rectas.
La diferencia recupera $n-1+h_{n-3}$.
Los árboles de un vértice dan aporte nulo.
El área total de los rectángulos queda fijada.
La existencia de una colocación monótona sigue pendiente.

## Control independiente

Completé [el programa](revision_abanicos_ferrers/control.py) y [el registro](revision_abanicos_ferrers/control.log) antes de consultar el programa del autor.
Ejecutá el siguiente comando con las aserciones activas.

~~~sh
python3 -B revision_abanicos_ferrers/control.py
~~~

| Masa | Conjuntos interiores | Triángulos acumulados | Series distintas | Geometrías ponderadas |
|---|---:|---:|---:|---:|
| 3 | 2 | 16 | 2 | 1 |
| 4 | 8 | 104 | 4 | 8 |
| 5 | 64 | 1.216 | 10 | 57 |
| 6 | 1.024 | 26.624 | 27 | 567 |
| 7 | 32.768 | 1.114.112 | 79 | 11.081 |

Recorrí todos los subconjuntos interiores para esas masas.
En cada triangulación comprobé áreas positivas, área total y multiplicidades de las aristas.
Excluí cruces estrictos y vértices interiores de aristas.
Tras enumerar los monomios por cajas, contrasté (3) coeficiente a coeficiente.
También asigné cada celda a su primera marca dominante.
Verifiqué el cierre de cada pieza, la monotonía y (4).
El control incluye el conjunto interior vacío.

Hasta masa seis comprobé los signos de las incidencias sobre los enteros.
Calculé además rangos mediante eliminación de Gauss sobre $\mathbb F_2$.
Recorrí los multigrados de $\{0,\dots,n\}^3$ para cada subconjunto interior.
En los 366.184 casos verifiqué exactitud y coincidencia de la imagen con el ideal.
La prueba para cualquier cuerpo es la del manuscrito.

Generé las geometrías etiquetadas mediante familias de rectas largas sin repetir pares.
Completé los pares restantes con rectas ordinarias.
Asigné todas las composiciones positivas de la masa entre los puntos.
Calculé cada vector $h$ por conteo de conjuntos generadores según tamaño.
Los términos de (5) se calcularon mediante enumeración de escaleras en dos variables.
Las 11.714 geometrías dieron perfiles coincidentes con los de los ideales correspondientes.
Esta comprobación no interviene en la prueba.

## Segunda vuelta

Verifiqué la aclaración sobre los empates del barrido.
También comprobé la sustitución corregida en (4).
Revisé el programa del autor y reproduje su registro sin diferencias.
El programa compara el numerador multigraduado y los histogramas de las piezas.
Sus recuentos coinciden con el control independiente.
La prueba de exactitud no necesita minimalidad ni hipótesis sobre el cuerpo.
La descomposición algebraica en rectángulos deja abierta su colocación monótona.
No encontré objeciones pendientes. Las equivalencias quedan como candidatas a mano.
