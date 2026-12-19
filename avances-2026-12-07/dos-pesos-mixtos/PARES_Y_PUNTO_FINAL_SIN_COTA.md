# Entrada para un punto final sin acotar las ternas BBC

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

En [Pares y punto final](PARES_Y_PUNTO_FINAL.md) se puede suprimir la hipótesis 2. Es decir, para clases $A,B,C$ de pesos $\alpha\ge\beta\ge\gamma$ y un punto final $f$ de peso arbitrario, bajo las condiciones de rango y rectas de aquella nota, basta lo siguiente.

- $a\ge2$, $b,c$ pares, $Z=as$ con $s$ par y $P_i=aq_i$.
- $V_{AB},V_{AC},V_{BC}$ son pares en la fila de $f$.

Conservamos la prueba de la nota anterior salvo por la entrada y la posición de la componente que recibe la letra $g$ de $A$ en el último paso. Llamamos $L=[BB]$, $S=[CC]$, $X=[BC]$, $Y=XX$. Una $L$ o una $S$ siempre se puede abrir. Sea $k$ mínimo con $bk-k(k+1)/2\ge H=\#BBC$. Por [Dos primeras, §1](DOS_PRIMERAS.md), $k\le\min(b-1,c)$. Solo hay que tratar $k>s$. Ponemos
$$
 k-s=2t+\delta,\qquad \delta\in\{0,1\},\qquad
 u=t+\delta,\qquad \lambda=1-\delta,\qquad
 l=(b-s)/2,\quad z=(c-s)/2 .
$$
Hay $l$ grupos $L$ y $z$ grupos $S$, con $l\ge u+\lambda$ y $z\ge u$. Se necesitan $u$ parejas de grupos de distinto tipo y, si $\lambda=1$, una $L$ adicional.

## 2. Cómo pagar las mixtas que sobran abajo

Conservamos todas las $Y$ tanto arriba en la primera fila de $A$ como abajo en la última de $B$. En los demás grupos se usan los reemplazos siguientes. Las palabras se dan en orden superior/inferior.

- Antes del lugar donde falta una $B$ abajo, se permiten $LS/XX$. El corte inferior tras $X$ llega al final de $L$ con avance $\beta-\gamma$.
- Después de ese lugar se permiten $SL/XX$. Por el desplazamiento $\beta$, el avance es $\gamma$.
- Si $\delta=0$ se usa una $L/B$ especial. Si $\delta=1$ se usa $LS/XC$ o $SL/CX$. En la primera de estas dos opciones los avances son $\beta-\gamma,\beta$ y en la segunda $\gamma,\beta$.
- En los demás lugares se copian las letras de cada $L,S$ abiertas abajo. El corte interior usa el final de la pareja o el comienzo según el desplazamiento sea cero o $\beta$.

Los $u$ grupos dobles seleccionados son disjuntos. Si $\delta=1$, uno es especial y los otros $t$ dan dos $X$ cada uno abajo. Si $\delta=0$, los $u=t$ dan dos cada uno y la $L$ especial está fuera de ellos. Las $k$ mixtas de abajo quedan acompañadas por parejas posibles de letras puras y una única suelta. Para $\delta=0$ la suelta es $B$, y para $\delta=1$ es una $C$ contigua a una $X$. La regla de borrado de [Pares y punto final, §2](PARES_Y_PUNTO_FINAL.md) se aplica sin cambios, empezando por esa $X$ en la primera bajada cuando $\delta=1$.

## 3. Qué órdenes necesitamos arriba

Usamos los dos emparejamientos en vértices de dos letras del §4 de la nota anterior. Consideremos las componentes de §5 antes de reflejar, retirando las $A$ y usando en la entrada la forma previa a separar un permanente. La tabla siguiente clasifica sus palabras restantes. Las repeticiones de una letra mayúscula designan grupos consecutivos.

| Componente | Palabras posibles en la entrada |
|---|---|
| Vértice aislado, arista común o una sola roja | Vacía, $L,S,Y$ |
| Una sola azul | $L,S,SL$ |
| Camino de dos aristas | $LS,SL,Y$ |
| Dos rojas y una azul | $SL,YL,YS$ |
| Dos azules y una roja | $Y,LSL,SLS$ |

Para obtener la cuarta fila, cuando las dos rojas son $AB,AC$, va primero la de $C$ por ser la más liviana entre las dos. Cuando hay una roja $BC$ va primero esa. En empates se usa el orden $A,B,C$ desde el más pesado. No pueden darse $YL$ e $YS$ simultáneamente, porque la primera pide una roja $AB$ y una azul $AC$, y la segunda una roja $AC$ y una azul $AB$. Ya se quitaron las aristas comunes.

Un conjunto cualquiera de estas componentes permite juntar $\min(l',z')$ parejas opuestas, donde $l',z'$ son sus números propios de $L,S$. Más precisamente, se pueden formar paquetes que se permutan a voluntad. En cada paquete los grupos elegibles se leen por pares consecutivos $LS$ en todos ellos o $SL$ en todos ellos. Llamaremos positivo o negativo al paquete, respectivamente. Los $Y$ que haya van en un extremo del paquete.

Para probarlo, se conservan $LS$ y $SL$ como paquetes de un par. Las componentes desequilibradas con una $L$ de más tienen forma $L,YL,LSL$ y las de una $S$ de más, $S,YS,SLS$. Se juntan de dos en dos de distinto signo hasta agotar un lado. Salvo si hay $YS$, primero se escribe la que tiene una $L$ de más. Quedan parejas $LS$, con una eventual $Y$ inicial. En el caso $YS$, se escribe primero esta. No hay $YL$, por lo que quedan parejas $SL$. Las no juntadas conservan todos los pares posibles dentro de cada una. En particular, una $LSL$ suelta puede dejar su última $L$ libre después de un par positivo o la primera antes de uno negativo. Una $SLS$ suelta admite la regla simétrica. Los grupos restantes son vacíos o $Y$.

**Ordenación sin extremos fijados.** Si hay $l'\ge u+\lambda$, $z'\ge u$, se pueden satisfacer las reglas de §2. Para $\delta=1$ se seleccionan $u$ de las parejas elegibles. Se ponen primero los paquetes positivos y luego los negativos. Se declara especial la última pareja positiva seleccionada, o la primera negativa si todas fueran negativas. Para $\delta=0$ se aparta una $L$ libre para el lugar especial. Se puede tomar una sobrante del procedimiento si existe. En una $LSL$ sobrante se toma la del final y se lleva esa componente al final de los paquetes positivos. Si no hay $L$ sobrante se toma la de la última pareja de un paquete positivo, o de la primera pareja de uno negativo, situando el paquete en la frontera entre ambos signos. Se descarta esa pareja, conservando $l'-1\ge u$ elegibles. Se seleccionan $u$ de las disponibles. En todos los casos los grupos no utilizados pueden copiarse. La misma regla vale si todas las componentes están reflejadas. Basta reflejar también cada paquete como unidad, invirtiendo su signo.

## 4. La componente de la última letra A

Si $a$ es impar, $g$ se añade como suelta al final. Si $a$ es par, distinguimos el par abierto de $A$ que contiene a $g$ en la comparación provisional del §5 anterior. Se puede poner **su componente en cualquier lugar** si se reflejan las filas de las componentes que quedan después. En efecto, dentro de su componente el par de $A$ está al final y se omite la última letra, manteniendo todos los testigos hacia delante. Los grupos posteriores reciben un desplazamiento $\alpha$ en la fila de $f$. Al invertir ambas palabras en cada uno, un avance anterior $e$ pasa a $\alpha-e$. También se puede invertir el orden en que se concatenan varias componentes reflejadas. Dentro de las filas de $A$, las llegadas locales en componentes reflejadas son reflejos de los pasos locales completos con inserción. Por tanto conservan ventanas de amplitud $\alpha$.

La componente distinguida tiene palabra inicial vacía, $Y$, $L$ o $S$, pues $g$ solo participa en un vértice sin arista roja. Si es vacía o $Y$, se pone al final. Si es $L$ o $S$, también se la pone al final, sin usarla para §2, siempre que al retirarla sigan valiendo $l'\ge u+\lambda,\ z'\ge u$. Restan dos tipos de dificultad.

**La componente distinguida es $S$, con $z=u$.** Entre las demás componentes quedan $u-1$ grupos $S$ y al menos $u+\lambda$ grupos $L$. Formamos los paquetes de §3. Hay una componente sobrante $L,YL$ o $LSL$. La ponemos al comienzo y a continuación la $S$ distinguida. Esto forma un paquete positivo completo que termina en $LS$. Reflejamos después todos los demás paquetes. En total hay $u$ parejas elegibles y al menos $\lambda$ letras $L$ sobrantes. Se ordenan los demás paquetes con los positivos antes de los negativos. Si se necesita una $L$ especial, se toma entre las sobrantes de esos otros paquetes. Una $LSL$ reflejada puede dejar la primera $L$ para ese fin antes de su $SL$ negativo. Si se necesita una pareja especial, se toma la última positiva. Estas elecciones respetan el paquete inicial.

**La componente distinguida es $L$, con $l=u+\lambda$.** Si $z\ge l$, entre las demás hay una componente sobrante $S,YS$ o $SLS$. Se termina con esa componente seguida de la $L$ distinguida, formando un paquete negativo completo. Hay $l$ parejas elegibles, de las que se requieren $u$. Si $\delta=1$, se elige la última positiva o la primera negativa para especial. Si $\delta=0$, se puede descartar la primera pareja de un paquete negativo situado justo después de los positivos, contando el paquete final si es el único negativo. Su primera $L$ se usa como especial, conservando todas las parejas siguientes. Así la componente distinguida permanece al final.

El único caso no tratado exige $\delta=0$, $l=t+1$, $z=t$. Entonces $k=c$, $b=c+2$ y la minimalidad de $k$ da
$$
 (c-1)(b-c/2)<H\le bc/2 .
$$
Al sustituir $b=c+2$ resulta $c<4$. Por paridad se tiene $c=2$, $b=4$, $s=0$, $H=4$. No hay mixtas $BC$ en la fila de $f$, pues $2H+V_{BC}\le bc$. Antes de la $L$ distinguida quedan una $L$ y una $S$. Si se pueden poner en orden $LS$ ya sirve §2. Si forman una componente forzada $SL$, la tabla de §3 muestra que solo puede venir de una arista roja $AB$ y una azul $AC$. En particular esa primera $L$ es de un permanente y se puede abrir sin coste. Usamos la entrada
$$
 S\,B\,B\,L\quad/\quad B\,X\,X .
$$
Si $2\gamma\ge\beta$, el corte tras la primera $B$ inferior llega a $S$. En otro caso llega a $SB$ con avance $2\gamma$. El corte tras la primera $X$ llega a $SBB$ con avance $\gamma$ y el final con avance $\beta$. Se conserva abajo la única suelta de $B$ y se aplica de nuevo el mismo borrado.

## 5. Compatibilidad del préstamo

La única reordenación adicional del préstamo de [Pares y punto final, §6](PARES_Y_PUNTO_FINAL.md) se usa cuando todos los permanentes se separan, $D=1$, $F>0$ y $2\gamma>\alpha$. Hay al menos dos permanentes, en componentes de tipo $SLS$. Para el que presta, la llegada de capacidad uno debe ocurrir a su derecha si se usa la transición sin reflejar y a su izquierda si se refleja. Esta es la única condición de posición que se utilizaba al ponerlo al principio.

Si la capacidad uno es la suelta que acompaña a $g$, cualquier componente $SLS$ sirve. Las que preceden a la distinguida se usan sin reflejar y las que siguen se reflejan. Si la capacidad uno pertenece a otro permanente, elegimos para el préstamo la primera de las $SLS$ no reflejadas si la hay. Ponemos la capacidad uno en otra $SLS$, necesariamente posterior. Si todas están reflejadas, elegimos para prestar la última y la capacidad uno se pone antes. Las capacidades se asignan después de ordenar las componentes. En la fila final, el paso del préstamo, reflejado o directo, conserva la ventana en su grupo y los demás usan el orden maestro con la inserción de la capacidad uno. La asignación no altera la entrada de §2.

Por tanto se pueden ejecutar los calendarios y el paso a $f$ de la proposición anterior sin la cota de $H$. $\square$

[Revisión independiente](REVISION_PARES_Y_PUNTO_FINAL_SIN_COTA.md).
