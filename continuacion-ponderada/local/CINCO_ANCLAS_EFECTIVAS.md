# Cinco clases exteriores y cinco anclas efectivas

**Teorema.** Sea $A$ una recta de la simplificación del dual.
Supongamos cinco clases exteriores a $A$.
Hasta cinco clases de $A$ pertenecen a secantes entre exteriores.
Todas las multiplicidades positivas son independientes.
Entonces el h-vector admite un ideal puro.
La cantidad de clases sobre $A$ puede ser arbitraria.

Con hasta cuatro anclas se aplica el [teorema anterior](CINCO_EXTERIORES_Y_CUATRO_ANCLAS.md).
Queda el caso exacto de cinco anclas efectivas.
Conservemos esas cinco clases y las cinco exteriores.
Todas las restantes forman rectas ordinarias con los exteriores.

Enumeramos los bloques exteriores como en [nueve clases](NUEVE_CON_CUATRO_COLINEALES.md).
Permitimos cinco etiquetas de anclas y exigimos que aparezcan todas.
El procedimiento produce 6.303 representantes con orden exterior marcado.
Se reparten por estructura de los bloques exteriores largos.

| Estructura exterior | Representantes |
|---|---:|
| Uniforme | 3.858 |
| Una triple | 2.320 |
| Dos triples | 120 |
| Una cuádruple | 5 |

Las tres construcciones del teorema anterior conservan su demostración con cinco anclas.
La primera comienza con toda la recta.
La segunda incorpora al final un centro sobre $A$.
La tercera coloca el primer punto genérico en otra dirección.
Las codificaciones correspondientes son `S`, `T` y `P`, como antes.

Usamos además una cuarta construcción, identificada mediante `X`.
Quitamos inicialmente una ancla efectiva $q$.
Preparamos una pila ordinaria con las nueve clases restantes.
Su masa total se denota $W$.
Ordenamos los grupos de la verdadera contracción en $q$.
Para cada fila con conjunto anterior $S$, sea $c$ su último corte.
Exigimos algún corte $d$ de esa contracción con
$$w(c)\le w(d)\le w(S).$$
Entonces la proyección de esa fila cabe en la escalera de $q$.
En efecto, sus anchos máximos proyectados son $w(c)$ y $W-w(S)$.
La caja de corte $d$ tiene anchos $w(d)$ y $W-w(d)$.
Esto incluye toda la fila y todos sus divisores.

Incorporamos $q$ por el eje transversal.
El nuevo ideal tiene su proyección transversal dentro de aquella escalera.
Para agregar el primer genérico, crecemos su grupo sobre $A$ por $w_q$.
Refinamos todos los demás grupos en exteriores individuales.
Cada corte antiguo queda fijo o aumenta exactamente por $w_q$.
Este paso permite incorporar el punto genérico en ese mismo eje.
Repetimos para todas las clases genéricas restantes.
La construcción también admite que no haya ninguna.

El [catálogo comprimido](cinco_anclas_prolongables.cert.gz) conserva todas las pilas y sus cortes.
Los registros `S` y `X` certificados globalmente resuelven 5.999 representantes.
Para los otros 304 recorremos $10!/5!=30.240$ órdenes.
Cada orden se comprueba en sus diez rayos indicadores de prefijos.
El orden extiende la ordenación por peso de los cinco exteriores.
Las restantes cinco clases tienen pesos libres.
Un último barrido transversal cierra 639 órdenes.
El catálogo contiene 5.829 registros `S`, 35.774 `T`, 436 `P` y 170 `X`.
Comprobar todas las ventanas implica la pureza y el polinomio, por los lemas precedentes.
La enumeración cubre además cualquier empate entre pesos. □

Para regenerar los testigos, ejecutar `bash reproducir_cinco_anclas.sh`.
La verificación independiente del catálogo figura en el registro adjunto.

El control reconstruyó 756.360 incidencias con anclas rotuladas.
Tras identificarlas, obtuvo los mismos 6.303 representantes.
Verificó 42.209 pilas, 606 cambios de eje y 719.299 ventanas.
Cubrió 190.602.720 combinaciones de representante y orden total.
[Control independiente](../geometry/rev_cinco_anclas_colineales.cpp) y [registro](../geometry/rev_cinco_anclas_colineales.log).
