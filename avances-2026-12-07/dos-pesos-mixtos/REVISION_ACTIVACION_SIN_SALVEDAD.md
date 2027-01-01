# Revisión de Activación por la derecha sin salvedad

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** Revisión independiente, sin leer código de los autores. No hay prueba general.

**Dictamen favorable.** Se elimina la salvedad de activación en Sitios superiores, §6. Se mantienen las cotas de tamaño y de capacidad, la condición de entrada con su alternativa para base uniforme, el orden de los pesos y la ausencia de ternas de tres superiores. El resultado nuevo se refiere a los sitios dobles de ese apartado.

## Primera ronda. Inventarios y ventanas

Comprobé el paso que asigna cero mixtas al grupo recién activado. Antes de retirarlo, el primer paquete ordinario tiene estado $LS$ exactamente si $v_i=0$, pues consta en la numeración y $H_i\ge1$. Se deduce $x_i+e_i\le a(i)+1$. La inserción derecha exige $D_{i+1}\le D_i$, también con empate, de modo que $x_{i+1}\le a(i)-(e_{i+1}-1)$. La cantidad de la derecha es el número de sitios ya activos disponibles, porque solo una obligación corresponde a la nueva letra y el otro sitio del grupo está vacío de superiores. Así todas las mixtas caben y no se alteran los cupos de puras en el resto de la fila.

En las palabras excepcionales se usan dos letras de cada color y exactamente los superiores presentes. En (A) se paga una pareja superior con $B$. En (D) se pagan dos. En las primeras dos líneas de (P) se paga una y se conserva la elección entre cero y una mixta. En la tercera se pagan una con $B$ y otra con $C$, sin mixta. En la salida $C[VB]$ se conserva la contabilidad del sitio invertido. Como las letras de cada color tienen pesos iguales, se pueden identificar con los extremos reales de los emparejamientos en cada fila por separado.

Rehice las sumas en la orientación invertida.

- En la activación de (A) desde $CCBB$ los incrementos interiores son $0,0,u$. Cerrar una o ambas puras del origen solo suprime cortes. En (D) se conservan los tres cortes interiores.
- Al cesar la exigencia de $U$ con $B$, los cortes tras $C,CC$ usan el primer par de su sitio normal, de masa $\gamma+\beta$ o $\gamma+u$. El corte de masa $2\gamma+u+\beta$ llega al final del grupo sin $V$, al primer par normal de $V$ libre o emparejado con $C$, o a la primera $C$ en $C[VB]$. Los aumentos respectivos son $\beta$, uno de $\beta,v$, y cero. La salida del sitio $C[VB]$ funciona con los mismos aumentos $\beta,v$ al dejar de exigirse la pareja y el sitio de $U$ puede variar independientemente.
- En la entrada a (P) los incrementos interiores son $\beta,\beta-\gamma,\beta-\gamma$. Para salir, los cortes tras $B$ y $BC$ llegan a la masa del primer par normal de $U$. El máximo incremento es $u$ y el mínimo cero. El corte tras $BC[UB]$ aumenta en la masa del primer par del segundo sitio menos $\beta$, entre cero y $v$ si está presente, y en $\gamma$ si sigue ausente. El corte adicional tras $BC[UB]C$, cuando es interior, alcanza el extremo con aumento $v$.

El peso de la ventana es el del centro que se inserta. Acota todos los superiores involucrados, aun si el destino es la fila de un último centro de peso libre. Al invertir un paso sin cambio de inventario local los aumentos cambian de signo, compensados por el desplazamiento exterior. Si el grupo recibe la nueva letra se complementan respecto del peso de esa letra. Ambas reglas incluyen los extremos.

## Segunda ronda. Posiciones y contigüidad de los dos sitios

Intenté interponer varios individuales entre la primera y la segunda llegada, con activaciones de otros grupos en el lado opuesto y cambios de sentido en $D_i$. Para cada lado ordené los grupos por su primer índice y los individuales por su índice, desde el exterior. El intervalo de índices entre las dos llegadas de un grupo no contiene ningún índice con sitio del mismo lado, por el emparejamiento de sitios consecutivos. Pueden ocurrir los tres casos siguientes.

1. Al llegar un individual, todo grupo con un superior presente en su lado tiene primer índice anterior. Queda más afuera, incluso cuando el segundo superior todavía está ausente.
2. Al llegar el primero de un grupo, todos los demás grupos de ese lado con un superior presente quedan más afuera y los pendientes restantes, más adentro.
3. Al llegar el segundo, los únicos superiores ya presentes de ese lado que pueden quedar más adentro son individuales de índice intermedio. Una posición así contiene una letra sola y no cambia de masa. Sus dos cortes reciben el desplazamiento de todo su tramo, cero o el peso entrante. Los otros grupos con algún superior presente quedan más afuera.

En el lado opuesto no cambia ningún orden. Los grupos activos sin superiores admiten ambos signos para $X$ y sus aperturas. Los pendientes quedan en el lado del centro respecto de la inserción, como requiere la comparación de paquetes ordinarios por $D_i$. Los auxiliares de índice infinito entran al final de la lista de sitios, incluso cuando el segundo sitio nunca recibirá superior. Por tanto nunca hay que intercalar una letra en (A), (D) o (P). En la entrada todos los individuales están ausentes y los primeros índices ordenan los grupos igual que en Sitios superiores. En particular no cambia el número $J$ del criterio de entrada.

## Tercera ronda. Control simbólico independiente

Como comprobación adicional enumeré los pares de palabras usados en la parte excepcional, incluyendo aperturas y la inserción posible de $V$. Para cada corte busqué en el destino un corte tal que los cinco incrementos de cardinalidad en las colas del orden $C,B,U,V,W$ estén entre cero y el indicador de que la cola contiene la letra del peso de la ventana. $W$ representa una inserción posterior ajena al grupo. Si $V$ está ausente de ambas palabras se puede elegir su peso auxiliar entre $u$ y el de la ventana. Esta prueba de colas basta para todo peso permitido, incluidos los empates.

| Paso | Pares comprobados |
|---|---:|
| Entrada en (A) | 4 |
| Paso a (D) y permanencia | 2 |
| Salida con $V$ ausente | 8 |
| Salida con ambos presentes en destino | 30 |
| De (P) a sitios normales | 96 |
| Permanencia y salida de $C[VB]$, variando el sitio de $U$ | 64 |
| Total | 204 |

Todos pasaron. El cálculo respalda las sumas de la primera ronda. La prueba del orden global depende de la segunda ronda, que no presupone contigüidad cronológica de las dos inserciones.

[Programa de la tercera ronda](rev_activacion.py) y [registro](rev_activacion.log).
