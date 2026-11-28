# Dos reducciones ponderadas que fallan

## Truncar un certificado proveniente de algún dual simple

Tomemos cuatro puntos en posición general con pesos $(3,3,3,1)$.
El vector dual es $(1,3,6,10,12,12,7,3)$.
Los independientes se cuentan tomando complementos que tocan al menos tres puntos originales.
El programa prohibicion.py enumera esas posibilidades.

El coeficiente de $y^7$ en $(1-y)^3h(y)$ vale $6$.
En un dual simple con $n\ge10$ ese coeficiente siempre es no positivo.
En efecto, la fórmula por conjuntos generadores da
$[y^7](1-y)^3 h(y)=-\#\{L:|L|=n-7\}$.
Esto también vale cuando $n=10$.
Los términos correctivos de puntos simples recién aparecen desde grado $n-1$.
Por tanto ningún vector de un dual simple empieza con ese prefijo completo.
Un testigo truncado de rango mayor tampoco puede realizarlo.

## Estirar los planos coordenados del certificado simple

Tomemos cinco puntos en posición general, con pesos $1,2,3,4,5$.
Su simplificación tiene como certificado único tridimensional todos los monomios hasta grado dos.
Su vector simple es $(1,3,6)$.
Permitamos reemplazar cada celda unitaria por una caja.
El espesor en cada eje puede depender arbitrariamente del eje y del índice.
Todas las celdas dentro del mismo plano coordenado comparten ese espesor.

La pureza impone un espesor común $L$ para los índices uno y dos.
En efecto, los maximales simples son todas las ternas de suma dos.
Comparar $(1,1,0)$ con $(0,2,0)$ iguala un primer espesor con otro segundo.
Comparar $(1,0,1)$ con $(0,1,1)$ iguala dos primeros espesores.
Las permutaciones relacionan los tres primeros y los tres segundos.
Quedan libres los espesores iniciales $a,b,c$ de índice cero.

El peso total quince impone $a+b+c+2L=15$ por el grado maximal.
Hasta permutar los ejes hay exactamente 38 cuádruplas positivas.
El volumen de un certificado así es

$$
 abc+2L(ab+ac+bc)+L^2(a+b+c).
$$

Se obtiene sumando las cajas asociadas a las diez ternas simples.
El objetivo tiene 225 bases, contando una copia de cada punto elegido.
Ninguna de las 38 cuádruplas produce ese volumen.
El programa estirar.py enumera las cuádruplas y verifica además todos los grados.
Esto descarta la dilatación separable aun permitiendo espesores ajenos a los pesos.
La conclusión se limita a esta construcción.

## Asignar un eje distinto a cada maximal del ideal canónico

Tomemos ocho puntos, con estas rectas largas:

- $\{3,5,6,7\}$,
- $\{2,4,6\}$,
- $\{0,1,4,5\}$.

Cada par restante determina una recta ordinaria. Las intersecciones cumplen el axioma de unicidad.
En la configuración simple, el testigo canónico producido por D tiene catorce maximales.
La lista completa figura en ejes_exactos.cpp.
Aumentamos el peso del punto cinco desde uno hasta cinco.
Permitimos sumar cuatro unidades a cada maximal, independientemente en cualquiera de los tres ejes.
Tomamos todos los divisores de los máximos resultantes.

El vector buscado es $(1,3,6,10,13,15,15,15,15,14)$.
El programa comprueba los $2^{12}$ subconjuntos de los elementos etiquetados.
Después recorre las $3^{14}=4.782.969$ asignaciones de ejes posibles.
Ninguna produce el vector buscado.
ejes_apices.py obtiene independientemente la inviabilidad mediante restricciones booleanas.
La enumeración exhaustiva en C++ puede ejecutarse sin ese solver auxiliar.

El obstáculo depende del ideal canónico elegido.
Al quitar primero el punto cinco, aparecen partes de tamaños $3,1,3$.
Un certificado compatible distinto existe, por el criterio de dos rectas incidentes largas.

## Pila de centros reales con el punto excepcional primero

En las tres rectas cuádruples concurrentes de ELIMINACION_TRIPLES, quitemos el punto común primero.
La escalera de su contracción tiene partes $(3,3,3)$ y solamente dos cortes.
En la eliminación quedan tres triples disjuntos sobre nueve puntos.
Para cualquier siguiente centro, su contracción tiene una parte doble y seis unitarias.
Por tanto su escalera tiene seis cortes distintos.
La diferencia de pesos totales entre estas dos escaleras vale uno.
La contención exige cubrir cada corte superior mediante un corte inferior o su predecesor.
Los dos cortes inferiores cubren a lo sumo cuatro cortes superiores distintos.
Así falla cualquier pila de un eje formada por centros reales con ese comienzo.
El pegado por paridades sí construye el ideal puro correspondiente.
