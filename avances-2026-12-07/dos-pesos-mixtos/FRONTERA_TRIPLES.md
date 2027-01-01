# Frontera con tres letras consecutivas por cada color impar

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## 1. Refuerzo simultáneo de la entrada

Adoptamos las notaciones de [Dos arriba](DOS_ARRIBA.md) y de la [segunda ronda de su revisión](REVISION_DOS_ARRIBA.md). Las letras $B,C$ pesan $\beta\ge\gamma>0$, y $k$ es la cantidad de parejas mixtas necesarias en la última fila de $B$ en orden de inserción, según [Dos primeras, §1](DOS_PRIMERAS.md). Sea $p=b-s$, $q=c-s$. En la primera fila de $A$ dejamos las $s$ parejas $X=[BC]$ al comienzo y pedimos los cupos puros máximos, con aperturas arbitrarias. Si $p,q>0$, se puede exigir una misma frontera entre ambos colores con estas propiedades.

- Cada cantidad impar deja su suelta en la frontera.
- Si además es al menos tres, del otro lado de esa suelta, tocándola, está una pareja pura de su propio color.

Para un único color con letras puras basta el extremo correspondiente de una potencia. Cuando $k\le s$ la palabra superior $X^s C^q B^p$ da todo por el argumento de Dos arriba. Tratamos $k>s$, cuando
$$
 l=k-s\ge1,\quad d=p-l-1\ge0,\quad e=q-l\ge0.
$$
En particular $p\ge2$, $q\ge1$. Si ambos son pares o si $p$ es par y $q=1$ no hay requisito nuevo. En los demás casos escribimos $L=[BB]$, $S=[CC]$. La columna $u$ de la tabla es $1,2$ o $3$, de igual paridad que $l$ y entre uno y $l$. Tras las $s$ mixtas comunes ponemos arriba $(LS)^{(l-u)/2}$ y abajo $X^{l-u}$, seguidas por los núcleos de la tabla. Completamos **después** en ambos lados con las mismas cantidades sobrantes de $C$ y luego de $B$, pares en los dos colores. Arriba cerramos todas esas parejas y abajo usamos los cortes de la palabra abierta, salvo las $X$.

| $p$ | $q$ | condición | $u$ | arriba | abajo | desplazamientos |
|---|---|---|---:|---|---|---|
| impar | $1$ | $l=1$ | 1 | $CBL$ | $XB$ | $0,\beta$ |
| impar | par | $l$ par | 2 | $SBL$ | $XX$ | $\gamma,\beta$ |
| impar | par | $l$ impar | 1 | $SBL$ | $CXB$ | $\gamma,0,\beta$ |
| par | impar $\ge3$ | $l$ par | 2 | $LCSL$ | $XCXB$ | $\beta-\gamma,\beta-\gamma,0,\beta$ |
| par | impar $\ge3$ | $l$ impar, $e\ge2$ | 1 | $LCS$ | $XCC$ | $\beta-\gamma,\beta-\gamma,\beta$ |
| par | impar $\ge3$ | $l$ impar, $e=0$ | 3 | $LCSL$ | $XXX$ | $\beta-\gamma,\gamma,\beta$ |
| impar | impar $\ge3$ | $l$ par | 2 | $SCBL$ | $XCX$ | $\delta,\gamma,\beta$ |
| impar | impar $\ge3$ | $l$ impar, $e\ge2$ | 1 | $SCBL$ | $XCCB$ | $\delta,\gamma,0,\beta$ |
| impar | impar $\ge3$ | $l$ impar, $e=0$ | 3 | $LSCBL$ | $XXXB$ | $\beta-\gamma,0,0,\beta$ |

La última columna indica cuánto se avanza desde cada corte inferior no inicial para llegar a un corte superior. En las dos filas con $\delta$, al primer $X$ le sirve el final de $SC$ si $2\gamma\ge\beta$ y el de $SCB$ en caso contrario. Así $\delta=2\gamma-\beta$ o $2\gamma$, respectivamente. Todas las diferencias están en $[0,\beta]$ para $0<\gamma\le\beta$.

Los inventarios disponibles tras el prefijo repetido son $u+1+d,u+e$ arriba y $u+d,u+e$ abajo, en orden $B,C$. Los núcleos usan $u$ mixtas abajo y exactamente una $B$ adicional arriba. Las condiciones de cada fila aseguran que quepan y los sobrantes sean pares. En particular cuando $l$ es impar y $q$ impar, $e$ es par. Si además $e=0$ y $q\ge3$, entonces $l\ge3$. El prefijo repetido usa los avances $\beta-\gamma,0$ por cada $XX$. Tras los núcleos se lleva un adelanto de $\beta$, por lo que en las potencias finales cada corte inferior puede usar el corte superior local coincidente o el principio de la pareja superior que lo tapa.

La lista inferior cumple las condiciones de [Cinco tipos sin cota, §5](CINCO_TIPOS_SIN_COTA.md). Antes de la última $X$ solo puede intercalarse una $C$ suelta adyacente a esa $X$. Detrás de la última $X$ quedan grupos pares de $C$ y grupos pares de $B$ salvo, a lo sumo, una $B$ aislada. Si se mantiene la cantidad de $X$, se retira primero esa $B$ si existe y luego las letras de parejas puras. Si disminuye el número de $X$, la $C$ de la primera retirada encuentra la eventual $C$ suelta anterior. Desde la segunda retirada no quedan $B$ fuera de las $X$ y las $C$ de la cola quedan juntas. Esto permite conservar todos los cupos inferiores. Las aperturas de la parte superior solo añaden cortes.

En cada núcleo la frontera se elige junto a las letras sueltas. En $LCS$ y $LCSL$ se usa $L\mid C$, en $SBL$ se usa $S\mid B$ y en los restantes se usa $C\mid B$. Así se obtiene simultáneamente el refuerzo de ambos colores.
