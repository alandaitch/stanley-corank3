# Revisión de Orugas con el tamaño menor impar y el mayor par

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Examiné [Orugas con el tamaño menor impar](ORUGAS_MINIMO_IMPAR.md) a mano sin usar programas del autor.

## Ronda 1. Reservas y tamaños

Las hipótesis incluyen la marca común de todas las aristas salientes de un mismo progenitor y el peso de cada centro al menos $\beta$. No se necesita monotonía entre los pesos de los centros.

Conté en las palabras, antes de abrir puras, las sueltas de $B,C$. Para $j<2n+1$ dan los siguientes valores.

| Fila | $c>b$, par | $c>b$, impar | $b>c$, par | $b>c$, impar |
|---|---|---|---|---|
| Raíz | $(1,0)$ | $(0,1)$ | $(0,1)$ | $(1,0)$ |
| $BB$ | $(3,0)$ | $(2,1)$ | $(2,1)$ | $(3,0)$ |
| $BC,CB$ | $(1,2)$ | $(2,1)$ | $(2,1)$ | $(1,2)$ |
| $CC$ | $(1,2)$ | $(0,3)$ | $(0,3)$ | $(1,2)$ |
| Hoja $B$ | $(1,0)$ | $(2,1)$ | $(2,1)$ | $(1,0)$ |
| Hoja $C$ | $(1,2)$ | $(0,1)$ | $(0,1)$ | $(1,2)$ |

Las potencias $T,U$ aportan $2h$ letras por color y $Z$ aporta $2h-2$. La suma con los bloques restantes y las $j$ mixtas recupera los inventarios. En índice impar de tabla se tiene $h\ge1$. En índice par las dos excepciones que requieren $Z$ dejan tres letras del color menos numeroso y por ello $j\le2n-2$.

Solo hacen falta los máximos de puras descontando una marca por arista entrante y, en interiores, una marca de salida. Puede haber muchas salidas de igual marca y el perfil real requerir menos puras todavía. Las ternas de esas aristas utilizan distintas letras libres por unicidad de la recta. Si $j=2n+1$ y se separaron $t$ parejas de la clase mayor, hay $2t+1$ puntos fuera de las mixtas en ese color. Con entrada y salida se tiene $t\ge1$ y caben a lo sumo $t-1$ puras. Una de las $t$ parejas fijas se puede abrir y el pago entrante usa la suelta activa. La cola queda por fuera de las listas de centros.

## Ronda 2. Residuos, con una precisión incorporada

Verifiqué las raíces e interiores y las hojas regulares con las puras abiertas. En el caso $c>b$ las mixtas se recorren en longitudes impares de valor $-1$ y los inicios de $SL,LS$ tienen residuos $0,2$. En $b>c$ las mixtas se recorren en longitudes pares de valor cero y los inicios de $SL,LS$ tienen residuos $3,1$. Esto da los dos patrones por pasos de una unidad. Se extiende a las palabras saturadas.

Para las hojas excepcionales obtuve esta tabla. El cambio es el valor de la hoja menos el del patrón a igual longitud, incluyendo cortes que solo aparecen al abrir una pura.

| Caso y marca | Índice | Residuos distintos | Cambio | Llegada desde regular | Salida a regular |
|---|---|---|---|---|---|
| $c>b$, $B$ | par | $2$ | $2$ | $+$ | $-$ |
| $c>b$, $C$ | impar | $0,1$ | $-2$ | $-$ | $+$ |
| $b>c$, $B$ | impar | $0,1$ | $2$ | $+$ | $-$ |
| $b>c$, $C$ | par | $3$ | $-2$ | $-$ | $+$ |

En ambas filas de cambio positivo, el valor regular inmediatamente anterior a la discrepancia está una unidad por debajo del valor de la hoja. Para cambio negativo, el valor regular siguiente está una unidad por encima. Por ello la comparación funciona incluso si en el destino falta un corte. En las posiciones ordinarias se usa el paso regular correspondiente.

En el §3, para $CWT$ con $j$ impar, al salir con las puras abiertas se necesita incluir la discrepancia de residuo 0. La señalé y confirmé en la redacción corregida que ahora se da la comparación. Allí el origen vale $-2$ y usa el vecino regular siguiente $-1$. Al entrar en la palabra cerrada el corte de residuo 0 de ese tramo está tapado y se puede usar el anterior de valor $-1$.

## Ronda 3. Sucesión de hijos y cierres

Al crecer el índice en la misma casilla excepcional se sustituyen bloques $SL$ por $XX$ cuando $c>b$ y bloques $LS$ por $XX$ cuando $b>c$, también en presencia de una letra fija en el borde. En el primer caso las tres diferencias interiores desde $CCBB$ son $\beta,\beta-\gamma,\beta$. En el segundo, desde $BBCC$, son $-\beta,\gamma-\beta,-\beta$. Los signos respectivos son positivo y negativo. Al decrecer el índice se invierten los signos. Los empates no exigen cambio.

El orden de las hojas hace que el primer hijo siga siempre a una palabra regular. Tras las excepcionales viene una hoja regular, el siguiente interior o una raíz nueva. El siguiente vértice del camino, si va a tener hijos, se coloca el último entre sus hermanos. El progenitor ocupa en todas esas filas el mismo borde junto a la reserva. Al insertar un hermano por ese lado se lo pone por fuera del progenitor, lo que mantiene la pareja a través de toda la sucesión de hijos por [Estrellas, §2](ESTRELLAS.md). Solo el cambio de progenitor necesita el argumento de los bordes de [Orugas impares, §4](ORUGAS_IMPARES.md). Para $C$ basta cualquier primer bloque. En el otro extremo toda raíz o interior que emite $B$ termina en $B,L$ o $X$. Esto sigue dando masa al menos $\beta$ cuando se abren las puras. El supuesto de una única marca saliente por vértice es el que permite mantener ese borde.

## Ronda 4. Entrada y casos mínimos

Con alguna mixta superior el índice inferior está en $[0,2n]$ salvo la excepción $c=1<b$, $k=1$. Para $c>b$ las palabras inferiores de índice par tienen en $W$ altura $-2$ en longitudes pares y alcanzan la altura siguiente $-1$ en caso de discrepancia. Las de índice impar siguen el patrón. Para $b>c$ las pares son regulares y en las impares los dos valores por debajo del patrón en $T$ son $-1,-2$ en residuos $3,0$, con vecinos siguientes $0,-1$. Las cuatro fórmulas tienen el inventario inferior correcto y alcanzan los máximos de puras. Con $k>0$ y una $C$ individual, esa $C$ es adyacente a una mixta.

Probé también $n=0$. Con $c>b$ queda abajo $S$ y con $b>c$ quedan $CB$ o $X$, esta última precisamente para $k=c=1$. Todas las fórmulas que exigirían $Z$ han quedado excluidas por disponibilidad y los saturados usan la regla separada. Si no hay ninguna mixta superior la frontera de [EC, §7](MATCHING_EXTERIORES.md) admite hijos consecutivos con el mismo pago mantenido. Los centros ya insertados no necesitan desplazarse en función del peso de otro.

**Dictamen favorable** tras la precisión del §3. No hallé otra objeción.
