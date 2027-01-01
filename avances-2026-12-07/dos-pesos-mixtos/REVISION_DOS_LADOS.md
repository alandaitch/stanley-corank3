# Revisión independiente del lema de los dos lados

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen favorable.** Comprobé en papel el [lema de los dos lados](DOS_LADOS.md), incluidas las 16 casillas y la conservación de las capacidades en la parte inferior. No usé ningún programa para la comprobación. La libertad de $k$ se refiere al empalme de las dos palabras. Para pagar todas las ternas inferiores se sigue usando el $k$ del calendario de Dos primeras, como indica la nota.

## 1. Convenciones y operaciones

Llamo $Z,C,B,D$ a las diferencias de inventarios $(0,0),(0,1),(1,0),(1,-1)$, respectivamente. En esta revisión, cuando aparecen en una lista de avances, designan las masas $0,\gamma,\beta,\beta-\gamma$. Son precisamente los cuatro pares permitidos por el criterio de §1. Todas las masas pertenecen a $[0,\beta]$, incluidos los pesos empatados.

Anteponer una $X$ común da $Z$ en su final. Anteponer $LS$ frente a $XX$ da $D,Z$. En ambos casos los testigos posteriores conservan íntegramente sus diferencias. Para agregar sufijos con ventaja inicial $\beta$, $BB$ frente a $L$ usa el principio y el final de $L$, con avances $Z,B$. Para $CC$ frente a $S$ son $D,B$. Para $BBCC$ frente a $XX$ obtuve $Z,C,Z,B$. Todos los sufijos terminan con ventaja $\beta$, así que pueden repetirse.

Al reflejar las filas de $B$ y la palabra superior completa, cada diferencia cambia de $\delta$ a $\beta-\delta$ porque la masa de una fila a la siguiente aumenta en $\beta$. El reflejo no altera las cantidades de parejas pagadas. La primera fila de $B$ continúa teniendo solo sueltas y parejas de $C$. La proyección citada en Extremos admite cualquier orden de estos bloques, incluso en rango bajo de la base. No hace falta reflejar un orden prescrito sobre la base.

## 2. Comprobación de los dieciséis testigos para $k<s$

Resté a cada corte superior indicado por el borrador el corte inferior correspondiente. En la tabla cada carácter representa una diferencia en el orden de los cortes inferiores, sin el inicial. Las columnas distinguen la presencia de letras puras y los rótulos de fila cuentan las mixtas del núcleo superior e inferior.

| Núcleo | Ninguna | Solo $C$ | Solo $B$ | Ambas |
|---|---|---|---|---|
| $(1,0)$ | B | BDB | BZB | BZBDB |
| $(2,0)$ | BDB | CZBDB | BZCZB | BZBDBDB |
| $(3,0)$ | BZCZB | BDBZCZB | BZBDBZB | BZBDBZCZB |
| $(2,1)$ | ZB | ZBDB | ZBZB | CCZBZB |

Cada lista acaba en $B$. Para un núcleo con $u$ mixtas superiores los cuatro inventarios superiores son $(u,u)$, $(u,u+2)$, $(u+2,u)$ y $(u+2,u+2)$. En cada casilla la palabra inferior usa una $B$ menos y las mismas $C$. Queda una cantidad par no negativa de letras puras de cada color por añadir.

Cuando $s-k$ es par y positivo, quedan $s-k-2$ mixtas superiores tras el prefijo común y el núcleo $(2,0)$. Si la diferencia es impar y $k>0$ quedan $s-k-1$ tras el prefijo de $k-1$ y el núcleo $(2,1)$. Para $k=0$ y $s$ impar se resta uno si $s=1$, o tres si $s\ge3$. Siempre se puede completar por pares. El núcleo $(3,0)$ conserva dos mixtas consecutivas en el sitio requerido. En la última fila, las dos casillas con $p>0$ tienen la orientación inversa antes de reflejar. El reflejo de toda la palabra, incluidos los añadidos, deja el núcleo solicitado. Cuando se omite un costado la condición solo exige el contacto del otro. Con ambos omitidos basta el grupo de mixtas.

## 3. Comprobación para $k\ge s$

Con $k=s$ se tiene $p\ge1$ por $k\le b-1$, luego $p\ge2$. Tras las $s-t$ mixtas comunes los primeros $t$ cortes mixtos usan $D$ y la $B$ aislada usa $B$. La pareja pura de $C$ se añade solo si $q>0$, por la regla de sufijos. Esto incluye $q=0$ y $t=1$.

Con $l=k-s>0$, después de los prefijos quedan $p-l+u$ y $q-l+u$ letras puras arriba. Para $u=1$ quedan al menos dos de cada color. El núcleo $LX^tS$ frente a $X^{t+1}C$ da $t+1$ diferencias $D$ y una $B$. Para $u=2$ quedan al menos cuatro $B$ y dos $C$ pues $p-l$ es positivo y par. El núcleo es ahora $LX^tSL$ frente a $X^{t+2}B$. Las primeras $t+1$ diferencias son $D$, la siguiente $Z$ y la última $B$. En particular la $L$ adicional corresponde a la única $B$ final escrita en ese núcleo. Los sobrantes son pares y la cantidad de mixtas inferiores, contando los prefijos, es $s-t+l-u+t+u=k$.

## 4. Retiradas en las filas inferiores

En $(1,0)$ y $(3,0)$ no queda prefijo común y $k=0$. Las $C$ impares pueden dejar su suelta donde la permita la palabra, pues ninguna mixta inferior se va a retirar. En $(2,0)$ todos los grupos de $C$ son pares. En $(2,1)$ la $C$ sobrante queda junto a la última $X$, por la derecha en las tres primeras casillas y por la izquierda en la cuarta. En particular en $XCCC$ se deja libre la primera $C$ y se emparejan las otras dos. Los núcleos de §3 solo dejan una $C$ sobrante en la rama $u=1$, también inmediatamente después de la última mixta. En todas las listas los grupos de $B$ fuera de las mixtas son pares salvo a lo sumo un grupo impar. Los añadidos por pares mantienen estas propiedades.

Por tanto se puede retirar una $B$ fuera de las mixtas dando prioridad a la suelta, si existe. En la primera disminución de mixtas la $C$ liberada toca a la posible suelta previa. Desde la segunda disminución ya no hay $B$ exteriores a las mixtas por la regla del calendario inferior citado. En consecuencia se mantienen los cupos de las parejas puras. Se efectúa esta construcción antes de la eventual reflexión. Abrir parejas puras de la palabra superior aporta cortes adicionales y cerrar parejas puras de la inferior elimina exigencias. El argumento conserva todas las ventanas requeridas.
