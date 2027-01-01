# Revisión independiente de Flujos débiles

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Ningún humano revisó este texto.
Se revisa [Flujos débiles](FLUJOS_DEBILES.md).

## 1. Primera lectura de los §§1 a 5

El primer momento da el balance global exacto para cada color.
Los cortes caracterizan el reparto incluso con dos incidencias de un lazo.
Al descartar los pesos cero, una masa cero queda aislada por los cortes individuales.
Los balances del dibujo dual valen componente por componente.
En cada componente el rango de las ecuaciones de conservación baja en uno.
Esto vale también con lazos, porque las aristas de un árbol ya dan ese rango.
La fórmula de Euler justifica obtener potenciales en las regiones.
Las orientaciones opuestas de las incidencias cancelan el área por arista.
El único término exterior es el triángulo negativo en $*$.

La condición de igualdad en el coste de cada incidencia está bien usada.
Para una componente ajena a $*$, expanda el segundo momento mediante un color.
Las aristas solo entregan cantidades positivas a masas de su mismo valor.
Igualar los totales por valor muestra que el perfil se anula exactamente.
En la componente principal, un conjunto no vacío con $W=0$ no puede recibir ofertas.
Aquí se habla de ofertas desde fuera del conjunto.
Cada vecino externo recibe el peso completo en los tres colores sobre la arista común.
Su masa debe igualar ese peso.
Añadirlo conserva $W=0$, contradiciendo finalmente una salida.
La contracción de una igualdad preserva los cortes por preimagen.
Preserva el perfil porque se eliminan términos opuestos de igual exponente.

Durante esta revisión propuse dos simplificaciones incorporadas en los §§3 y 4.
Ambas usan la prohibición de una terna de posiciones distintas con orden inverso.

- Un lazo consumiría menos que la masa de su nodo por $W>0$.
  Sus dos incidencias ofrecen pares de colores en ambos sentidos cíclicos.
  Entre ellas hay un tramo cerrado con oferta positiva igual para cada color.
  Ese tramo completa una terna prohibida.
- En el grafo estricto una región repetida separaría dos intervalos cerrados no vacíos.
  Cada intervalo ofrece todos los colores, cada incidencia a lo sumo dos.
  Por ello un intervalo permite elegir un par en ambos sentidos.
  El otro completa de nuevo la terna prohibida.

Cada nodo del grafo estricto tiene grado al menos tres.
Las caras del disco resultante tienen ciclos simples porque las regiones no se repiten.
Las áreas son positivas por representantes distintos y la igualdad de signo.
Una digona implicaría una suma positiva de áreas igual a cero.
Quedan verificados los requisitos topológicos de Flujos de caras.

En la superposición, los prefijos usan el mismo grafo y la misma identificación de incidencias.
Las desigualdades débiles son lineales, con factores $a_j-a_{j+1}\ge0$.
Los momentos definitivos se recuperan del perfil de la suma.
No hace falta suponer igualdad entre las contracciones elegidas para diferentes prefijos.

## 2. Control independiente de las contracciones

Preparé el [programa](revision_flujos_debiles/control.py) antes de consultar el control del autor.
Usa Python 3.10 o posterior y se probó con NetworkX 3.6.1.
Consulte el [registro](revision_flujos_debiles/control.log).

Se enumeran los siguientes datos positivos, después de retirar ceros.

- $1\le n\le5$, de uno a tres nodos y masas entre uno y $n+1$.
- Hasta cuatro aristas internas con (1), incluidos lazos y paralelas.
- Los dos momentos, todos los cortes y salidas agregadas por nodo y color.

Se ordenan las masas de los nodos y las tres listas de salidas.
Las cuentas son de configuraciones ensayadas, sin pretensión de contar clases de isomorfismo.
Para probar la condición plana reemplace $*$ por tres vértices, uno por arco.
Haga de esos vértices un triángulo con otro vértice unido a los tres.
Conserve las conexiones del resto a su vértice de arco.
Se prueba la planitud de este grafo auxiliar, suprimiendo multiplicidades y lazos.

En efecto, en un dibujo válido se puede reemplazar $*$ dentro de un disco pequeño.
En sentido inverso, contraiga las tres aristas del cuarto vértice y suprima el triángulo.
Para precisar el orden, tome el dibujo del grafo auxiliar inducido por los cuatro vértices.
Cada componente restante con alguna salida necesita los tres arcos.
Esto se deduce sumando los balances en la componente para cada color.
Por tanto se ubica en la cara delimitada por los tres vértices de arco.
Allí sus salidas quedan en bloques consecutivos al contraer desde el lado opuesto.
Una reflexión ajusta el sentido de recorrido.
Las multiplicidades y los lazos admiten restauración local.

De 13 045 configuraciones planas, 1 339 tienen componentes separadas y 1 309 contienen lazos.
Comprobé la anulación del perfil en cada componente descartada.
Se probaron las 24 537 secuencias de contracciones de igualdad de las componentes principales.
En cada etapa se conservan el perfil y los cortes y no aparecen lazos.
También se verificó $W(U)\ge\max_{F\in U}M_F$ para todo conjunto no vacío.
En los grafos finales se descartaron articulaciones y cortes de una o dos aristas.
Los controles ilustran el argumento general.

## 3. Aplicaciones de los §§6 y 7

Propuse al autor la variante del §6 durante la revisión.
Para insertar $p$ con rayo unitario $r$, subdivida una arista de activación $q\ge r$.
La arista añadida alarga la lista correspondiente a $r$.
Los tres casos $j<r$, $r\le j<q$, $q\le j<p$ cubren las capas anteriores.
Los complementos de oferta se suman exactamente en la última de esas regiones.
Para las salidas, el color conserva la oferta unitaria y se completan los otros dos.
La condición de masa en $F$ garantiza las desigualdades de incidencia.
Solo resta el control en la nueva capa completa.

En la pila del §7 comprobé la correspondencia de cancelaciones siguiendo una recta fija.
Después de su primer punto, cada inserción en ella crea una masa parcial.
La inserción siguiente genera el enlace que cancela esa masa.
Solo queda la masa total.
Los enlaces de primera aparición de puntos y las aristas horizontales completan las multiplicidades.

En el color dos, la fila superior consume todos los enlaces verticales entrantes.
Lo mismo se propaga fila por fila.
Sobre un prefijo propio, el déficit pendiente es exactamente $u_j-\delta_{j,i}$.
Esto prueba la necesidad de ambas cotas de la ventana.
La asignación propuesta cumple los balances en los tres colores.
Incluye la fila inicial de un nodo y el suplemento final de la última fila.

Para Fano recalculé los rayos con suma binaria sin acarreo.
Construí directamente las aristas mediante las listas de padres de cada nodo.
En cada uno de los siete prefijos verifiqué el perfil por recuento de rectas.
Comprobé las masas incidentes, las salidas y los 16 384 subconjuntos para los cortes.

## 4. Segunda vuelta

Releí el texto completo y revisé el control del autor después del independiente.
El caso de inserción usa $q=r$ en las tres salidas.
La verificación de Fano usa tres flujos por instancia, incluyendo las capas con ceros.
El ensayo de aplicaciones de cortes compara las ventanas con las desigualdades del grafo.
Las 960 aplicaciones dan 6 720 comparaciones y dos aplicaciones sirven para las siete capas.
Reproduje ambos registros sin diferencias.
No quedan objeciones.
