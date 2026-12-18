# La Conjetura G2: dato reproducible y forma con pesos

17 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto.

Esta nota continúa a [PEGADOS_Y_DOMINANCIA](PEGADOS_Y_DOMINANCIA.md) y a [ULTIMO_PUNTO_LIBRE](ULTIMO_PUNTO_LIBRE.md). Usa su marco: puntos con pesos, orden de inserción, palabras, bloques, disposiciones, cortes y pila anidada.

## 1. Resumen

No hay prueba general de la conjetura de Stanley. No hay método nuevo.

La Conjetura G2 está en el relevo [CONTINUAR_14](CONTINUAR_14.md). Un punto *cierra* una recta si es su punto más pesado. Los empates de peso se rompen con el orden. G2 dice: si ningún punto cierra tres rectas, el orden por peso admite pila de dominancia.

**Probado a mano (§3 y §4).**

- Corolario E. Rectas de hasta tres puntos, orden por peso con último punto libre. Si cada palabra tiene a lo sumo dos parejas pesadas, el orden admite pila anidada.
- Corolario G. Con las mismas rectas y el mismo orden: si ningún punto cierra tres rectas, el orden admite pila anidada con todo vector de pesos compatible. Es la forma con pesos de G2. La conjetura de Stanley solo pide esa forma.
- Los dos salen del criterio de los dos extremos. El criterio es previo. Está en [NUEVE_CON_POCAS_TRIPLES](../../continuacion-ponderada/hall/NUEVE_CON_POCAS_TRIPLES.md), en [DOS_RAYOS](DOS_RAYOS.md), §2, y en [TRES_PAREJAS](TRES_PAREJAS.md), §2. El §4 cita las frases previas más cercanas. Lo nuevo es la hipótesis en términos de cierre, el enunciado aislado en este marco y su lectura para G2.
- Lema X. Extiende el criterio: varios bloques pesados caben junto a un extremo si el anfitrión alcanza.

**Asistido por cómputo (§5).** El dato de G2 ahora es reproducible. El [control de dominancia](control_dominancia_ternas.py) cuenta las rectas que cierra cada punto en los sistemas que fallan por peso. Recorre todos los sistemas de ternas rotulados de 7, 8 y 9 puntos. En las 12 651 fallas de 9 puntos, la cima del primer prefijo malo cierra tres o cuatro rectas. Ningún sistema sin punto que cierre tres rectas falla.

**Comprobado en ejemplos (§6).** El plano de Fano con pesos casi iguales tiene tres parejas pesadas en la cima. El orden por peso admite pila anidada solo bajo una desigualdad entre los pesos. El dato es previo: está en [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md), §5. Acá lo repetimos con otro rotulado. La hipótesis del Corolario E no sube de dos a tres sin otra condición.

**Intento fallido, con obstrucción asistida por cómputo (§7).** Busqué un invariante local para la forma de dominancia. Un juego sin geometría lo descarta con 9 puntos. El [control del juego](control_juego_parejas.py) lo reproduce.

La forma de dominancia de G2 sigue abierta. Vale hasta 9 puntos por cómputo.

## 2. Marco

El rango es tres. Cada punto $x$ tiene un peso entero $a_x\ge 1$. Toda recta tiene a lo sumo tres puntos.

Un orden de inserción es $p_0,\dots,p_{n-1}$. La palabra $W_i$ del centro $p_i$ tiene las letras $p_0,\dots,p_{i-1}$. Cada recta $\{x,y,p_i\}$ con $x,y$ anteriores da la *pareja* $[x\,y]$. Las demás letras son bloques sueltos. Una disposición $D_i$ ordena los bloques de $W_i$. Sus cortes son las sumas parciales de las masas, con $0$ y la masa total.

Sea $g=p_{i-1}$ el centro anterior. La transición de $D_{i-1}$ a $D_i$ es *compatible* si cada corte $c$ de $D_{i-1}$ tiene un corte de $D_i$ en $[c,\,c+a_g]$. El peso $a_g$ es la *ventana*. Una pila anidada elige $D_1,\dots,D_{n-1}$ con todas las transiciones compatibles. Por el Teorema 1 de [RESULTADO](../../RESULTADO.md), una pila anidada da una O-sucesión pura para el vector $h$.

**Bloque pesado.** Un bloque de $W_i$ es *pesado* si su masa es al menos $a_g+2$.

**Orden por peso con último punto libre.** Pedimos $a_{p_0}\le\dots\le a_{p_{n-2}}$. El último punto $p_{n-1}$ es cualquiera. Su peso no entra en ninguna palabra ni en ninguna ventana. En este orden, $g$ es la letra más pesada de $W_i$ para todo $i$. Un bloque suelto tiene masa a lo sumo $a_g$. Luego todo bloque pesado es una pareja.

**Lenguaje de las notas del 13 de diciembre.** Esas notas borran puntos. Su orden es el inverso del nuestro. Su piso $P$ es nuestra palabra posterior. Su piso $R$ es nuestra palabra anterior. Su punto $q$ de peso $b$ es nuestro centro anterior $g$.

## 3. El criterio de los dos extremos

Esta sección vale con cualquier orden de inserción. Fijamos una transición. Sean $B=D_{i-1}$, $A=D_i$ y $w=a_g$. Las letras de $A$ son las de $B$ y la letra $g$. Luego las masas totales cumplen $T_A=T_B+w$.

**Lema Z (zonas).** Un bloque de $A$ que ocupa $[u,v)$ tiene la *zona* abierta $(u,\,v-w)$. La transición es compatible si y solo si ningún corte de $B$ cae en una zona.

*Prueba.* Es el Lema Z de ULTIMO_PUNTO_LIBRE, §3. Repetimos la cuenta. Sea $c$ un corte de $B$. Vale $c\le T_B=T_A-w$. Si $c=T_B$, el corte $T_A$ de $A$ está en $[c,c+w]$. Si $c$ es un corte de $A$, sirve $c$. En otro caso vale $c<T_B<T_A$, y $c$ es interior a un bloque $[u,v)$ de $A$. El primer corte de $A$ a la derecha de $c$ es $v$. Luego $[c,c+w]$ no tiene cortes de $A$ exactamente cuando $c+w<v$. Eso dice $u<c<v-w$. $\square$

Los cortes son enteros. La zona de un bloque de masa a lo sumo $w+1$ no contiene enteros. Solo importan los bloques pesados.

**Lema X (extremos).** Sean $\mu_L$ y $\mu_R$ las masas del primer y del último bloque de $B$. Supongamos que cada bloque pesado de $A$ cumple una de estas dos condiciones.

- Termina a lo sumo en $\mu_L+w$.
- Empieza en $T_B-\mu_R$ o después.

Entonces la transición es compatible.

*Prueba.* Sea $[u,v)$ un bloque pesado con $v\le\mu_L+w$. Su zona está en $(0,\mu_L)$. Los cortes $0$ y $\mu_L$ de $B$ son consecutivos. Ningún corte de $B$ cae en la zona. Sea ahora $u\ge T_B-\mu_R$. Vale $v\le T_A$. Luego $v-w\le T_B$. La zona está en $(T_B-\mu_R,\,T_B)$. Esos dos cortes de $B$ son consecutivos. Los bloques no pesados no tienen enteros en su zona. El Lema Z termina. $\square$

La hipótesis habla de todos los bloques pesados, no solo de las parejas. Fuera del orden por peso, un bloque suelto puede ser pesado. La revisión dio un ejemplo: sin esa precisión el lema es falso.

El caso con un solo bloque pesado en cada extremo es el criterio previo. DOS_RAYOS, §2, lo escribe así: $P_1\le b+R_1$, $P_2\le b+R_2$ y $P_j\le b+1$ para $j\ge3$. Si $B$ tiene un solo bloque, el lema vale con $\mu_L=\mu_R=T_B$.

## 4. Dos parejas pesadas por palabra

**Corolario E.** Sea $p_0,\dots,p_{n-1}$ un orden por peso con último punto libre. Supongamos que cada palabra tiene a lo sumo dos parejas pesadas. Entonces el orden admite pila anidada.

**Regla.** En cada $D_i$, los dos bloques de mayor masa van en los extremos. Los demás van en el medio, en cualquier orden. Los empates se rompen de cualquier modo. El extremo de mayor masa de $D_i$ queda del lado del extremo de mayor masa de $D_{i-1}$.

*Prueba.* El argumento es el de TRES_PAREJAS, §2. Fijamos $i\ge2$ y la notación del §3. Sean $A_1\ge A_2$ las masas de los extremos de $A$. Sean $B_1\ge B_2$ las de $B$. Si $B$ tiene un solo bloque, solo existe $B_1$.

(a) Los bloques pesados de $A$ son parejas y están en sus extremos. En efecto, estamos en el orden por peso. Una pareja pesada tiene masa al menos $w+2$. Todo otro bloque tiene masa a lo sumo $w+1$. Hay a lo sumo dos parejas pesadas.

(b) Cada letra de una pareja de masa $h$ pesa al menos $h-w$. En efecto, la otra letra pesa a lo sumo $w$, porque $g$ es la letra más pesada.

(c) Si el bloque de masa $A_1$ es una pareja pesada, entonces $B_1\ge A_1-w$. En efecto, una de sus letras no es $g$. Esa letra está en $B$. Su bloque en $B$ tiene masa al menos $A_1-w$ por (b). Por la regla, $B_1$ es la mayor masa de un bloque de $B$.

(d) Si el bloque de masa $A_2$ es una pareja pesada, entonces $B$ tiene al menos dos bloques y $B_2\ge A_2-w$. En efecto, las dos parejas de los extremos son pesadas. Tienen cuatro letras distintas. Cada una pesa al menos $A_2-w$ por (b). A lo sumo una es $g$. Las otras tres están en $B$. Un bloque tiene a lo sumo dos letras. Luego ocupan al menos dos bloques de $B$, de masa al menos $A_2-w$ cada uno. Por la regla, $B_2$ es la segunda mayor masa de un bloque de $B$.

(e) Por la regla, el bloque de masa $A_1$ está del lado del bloque de masa $B_1$. Supongamos que es el lado izquierdo. El otro caso es simétrico. Si la pareja de masa $A_1$ es pesada, termina en $A_1\le B_1+w=\mu_L+w$ por (c). Si la pareja de masa $A_2$ es pesada, empieza en $T_A-A_2=T_B+w-A_2\ge T_B-B_2=T_B-\mu_R$ por (d). Si $B$ tiene un solo bloque, hay a lo sumo una pareja pesada por (d), y vale $\mu_L=\mu_R=B_1$. Por (a) no hay otro bloque pesado. El Lema X da la compatibilidad. $\square$

La prueba no usa que dos rectas comparten a lo sumo un punto. Usa que cada bloque tiene a lo sumo dos letras. Usa también que $g$ es la letra más pesada.

**Corolario G.** Las rectas tienen a lo sumo tres puntos. Sea $p_0,\dots,p_{n-1}$ un orden. Decimos que $p_i$ *cierra* una recta de tres puntos si es su último punto en el orden. Supongamos que ningún punto cierra tres rectas. Entonces el orden admite pila anidada con todo vector de pesos enteros positivos que cumpla $a_{p_0}\le\dots\le a_{p_{n-2}}$.

*Prueba.* Las parejas de $W_i$ son las rectas que cierra $p_i$. Cada palabra tiene a lo sumo dos parejas. Vale la hipótesis del Corolario E. $\square$

Con el último punto más pesado, cerrar una recta es ser su punto más pesado, con los empates rotos por el orden. Esa es la hipótesis de G2.

**Antecedentes.** Tres frases previas contienen casi todo el enunciado.

- NUEVE_CON_POCAS_TRIPLES, «Cálculo exhaustivo»: «Si todos los grados son ≤2, basta incorporar los pesos en orden creciente». Sigue con el argumento de los cuatro puntos del paso (d). Su marco tiene nueve clases pesadas sobre un fondo unitario.
- TRES_PAREJAS, §2: «Si hay hasta dos grandes en $P$ basta la orientación del mismo índice». Es el Corolario E dentro de otra prueba.
- [BLOQUES_INTERCALADOS](BLOQUES_INTERCALADOS.md), Teorema, familia 1: pide a lo sumo dos parejas por centro. Su régimen de pesos es otro: marcas sobre muchos puntos ordinarios.

En nuestro marco, el Corolario G pide menos que la primera frase. Cerrar a lo sumo dos rectas es más débil que tener grado a lo sumo dos. En las rectas $014$, $025$ y $036$, el punto $0$ tiene grado tres y no cierra ninguna recta.

**Observación 1.** Con todos los pesos iguales, todo orden es un orden por peso. Un sistema de ternas tiene un orden sin punto que cierre tres rectas en un caso exacto: cada subsistema inducido no vacío tiene un punto en a lo sumo dos ternas. En efecto, el último punto de un subsistema cierra todas sus ternas. La vuelta arma el orden desde el final.

**Observación 2.** El teorema de [GIRO_CICLOS](GIRO_CICLOS.md), §1, pide otra condición sobre el mismo orden. Anota una arista $xy$ por cada recta $\{p,x,y\}$ que cierra $p$. No anota la recta de los tres primeros puntos. Pide grado máximo dos en el grafo de las aristas anotadas. Las dos condiciones no se comparan. Las rectas $014$, $025$ y $036$ con el orden $0,\dots,6$ cumplen el Corolario G: los puntos $4$, $5$ y $6$ cierran una recta cada uno. No cumplen la otra condición: el punto $0$ tiene grado tres en ese grafo. Las rectas $016$, $236$ y $456$ con el mismo orden cumplen la otra condición. No cumplen el Corolario G: el punto $6$ cierra tres rectas.

**Observación 3.** La hipótesis de G2 cubre 5071 de los 5596 sistemas rotulados de 7 puntos. Cubre 170 017 de los 231 577 de 8 puntos. Cubre 10 155 455 de los 21 286 940 de 9 puntos.

El [control](control_g2_pesos.py) comprueba la regla. Recorre todos los sistemas rotulados de 6, 7 y 8 puntos con ocho tipos de pesos. Sortea 60 000 casos de 6 a 12 puntos con último punto libre. Comprueba el Lema X en 40 000 transiciones con orden de inserción y disposiciones al azar. Su registro es [este](control_g2_pesos.log).

## 5. El dato de G2 en dominancia

El relevo citaba un dato sin programa. Ahora lo reproduce el [control de dominancia](control_dominancia_ternas.py). Los registros son los de [7](control_dominancia_ternas_7.log), [8](control_dominancia_ternas_8.log) y [9](control_dominancia_ternas_9.log) puntos.

| puntos | sistemas rotulados | fallan por peso | sin punto que cierre tres rectas | de esos, fallan |
|---|---|---|---|---|
| 7 | 5596 | 14 | 5071 | 0 |
| 8 | 231 577 | 97 | 170 017 | 0 |
| 9 | 21 286 940 | 12 651 | 10 155 455 | 0 |

«Fallar por peso» es no tener pila de dominancia en el orden por peso.

- El primer prefijo malo de las 12 651 fallas tiene 7 puntos en 508 casos, 8 en 1032 y 9 en 11 111.
- En toda falla, la cima del primer prefijo malo cierra tres rectas o más. Con 9 puntos cierra tres en 6483 casos y cuatro en 6168.
- El dato del relevo decía «algún punto del primer prefijo malo». El punto es siempre la cima.

**Las dos formas de G2.** Una pila de dominancia sirve para todos los pesos compatibles con el orden. La regla del Corolario E depende de los pesos: los dos bloques de mayor masa cambian con el vector. El Corolario G no da una pila de dominancia. La forma de dominancia sigue como conjetura. Para la conjetura de Stanley alcanza la forma con pesos.

## 6. Límite: tres parejas pesadas

El dato de esta sección es previo. CRITERIO_SIN_PESOS, §5, lo registra para el plano $T_2$ con 400 vectores. ULTIMO_PUNTO_LIBRE lo vuelve a comprobar. Acá lo repetimos con otro rotulado y más vectores.

Tomamos el plano de Fano con las rectas $013$, $024$, $056$, $125$, $146$, $236$, $345$. Es $T_2$ con los rótulos $3$ y $4$ cambiados. Los pesos son $a_i=1000+e_i$ con $0\le e_0<\dots<e_6<60$. La cima tiene las parejas $[0\,5]$, $[1\,4]$ y $[2\,3]$. Las tres son pesadas.

**Comprobado en 3000 vectores sorteados.** El orden por peso admite pila anidada exactamente cuando
$$
 e_3+e_4\le e_0+e_5 .
$$
Hay pila en 342 vectores y no la hay en 2658. El orden $1,2,3,4,5,6,0$ admite pila anidada en los 3000. La búsqueda de pila es completa. Los $e_i$ son distintos. Con empates la equivalencia es falsa, como anota CRITERIO_SIN_PESOS. No hay prueba a mano de la desigualdad.

El dato concuerda con la Proposición F de PEGADOS_Y_DOMINANCIA: el plano de Fano admite pila anidada para todo peso, con otro orden. TRES_PAREJAS cubre tres parejas grandes bajo una condición sobre los pesos. Con pesos casi iguales esa condición falla.

## 7. Intento fallido: un invariante local para la forma de dominancia

**Idea.** Elegir para cada palabra una familia de disposiciones. Pedir que la familia sea cerrada: desde cada disposición de la familia, toda palabra siguiente con a lo sumo dos parejas tiene una disposición compatible en la familia. Eso probaría G2 sin mirar la geometría.

**El juego.** Usamos el orden por peso y transiciones de dominancia, como en PEGADOS_Y_DOMINANCIA, §6. El nivel $c$ es la palabra del centro $c$, con letras $0,\dots,c-1$. En cada paso, un adversario elige a lo sumo dos parejas disjuntas entre las letras del nivel siguiente. No respeta ninguna geometría. El jugador elige una disposición de ese nivel con transición de dominancia. Una disposición es *segura* con $H$ puntos si el jugador sobrevive desde ella hasta el nivel $H-1$.

**Obstrucción, asistida por cómputo.** Con 8 puntos el jugador gana. Con 9 puntos, ninguna de las 66 disposiciones del nivel 4 es segura. El adversario gana siempre. Luego no existe una familia cerrada. El dato no cambia si el adversario no puede repetir una pareja del nivel anterior. El [control del juego](control_juego_parejas.py) lo reproduce. Su registro es [este](control_juego_parejas.log).

Las jugadas del adversario no salen de un solo espacio lineal. No es un contraejemplo a G2. Una prueba de la forma de dominancia debe usar la historia: cada par de puntos forma pareja en una sola palabra.

## 8. Qué sigue

1. Palabras con tres parejas pesadas o más. Es el caso de pesos casi iguales con un punto que cierra tres rectas. El tercer bloque pesado pide un anfitrión interior. El Lema X no lo da.
2. Probar a mano la desigualdad del §6. Es un problema abierto desde CRITERIO_SIN_PESOS. Diría qué anfitrión interior usa el plano de Fano.
3. Usar el último punto libre y el orden libre cuando el orden por peso falla.

[Revisión independiente](REVISION_G2_CON_PESOS.md).
