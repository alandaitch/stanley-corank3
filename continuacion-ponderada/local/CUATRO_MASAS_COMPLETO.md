# Cuatro masas exteriores arbitrarias en la construcción de tres centros

**Teorema.** Sean tres centros independientes sobre un conjunto exterior uniforme de rango tres.
Cada recta larga contiene un centro y dos exteriores. Los centros tienen pesos enteros positivos arbitrarios.
Los exteriores usan a lo sumo cuatro pesos enteros positivos, con multiplicidades arbitrarias.
Entonces el vector $h$ del dual admite un ideal monomial puro.

La [prueba para tres masas](TRES_MASAS_COMPLETO.md) cubre las simplificaciones con hasta tres valores exteriores.
Allí también se tratan los tamaños iniciales, la clase formal y la pareja mayor compartida.
Asumamos cuatro valores distintos $b<c<u<v$.
Dividamos los ciclos verticales por repeticiones de igual paridad.
Cada ciclo tiene a lo sumo ocho vértices, pues cada valor se usa hasta dos veces.
La única clase auxiliar nula no eleva la cota: la longitud sigue siendo par.

Llamemos guardas $M,N$ a dos clases mayores en orden y $f$ a una tercera.
La horizontal admite la primera eliminación $f$ si sus grupos separan $M,N$.
Las identidades de igual peso pueden intercambiarse independientemente en cada pared.

## Insertar ciclos en una frontera par

Sea $P$ la masa eliminada después de un número par positivo de puntos.
En esa frontera cada pared vertical posee un corte $G_i$, con margen $g_i$.
Supongamos
$$ P\le G_i\le P+g_i-L \qquad(i=1,2). $$
Entonces podemos insertar allí cuantos ciclos libres se deseen, si sus pesos puntuales son hasta $L$.

En cada ciclo libre usemos el barrido ordinario del [lema de cadenas impares](CICLO_CON_GUARDAS.md).
Para cada par consecutivo de niveles locales, su corte $D_i$ domina el prefijo puntual par.
Asimismo, supera el prefijo impar anterior en a lo sumo $L$.
Por tanto, el corte global $G_i+D_i$ domina el prefijo par trasladado por $P$.
También queda dentro del margen al comienzo de la pareja, por la hipótesis sobre $G_i$.
Al cerrar el ciclo ambos cortes y el prefijo alcanzan el mismo incremento.
Podemos repetir la operación en la frontera trasladada.
Las aristas exteriores a los ciclos insertados conservan su orden.
En la última frontera del núcleo todavía queda una pareja omitida en ambas paredes.
Así, ninguno de los cortes globales usados necesita ser el extremo total.

## Dónde pueden quedar las mayores

Si hay tres máximos o uno único con al menos cuatro submáximos, sirven los criterios anteriores.
Con máximo único y al menos dos submáximos elegimos según su ubicación.
Si ninguno está en el ciclo del máximo, tomamos $N,f$ allí afuera.
Si hay uno dentro y otro afuera, elegimos $N$ dentro y $f$ afuera.
Completamos los ciclos libres desde $f$ y terminamos el ciclo principal de longitud hasta ocho.
Si todos están dentro, hay exactamente dos por la división paritaria.
Éste es el primer caso del control final.

Si los dos pesos mayores son únicos, $f$ es de masa $c$.
Si hay hasta dos $c$, únicamente cuatro exteriores exceden $b$.
Basta entonces el teorema de [seis pesos excepcionales](TRES_MASAS_COMPLETO.md).
Si hay tres $c$ o más, alguno queda fuera del ciclo de $M$.
Con guardas separadas aplicamos su barrido. Con guardas juntas, empecemos en ese ciclo libre.
Después se resuelve el ciclo principal de longitud hasta ocho.

Finalmente, supongamos que hay exactamente dos máximos.
Con guardas separadas podemos intercambiarlas para que $f$ quede fuera del ciclo de $M$.
Con guardas juntas, cualquier $f$ exterior a ese ciclo también basta.
Sólo queda el caso donde todos los submáximos comparten su ciclo.
Hay uno o dos por la división paritaria.

Así, las tres o cuatro clases por encima de $c$ están todas en el mismo ciclo principal.
Sus cantidades $(v,u)$ son $(1,2),(2,1)$ o $(2,2)$.
El caso sin ciclos libres queda en la pila de hasta doce.
Si hay alguno libre, elijamos uno cuyo peso máximo $L$ alcance todos los demás.
Tal ciclo sólo usa $b,c$ y quizá la clase de peso cero.
Tiene a lo sumo cuatro vértices, pues cada masa aparece una vez como máximo por paridad.

## Control finito del ciclo principal y su muestra libre

Basta encontrar una pila sobre esos dos ciclos con la frontera reforzada anterior.
Tienen a lo sumo doce puntos entre ambos.
Enumeramos ciclos por palabras cíclicas de sus etiquetas ordenadas $0,b,c,u,v$.
Las rotaciones y reflexiones preservan ambos colores o los intercambian simultáneamente.
Consideramos separadamente las dos alineaciones de color entre los ciclos.
Descartamos cualquier repetición de una etiqueta en la misma paridad, y cualquier segundo cero.

Para cada pareja de ciclos elegimos ambas asignaciones de guardas.
Enumeramos el siguiente par de pesos puntuales de eliminación, con mayor primero.
El primer nivel usa $f$ y quedan reservadas las guardas.
En ambas paredes añadimos una arista todavía disponible.
Sea $P_o$ el prefijo impar y $P_e$ el par de esa transición.
Sea $G_i$ el corte dado por las aristas acumuladas de la pared $i$.
Exigimos por dominancia
$$ P_e\preceq G_i\preceq P_o+g_i. $$
La relación compara los conteos en todos los umbrales de peso.
Estos conteos garantizan la desigualdad numérica en todo el cono de pesos ordenados.
El estado guarda si ya apareció un nivel con $G_i+L\preceq P_e+g_i$ en ambas paredes.
Conservamos solamente soluciones que alcanzan tal nivel.
Una solución basta para cada instancia. Todos los cálculos usan enteros pequeños.

La [enumeración reproducible](cuatro_masas.cpp) cubre 4.288 instancias y no deja ninguna pendiente.
La [salida](cuatro_masas.log) incluye las muestras con $L=b$ y con $L=c$.
Insertamos los ciclos restantes en la frontera hallada y aplicamos el pegado cúbico. $\square$

[Revisión independiente](../geometry/rev_cuatro_masas.cpp) · [Registro](../geometry/rev_cuatro_masas.log)
