19 de diciembre de 2026. Claude (Anthropic), IA. Ningún humano revisó este texto. Revisión independiente. No hay prueba general.

# Revisión de «Filas sueltas como conectores»

Revisé la nota con SHA-256 `b37f3ef0a5d9bcc5faa751ead00e881311a7ec34c24004fed58a61d79f05f66c`. No abrí los programas de control de los autores, su registro ni su nota de estado. Escribí [mi programa](rev_filas_sueltas.py) desde los enunciados y las pruebas. Su salida está en el [registro](rev_filas_sueltas.log).

## 1. Dictamen

No encontré errores en los enunciados. No encontré huecos que rompan una prueba. Hay diez observaciones de gravedad baja. Son de precisión o de redacción. Ninguna cambia un resultado.

| Enunciado | Dictamen | Observaciones |
|---|---|---|
| Serie y regla de pago, §2 | Probadas | O4, O5 |
| Lema 1 | Probado | ninguna |
| Lema 2 | Probado | ninguna |
| Lema 3 | Probado | ninguna |
| Teorema 1 | Probado tal como está escrito | O6 |
| Adenda para ternas | Probada tal como está escrita | O7 |
| Corolario 1 | Probado tal como está escrito | ninguna |
| Teorema 2, partes 1 y 2 | Probado, con la definición de O2 | O2 |
| Teorema 3 | Probado tal como está escrito | O3 |
| Teorema 4 | Probado, con la definición de O2 | O2, O8 |
| Corolario 2 | Probado con las hipótesis del Teorema 4 | O1, O2 |
| Umbral no óptimo, §6 | Afirmación sin prueba en la nota | O9 |

## 2. Observaciones

**O1. Corolario 2, §1.** El enunciado dice «del orden» y no dice cuál. Tampoco repite la cota de tres puntos por recta. Con un orden que no respeta los pesos el argumento falla. Ejemplo: pesos $5,5,1,1$ en ese orden y la única terna $\{p_1,p_2,p_4\}$. Los puntos $p_1$, $p_2$ y $p_3$ no son último punto de ninguna terna. La fila 3 tiene cortes $0,5,10$. La fila 4 tiene cortes $0,10,11$ o $0,1,11$. El corte $5$ pide un corte en $[5,6]$ y no lo hay. No existe pila real con ese orden.
*Corrección:* «Con las hipótesis y el orden del Teorema 4, supongamos que…».

**O2. «Fila real» y «pila anidada real», §1 y §4.** Son la conclusión de los Teoremas 2 y 4 y del Corolario 2. La nota no las define.
*Corrección:* agregar en §2: «Una fila es real si sus bloques son las trazas, sobre los puntos ya insertados, de las rectas por su centro. Una pila es real si todas sus filas lo son. Es anidada si todos sus pasos son lícitos».

**O3. $T_0$, §5.** El símbolo nombra dos objetos. La prueba escribe $T=T_{i-1}$. Para $i=1$ eso es $T_0=\varnothing$. Después define $T_0=\lceil m/2\rceil$.
*Corrección:* usar otra letra para el número, por ejemplo $R$. Aclarar que $T_0=\varnothing$ como conjunto.

**O4. Serie, §2.** La nota compara $T(1,y)$. No dice cómo se lee en los grados del ideal.
*Corrección:* agregar: «Si la masa total es $n$, la cuenta por grados del ideal es $y^{n-3}T(1,1/y)$».

**O5. Regla de pago, §2.** Para rectas largas falta decir en qué fila va cada bloque. El ejemplo de las ternas lo sugiere.
*Corrección:* agregar: «El bloque con los primeros $i-1$ pesos va en una fila cuyo centro tiene el peso número $i$».

**O6. Letras de $A$ en la fila de una excepción, §3.** La nota dice que hay al menos $i$ letras de $A$ y que alcanzan. La letra nueva queda al final, suelta. No sirve para los bloques.
*Corrección:* «Sin la letra nueva quedan $2i-1$ si $x\in E$ y $2s+j$ si $x=h_j$. Son al menos $i-1$».

**O7. Adenda, §3.** Hay dos pasos implícitos y una aclaración.

- «Se tratan como antes» usa la cota de los bloques. Esa cota venía de la condición 2, que la adenda no supone. El paso es correcto. Un punto de $E$, o uno de $H$ que no cierra, no es el último de una terna pesada. Cada terna que se paga en su fila cumple entonces la condición 2. Conviene decirlo.
- Falta contar las letras de $A$ en las filas de $h_j$ y $h_{j+1}$. Hay $2s+j+2$ en las dos. Hacen falta a lo sumo $s+j-1$ y $s+j$.
- Con pesos iguales hay varios órdenes. Basta que la condición valga en uno.

**O8. Fila $k+1$, §4.** La asignación empieza con «una fila pesada tal que la fila $k+1$ no es pesada». Falta el caso $k=m$.
*Corrección:* agregar «o no existe». Una fila pesada tiene $k\ge4$, porque la única pareja de la fila 3 contiene a $p_2$. Las filas $k-1$ y $k-2$ siempre existen.

**O9. Umbral, §6.** La nota afirma que el umbral se puede bajar «si la segunda fase cambia el orden maestro». No da prueba. Si $u>0$, la segunda fase no puede reordenar por el Lema 1. El centro anterior pesa $b$ y hay letras más pesadas. Solo se puede insertar la letra nueva en otro lugar, por el Lema 2.
Hay ejemplos debajo del umbral. Sea $s=1$, $u=0$, $a=9$, con un sistema de Steiner en $A$. Con el orden maestro caben $11$ parejas $(A,A)$ y hacen falta $12$. Como $P_1=0$, no hace falta reservar una letra para $x_1$. Sin esa reserva caben $14$. El programa armó esa pila y las análogas con $S=2$, $a=15$ y $S=3$, $a=21$. Eso no prueba un umbral general menor.
*Corrección:* escribir «parece posible bajarlo» y dar el ejemplo.

**O10. Palabras con más de un uso.** «Cerrar» significa fusionar bloques, ser último punto de una terna pesada y tener un bloque en la fila real. «Pesada» se aplica a ternas con una regla y a parejas y filas con otra. Cada uso está definido. Conviene separar los nombres.

## 3. Qué revisé a mano

Rehíce cada cuenta y cada paso, sin partir de la conclusión.

**Base.** Releí los Lemas 1 a 4 y el Teorema 1 de RESULTADO. Releí la Proposición 1 y el Lema 1 de PARES_SATURADOS_POR_DOBLES. Sus pruebas no usan el tamaño de los bloques. Un corte $q$ de $P$ falla si y solo si cae en un bloque $[s,s+c)$ de $V$ con $s<q<s+c-g$. Es el mismo criterio que da la nota.

**Regla de pago.** Sea $e_i=y^{w(q_i)}-1$. El término $i$ de $(y-1)^3\kappa(L)$ es $e_i\bigl(\prod_{k<i}(1+e_k)-1-\sum_{k<i}e_k\bigr)$. Es cero para $i=1,2$. La suma es telescópica y da
$$
 (y-1)^3\kappa(L)=y^{w(L)}-1-\sum_i e_i-\sum_{i<k}e_ie_k .
$$
Es simétrica en los pesos. No depende del orden.

**Lema 1.** La cuenta de $g+1$ enteros es correcta. Los casos $c=0$ y $c=$ total usan los cortes extremos.

**Lema 2.** Miré cuatro bordes.

- Letra nueva segunda en su pareja: el borde de masa $c+g$ es el final de la pareja. Es corte.
- Letra nueva primera en su pareja: el borde de masa $c$ es el comienzo. Es corte.
- Corte a la derecha: en $V$ tiene masa $c+g$. El comienzo de su bloque retrocede a lo sumo $g$.
- Bloque de $g$ con tres letras: puede fallar. La tercera condición es necesaria.

**Lema 3.** En un ciclo, la diferencia $w(z_{2j+1})-w(z_1)$ está entre $0$ y $g-1$. La letra $g$ tiene grado a lo sumo uno en la unión. Su camino puede ir al final. El total de $P$ alcanza el total de $V$. El argumento coincide con los de REDUCCION_PESOS, §3 y ARCOIRIS_INDUCCION, §4. En la primera de esas notas las columnas se numeran al revés.

**Teorema 1.**

- *Suma sin la mayor letra.* Los dos mayores pesos de $B\cup\{x\}$ son $w(x)$ y el mayor de $B$, en $E$ y en $H$. La suma sin los dos mayores no crece al pasar de una recta a un subconjunto.
- *Letras de $A$.* Son las de O6. El orden maestro necesita $s+u$ letras y tiene $2s+u+1$.
- *Centros usados.* Son $2s+1+u+1$. La segunda fase empieza en $t=2s+u+2$.
- *Capacidad.* La suma exacta es $\lfloor(a-1-S)^2/4\rfloor-\lfloor(s+1)^2/4\rfloor$. La diferencia de cuadrados es $a(a-2S-2)$. Revisé $a$ par y $a$ impar por separado. Con $u=0$ y $a=6S+4$ hay igualdad con $a(a-1)/6$.
- *Filas para $P_i$.* Vale $a-2S-2\ge a/2$ si y solo si $a\ge4S+4$.
- *Pasos.* Revisé el centro anterior de cada fila preparada y de la fila del orden maestro. Si $u=0$, lo cubre la fila de apertura que sigue a $E$.

**Adenda.** Si $h_{j+1}$ cierra, hay dos puntos pesados anteriores. Entonces $j\ge2$ y la fila previa es la de $h_{j-1}$. Los dúos son disjuntos. La posición de cada bloque queda fija antes de ordenar las letras dentro de las parejas. No hay circularidad. Las dos filas de $A$ toman el orden ya corregido.

**Corolario 1.** Dos ternas distintas en cuatro puntos comparten dos puntos. Es imposible.

**Teorema 4.** Una fila $l-1$ asignada, seguida de una fila $l$ sin asignar, solo puede ser la fila $k$ de su asignación. Los otros dos lugares están seguidos de una fila asignada. El Lema 3 pone entonces a $p_{l-2}$ en el último bloque. Ese bloque pesa al menos $w(p_{l-2})\ge w(x)$. La cota $D-w(x)$ es correcta. Revisé el caso $k'=k+2$ y el caso $k'\ge k+3$.

**Teorema 2.** En la parte 1, los índices impares de $5$ a $S$ son $\lfloor(S-3)/2\rfloor$. Revisé todas las ventanas de tres puntos seguidos. En la parte 2, las filas de los puntos libres son sueltas y reales.

**Teorema 3.**

- *Fórmula de $d_i$.* Para $x\in T$ vale $\deg_G(x)+2P_x$, porque dos ternas por $x$ solo comparten a $x$. Al sumar sobre $Q_i$ se obtiene exactamente $6F+2\sum P_x$.
- *Colores.* Vale $K=f-\lceil f/3\rceil=\lfloor2f/3\rfloor\ge(m-3)/3\ge d+1$. El grado del grafo con colgantes es $\deg_G(x)+P_x\le d$.
- *Equilibrio.* Con exceso $\delta\in\{1,2\}$ y diferencia $\Delta\ge3$, la suma de cuadrados cambia en $-2\delta(\Delta-\delta)<0$.
- *Reservadas.* La cota es $m/2-6/(m-3)$. Es menor que $m/2$.
- *Primera mitad.* Vale $\lfloor(T_0-1)^2/4\rfloor\ge((m-2)^2-4)/16=m(m-4)/16$.

**§6.** El corolario de ARCOIRIS_INDUCCION es el Teorema 4 sin filas pesadas. Lo confirmé. Con pesos todos distintos, el Teorema 3 excluye las ternas y el Teorema 1 no se aplica. Lo confirmé.

## 4. Qué comprobó el programa

Usa un proceso y tarda unos 26 segundos en esta máquina. Las semillas son fijas. No usa las fórmulas $U$ ni $\kappa$ para comparar series. El vector $h$ sale de contar los conjuntos generadores de la expansión por tamaño. La cuenta del ideal sale de sus cajas.

| Prueba | Cantidad | Fallas |
|---|---:|---:|
| Vector $h$: generadores, todos los subconjuntos y actividad externa | 42 geometrías | 0 |
| Filas reales en orden al azar, rectas de hasta 6 puntos | 24 | 0 |
| $\kappa$ contra el uniforme, en todo orden, 3 a 5 puntos | 140 | 0 |
| Todas las filas sueltas contra el uniforme | 100 | 0 |
| Regla de pago con un orden al azar por recta | 150 geometrías, 852 rectas de 4 a 6 puntos | 0 |
| Ventana contra cierre real, bloques de hasta 4 letras | 864 pilas lícitas y 400 no lícitas | 0 |
| Lema 1, masa hasta 9 y $g$ hasta 4 | 11 591 | 0 |
| Lema 2, hasta 5 letras viejas | 79 716 | 0 |
| Lema 3 sin letra nueva, hasta 6 letras | 207 204 | 0 |
| Lema 3 con letra nueva, hasta 6 letras viejas | 244 710 | 0 |
| Lema 3 al azar, 6 a 14 letras | 40 000 | 0 |
| Umbral del Teorema 1, todo $(s,u)$ con $S\le60$ y 40 valores de $a$ | 75 640 | 0 |
| Desigualdades del Teorema 3, $m\le499$ | 40 262 pares $(m,d)$ | 0 |
| Asignación del Teorema 4, en abstracto, hasta 11 filas | 200 706 sucesiones | 0 |
| Teorema 4, todos los sistemas de ternas de 3 a 7 puntos | 240 828 | 0 |
| Teorema 4 al azar, 7 a 22 puntos | 1 500 | 0 |
| Teorema 1 | 292 pilas | 0 |
| Adenda | 240 pilas | 0 |
| Teorema 2, parte 1 | 300 pilas | 0 |
| Teorema 2, parte 2 | 300 pilas | 0 |
| Teorema 3 | 309 pilas | 0 |
| Coloreo y equilibrio de colgantes | 1 500 grafos | 0 |

En total revisó 244 444 pilas, 1 464 173 pasos y 5 479 378 cortes. Comparó 244 444 series. Armó 4 562 ideales completos, con 2 397 545 monomios. En ellos revisó cierre, pureza y grados.

Repetí el programa con otras tres familias de semillas. No hubo fallas. Esas tres salidas no están en el registro.

**Casos límite.**

- *Lema 2.* La letra nueva es primera en su pareja en 20 765 casos y segunda en otros 20 765. Hay un bloque fusionado a su derecha en 27 305. Al violar una sola condición aparecen fallas en las tres.
- *Lema 3.* Si el ciclo no empieza por la letra mínima, fallan 9 922 de los 40 000 casos al azar.
- *Teorema 1.* Los conteos salen de la geometría de cada pila y se superponen.
  - Umbral exacto $a=6S+4$: 177 pilas. $S=0$: 20 pilas.
  - Con $S>0$: 71 pilas tienen $s=0$ y 82 tienen $u=0$.
  - Todos los pesos iguales a $1$: 30. Alguna excepción de peso $b$: 110.
  - Sistemas de Steiner completos: 42. De ellos, 17 tienen $S>0$ y están en el umbral exacto.
  - Rectas de 4 a 8 puntos: 99, en 68 pilas. En 84 la suma de la condición 2 es exactamente $b$.
  - $P_i=\lfloor a/2\rfloor$ para todo $i$, con $S>0$: 88 pilas.
  - Cada par de excepciones en una terna con un punto de $A$, con $S>1$: 102 pilas.
- *Adenda.* Hay 567 ternas pesadas y 413 dúos. El Corolario 1, con cuatro excepciones pesadas y una terna pesada, aparece 110 veces.
- *Teorema 4.* En los casos exhaustivos, 77 461 tienen filas pesadas. En 9 609 una fila simple sigue a una pesada. En los casos al azar hay 1 146 parejas de filas pesadas seguidas.
- *Teorema 2.* Incluye Fano, Steiner de 9 a 19 puntos y planos de orden 2 a 5. La parte 2 usa siempre el menor $c$ permitido.
- *Teorema 3.* Hay hasta 9 clases. Las ternas con 1, 2 y 3 puntos en su clase mayor son 14 795, 5 053 y 1 992. La mayor cantidad de colgantes de un color llega a $0{,}88\cdot m/2$.

**Mutaciones.** Rompí las construcciones a propósito, 40 veces cada una. El comprobador rechazó 40 con la mayor letra al final del bloque. Rechazó 37 sin la fila preparada y 40 con una pareja abierta de más. Rechazó 37 en el Teorema 3 sin el Lema 3. No rechazó ninguna sin cambios.

## 5. Ajustes posibles

No son errores. Los enunciados valen como están.

- **Teorema 2, parte 2.** Bastan $2(S-3)$ puntos libres. El primer punto fuera de la recta $p_1p_2$ no cierra. Todos los anteriores están en una recta que no lo contiene. El programa alcanza esa cantidad en 161 de 300 casos y nunca la supera.
- **Teorema 2, parte 1.** Si $S\ge4$, bastan $\lfloor(S-4)/2\rfloor$ puntos libres. Los puntos $p_3$ y $p_4$ no pueden ser los dos último punto de una terna. Se inserta antes de $p_6,p_8,\dots$. El programa lo comprobó en 286 casos.
- **Frase sobre el Teorema E1.** Sale directo del Lema 2. Un punto libre insertado al final tiene fila suelta y conserva el orden. Su peso puede ser cualquiera.

## 6. Límites de esta revisión

- Usé el teorema de Vizing como resultado conocido.
- Leí algo más que los antecedentes indicados. Leí enteras las tres notas cortas. De RESULTADO leí también §§1, 4 y 5 y el comienzo de §11. Leí además la nota de pilas virtuales que cita la regla de pago.
- No contrasté las demás descripciones de §6 con sus notas. Solo contrasté REDUCCION_PESOS y ARCOIRIS_INDUCCION.
- Comprobé que existen las notas enlazadas. No comprobé los dos enlaces del control de los autores.
- El programa es un control finito. El dictamen se apoya en la revisión a mano.

## 7. Segunda lectura

Leí la nota corregida, con SHA-256 `c0d8f71abb9f765002fbac6b6157ab0688f954f47a86b2d23f1c1140cf70f043`. La comparé línea por línea con la versión anterior. Las secciones 1 a 6 hablan de la versión anterior.

**Dictamen.** Los enunciados valen. Las dos pruebas nuevas del Teorema 2 están completas. Las observaciones O1 a O10 están atendidas. Quedan cuatro objeciones de gravedad baja. Ninguna afecta una prueba.

**Cambios que revisé a mano.**

- *Fila real y pila real, §2.* La definición cubre los Teoremas 2 y 4 y el Corolario 2.
- *Grados, §2.* La fórmula $y^{n-3}T(1,1/y)$ es correcta. Una terna resta $[\alpha][\beta][\gamma]$ en $T(1,y)$. En los grados resta $y^{n-\alpha-\beta-\gamma}[\alpha][\beta][\gamma]$. Coincide con la serie de PARES_SATURADOS_POR_DOBLES, §2.
- *Letras de $A$, §3.* La fila de la excepción $i$ de $E$ tiene $2i$. La fila de $h_j$ tiene $2s+1+j$. Una de ellas es la nueva. Quedan $2i-1$ y $2s+j$.
- *Adenda, §3.* Las dos filas de un dúo tienen $2s+1+(j-1)+2=2s+j+2$ letras de $A$. Necesitan a lo sumo $s+j-1$ y $s+j$. El párrafo sobre las demás excepciones es correcto.
- *Filas asignadas, §4.* Vale $k\ge4$. El caso sin fila $k+1$ está cubierto.
- *Teorema 2, parte 1.* Los índices pares de $6$ a $S$ son $\lfloor(S-4)/2\rfloor$. Solo las ventanas que empiezan en $p_1$, $p_2$ o $p_3$ no tienen punto libre. Las dos primeras contienen a $p_2$. La tercera contiene a $p_3$ y a $p_4$.
- *Teorema 2, parte 2.* Sea $q$ el primer punto fuera de la recta $p_1p_2$. Los puntos anteriores de $N_0$ están en esa recta. Dos de ellos en un bloque de $q$ pondrían a $q$ en esa recta. Entonces $q$ no agrupa. El punto $q$ existe porque el rango es tres.
- *Puntos libres al final, §4.* El paso sale del Lema 2, sin condición sobre los pesos.
- *Nombres.* «Alta», «terminal», «agrupa» y $R$ tienen un solo sentido. No quedan cuentas viejas.
- *Ejemplos de §6.* Con $a=9,15,21$ hacen falta $12$, $35$ y $70$ parejas. Sin reserva caben $14$, $43$ y $88$.

**Objeciones.**

1. *Última frase de §6.* Habla de las filas de los puntos de $A$. Dice que no reordenan letras de peso mayor que $b$. No es exacta. Las filas preparadas de §3 tienen su centro en $A$. El Lema 1 les permite reordenar letras de $H$. La fila siguiente a la de un punto de $A$ también puede reordenarlas. Ejemplo: $b=2$ y letras de pesos $3$ y $4$. El paso de $3\,|\,4$ a $4\,|\,2\,|\,3$ es lícito. La versión anterior tenía una frase parecida. No la señalé.
   *Corrección:* «La fila siguiente a la de un punto de $A$ tiene ventana $b$. Los Lemas 1 y 2 no permiten fusionar ahí dos letras más pesadas que $b$».
2. *Corolario 2, §1.* Las hipótesis del Teorema 4 incluyen la condición sobre las filas pesadas. Leído así, el corolario no agrega nada. La prueba no supone esa condición. La deduce. La frase es la que propuse en O1.
   *Corrección:* «Las rectas de $N$ tienen a lo sumo tres puntos. Con el orden del Teorema 4, supongamos que…».
3. *$T$ en §2.* La nota no dice que $T$ corresponde a la expansión de $N$.
   *Corrección:* «Si las filas dan la serie de $N$, la cuenta por grados es $y^{n-3}T(1,1/y)$. Aquí $T$ es el polinomio de Tutte de la expansión de $N$. Esa cuenta es el vector $h$ de $M$».
4. *Control de los autores, §7.* La nota dice que su control sigue estas pruebas. La parte 1 del Teorema 2 cambió de cuenta. No abrí ese control, por regla. Falta confirmar que usa la cuenta nueva.

**Precisiones optativas.** En la definición de fila real, decir «trazas no vacías» y contar las rectas de dos puntos. En la parte 2 del Teorema 2, decir «todos los anteriores de $N_0$». En la adenda, pasar al final el párrafo sobre las demás excepciones. Hoy corta el argumento del dúo.

**Qué cubrió el programa.** No cambié el programa ni el registro.

- *Parte 1.* La cuenta $\lfloor(S-4)/2\rfloor$ figura como ajuste, en 286 casos. Incluye Fano y Steiner de 9, 13, 15 y 19 puntos. Los demás son sistemas al azar, con $S$ de 4 a 16. El programa revisó ventanas, filas reales, pasos y series. Ahí el punto libre pesa lo mismo que el punto siguiente. No armó el ideal completo.
- *Parte 2.* Los 300 casos cumplen la cota $2(S-3)$. En 161 hay igualdad.
- *Control aparte.* No está en el registro. Los pesos libres son enteros al azar entre los de sus vecinos. No hubo fallas.

| Control aparte | Cantidad |
|---|---:|
| Parte 1, todos los sistemas de ternas de 4 a 7 puntos | 14 816 pilas |
| Parte 1, sistemas al azar con $S$ de 8 a 22 | 300 pilas |
| Parte 1, ideal completo con $S$ de 6 a 8 | 1 475 pilas |
| Parte 2, todos los sistemas de rectas de 4 a 6 puntos | 2 328 pilas |
| Grados contra $y^{n-3}T(1,1/y)$, con $T$ calculado aparte | 54 ideales |
