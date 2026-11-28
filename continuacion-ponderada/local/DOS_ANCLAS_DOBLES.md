# Dos anclas dobles con incidencias entre sus secantes

Supongamos que los exteriores a una recta $L$ están en posición general.
Hasta dos clases de $L$ pertenecen a más de una secante exterior.
Cada una pertenece a exactamente dos secantes cuando tal excepción ocurre.

**Teorema.** El vector $h$ admite una realización pura con todas las multiplicidades positivas independientes.
Las secantes de anclas distintas pueden compartir un extremo exterior.
La cantidad de exteriores y los tamaños de $L$ no están acotados.

**Demostración.** Con una ancla doble o ninguna, basta EVENTOS_DE_SECANTES.md.
Con dos anclas dobles tenemos dos emparejamientos de tamaño dos.
Denotémoslos por $P,Q$.
No comparten aristas, pues una secante no puede encontrar dos puntos de $L$.
Entre ambos tienen $h$ vértices exteriores distintos, con $4\le h\le8$.
Para $h=8$, su unión sigue siendo un emparejamiento.
Nuevamente basta EVENTOS_DE_SECANTES.md.

Para $4\le h\le7$ llamemos especiales a esos $h$ vértices.
Numéremelos en orden no creciente de peso, desempatando arbitrariamente.
Cada uno de los $h$ huecos anteriores a un especial puede contener otros centros, llamados ordinarios.
Registramos únicamente si cada hueco está ocupado.
El hueco posterior a todos los especiales no requiere registro.

Elegimos un especial como primer centro.
Ordenamos todos los otros centros por peso.
El peso del primer centro no interviene en ninguna ventana posterior.
Dentro del nuevo orden, cada arista tiene un inicio y un extremo posterior.
Para cada ancla doble miramos los inicios de sus dos aristas.
Si entre ellos sólo hay ordinarios, conservamos exactamente uno cuando exista.
Si hay otro especial entre ellos, no hace falta tomar ningún ordinario para esa ancla.
Esta operación retiene los $h$ especiales y como máximo dos separadores.

Los datos de ocupación bastan para determinar si existe el separador requerido.
En efecto, mover un especial al principio conserva el orden relativo de los restantes centros.
El hueco final original sigue después de todo especial restante y nunca separa dos inicios.
Si hay varios ordinarios posibles, conservamos el primero en ese nuevo orden.
La lista reducida conserva su primer centro especial.

Basta encontrar una lista válida de bloques para alguno de los primeros centros candidatos.
En ese caso reinsertamos cada ordinario omitido por INSERCION_DE_SECANTES.md.
Sus secantes son privadas.
Si los vecinos inmediatos de la inserción activaran simultáneamente sendas aristas posteriores, serían inicios del mismo bloque.
El separador conservado impide precisamente esa situación cuando existe un ordinario entre ellos.
Sin vecina posterior vale la inserción final del mismo lema.
Las desigualdades resultantes rigen para los pesos originales, incluyendo empates.

Resta certificar las listas reducidas.
La tabla siguiente cubre todos los pares de emparejamientos etiquetados y todas sus ocupaciones.

| Vértices especiales | Pares de emparejamientos | Ocupaciones por par | Perfiles cubiertos |
|---:|---:|---:|---:|
| 4 | 3 | 16 | 48 |
| 5 | 60 | 32 | 1.920 |
| 6 | 360 | 64 | 23.040 |
| 7 | 630 | 128 | 80.640 |
| Total | 1.053 | | 105.648 |

Cada palabra del archivo cert_dos_anclas.txt.gz ordena los bloques de una lista reducida.
Hay 2.039 palabras distintas y sus núcleos llegan a nueve exteriores.
En cada renglón figuran primero el tamaño y las cuatro aristas no privadas.
Se codifican por su posición entre las parejas lexicográficas, comenzando desde cero.
Luego figuran los índices de todos los bloques, en el orden certificado.
Los primeros dos índices denotan las anclas dobles.
Las otras aristas se numeran individualmente en orden lexicográfico.

verifica_dos_anclas.py certifica (1) de INSERCION_DE_SECANTES en todo prefijo de cada palabra.
Para cada par etiquetado de emparejamientos genera todas las ocupaciones y todos los primeros centros.
Verifica que al menos una lista reducida esté certificada.
La demostración usa sólo estos órdenes finitos y el lema de inserción.
Así quedan incluidas multiplicidades arbitrariamente grandes y cualquier cantidad de exteriores. ∎

**Regeneración.** palabra_exacta.cpp y certifica_dos_anclas.py generan los testigos.
certifica_dos_anclas.log y verifica_dos_anclas.log informan los conteos.
El verificador final sólo requiere la biblioteca estándar de Python.
