# Revisión de la eliminación de paridades en el punto final

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Dictamen.** Favorable para [Ternas arbitrarias por el punto final](PARES_Y_PUNTO_FINAL_PARIDADES.md), con las demás hipótesis de [Pares y punto final](PARES_Y_PUNTO_FINAL.md), en adelante P, y la eliminación de la cota de [Entrada sin cota](PARES_Y_PUNTO_FINAL_SIN_COTA.md), en adelante E. No leí programas del autor. Durante la revisión se corrigió el ejemplo de la octava fila del §4 y se explicitó en §5.2 la prioridad de la $L$ sobrante. Verifiqué ambas rectificaciones.

## Ronda 1. Completar las demandas

Un emparejamiento completo de tres clases con cantidades pares de letras tiene las tres frecuencias mixtas congruentes módulo dos, sumando las dos incidentes en cada color. Si $a$ es impar y un número par de $A$ ya están emparejadas, queda una $A$ disponible para $g$. Si es impar el número emparejado, quedan pares las sueltas de $A$ y es impar el número de sueltas de exactamente uno de $B,C$. La pareja ficticia con $A'$ completa los inventarios. La cuenta de vértices de $A$ tras separar el par $(g,A')$ vuelve a ser $(a-1)/2$, exactamente la oferta de la fila anterior.

Se puede completar cerrando primero puras y luego, en el primer caso, a lo sumo una mixta. Tras abrir los bloques auxiliares todos los bloques requeridos siguen presentes. La letra ficticia solo interviene en la contabilidad. En el paso real entra una sola letra de peso $\alpha$, independientemente del peso final. Aun cuando se marque un bloque distinto dentro de las parejas de un mismo tipo, los números de bloques reales que quedan se conservan y eso es lo que exige la pila virtual.

## Ronda 2. Triángulos, cancelaciones y vértices

En §2, al quitar parejas de aristas iguales en ambos repartos se conservan al menos los vértices del triángulo. Si hay una roja y falta un vértice libre del tercer color, una roja incidente en ese color permite formar un par de rojas de tipos distintos. Comparten color pero consumen dos vértices diferentes de él. Tras la cancelación no queda azul ordinaria incidente allí, de modo que uno de esos vértices admite el bloque puro requerido. El único avance interior que no se anula en esa disposición es $\max(x-z,y-x)$, que pertenece a $[0,\alpha]$ porque $z\le y$. En los otros dos casos comprobé los cinco y tres avances indicados. Cuando el par que contiene a $g$ interviene se puede posponer en la disposición anterior.

En §3, con una azul $Ai$ superviviente y el vértice marcado sin roja, las componentes posibles son exactamente las de uno, dos y tres pasos indicadas. En la última de ellas el segundo grupo $[ij]AA$ puede enviarse a $[Aj][Ai]$ con avances $\alpha-i,\alpha,0$. Al retirar las dos $A$ finales antiguas, para todo corte restante se tiene $p+\alpha\le W-\alpha<W$. Por tanto no se usaba el único corte que cambia en el objetivo.

Si se debe reservar una roja y una azul $Ai$, el vértice $A$ de la roja queda para una pura o una azul $Aj$. Si se necesita esta azul y su vértice de $j$ no está libre, solo puede llevar roja $ij$. La cancelación deja para el extremo opuesto la pura $ii$. En §4, si se necesitan rojas $Ai,Aj$, ambas excluyen azules ordinarias incidentes en $A$ y los dos extremos de $A$ admiten $AA$. Si se usa una sola, una eventual prolongación por la azul del otro tipo dispone de un segundo vértice inferior libre porque no queda roja $ij$ y esa azul tampoco coexiste con la roja de su propio tipo. Las elecciones no requieren identificar puntos físicos en los emparejamientos.

## Ronda 3. Cálculo independiente de testigos

Recalculé las diferencias de prefijos de las dieciséis filas de §§3 y 4 por álgebra lineal. La tabla da los avances en orden, incluyendo el testigo del último corte viejo, que no tiene por qué alcanzar el último corte nuevo. En todas las filas la masa nueva menos la vieja es $\alpha$.

| Sección | Fila | Avances |
|---|---|---|
| 3 | 1 | $\alpha-i,\alpha-i$ |
| 3 | 2 | $0,j,0,\alpha$ |
| 3 | 3 | $\alpha,\alpha-j,\alpha-i,\alpha-i$ |
| 3 | 4 | $0,j,i,\alpha$ |
| 3 | 5 | $\alpha-i,\alpha-j,\alpha-j,\alpha$ |
| 4 | 1 | $0,\alpha-i$ |
| 4 | 2 | $j,j,0,\alpha$ |
| 4 | 3 | $\alpha,\alpha-j,\alpha,\alpha-i$ |
| 4 | 4 | $\alpha-i,j,0,\alpha$ |
| 4 | 5 | $\alpha,\alpha-j,0,\alpha-i$ |
| 4 | 6 | $\alpha-j,\alpha-j,\alpha,\alpha-i$ |
| 4 | 7 | $j,j,\alpha,\alpha$ |
| 4 | 8 | $\alpha,\alpha-j,0,j,0,\alpha$ |
| 4 | 9 | $j,j,i,i,0,\alpha$ |
| 4 | 10 | $\alpha-i,j,\alpha,\alpha$ |
| 4 | 11 | $\alpha-j,\alpha-j,0,\alpha-i$ |

Todo pertenece a $[0,\alpha]$ sin imponer una relación entre $i,j$.

## Ronda 4. Orden de entrada y préstamo

El triángulo sin letra ficticia aporta palabras del catálogo de E. Si hay dos rojas y aparece $YL$, la roja $AB$ impide la azul $AB$ necesaria para una $YS$ ordinaria. Lo mismo con los colores cambiados. En las componentes marcadas de §§3 y 4 se puede escoger entre $YL,LY$ o entre $YS,SY$ cuando corresponde, pues la tabla da ambos órdenes. Solo se necesita exponer la letra pura por un lado.

Cuando se puede elegir entre $LS,SL$ se reserva $SL$ final. Si se requiere una $L$ especial y queda una sobrante, se usa primero esa. Si no sobra, $l\le z$ y se pueden perder una pareja y su $L$ manteniendo $l-1\ge u$ parejas. Esta precisión evita que se gaste una de las $u$ únicas $S$ cuando $z=u<l$. En $LSL$ con $l=u+\lambda$ y $z\ge l$ sobra una componente con exceso de $S$ entre las demás. Con ella se forma el paquete negativo terminal. Si $z<l$ solo queda el caso pequeño de E y se toma el $LS$ seguido de la $L$ especial. Para $SLS$ con $z=u$, en las demás componentes el exceso de $L$ es al menos $1+\lambda$, suficiente para completar el paquete inicial y reservar la $L$ adicional si es necesaria. Las componentes posteriores se reflejan con la ventaja $\alpha$.

En $b=4,c=2,k=2,s=0,H=4$ se consumieron todos los pares entre colores inferiores. La única mixta provisional $BC$ que podría agregarse no produce una arista azul ordinaria. Si un triángulo obliga a usar la única $S$ y la $L$ anterior a la distinguida, con roja $AC$ y vértice libre de $B$ puede elegirse también $LS$ porque $B$ pesa al menos $C$. Si el orden forzado es $SL$ queda una roja $AB$, que permite abrir la primera $L$ sin perder oferta. No aparece una $Y$.

El préstamo solo se necesita con $a$ par. Un permanente que interviene en el triángulo queda sin separar y puede usarse para el préstamo antes de la última fila. Si todos se separan, la componente que recibe $g$ no es una de esas componentes y sigue valiendo la regla de E de situar la capacidad uno en el lado correcto. Las variaciones de entrada no alteran ninguna capacidad. Así se conservan las hipótesis de las verificaciones de serie y pureza de P.
