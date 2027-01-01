# Revisión de una pareja permanente en el lado impar

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.

**Dictamen.** No encontré una laguna matemática en [Permanente impar](PERMANENTE_IMPAR.md) bajo sus hipótesis. Revisé los dos apartados del teorema, incluida la alternativa $R_J=-1$ del segundo, los auxiliares de [Mixtas constantes](MIXTAS_CONSTANTES.md), abreviada MC, y los siete empalmes adicionales. No consulté código del autor. En la segunda lectura confirmé la corrección de la referencia a MC, §§4 a 8 y la precisión sobre las paridades de las letras puras en la cabecera de la tabla.

## 1. Hipótesis y recuentos

Las dos desigualdades de (1) se obtienen de $2(U_i+P_i)+Z\le ab_i$ y $P_T+P_J+3F\le\binom a2$. La segunda implica $D\ge0$. La primera con $\Delta<2a$ implica $R_i>-2$, y la paridad mejora a $R_T\ge0$ y $R_J\ge-1$. La exigencia $q_J>0$ implica $a\ge3$. No hay un caso de una o dos filas escondido en la prueba.

Para $\Delta=2d+\epsilon\le2a-2$, la fila intermedia con $\epsilon=1$ tiene sitio porque $d+1\le a-1$. Si $d=0$ y $\epsilon=1$ es la última fila, sin fase final de dos parejas puras. Cuando $\Delta=0$ se conserva el prefijo completo. El número de mixtas en las filas suma $as-2d-\epsilon$ en todos estos bordes. Los $d$ lugares adicionales de cada color proceden de las dos primeras mixtas, de modo que están separados de la frontera utilizada por MC.

En el primer caso $R_T\ge2$, $R_J\ge1$. Hay $b_J-s=2q_J+R_J\ge3$ letras puras del lado impar. [Frontera de tres](FRONTERA_TRIPLES.md) permite elegir la suelta junto a la pareja de $T$ y una pareja de $J$ al otro lado. Se pueden seleccionar simultáneamente los $q_i$ pares permanentes, reservando la pareja de $T$ para el intervalo y el eventual auxiliar. Si $J$ necesita recuperación, se selecciona como permanente la pareja junto a su suelta. Si necesita en cambio un auxiliar propio y $R_J\ge3$, queda libre al menos una pareja distinta de la suelta. Estos dos usos recaen en regiones disjuntas de $m_J$.

## 2. Reutilización de los calendarios de MC

La suma de capacidades de los permanentes ordinarios es $a(q_T+q_J)$. Quedan $D$ capacidades con suma $Da/2$. Los cálculos de pagos centrales y parejas $AA$ dependen de $m_T,m_J,D,a$ por la segunda desigualdad de (1). Revisé por separado las condiciones sobre extremos y parejas puras, que en la prueba original de MC se justificaban con un límite de pares distinto.

El lado $T$ conserva al menos $aR_T/2+d-m_T$ lugares puros, pues cada pago toca a lo sumo una pareja. En $J$, restando las permanentes y reservando la suelta, queda el cupo
$$
 a(R_J-1)/2+d.
$$
La diferencia máxima que puede exigir (1) sobre ese cupo es $\lfloor(a+\epsilon)/2\rfloor-m_J$.

Para $m_J<a/2$ no se exige auxiliar. En la configuración $J_1,A_w,A_v,J_2,J_3$ con $w>v$ hay $a-w$ oportunidades de $J_1J_2$ antes de la primera llegada y $w-v$ de $J_2J_3$ antes de la segunda. En estas últimas se descartan a lo sumo $m_J$ filas. Quedan $a-v-m_J$ oportunidades, suficientes incluso si $a$ es impar y $\epsilon=1$, pues entonces $v\le(a-1)/2$. El préstamo para $D=1$ usa $v=a/2$, que sigue dando la cota para $a$ par. Antes de que estén presentes ambas letras prestadas no se requiere ningún $AA$ de ese lugar.

Para $m_J\ge a/2$ la diferencia anterior es no positiva. Cuando hay auxiliar en el lado impar, MC cobra al menos $\lceil a/2\rceil$ pagos de ese color en el intervalo. Por tanto aun si cada pago auxiliar cuesta un lugar puro, con $R_J\ge3$ queda oferta suficiente. Con $R_J=1$ y sin auxiliar propio todos los pagos del lado impar se hacen gratuitamente sobre la suelta.

## 3. La única suelta y los auxiliares

En $R_J=1$ las cotas usuales de MC no garantizan la existencia de la pareja para un auxiliar. Revisé las posibilidades de sus §§7 y 8.

* **Ambos máximos y $D=4$ o $D\ge6$.** Los residuos son iguales. El extremo que requiere la capacidad uno puede elegirse en $T$, donde existe la pareja necesaria.
* **Cinco capacidades.** Con $a=2h$, $v=\max(2,f)$, las desigualdades $2\le v<h$ y $v+f\le h$ son las de MC. La capacidad $2h-1$ admite cualquier residuo en el primer extremo. La de $2h-v$ admite $2h-v-f$ tras hacer los $f$ cierres con la de capacidad $v$. Lo que falte del segundo residuo es a lo sumo $v+f-1\le h$. Hay sitio para pagar en el auxiliar de $T$ aunque $m_T$ sea el mayor. No se usa un orden particular de los residuos en este reparto.
* **Tres capacidades y suma $3h$.** Se tienen $m_T,m_J>h$ porque el otro residuo es a lo sumo $2h-1$. Las capacidades $m_J,h,2h-m_J$ son distintas y simétricas. La última paga $m_T-h$ en el auxiliar de $T$. Las otras dos caben en los extremos del intervalo y $f=0$.
* **Tres capacidades y gran diferencia.** Si $m>n$ son los residuos y $m-n>h+\sigma$, con $\sigma=3h-m-n-2f$, resulta $m+f>2h$ y $n+2f<h$. Así las capacidades $h+f,h-f$ del intervalo se pueden emparejar $f$ veces y conservan $h$ pagos del mayor y al menos $n$ del menor. Si el mayor es $J$, la demanda auxiliar es $m_J-h>0$. Como $R_J=1$, $a=2h$, (1) da $U_J+(m_J-h)\le d$. El auxiliar de capacidad $h$ y la pareja liberada coinciden en $\min(h,d)$ filas. Bastan porque $m_J-h\le h-1$ y $m_J-h\le d$.

En el último caso la letra auxiliar está al exterior del prefijo distinguido, a la izquierda para $J=B$ o tras las dos primeras mixtas para $J=C$. Si hay más mixtas fijas o el intervalo queda en el mismo hueco, se ordenan las llegadas para que cada una toque el bloque correspondiente. Con fila intermedia el cotejo es por orden maestro. En la conversión directa por la izquierda la coincidencia exige $d=h$ y se puede pedir un pago en esa misma fila, pues la demanda es positiva. El corte tras la primera $B$ tiene avance $\alpha-\gamma$. En los demás pasos directos hay un corte tras $BB$ con avance $\beta-\gamma$.

No hay auxiliares de este tipo en $D=0,1,2$. El caso de ambos máximos con $D=3$ obliga a $h=2$ por $4h-2\le3h$ y ya pertenece a la suma $3h$. No se omitió otra rama en la que falte la pareja de $J$.

## 4. La última unidad de déficit

Cuando $\Delta=2a-1$ se tiene $Z=a(s-2)+1$. Tras dejar $s-2$ mixtas fijas se dispone de $R_T+2$ y $R_J+2$ letras por fuera de las permanentes. Por (1),
$$
 U_T+m_T\le a(R_T+2)/2-1,\qquad
 U_J+m_J\le\lfloor(a(R_J+2)-1)/2\rfloor.
$$
La primera resta permite perder una activación inicial de $T$. En $J$ hay margen para usar la cuenta ordinaria de MC, con recuperación si el residuo es pequeño, pues $q_J>0$. Si $R_J=-1$ se tiene $m_J\le\lfloor(a-1)/2\rfloor$, con lo que no se necesita auxiliar de ese lado. En particular esto incluye la combinación límite $R_T=0,R_J=-1$.

Para la entrada con $s_0=s-1\ge1$ mixtas, $b_T-s_0$ es impar positivo y $b_J-s_0$ es par al menos dos. En $k\ge s_0$ se puede separar $s_0-1$ mixtas y usar la tabla con una sola mixta distinguida. La posible pérdida inferior de $CC$ cuando $k=s_0$ está cubierta por [Entrada desigual](ENTRADA_DESIGUAL.md), aplicable con el mismo $Z>0$. Para $k<s_0$ verifiqué los inventarios y testigos de las siete nuevas casillas. En la siguiente tabla $b,c,d$ denotan los avances $\beta,\gamma,\beta-\gamma$ y el cero denota coincidencia.

| Fila | $B$ impar y $C$ par | $B$ par y $C$ impar |
|---|---|---|
| $(1,0)$ | 0bdb | b0bd |
| $(2,0)$ | 0c0c0b | b0c00b |
| $(2,1)$ | ddc0b | db00b |
| $(3,1)$ | — | 00b0c0b |

El prefijo y el añadido de mixtas por pares son posibles porque $s_0-k-(u-v)$ es par no negativo. La columna con $(3,1)$ se usa cuando $k>0$ y la diferencia par es al menos dos. Su palabra inferior $CXBBBCC$ deja una $C$ antes de la última mixta, una $B$ sin pareja y las demás en parejas posibles. Al reflejar la pila, $CXLXX$ da $XXLXC$, cuyo final tiene el contacto pedido. En las dos filas de $(2,1)$ la posible $C$ excepcional está antes de la última mixta, y las otras letras cubren los cupos. Cuando se repone un prefijo en $(2,0)$ solo se usa la primera columna, cuya cola tiene número par de $C$. Los añadidos finales preservan esas propiedades.

Desde el lado de $T$ al de $J$ la palabra inicial es $T_1,X,J_2,J_1$. Puede orientarse la mixta cerrada como $T_2,J_3$. Al abrirla quedan contiguas $T_1T_2$ y $J_3J_2J_1$, con el intervalo entre ambas. Al inicio solo se perdió la oportunidad $T_1T_2$. La pareja $J_2J_1$ sigue cerrable antes de toda llegada, incluso si después se la destina a recuperar pares puros de una permanente. La activación de la mixta inicial y su apertura posterior son compatibles con el orden maestro, también si se inserta una letra en el hueco recién abierto.

Las cuentas de $Z,U_i,P_i,F$ se pueden cumplir simultáneamente con estas reservas. El lema de entrada y el pegado de las filas inferiores son los de las referencias del borrador. Esta verificación no aporta una conclusión para $\Delta\le2a-2$ con $R_T=0$ o $R_J=-1$ fuera de los otros resultados disponibles.
