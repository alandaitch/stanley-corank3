# Reasignación de incidencias a bosques de rectas

Fijemos un espacio lineal de rango tres con pesos positivos arbitrarios.
Llamaremos largas a sus rectas con al menos tres clases.
Para cada peso $x$, haya $n_x$ clases y $s_x$ incidencias con rectas largas.
Pongamos $d_x=\max(0,s_x-n_x)$.

Los vértices auxiliares son las $l$ rectas largas.
Para cada $x$ unimos con aristas de color $x$ las rectas que contengan alguna clase así.
Pueden existir aristas paralelas de distinto color.
Para un conjunto de colores $S$, sea $r(S)$ el rango gráfico de sus aristas juntas.
Éste vale $l$ menos su número de componentes conexas, incluyendo vértices aislados.

**Teorema.** Las desigualdades
$$
\sum_{x\in S}d_x\ \le\ r(S)\qquad\text{para todo conjunto de pesos }S
$$
equivalen a poder reasignar las incidencias dejando un bosque de rectas largas.
Se conserva el inventario de pesos por recta y el número total de clases por peso.
En particular, bajo estas desigualdades, el vector $h$ original es una O-sucesión pura.

**Invariancia.** Partamos del uniforme sobre las mismas clases ponderadas.
Se pierden exactamente los soportes generadores con al menos tres clases sobre una recta no ordinaria.
Cada soporte perdido pertenece a una única recta larga.
Su contribución agrupada depende solamente de los pesos sobre dicha recta y la masa total.
Por tanto cualquier reasignación válida de los inventarios conserva el polinomio dual completo.
Véase también la [identidad de relajación](../geometry/RELAJACION.md).

**Representantes independientes.** Preparemos $d_x$ peticiones idénticas por color $x$.
Cada petición admite todas las aristas de ese color.
Existe un representante por petición formando bosque exactamente bajo las desigualdades del teorema.
La necesidad resulta del rango gráfico. Demostremos la suficiencia para familias arbitrarias de peticiones.
Basta que cualquier subfamilia tenga rango conjunto al menos igual a su cantidad de peticiones.
Las desigualdades lo garantizan aquí, completando cada color presente hasta todas sus peticiones.

Procedamos por inducción. Una sola petición admite una arista que no es lazo.
Si una subfamilia propia no vacía satura su cota, resolvámosla primero por inducción.
Sus representantes forman una base de todas sus aristas disponibles.
Contraigamos esa base. Para otras peticiones, el rango nuevo es
el rango de su unión con la subfamilia saturada, menos el tamaño de aquella subfamilia.
Esto se comprueba uniendo los componentes del bosque contraído.
Por tanto, cada subfamilia restante sigue cumpliendo su cota.
La inducción completa el bosque original.

Si ninguna subfamilia propia no vacía satura, toda esa subfamilia tiene holgura al menos uno.
Elijamos una arista no lazo para cualquier petición. Contraigámosla y eliminemos esa petición.
Cada rango restante disminuye a lo sumo uno. Así vuelve a aplicarse la inducción.
La familia vacía no requiere representante.
Esta prueba es la especialización gráfica del teorema de Rado.

**Del bosque auxiliar al espacio.** Creemos primero una clase privada por incidencia en cada recta.
Para cada color $x$ designemos una ocurrencia de ese peso en cada recta que lo contenga.
Identifiquemos las ocurrencias designadas en cada componente conexa de representantes de color $x$.
Un árbol como ése, sobre $q$ rectas, ahorra $q-1$ copias.
Ninguna identificación mezcla dos ocurrencias de una misma recta.
Quedan $s_x-d_x$ copias incidentes. Completemos hasta $n_x$ con puntos genéricos.

El grafo bipartito entre rectas y puntos incidentes es un bosque.
En efecto, cada árbol monocromo se reemplazó por una estrella sobre sus mismos vértices.
El reemplazo conserva los componentes y sus números de ciclos independientes.
Las demás ocurrencias sólo aportan hojas.
Dos rectas distintas no pueden compartir dos clases, pues formarían un ciclo de cuatro aristas.
Completando las parejas ordinarias obtenemos un espacio lineal genuino.
El rango es tres porque ninguna recta inicial contenía la masa completa.

**Dirección inversa.** En un bosque reasignado, un punto de peso $x$ incidente en $q$ rectas
puede reemplazarse por un árbol de $q-1$ aristas de ese color entre dichas rectas.
Los reemplazos mantienen un bosque.
Para cada $x$ aparecen al menos $s_x-n_x$ aristas.
Descartando las sobrantes se obtienen todos los representantes exigidos.

**Certificado puro.** Cada componente no trivial del bosque puede construirse mediante rectas colgantes.
Si contiene dos rectas que se cortan, empecemos con ambas como lápiz ponderado.
Luego cada nueva recta comparte exactamente un punto con la parte anterior.
El [teorema de rectas colgantes](../../continuacion-2026-11-27/informe.md) conserva un certificado con primer centro real.
Para iniciar otro componente, agreguemos un punto libre, y adjuntemos a éste su primera recta.
La inserción libre es el caso de una nueva recta ordinaria con un punto previo.
Continuemos agregando las demás rectas desde intersecciones simples.
Si inicialmente sólo hay rectas largas disjuntas, tomemos una recta y algún punto exterior.
Su certificado es el prisma ponderado de esa recta y el punto exterior, con centro real.
El resto sigue por las mismas adjunciones. Sin rectas largas sirve el uniforme ponderado.
Esto prueba el teorema. $\square$

## Cuántos puntos genéricos hay que añadir

La mínima cantidad total de nuevos puntos genéricos para alcanzar este criterio es
$$
e=\max_S\biggl(\sum_{x\in S}d_x-r(S)\biggr).
$$
Se admite el conjunto vacío, que aporta cero. Los nuevos pesos se eligen libremente.

**Demostración.** Cada punto nuevo disminuye como máximo una unidad alguna demanda.
Por ello hacen falta al menos $e$. Agreguemos al grafo auxiliar $e$ aristas independientes disjuntas.
Cada petición puede utilizar cualquiera de esas aristas adicionales.
El rango disponible para toda subfamilia no vacía aumenta en $e$.
La prueba de representantes proporciona entonces un bosque completo.
Al eliminar aristas adicionales, incorporemos un punto genérico del peso correspondiente a cada petición liberada.
Esto requiere a lo sumo $e$ puntos y completa el argumento. $\square$

Si sólo se permiten nuevos puntos de peso $b$, las desigualdades para $b\notin S$ son necesarias.
Cuando éstas valen, el mismo número $e$ basta y es mínimo.
En efecto, $e\le d_b$ por las desigualdades que omiten $b$ y monotonía del rango.
Reducir $d_b$ en $e$ verifica simultáneamente todas las restantes desigualdades.

Como caso particular, cualquier espacio ponderado admite una extensión libre que cumple Stanley.
Basta duplicar en puntos genéricos las incidencias necesarias según la fórmula.
La pureza probada concierne a la extensión. Para la ponderación original se requiere $e=0$.

El [programa](despegar_bosque.py) construyó representantes mediante intercambios gráficos y por color.
Comprobó la condición de rango y reconstruyó todas las incidencias del espacio reasignado.
De 240 espacios genuinos, 76 pasaron directamente y 164 requirieron clases adicionales. [Registro](despegar_bosque.log)

## Una variante que preserva hasta un ciclo por componente

Para cada punto original $p$, elijamos un árbol sobre sus rectas largas incidentes.
Con cero o una incidencia no agregamos aristas.
Distintas aristas de estos árboles mantienen la etiqueta puntual $p$, además del peso $w_p$.
El grafo auxiliar resultante es simple: dos rectas reales comparten a lo sumo un punto.

Busquemos exactamente $d_x$ aristas de cada peso $x$.
Exijamos asignar a cada arista elegida uno de sus extremos, sin repetir extremidades asignadas.
Este problema es un flujo entero.
La fuente envía $d_x$ unidades a cada tipo de peso.
Cada tipo conecta con sus aristas, con capacidad uno.
Cada arista conecta con ambos extremos. Cada extremo admite una unidad hacia el destino.
Si el flujo usa todas las demandas, el espacio original cumple Stanley.

**Demostración.** En cada componente conexa, las aristas elegidas no superan sus vértices.
Por tanto, la componente es un árbol o tiene exactamente un ciclo.
En cada árbol del punto $p$, las aristas elegidas separan sus rectas en componentes.
Asignemos una copia del mismo peso por componente.
Dos rectas sólo pueden compartir clases cuando ya compartían ese punto en el espacio original.
Por eso sigue cumpliéndose la unicidad de rectas entre dos puntos.
El recuento de copias es de nuevo $s_x-d_x$, antes de añadir las libres.

Cada componente formada dentro de un árbol puntual se reemplaza por una estrella.
Esto conserva conexión y número de ciclos en cada componente.
En una componente monocíclica, el ciclo del grafo bipartito tiene al menos seis aristas.
Luego es un polígono de al menos tres rectas.
Cada recta del ciclo contiene sus dos intersecciones y al menos otro punto.
Estos otros puntos son distintos entre sí y distintos de las intersecciones.
En caso contrario habría otro ciclo.
Empecemos por el [certificado ponderado del polígono](../geometry/CAMINOS.md).
Añadamos las ramas restantes como rectas colgantes.
Un polígono separado también puede unirse al certificado previo comenzando por un punto libre.
En ese caso tomamos esta nueva clase como base del polígono.
Los teoremas de polígonos y ramas preservan el certificado centrado.
El argumento anterior agrega las demás componentes. $\square$

Este criterio es suficiente para los árboles puntuales elegidos.
Puede ensayarse con otras elecciones cuando un flujo no cubre todas las demandas.
El [programa de flujo](despegar_poligonos.py) reconstruyó 123 de 130 ejemplos.
Verificó los numeradores y 74 componentes monocíclicas. [Registro](despegar_poligonos.log)

Todas las reasignaciones anteriores admiten realizaciones racionales en el plano.
En un bosque elegimos cada recta nueva por su único punto previo.
Hay infinitas pendientes racionales y sólo finitas pendientes prohibidas.
Sobre cada recta elegimos los puntos nuevos evitando encuentros no pedidos con secantes previas.
En un polígono empezamos por rectas racionales en posición general.
Retenemos únicamente sus intersecciones consecutivas y los puntos adicionales escogidos sobre cada recta.
Elegimos las rectas genéricamente para evitar triples accidentales entre los vértices del polígono.
También puede comenzarse escogiendo los vértices genéricamente y trazando sus lados.
En cada paso posterior sólo se excluyen finitos puntos o pendientes.

## Conservar un núcleo ponderado

Elijamos una población $U$ de peso común $b$.
Su complemento $Q$ tiene rango tres y admite un certificado puro conocido.
Pidamos que una proyección del certificado quepa en una escalera individual de $Q$.
Esto último vale siempre para un núcleo homogéneo, por dilatación del dual simple.
También vale si el certificado proviene de una pila con primer centro real.
Para estos certificados, la escalera individual refina la primera contracción e incorpora primero su centro.

Toda recta larga que toque $U$ debe contener como máximo una clase de $Q$.
Sea $s$ la cantidad de incidencias de $U$ en todas esas rectas.
Cuando $|U|\ge s$, el espacio original cumple Stanley.
En general bastan $\max(0,s-|U|)$ nuevos puntos genéricos de peso $b$.

**Demostración.** Conservemos en $Q$ todas sus incidencias y pesos.
Para cada incidencia de $U$ en una recta larga, usemos una copia privada de peso $b$.
La cota asegura suficientes copias. Las sobrantes serán genéricas.
Se conservaron todos los inventarios por recta, luego el polinomio sigue intacto.
Cada recta mixta ahora es una rama colgante unida a su único punto en $Q$.
Cada recta enteramente en $U$ es una componente sin puntos compartidos.
La primera rama se puede acoplar al núcleo en la orientación de su proyección individual.
En efecto, al eliminar todos sus nuevos puntos salvo el último, éste ve solamente partes individuales de $Q$.
La escalera disponible es exactamente la hipótesis.
Las demás etapas de la rama agrandan una sola de esas partes.
La [construcción de ramas](../../continuacion-2026-11-27/informe.md) produce un certificado con primer centro real.
Las próximas ramas se agregan mediante el mismo procedimiento.
Para una recta disjunta empecemos con uno de sus puntos como nueva extensión libre.
Si es el primer punto agregado, sirve también la proyección individual inicial.
Después adjuntemos a éste todos los demás puntos de su recta.
Las clases genéricas restantes se agregan libremente. $\square$

La [auditoría independiente](../geometry/rev_bosque_rado.py) probó identificaciones directas entre clases.
Entre 300 inventarios genuinos detectó 157 bosques y 143 obstrucciones. [Registro](../geometry/rev_bosque_rado.log)
