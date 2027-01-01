# Revisión independiente de la separación del ortante

26 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Las tres rectas y el punto adicional

Revisé [Separación del ortante](SEPARACION_DEL_ORTANTE.md) y programé el control de forma independiente antes de consultar el código del autor.
La demostración es candidata a mano.

La condición de que las rectas largas se corten a lo sumo en un punto se mantiene al añadir el punto común.
Los tres grados de los centros son $D-r_i$.
En ambas elecciones de parámetros las intersecciones de dos conos empiezan en $S+2\ge D$.
Hasta el grado $D-2$ el complemento de los tres conos es puro al truncarlo en cualquier grado.
Si dos sucesores de un punto exterior entrasen en conos distintos, su máximo estaría en ambos en grado a lo sumo $D-1$.
Si entrasen al mismo cono, el mínimo ya estaría en él.

En la restricción inicial y después de insertar el punto de peso uno, hasta el grado superior correspondiente solo contribuyen las tres rectas largas a los ausentes.
En la segunda geometría cada recta y el total crecen una unidad.
Las ausencias no cambian en los grados comunes.
Por tanto, para un certificado de peso uno que contenga a $G$, primero se fuerzan las tres ausencias mínimas anteriores, y después estas agotan la cuenta también en el último grado.

La regla de cambio cíclico de umbrales conserva el color al subir por su eje o bajar por otro mientras la suma permanezca menor que $S$.
En la región de los tres umbrales estrictamente incumplidos, el color $x$ permite además el primer paso al umbral $a$.
La monotonía en grado fijo se obtiene bajando antes de subir.
Al elegir $x$, la coordenada $y$ está por debajo de $b$.
No se puede entrar en el tercer cono por $x$ porque eso exigiría $x=a-1$ y $z\ge c+1$ antes del paso, de color $z$.
Los casos $y,z$ también conservan el exterior por las comparaciones de la nota.
Para $m\ge1$ la región admite la capa siguiente completa y se puede aplicar la segunda firma de [Firmas por filas](FIRMAS_POR_FILAS.md).

## 2. Los dos impedimentos

En la tabla del §3 comprobé la versión con $\delta=S-d$ en las tres filas.
Las posiciones indicadas se obtienen desde $q$ conservando la coordenada de su posible color, bajando solo por otro eje.
En particular para $m\ge1$ se tiene $c-\delta=r_1+m-3\ge m-1=\mu$.
En el caso $m=0$ se tiene $c-\delta=r_1-1\ge1$.
La imagen del punto forzado contiene el centro prohibido.
Así se excluye toda firma monótona global porque el argumento solo usa la presencia de las imágenes de las caras y la necesidad de conservar las ausencias.

Para $m=0$ y peso $w\ge2$ tampoco hay rectas ordinarias nuevas que pasen por el punto agregado.
Las parejas anteriores empiezan a contribuir en grado $D+w-2\ge D$ y el término del nuevo punto en grado $D$.
Las ausencias en los grados hasta $D-1$ quedan así agotadas por los tres conos.
Se exige $q$ en grado $D-2$ y se excluyen sus tres sucesores en el grado siguiente.
La pureza impide cualquier certificado de esa serie que contenga a $G$, sin necesidad de una hipótesis sobre las etiquetas.

## 3. Llegada y segunda lectura

La construcción del §5 empieza con simplices completos.
Las dos primeras reducciones de las coordenadas de $\alpha$ dejan $\alpha_0$ no negativo, de grado $m+4$.
Al completar la primera recta, el corte en la primera coordenada impide toda entrada exterior.
En las dos rectas restantes cada centro previamente usado se desplaza por el eje de la etapa.
Si un punto exterior entrase por ese eje en un cono trasladado, su preimagen ya estaría en el cono anterior.
El centro propio es independiente del eje elegido.
A su vez, cualquier ausencia previa sigue ausente bajo el traslado.
Esto prueba las condiciones de caras y de agregados en ambos sentidos.
Comprobé las expresiones de los máximos de centros de dos en dos en cada etapa.
Sus grados son al menos la masa de esa etapa.

## 4. Control propio

El [programa](revision_separacion_del_ortante/revisar_separacion.py) reproduce el [registro](revision_separacion_del_ortante/revisar_separacion.log) con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_separacion_del_ortante/revisar_separacion.py
~~~

Tomé todas las ternas ordenadas de longitudes entre tres y cinco y los valores $m=0,1,3,8$.
Para la construcción inicial conté los conjuntos generadores de tamaño $j\ge3$ como $\binom nj-\sum_i\binom{r_i}j$ en cada etapa y calculé la serie por sus complementos.
Comparé las caras y ausencias transportadas con los certificados truncados.
Para la inserción final verifiqué las transferencias de color y los tres conflictos posibles en $q$.
Calculé el perfil requerido con la escalera de la contracción y las copias paralelas.
En los pesos uno, dos y cinco se cotejaron los perfiles de los certificados o, si $m=0$ y el peso supera uno, las ausencias forzadas hasta $D-1$ y los tres sucesores de $q$.
Completé las dos lecturas y reproduje el registro del autor.
No quedan objeciones.
