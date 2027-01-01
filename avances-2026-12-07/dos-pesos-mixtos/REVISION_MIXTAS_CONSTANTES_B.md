# Segunda revisión de Mixtas constantes y Frontera triples

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

**Ronda 1.** Revisión a mano de las dos notas. No leí los programas del autor ni los informes previos de estas notas. No encontré una objeción matemática pendiente. La excepción de §5 de Mixtas constantes con $D=2$ y $m=n=a/2$ es imposible. Por definición $D\equiv a-1\bmod 2$, de modo que $a$ es impar en ese caso. Avancé esta observación al autor.

## 1. Entrada con los dos extremos disponibles

En la tabla de Frontera triples cotejé cada núcleo con los inventarios y con todos los cortes inferiores. Para reproducir el cálculo sin depender de las diferencias impresas, la tabla siguiente da los índices de los cortes superiores que sirven, leyendo los inferiores de izquierda a derecha. El índice uno es el primer corte positivo del núcleo. Se incluye el final. La segunda columna cuenta las letras $B,C$ del núcleo superior.

| Superior | Inventario | Índices |
|---|---|---|
| $CBL$ | $3,1$ | $2,3$ |
| $SBL$ frente a $XX$ | $3,2$ | $2,3$ |
| $SBL$ frente a $CXB$ | $3,2$ | $1,2,3$ |
| $LCSL$ frente a $XCXB$ | $4,3$ | $1,2,3,4$ |
| $LCS$ | $2,3$ | $1,2,3$ |
| $LCSL$ frente a $XXX$ | $4,3$ | $1,3,4$ |
| $SCBL$ frente a $XCX$ | $3,3$ | $j,3,4$ |
| $SCBL$ frente a $XCCB$ | $3,3$ | $j,3,3,4$ |
| $LSCBL$ | $5,3$ | $1,2,4,5$ |

En los dos casos de $j$ usé 2 si $2\gamma\ge\beta$ y 3 en otro caso. En el primero $3\gamma-(\beta+\gamma)=2\gamma-\beta$ está entre cero y $\beta$. En el segundo la diferencia es $2\gamma<\beta$. Las demás restas dan los avances de la nota, incluidos los empates. El uso del mismo servidor para dos cortes no presenta problema. Tras descontar el prefijo repetido queda $(u+1+d,u+e)$. Al restar la segunda columna de la tabla se obtienen, por filas,
$$
(d-1,0),\quad(d,e),\quad(d-1,e-1),\quad(d-1,e-1),
\quad(d,e-2),\quad(d,0),\quad(d,e-1),\quad(d-1,e-2),\quad(d-1,0).
$$
Son pares no negativos por las condiciones de cada fila. Abajo se consume una letra $B$ menos. El desplazamiento al final del núcleo es $\beta$, y por eso el inicio local de una pareja superior sirve al corte interior inferior en las potencias agregadas. En cambio en el prefijo repetido la diferencia inicial es cero y $2\beta$ sirve a $\beta+\gamma$.

La única $C$ intercalada antes de la última $X$, cuando aparece, queda junto a la $C$ que libera la primera bajada. Las potencias adicionales de $C$ son pares. Una $B$ suelta entre la última $X$ y esas potencias se retira primero cuando haga falta disminuir el número de $B$ puras. Si en cambio se retira la última $X$, la $C$ liberada forma pareja con la intercalada o queda como única suelta de su color. Las bajadas posteriores tienen lugar sin más $B$ fuera de $X$, como exige la regla de los pisos inferiores. Leí las fronteras directamente en los núcleos. En los casos con una cantidad impar de al menos tres hay una pareja del mismo color al otro lado de la suelta. Las potencias agregadas no separan esas letras.

## 2. Capacidad de los pares puros

La cuenta por incidencias da $2U_i+2P_i+Z\le ab_i$. Así
$$
 U_i\le\lfloor aR_i/2-m_i\rfloor,\qquad R_i\ge2m_i/a.
$$
Hay suficientes parejas puras para apartar las $q_i$ permanentes. Si $R_i$ es par y $m_i>0$, sobran al menos dos letras en la pareja de frontera. Si es impar se deja la suelta. Si se pide un auxiliar con residuo impar, se ha comprobado $R_i\ge2$, y por paridad hay al menos tres letras. Se deja una pareja no permanente para ese auxiliar. En cambio al recuperar capacidad con $m_i<a/2$ se quiere una pareja permanente junto a la suelta. Estas dos exigencias no se dan juntas en el mismo color.

Las llegadas en un par permanente se sitúan dentro de ese par. Los auxiliares se sitúan siempre por fuera del suyo. El extremo central y el auxiliar exterior de una misma pareja usan letras diferentes. Ninguna inserción divide una pareja $BC$. Si un par permanente se usa para recuperar cupos, las únicas parejas adicionales antes de completar sus dos llegadas son $i_1i_2$ e $i_2i_3$ en intervalos disjuntos. En el segundo intervalo se descartan los pagos centrales que ocupan a $i_3$. Hay $a-w$ filas antes de la primera llegada y $w-v$ entre las dos. Se recuperan al menos $a-v-m_i$ plazas. La cuenta depende de $v\le a/2$ y admite el préstamo de §5 con $v=a/2$. No hay conflicto con las activaciones $AA$ posteriores de ese préstamo.

Al contar capacidad pura, un pago permanente no se vuelve a cobrar como pérdida en el resto. Para $R_i$ par cada pago restante cuesta como máximo una activación. Con $R_i$ impar solo la cuesta un pago auxiliar y los casos que lo usan garantizan al menos $\lceil a/2\rceil$ pagos centrales. Para $q_i=0$ y $m_i<a/2$ la cota adicional (1) es la que permite conservar las cantidades necesarias. Es importante no sustituirla en ese caso por la sola cota de incidencias.

## 3. Selección de capacidades

El sobrante tras reservar los pagos permanentes cumple $S=\binom a2-\sum_iP_i$. Toda elección simétrica ordinaria de $D$ capacidades suma $Da/2$. Se puede fijar el orden interior de las llegadas y restringirlo a las presentes. Si hay una sola letra se encuentra junto a ambos extremos disponibles. Con dos pagos se requieren dos letras, una en cada extremo. En cada fila el tramo sin usar es consecutivo.

Con $x$ pagos simples y $y=(E-x)/2$ dobles, quedan $m-y$ y $n-y$ simples de cada lado. Tras usar primero las filas de una letra, la cantidad de filas disponibles para los dobles es $\min(w_2,w_1-x)\ge y$. Al priorizar las filas impares exactamente $|L-x|$ filas conservan cantidad impar. Esta desviación tiene la paridad de $S$. Una desviación de la paridad correcta y a lo sumo $S/3+1$ no excede $\sigma$ porque $\sigma\ge S/3$ y una violación sería de al menos dos.

- Para $D=0$, $E=F=0$. Para $D=1$ y $f>0$, $2f<h$, de modo que $h+2f,h,h-2f$ son capacidades distintas entre 1 y $a-1$. Se recuperan exactamente $a$ pagos en el par no complementario. Si se necesitan menos de $f$ parejas $AA$, las dos letras quedan sueltas en las ocasiones descartadas, sin restaurar pagos.
- Para $D=2$, $a$ es impar. El intervalo para $w$ es no vacío pues $m+n\le a$ y $n\le(a-1)/2$. Con $S=0$ la única elección requerida es $w=m$. Con $S>0$ la desviación de a lo sumo dos basta.
- Con $D=4$ y $n\le a-2$ el mayor $L$ cuando no manda $n$ es incluso $a-3$, pues $a$ es impar. Con $D=6$ el menor $L$ es 3 y el mayor $a-4$. Las estimaciones de §6 bastan. Con $D=2r$ y $r\ge4$ par, $S\ge(r-2)a+2+t$ domina tanto $3r$ como $3(t-r)$. Si $r\ge5$ es impar, $S\ge3a$.
- Para $D=2r+1$, la suma alternada vale $h$ por simetría. En (5) los dos extremos tienen paridad $E$. Para $r=1$ hay capacidad de dos pagos en $h$ filas y para $r\ge2$ en $2h-2$ filas. Al excluir los casos expresos, $E\le w_1+w_2$. Verifiqué los cuatro lados del intervalo. El exceso $t-h$ solo requiere atención adicional para $r=1$. El exceso $E-3h+2$ solo para $r=2$. Si $E<h$, la desigualdad $3(h-E)\le S$ vale ya con $r=1$.
- Con $D=3$ y $t-h>\sigma$ resulta $m+f>2h$, por lo que $n+2f<h$. En particular $f<h-f$ y caben las parejas internas. El primer color tiene auxiliar por $m>h$. Si $E=3h$, las capacidades $n,h,2h-n$ dan los dos extremos y el auxiliar. Esto cubre también $a=4,m=n=3$, el único caso $D=3$ con los dos máximos.
- Con $D=5$ la primera desigualdad excepcional implica $E+f\ge4h$ por integridad, luego $2f\le h$. Para los dos máximos también $2f\le h$. Con $v=\max(2,f)$ caben los $f$ usos internos y quedan al menos $h$ pagos para el segundo extremo. Si falta algo, el auxiliar se usa a lo sumo $v+f-1\le h$ veces.
- Con $m=n=a-1$ y $D=4$ o $D\ge6$, las capacidades interiores son distintas de las cuatro apartadas. Emparejando por orden de llegada, su oferta es la suma de las capacidades en posiciones pares. Da $l(a-1)/2$ para $k=2l$ y $la/2$ para $k=2l+1$. Al comparar con el objetivo, $l(a-3)\ge4$ basta en el caso par positivo. En el impar $l=1$ da exactamente $a/2$ por el piso y para $l\ge2$ basta $(l-1)a\ge4$.

Cada conjunto de decisiones se puede completar con las llegadas sin tarea al final de la palabra. Las activaciones puras, mixtas e internas así elegidas no se superponen en una fila. El orden maestro da las ventanas. No se requiere que las parejas virtuales sean las de cada centro real.
