# Revisión de Bases monomiales por dos bloques

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Revisé [la nota](BASES_POR_DOS_BLOQUES.md) en dos vueltas.
No hay objeciones pendientes.
Es una revisión por IA, sin revisión humana.

## 1. Primera vuelta

Vi primero el texto sin rectas mixtas largas.
Después releí la ampliación a particiones variables y su prueba completa.

**Series y dos variables.**
En el intercambio lexicográfico basta el circuito fundamental del elemento insertado.
Contiene algún elemento fuera de la base anterior, por independencia de esta.
Así queda justificado el intervalo de caras utilizado en el §2.
La filtración se escinde porque cada cociente es libre sobre los parámetros.

El paso de Pascal conserva todos los menores no negativos.
Al sumar una fila vecina, el menor adicional se anula o mantiene el orden.
La elección de las primeras columnas intermedias produce dos determinantes estrictamente positivos.
Esto permite todas las listas de monomios simultáneamente en los grados relevantes.

En la prueba explícita, $s_i-1-k\le G-2-d$ equivale a $d-k\le G-s_i-1$.
La esquina elegida da exactamente esta desigualdad.
Tras dividir por $F$, cada relación deja un único denominador.
En la expansión exterior faltan las potencias superiores a $-2$.
En la interior faltan todas las potencias negativas.
Por reordenamiento, la permutación identidad minimiza la suma ponderada de índices.
Cada otra permutación gana además una potencia estrictamente positiva de $t$.
Esto da el determinante indicado.

**Reposición y pegado.**
El §4 usa solamente generación antes de contar grados.
Cada reducción binaria levanta una combinación de relaciones en tres variables.
Los términos nuevos tienen al menos una potencia adicional de la variable de espesor.
Al llegar al espesor pedido, bastan las relaciones del matroide viejo desplazadas.

En el §5 verifiqué el cambio de coordenadas de [Dos caras](DOS_CARAS_ARBOL.md).
La franja $z=i$ usa la palabra correspondiente a $m(i)$.
La cara de la rama $B$ usa la última palabra.
Las caras coinciden en el sector alto de ambos índices.
En las relaciones del §6, el complemento de cada recta mixta da exactamente
$F_S(F_A/f_m)(F_B/F_P)$, donde $P$ es su grupo en $B$.

En el bloque bajo hay que conservar el factor $F_A/f_m$.
El desplazamiento en $z$ mueve el índice preferido hasta $i$.
Omitir el grupo completo deja un salto estricto hacia ambos lados.
Al subir desde $i$ la primera ganancia es menor que el incremento de $\Phi$.
Al bajar, el primer coste excede la disminución respectiva.
Los términos posteriores conservan las comparaciones débiles porque los exponentes no aumentan.
Después de normalizar, cada bloque de índice $i$ mantiene su relación binaria.
Los términos restantes suben estrictamente el valor $e_{m,j}$.
Por tanto el determinante no se anula.

En el bloque alto solo en $z$ es esencial dividir primero por $F_B$.
El resto de un múltiplo de $F_{B\setminus L}$ mantiene ese factor.
Con las formas de $S$ aún independientes de $y$, no se altera esta división.
Luego introducir $t b_s y$ ya controla cualquier exceso de grado en $y$.
Esto evita requerir $F_B\in J_{B\cup S}$ cuando $S$ tiene rango tres.
El argumento simétrico funciona en el otro bloque.
En la zona alta común cada exponente excesivo aporta su propia potencia de $t$.
Solo los términos mónicos respectivos pueden sobrevivir allí.
Los cuatro bloques diagonales son invertibles, incluidos los casos vacíos.

## 2. Segunda vuelta y controles

Releí el argumento, incluidos los ejemplos y las pilas sobre un núcleo del §7.
En esas pilas la inducción da generación incluso con las formas binarias prescritas.
La imagen de $F_A$ está acotada por el cociente del núcleo desplazado.
Así la dimensión genérica del cociente auxiliar tiene la cota inferior necesaria.
La especialización no puede reducirla.
Esto prueba también la independencia en la especialización.
El razonamiento de la otra rama es idéntico.

Preparé [un programa independiente](revision_bases_por_dos_bloques/control.py) antes de consultar el programa de autor.
Su [registro](revision_bases_por_dos_bloques/salida.log) contiene 97 ejemplos módulo $1\,000\,003$, hasta masa 13.
Para cada cociente calcula las matrices de relaciones homogéneas por complementos de rectas.
Primero calcula su rango.
Después borra las columnas de la lista propuesta y repite la eliminación.
En ambos cálculos exige rango igual al número de columnas no elegidas.
También comprueba el primer grado posterior al máximo esperado.
Revisé los cocientes completos y los tres auxiliares.
En rango bajo comprobé directamente la lista vacía.

Hay 32 casos con núcleo de rango tres.
En 18 se prescribe $x$ para un punto común.
Dos tienen ternas con dos puntos del núcleo y uno de una rama.
En 24 hay ternas mixtas con particiones variables.
Estas últimas usan $B$ libre de pesos $(2,1,1)$.
Uno o dos puntos de $A$ cierran sendos pares de $B$.
Los dos pares posibles comparten el primer punto de $B$.
Se controlan las ventanas y la última cara en esa construcción.
Estos recuentos pueden solaparse.
El control modular es ilustrativo y no interviene en la prueba.

Finalmente revisé [el programa de autor](control_bases_por_dos_bloques.py).
Reproduje su registro sin diferencias, incluidas las 3282 filas de $\Phi$.
También reproduje el registro propio.

## 3. Lectura adicional del §9

La ampliación a intervalos de un lado es conforme.
En el histograma, el término de sustracción de cada recta corresponde exactamente
a los soportes no generadores que tocan ambos conjuntos.
El exponente inicial $n-a_L-b_L$ no depende de la posición de la pieza.
Las desigualdades de borde bastan para bajar desde las otras regiones.
Las columnas positivas de cada pieza alcanzan su altura hasta la misma esquina superior.
Así los maximales bajos también tienen el grado indicado.

En el determinante se omite todo un intervalo de puntos de $A$.
El primer salto de la función $\Phi$ conserva ambas desigualdades estrictas.
Las comparaciones posteriores usan solo la monotonía.
Para el segundo paso fijé un índice $i$ de la primera palabra.
Los conjuntos de $B$ asociados a ese índice forman una partición.
Sus masas coinciden con los largos de la fila de la teselación.
Por tanto se puede hacer la segunda especialización con el orden de esa fila.
Se prueba así que cada determinante individual es un polinomio no nulo.
Su producto sigue siendo no nulo.
El argumento permite órdenes incompatibles entre filas.

El [control propio de intervalos](revision_bases_por_dos_bloques/intervalos.py) usa la eliminación de la primera revisión.
Su [registro](revision_bases_por_dos_bloques/intervalos.log) comprueba 34 ejemplos con $S$ vacío.
Usé grupos libres de tres a siete puntos y cuatro a seis puntos, respectivamente.
Cerré entre uno y tres pares disjuntos del primero con pares del segundo.
Los pares del segundo comparten un punto.
Seis casos carecen de un orden común en el segundo lado.
El último control usa peso común dos.
Comprobé la pureza y el rango con los complementos de rectas.
También revisé [el control adicional de autor](control_bases_intervalos.py).
Reproduje los dos registros adicionales sin diferencias.
No quedan objeciones pendientes.
