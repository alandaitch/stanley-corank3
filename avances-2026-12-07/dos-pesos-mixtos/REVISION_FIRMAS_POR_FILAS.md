# Revisión independiente de firmas por filas con varios rayos

26 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Leí [Firmas por filas](FIRMAS_POR_FILAS.md) y completé mi control independiente antes de consultar el programa del autor.
Las demostraciones son candidatas a mano.

La disjunción de los conos hasta $d+1$ da dos sucesores exteriores para todo punto exterior de grado menor que $d$.
En el descenso de los colores de ausentes se usa un grado más en el desvío por el tercer eje.
Ese desvío solo hace falta al bajar a $l\le d-2$, de modo que $l+3\le d+1$.
El color así obtenido conserva la condición de no entrada.
La separación se hereda al elegir un eje permitido común a los dos puntos comparados.

En la inversión por debajo de $d$, dos sucesores exteriores bastan para determinar el color $i$ de las preimágenes.
Se puede elegir uno por un eje distinto de $i$.
El paso que obliga a $u+e_k$ a ser central usa la disjunción hasta $l+2$, donde $l<d$.
Si ese punto fuese exterior, el sucesor común por $j$ seguiría exterior y tendría color $i$, con lo que al subir por $i$ entraría al centro.
La contradicción también vale cuando $k=i$.
No se necesita el mismo argumento en grado $d$, donde rige la prueba 3.

Los valores de la contracción cuentan los prefijos de las masas ordenadas.
La disjunción da la misma cuenta mediante diferencias de los tamaños de las partes centrales.
La separación superior implica que las imágenes de las caras previas son distintas y no quedan en el conjunto de ausentes.

## 2. Segunda firma e inflado

Comprobé que la regla 4 basta para el descenso al ideal.
En cada grado inferior a $d$, dos sucesores que impusieran etiquetas distintas violarían la separación en ese grado superior.
Cuando no hay imposición se puede tomar el propio eje de uno de los sucesores exteriores.
La no entrada da la subida por el eje elegido.
La transferencia hacia ese eje conserva después el color por descenso, lo que restablece la monotonía de la capa.

Al restringir al ideal, los terminales son exactamente los elementos nuevos.
Dos de colores distintos no pueden generar el mismo punto al desplazarse hacia arriba, pues su mínimo tendría que conservar ambos colores.
Cada punto nuevo del inflado pertenece a una de las cadenas de terminales.
En su línea paralela al eje elegido se empieza en la coordenada correspondiente del maximal sin desplazar y se llega al último punto del ideal en esa línea.
Subir hasta ese punto conserva el color.
La prueba 5 asegura que cada terminal tenga un maximal del mismo color por encima, lo que da toda la cadena.
Si la prueba falla falta el último punto de una de ellas para cada desplazamiento positivo.
Por tanto la equivalencia no necesita una extensión de la firma al ortante completo.

## 3. Cota y ejemplo

En el algoritmo por filas, las condiciones de monotonía local bastan.
Para un punto de color $i$ el punto una unidad más alto por $i$ está fuera de los conos.
Cada transferencia de una coordenada ajena hacia $i$ lo divide.
Estas transferencias permanecen en el exterior y generan toda la comparación requerida.
La comprobación de tres filas usa solamente el nivel intermedio y sus dos vecinos en la primera capa.

En la segunda capa un vértice puede conservar el color de su único predecesor sin perjudicar ninguna demanda.
Si en un punto que no sea vértice dos colores son posibles, la tercera coordenada debe ser cero.
En el lado correspondiente los dos predecesores marcan el paso de un color al otro.
Por monotonía esa transición es única, aun cuando haya centros en el lado.
Por eso tres bits bastan para la decisión.
Se obtienen $O(D^6)$ ternas de filas de la primera capa, con $O(D)$ posiciones por prueba conjunta y $O(D)$ niveles.
La cota $O(D^8)$ es válida también para decidir la existencia de la segunda firma.

En el ejemplo, para $v=(3,4,1)$ en los ejes $i,j,k$, la coherencia impone el color $i$ si la constante de $i$ es mayor que la de $j$.
El posible predecesor $v-e_i=(2,4,1)$ está presente.
El requisito 3 impide que falte $v$ en el ideal nuevo.
Su único posible sucesor del color exigido es $(3,5,1)$.
Bajar por $k$ da el color de $(3,5,0)$, de donde resulta la diferencia estricta mayor que dos.
Las dos diferencias consecutivas superan dos y se fuerza la entrada al centro desde $(1,2,5)$.
La solución con el corte en la primera coordenada pasa las pruebas 4 y 5, incluido el sucesor $(0,0,9)$ de $(0,0,8)$.

## 4. Control propio

Ejecute con Python 3.10 o posterior y aserciones activas el [programa](revision_firmas_por_filas/revisar_firmas.py).
El [registro](revision_firmas_por_filas/revisar_firmas.log) incluye los recuentos de firmas y de decisiones positivas.

~~~sh
python3 -B revision_firmas_por_filas/revisar_firmas.py
~~~

Comparé dos cálculos independientes.
En el primero enumeré todas las firmas por las comparaciones de pares, determiné las etiquetas de los ausentes mediante todos sus múltiplos superiores y calculé el cierre por divisores.
Obtuve la serie de la contracción directamente de la escalera.
En el segundo mantuve filas consecutivas y usé solo comparaciones locales.
Para la segunda capa enumeré las filas posibles después de decidir qué puntos se conservan, sin aplicar la reducción a tres bits.
Comprobé además que las ambigüedades se reducen a un punto por lado y que la elección indicada en los vértices preserva la decisión.
En los inflados comparé los perfiles de pesos dos y cuatro con la recurrencia de series.

Para $d=0,1,2$ las comprobaciones fueron exhaustivas con los datos formales permitidos y sin imponer realizabilidad geométrica.
Se reprodujeron las cuentas del autor para las dos decisiones, incluidas las negativas.
Para $d=3,4$ se tomaron en cada grado treinta muestras de centros y tres elecciones de máximos iniciales por muestra para peso uno.
Dos elecciones por muestra se comprobaron también con la segunda capa.

En el ejemplo comprobé la solución indicada para pesos $1,2,3,8$.
Aparte enumeré las firmas distintas de máximos por diferencias.
Tras restar el máximo de las constantes se pueden truncar los déficits en nueve y usar una prioridad para desempatar las partes enteras.
Hay 303 firmas distintas, de las que 114 evitan el centro y 18 pasan la coherencia y la cuenta.
Ninguna admite el inflado de la nota.
Reproduje el registro del autor.
No quedan objeciones.
