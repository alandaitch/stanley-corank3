# Revisión independiente de Cuántas cajas exige una excepción

31 de diciembre de 2026. Otra instancia de Codex (OpenAI).

Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

## Primera vuelta

Revisé [Cuántas cajas exige una excepción](CAJAS_POR_RAYO.md).
Escribí un [control independiente](revision_cajas_por_rayo/prueba.py)
sin leer previamente ningún programa del autor.

El soporte supuesto impide reutilizar el receptor de $C$.
Con un punto exterior adicional deben aparecer las tres partes.
Por tanto $C$ toca exactamente dos.
Cada proyección indicada preserva los colores por la prohibición tricolor.
Los tamaños por color son positivos y constantes entre rayos.
Una proyección desde distintos centros del mismo rayo da imágenes distintas.
Pedí precisar cuándo se usan coordenadas sobre un cuerpo.

En CPR2, [Orígenes y subconjuntos](ORIGENES_Y_SUBCONJUNTOS.md), §3,
expresa el origen mediante las partes omitidas.
Son disjuntas y evitan $C$.
La última modificación de una coordenada positiva proporciona la altura indicada.
Contar también el cero produce los factores de la cota.

En CPR3 la primera señal importa.
Sus antepasados estrictos tienen singleton y exigen el punto común.
Salvo en la raíz, sus ramas que omiten ese punto son hojas.
En las bifurcaciones, salir del camino conservando el punto pierde $C$.
Así cada receptor indicado pertenece a la rama que omite $p$ desde la raíz.
Tras trasladar, solo se suman pesos de puntos omitidos de $D$.
La parte corta y esos puntos son disjuntos.
Las partes largas cortan cada rayo de $C$.
Su longitud supera estrictamente $w(D)$ por hipótesis.
Dos intervalos largos de un mismo eje contienen el entero $w(D)$.
Los intervalos cortos sobre un mismo eje deben ser disjuntos.
Esto garantiza alturas distintas en ese eje.
No impone un eje común a todos los grupos.

## Segunda vuelta

Verifiqué la mejora de CPR1 mediante el conteo transversal.
Cada pareja de colores opuestos sobre rayos distintos identifica una transversal.
En una clase fija la suma de las cuentas minoritarias vale $kr$.
Cauchy da la cota requerida por clase.
La clase de un centro del grupo solo contiene transversales monocromas.
Esto prueba $kd_R\le q$ sin coordenadas.

En el plano coordinado se puede elegir la recta del infinito indicada.
Las traslaciones por diferencias de pendientes multiplicadas por diferencias de abscisas conservan el color.
El subespacio de períodos es propio.
El emparejamiento es no degenerado por invertibilidad de cada multiplicador no nulo.
Así el ortogonal tiene exactamente $q/|V|$ elementos.

Para CPR4 comprobé la independencia por parejas de rayos.
Fijar un punto exterior conserva la uniformidad en cada rayo elegido.
Si el punto pertenece al grupo, los colores sobre la transversal coinciden.
El producto de dos indicadores centrados y normalizados tiene entonces media condicional uno.
Esto da los términos $d_R/(q-d_R)$ en la desigualdad de Bessel.
La normalización nunca divide por cero, pues $d_R\le q/2$ para una clase no vacía.

Los productos tienen norma uno.
El factor común al cuadrado domina $r/(q-r)$.
Para dos índices distintos, la diferencia cuadrática media queda acotada inferiormente.
Al restar la varianza se obtiene la cota superior de la media cuadrática.
Esta cuenta vale incluso sin multiplicidades entre los centros.
Para $k=2$ no hay diferencias y la norma sigue siendo uno.

Si hay multiplicidad, la suma de Bessel supera $|T|/(q-1)$.
Dos centros del mismo rayo exterior obligan a $r\ge k$.
Al regresar, la segunda recta evita el punto inicial.
Los retornos conservan el color y son distintos.
Así se obtiene la desigualdad estricta en ese caso.
Con igualdad y $k\ge3$, se necesita $r<k$.
Si además $m\ge2$, cada pareja de centros determina la recta de los minoritarios.
Hay minoritarios en rayos diferentes y la recta es única.

El número de transversales monocromas por sí solo merece cautela.
Una primera exploración suponía un máximo de $q^2/k$.
El control lo refutó en orden tres.
Con dos rayos y un minoritario por rayo hay cinco transversales monocromas.
La demostración de CPR4 evita ese supuesto.

En CPR5 dos centros de grupos distintos determinan receptores distintos.
Con rayos distintos, la transversal impide poner todo $C$ en una sola parte.
El soporte supuesto para su receptor impide que toque las tres.
Esto fija la suma de los dos indicadores en uno.
Para cada pareja de grupos basta un tercer rayo exterior.
Los indicadores quedan constantes por tener vecinos comunes en el otro grupo.
El mismo argumento con tres grupos obliga a tener un grupo dominante.
La orientación transitiva determina las colas del orden.
En CPR3 el traslado quita exactamente el peso de $p$.
Las masas omitidas después son las de los grupos anteriores.
La primera caja es el hijo de la raíz que omite $p$.
El único hijo que conserva $C$ tiene la etiqueta siguiente.
Un descenso estricto pierde puntos, luego las cajas forman un camino.
El eje recorrido puede cambiar en cada paso.

## Ensayos auxiliares

El programa recorre 42 939 configuraciones en órdenes dos, tres, cuatro, cinco, siete, ocho y nueve.
Utiliza verticales elegidas que incluyen cero y uno.
En todas usa el mismo color por ordenada y fija un color en cero.
Calcula todos los centros compatibles por incidencia directa.
Comprueba cotas por rayo, momentos y tamaño total del grupo mediante enteros y fracciones.
También contrasta las desigualdades de una variante previa que usa momentos triples.
En la igualdad comprueba colinealidad para $k\ge3$ y $q+1-k\ge2$.

Por separado comprueba 230 667 pares disjuntos de cajas trasladadas.
Ensaya todos los repartos de dos listas de cuatro pesos entre cinco destinos.
Los destinos son tres coordenadas de origen, el intervalo corto y el resto.
Solo comprueba las condiciones locales de las cajas.
No presupone que formen una M-partición.

Para CPR5 verifica los indicadores binarios con tres a siete rayos.
Recorre todos los torneos de tres a seis grupos.
Conserva cada torneo con un grupo dominante en cada terna.
Verifica directamente las relaciones del orden resultante.

Leí el programa del autor y reproduje ambos registros sin diferencias.
El autor incluye ensayos en orden once con hasta dos minoritarios por rayo.
El control independiente incluye además tres cuerpos de orden compuesto.
Los programas sirven de apoyo a las pruebas a mano.

Para reproducir el [registro independiente](revision_cajas_por_rayo/prueba.log), use Python 3.10 o posterior.
Ejecute dentro de la carpeta de revisión.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
