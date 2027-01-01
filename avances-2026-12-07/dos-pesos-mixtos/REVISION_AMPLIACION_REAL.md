# Revisión independiente de la ampliación con pila real

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Leí el borrador de la demostración y los antecedentes. No leí el código del autor. Esta revisión cubre la prueba a mano.

## 1. Veredicto sobre la construcción por grupos disjuntos

La prueba funciona para cualquier orden original y pesos positivos arbitrarios. En los pasos de una copia a la siguiente, el vector que puede sumarse corresponde al índice original asignado a la copia que ingresa como letra. En los pasos entre centros originales es el índice del centro anterior. En ambos, el servidor queda fijado antes de elegir los pesos.

**Rango e incidencias.** Una línea agregada tiene un solo original y copias exclusivas de ella. No repite un par entre originales ni un par de otra línea agregada. Al completar con pares, cada par determina una sola recta. La terna no colineal que ya existía en los originales sigue sin ser colineal. Por lo tanto se trata de un espacio lineal de rango tres. Como $i\notin L$ e $i\le\max L$ para cada petición, la recta agregada tiene a lo sumo $|L|$ puntos. Al restringir a las copias pueden quedar rectas con tres o más miembros. Sus conjuntos de copias son disjuntos, como exige el arranque.

**Cota.** Para una posición en la lista de $L$ se usa a lo sumo $\max(1,n-|L|)$ copias, incluida la reserva cuando no hay peticiones. La suma de $|L|(|L|-1)$ sobre las líneas consideradas no excede $n(n-1)$. La desigualdad $3(|L|-1)\le |L|(|L|-1)$ usa exactamente $|L|\ge3$. En rango tres con $n=3$ no hay rectas de tres puntos ni se agregan copias. Lo mismo sucede en cualquier uniforme simple de rango tres.

**Lista y arranque.** Los segmentos requeridos en una misma lista son iniciales. Si hay varias peticiones de longitud máxima, basta elegir una. Las restantes van enteras al final. Fuera del segmento más largo no hubo ninguna petición, de modo que cada posición tiene su copia de reserva. Insertar dentro de un grupo ya iniciado prolonga el bloque final o lo inicia con una sola letra. El viejo extremo puede pasar al nuevo extremo. Al cambiar de grupo, todos los bloques previos quedan abiertos y se conserva el orden. El primer original no es centro de ninguna petición y su palabra consta de sueltas. Si no hay grupos tampoco hay problema de transición inicial.

**Disposiciones originales.** Para cada índice $x$ hay exactamente $c_x+\mathbf{1}_{x<i}$ letras en la palabra de $i$ y la misma cantidad de posiciones. Los bloques no triviales no compiten por una letra. Dos rectas originales distintas no pueden compartir $i$ y $x$. Las copias de las peticiones son distintas. Las únicas rectas por $i$ con dos o más letras anteriores son precisamente las atendidas. Por ello basta completar por índice con las letras aún no usadas. Una posición marcada por $x$ puede pasar de una copia al original o viceversa. No se exige que la letra física de una posición sea la misma en dos palabras.

**Ventanas.** Cada lista conserva la longitud y todos los índices en su orden. Un segmento de cero que pasa a uno no elimina un borde. Al crecer un segmento de longitud positiva solo puede perderse el borde justo anterior a la posición que se absorbe, cuyo índice es el del centro anterior. El nuevo extremo lo sirve. Al abrir después del máximo solo se crean cortes. Incluso si muchas listas crecen a la vez, los bordes entre listas no cambian. La cola se alarga al final. Las ventanas sirven también para cortes propios, pues con pesos positivos un servidor de un corte propio no puede ser extremo. Esto justifica la aplicación del Teorema 1 de la raíz para pesos enteros al parar cuando queda una recta.

## 2. Alcance y antecedentes

La ampliación de cualquier geometría por tablero firmado y la replicación de una pila existente son antecedentes distintos de la presente afirmación. La primera no ofrece estas contracciones reales independientes de las masas. La segunda supone la pila inicial. Conviene citar también la proyección de pilas de la nota sobre restricción cíclica, anterior al Lema H′ de pegados y dominancia.

En el ejemplo de Fano los tres pesos de las parejas finales son $47,47,47$. Se cumple $47<49<66$ y no hay empates de letras. Por FANO_CORTES el orden prescrito falla en la restricción. Esto descarta un descenso automático que conserve ese orden, aunque la ampliación permita elegir los mismos servidores para todos los pesos. Más aún, si hay alguna copia, todo divisor común positivo $N$ de los pesos originales enteros es a lo sumo la masa de esa copia. La suma de las masas auxiliares nunca es menor que $N$. No se puede aplicar la proyección por separación de escalas con los originales como parte pesada.

## 3. Mejora para ternas

Propuse la siguiente variante independiente para rectas de hasta tres puntos. Si $n=3$ no hace falta ninguna copia. Para $n\ge4$ ponemos $m=n-3$. A cada índice con $t_x>0$ le damos $m$ copias numeradas módulo $m$. Numeramos las listas que contienen una posición para $x$ con residuos distintos $h_x(L)$. Alcanza porque $t_x\le\lfloor(n-1)/2\rfloor\le m$.

En una petición $(L,i)$ usamos para cada índice $x$ la copia de color $i+h_x(L)$ módulo $m$. En un mismo centro las listas de $x$ reciben colores distintos. Para una lista fija, centros diferentes también dan colores distintos porque $3\le i\le n-1$. Este intervalo contiene solo $m$ enteros. Si dos peticiones tuvieran un mismo par de copias, sus dos índices determinarían la misma recta original. No se puede repetir el par en esa lista. Tampoco se repite ningún par de centro y copia. Esto prueba la unicidad de rectas, incluso para $m=1$.

Al restringir a copias, todas las rectas tienen a lo sumo dos puntos. Se puede iniciar por cualquier concatenación que respete las listas, con las demás copias al final. Basta una copia por posición inicial, pues $m\ge t_x$. Las asignaciones exigidas en una palabra original son disjuntas dentro de ese centro. Se completa por índice y la misma prueba de ventanas sirve. El número total es a lo sumo $n(n-3)$. Esta reutilización por sí sola no justifica el arranque para grupos de tres o más copias.
