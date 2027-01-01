# Un primer punto arbitrario y dos parejas pesadas fuera de su bloque

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## Regla

Sea una geometría simple de rango tres con rectas de hasta tres puntos y pesos enteros positivos. Insertamos primero un punto $f$ de peso arbitrario, por ejemplo un máximo aislado en peso. Insertamos los demás por peso no decreciente. La palabra de cada centro agrupa los puntos anteriores por sus rectas con él. Usamos el [criterio de zonas](G2_CON_PESOS.md), §3.

En cada paso de un centro $g$ a su sucesor $c$, después de la primera palabra no vacía, sean $b=w(g)$ y $x,y$ los pesos de la letra que acompaña a $f$ en la palabra nueva y en la vieja, respectivamente. Si no hay tal letra usamos cero. Miramos solo las parejas de la palabra nueva que **no contienen** a $f$ y tienen masa al menos $b+2$.

Pedimos a lo sumo dos. Cuando hay dos, sean $d$ el menor de sus excesos sobre $b$ y $M$ la segunda mayor masa de bloque de la palabra vieja quitando el bloque entero de $f$. Esta segunda masa existe y alcanza $d$, como probaremos. Pedimos
$$
 x+d\le y\qquad\text{o bien}\qquad 0\le x-y\le M-d.
$$

Entonces hay pila real en este orden y el vector $h$ del dual de la expansión es una O-sucesión pura. En particular basta admitir dos de esas parejas cuando $x=y$ y una en los demás pasos.

## Prueba

Ponemos el bloque de $f$ a izquierda en cada palabra no vacía. En el resto ponemos el de mayor masa a derecha y el segundo, cuando exista, inmediatamente después del bloque de $f$. Los demás se ordenan libremente.

La zona del bloque de $f$ se cubre en el mismo extremo porque $x\le b$. Fuera de él solo importan las parejas indicadas por integralidad de los cortes. Cada una de sus dos letras alcanza el exceso, pues ambas pesan a lo sumo $b$. Al pasar de las letras nuevas a las viejas fuera del bloque de $f$ se pierde a $g$ y quizá al acompañante viejo de $f$. No se pierden ambos miembros de una pareja. En tal caso la recta por $g$ y ese acompañante contendría a $f$ y a $c$. Por tanto el bloque viejo de la derecha alcanza el mayor exceso y protege la zona derecha.

Si hay dos parejas quedan al menos dos de las cuatro letras, de peso al menos $d$. Si quedan tres o más ocupan al menos dos bloques. Si quedan dos, se perdió a $g$. Su compañero nuevo queda suelto en la palabra vieja porque la recta por ambos ya contiene a $c$. Hay de nuevo dos bloques. Así $M\ge d$.

Desde el final del bloque viejo de $f$, la zona que queda por proteger es $(x-y,x-y+d)$. En el primer caso del enunciado está dentro del bloque viejo de $f$ porque su comienzo absoluto es $w(f)+x$. En el segundo está en el bloque de masa $M$. Al ser abierta nunca contiene cortes viejos. Esto prueba todas las ventanas. La primera palabra no vacía tiene una sola letra y no exige comparación. $\square$

## Antecedentes

Con una sola pareja exterior pesada basta [Dos rayos](DOS_RAYOS.md), §2, ecuación (3). El [Corolario E](G2_CON_PESOS.md) pone las dos parejas pesadas en los extremos en orden por peso con último libre. Aquí se permite que un punto arbitrariamente pesado entre primero y ocupe un extremo además de las dos parejas. Para el criterio de tres parejas con otra hipótesis véase [Tres parejas](TRES_PAREJAS.md).

## Revisión independiente por IA

Un revisor independiente examinó el argumento sin ver el código. Confirmó que la recta por $c$ y $g$ fuerza el bloque suelto, que la segunda masa alcanza el exceso menor y que las dos alternativas protegen la zona incluso en la igualdad. Pidió precisar la positividad del peso inicial y separar la primera palabra. Ambas precisiones están en la nota. Ningún humano revisó este texto.

## Límite de la regla

No basta permitir siempre dos parejas pesadas exteriores, aun dejando libres las posiciones de los bloques en todas las palabras. Tomemos en orden de inserción
$$
 (f,x,b,a,y,g,c),\qquad (100,4,4,5,5,5,5)
$$
con las únicas ternas colineales
$$
 fcx,\quad fgy,\quad gxb,\quad cag,\quad cyb,\quad yax.
$$
No se repite ningún par y los pares restantes completan una geometría de rango tres. Hay a lo sumo dos parejas exteriores por palabra. Las masas de los bloques finales son
$$
 W_y=(100,9,4),\qquad W_g=(105,8,5),\qquad W_c=(104,10,9)
$$
antes de reordenar. La última transición tiene aportes nuevo y viejo de 4 y 5 y exceso menor 4. No satisface la desigualdad de la regla.

Si el bloque de 105 queda en el medio de $W_g$, su zona de longitud 100 debe estar contenida en un único bloque de $W_y$. Este solo puede ser el de 100, que debe comenzar exactamente en el mismo sitio. En $W_g$ ese comienzo sería 5 u 8. En $W_y$ es 0, 4, 9 o 13. Es imposible.

Si queda en un extremo, leemos todas las palabras desde ese extremo. El corte 105 necesitaría un corte en $[105,110]$ en $W_c$. Sin el bloque de 104 no se llega. Con él se obtiene 104 o al menos 113. Así falla toda pila de ese orden.

La obstrucción concierne al orden prescrito. Se puede añadir la terna $fab$ para completar el plano de Fano sin alterar las últimas tres palabras. Véase [Fano con otros órdenes](FANO_CORTES.md). No es un contraejemplo a Stanley.

**Segunda revisión independiente por IA.** El revisor comprobó las ternas, las masas, la imposibilidad de la posición central y la simetría para las dos posiciones extremas. No halló objeciones. Ningún humano revisó este texto.
