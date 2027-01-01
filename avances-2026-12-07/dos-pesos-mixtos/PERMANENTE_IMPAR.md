# Una pareja permanente en el lado impar y una pareja libre en el par

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Enunciado

Usamos los tres pesos y las frecuencias de [Paridad inferior](PARIDAD_INFERIOR.md). Los tamaños $b,c$ tienen paridad opuesta, $Z>0$, y elegimos un entero $2\le s\le\min(b,c)$ con
$$
 0\le\Delta=as-Z<2a.
$$
Sean $T$ el color inferior con $b_T-s$ par y $J$ el de $b_J-s$ impar. Para cada uno de los dos escribimos
$$
 P_i=aq_i+m_i,\qquad 0\le m_i<a,\qquad R_i=b_i-s-2q_i.
$$
También usamos $D=a-1-2(q_T+q_J)$ y $d=\lfloor\Delta/2\rfloor$. Los pares reales dan
$$
 U_i+m_i\le\left\lfloor\frac{aR_i+\Delta}{2}\right\rfloor,\qquad
 m_T+m_J+3F\le Da/2. \tag{1}
$$
En particular $R_T\ge0$ y $R_J\ge-1$.

**Teorema.** Supongamos $q_J>0$. El vector $h$ del dual de la expansión es una O-sucesión pura en cada uno de los casos siguientes.

1. $R_T\ge2$, $R_J\ge1$.
2. $\Delta=2a-1$, sin otras condiciones sobre $R_T,R_J$.

En ambos se permiten rectas de tamaño arbitrario dentro de la clase más liviana $C$. Fuera de ella las rectas tienen a lo sumo tres puntos. No hay restricción sobre $D$.

## 2. Descontar las parejas nuevas

Tomemos el primer caso con $\Delta=2d+\epsilon\le2a-2$, $\epsilon=0,1$. En la fila inicial pedimos $X^s$ al principio y la frontera pura de [Mixtas constantes, §2](MIXTAS_CONSTANTES.md), abreviada MC. Aquí $X=[BC]$. La suelta de $J$ toca la pareja exterior de $T$. Por [Frontera de tres](FRONTERA_TRIPLES.md) podemos hacer que la suelta toque por el otro lado una pareja de su propio color. Hay al menos tres letras puras de $J$ porque $q_J>0$.

Ponemos todas las llegadas después de las dos primeras mixtas, salvo el caso puntual de §3. Usamos $B,B,C,C$ en lugar de esas dos mixtas en las últimas $d$ filas y $B,X,C$ en la fila inmediatamente anterior si $\epsilon=1$. Hay espacio para esa fila después de la inicial porque entonces $\Delta\le2a-3$. Como en [Paridad inferior, §4](PARIDAD_INFERIOR.md), los cambios por la fila intermedia son de orden maestro. Si se pasa directamente de $XX$ a $BBCC$, el corte anterior entre las dos mixtas puede usar el corte tras $BB$ con avance $\beta-\gamma$ cuando la llegada es a la derecha. Hay $d$ activaciones puras adicionales por color. Los $BC$ suman $Z$.

Usamos la asignación de capacidades de MC, §§4 a 8. Esas cuentas aritméticas solo requieren la segunda desigualdad de (1). Los pagos permanentes se hacen en $q_i$ parejas de cada color. El intervalo central se inserta entre la pareja de $T$ y la suelta de $J$. En $T$ queda disponible la pareja que sirve al intervalo porque $R_T\ge2$. Incluso si se necesitan pagos en un auxiliar, podemos usar la otra mitad de la misma pareja. Hay al menos $aR_T/2+d-m_T$ lugares para $U_T$.

En $J$ sea $p=(R_J-1)/2$. Disponemos de $ap+d$ activaciones puras al margen de las permanentes. La suelta paga en el intervalo a coste cero. Por (1) necesitamos a lo sumo
$$
 ap+d+\lfloor(a+\epsilon)/2\rfloor-m_J . \tag{2}
$$

Si $m_J<a/2$, no se pide auxiliar de $J$. Usamos la recuperación de MC, §3, en una permanente junto a la suelta. En orden desde el exterior al intervalo es
$$
 J_1,\ A_w,\ A_v,\ J_2,\ J_3\mid\text{intervalo},
$$
con $J_3$ la suelta, y $w>v$ complementarias, salvo en el préstamo de MC, §5, donde $v=a/2$. Antes de la primera llegada podemos contar $J_1J_2$ y hasta la segunda se puede activar $J_2J_3$ salvo cuando $J_3$ paga. Se recuperan al menos $a-v-m_J\ge\lfloor(a+\epsilon)/2\rfloor-m_J$ activaciones. Vale incluso cuando $a$ es impar porque entonces $v\le(a-1)/2$. Así se alcanza (2).

Si $m_J\ge a/2$ y $R_J\ge3$, hay una pareja no permanente disponible, en caso de hacer falta, para el auxiliar de MC. Siempre se cobra al menos $\lceil a/2\rceil$ en el intervalo cuando se usa un auxiliar de ese color. Por tanto el coste puro es a lo sumo $m_J-\lceil a/2\rceil$, lo que alcanza. Si $R_J=1$ y no se necesita auxiliar, también alcanza la oferta $ap+d$.

## 3. Cuando el lado impar solo tiene una suelta

Resta $R_J=1$ con un auxiliar en el reparto de MC. El lugar inmediato de MC puede faltar. Revisamos todas sus apariciones.

- En los dos máximos de MC, §8, para $D=4$ o $D\ge6$, damos el auxiliar a $T$.
- En la excepción de $D=5$ de MC, §8, hacemos que $T$ sea el segundo color, aun si su demanda es la mayor. En efecto, si $a=2h$ y se usa $v=\max(2,f)$ con $f=\lfloor(Da/2-m_T-m_J)/3\rfloor$, el primer color tiene $2h-1$ lugares y el segundo $2h-v-f\ge h$ en el intervalo. El resto del segundo, si es positivo, es a lo sumo $v+f-1\le h$ y lo da el auxiliar de capacidad $h$. Las cuentas no usan el orden relativo de los residuos.
- Para $D=3$ y $m_T+m_J=3h$ hacemos que $T$ sea el primero en la construcción de MC, §7. Ambos residuos superan $h$. Usamos $m_J,h,2h-m_J$, que dan $m_J$ pagos a la suelta, $h$ al extremo de $T$ y $m_T-h=2h-m_J$ al auxiliar de $T$.
- Queda el caso de MC, §7, $D=3$ en que la demanda mayor excede a la menor en más de $h+\sigma$, con $\sigma=3h-m_T-m_J-2f$. Si esa demanda es la de $T$ sirve MC sin cambios. Si es la de $J$, el intervalo da $h$ pagos de $J$ y queda una capacidad $h$ auxiliar para pagar $m_J-h>0$. Por (1), $m_J-h\le d$. En vez de usar una pareja pura del resto, situamos esa letra al lado exterior de las dos primeras mixtas, a la izquierda si $J=B$ y a la derecha si $J=C$. En la derecha se inserta justo después de esas dos, antes de cualquier otra mixta. Cobramos en $m_J-h$ de las últimas $\min(h,d)$ filas sobre la pareja de $J$ liberada. Quedan $d-(m_J-h)$ activaciones, suficientes por (2). Si la llegada coincide con la conversión directa y es por la izquierda, se elige esa fila para uno de los cobros. El corte tras la primera $B$ liberada tiene entonces avance $\alpha-\gamma$ respecto del corte viejo de en medio de $XX$.

Esto completa todos los calendarios cuando $\Delta\le2a-2$ en el primer caso. No se invocó el teorema de MC con frecuencias que violen sus hipótesis. Se usaron sus fórmulas de asignación y las cuentas de activaciones de esta nota.

## 4. Una sola mixta por encima de un múltiplo de $a$

Tratemos ahora el segundo caso, $\Delta=2a-1$. Tenemos $Z=a(s-2)+1$. La idea es usar $s-2$ mixtas fijas y una adicional solo en la fila inicial. Los recuentos de (1) dan
$$
 U_T+m_T\le a(R_T+2)/2-1,\qquad
 U_J+m_J\le\lfloor a(R_J+2)/2-1/2\rfloor. \tag{3}
$$
Fuera de las mixtas fijas hay ahora $R_T+2\ge2$ letras libres de $T$, y $R_J+2\ge1$ de $J$ tras reservar los lugares permanentes. Estas son las disponibilidades de MC con $s-2$ mixtas. En $T$ se conserva una activación pura de más por la primera desigualdad. En $J$ se puede usar la recuperación de MC si hace falta, pues $q_J>0$. En particular $R_J=-1$ implica $m_J<a/2$.

Para pedir la palabra inicial usaremos el siguiente detalle de [Entrada desigual](ENTRADA_DESIGUAL.md). Con $s_0=s-1\ge1$ mixtas se puede distinguir **una sola** $X$ entre la suelta de $T$ y la pareja pura de $J$. La paridad en la cabecera se refiere a las letras puras, tras quitar las mixtas. En este uso $b_T-s_0\ge1$ es impar y $b_J-s_0\ge2$ es par. Si $k\ge s_0$ basta el §4 de aquella nota tomando $t=1$ y anteponiendo $s_0-1$ mixtas comunes. Se usa la primera opción de la nota. Si $k<s_0$, aplicamos su §3 con las filas siguientes, en que basta una letra suelta y una pareja. Se repone de nuevo $k-v$ veces $X/X$ y se completa la diferencia por pares de mixtas al final, luego los pares puros sobrantes. Se dan los índices de testigos como en esa nota.

| $(u,v)$ | $B$ impar, $C$ par | $B$ par, $C$ impar |
|---|---|---|
| $(1,0)$ | BXS/BCCC 1223 | LXC/BBCC 1122 |
| $(2,0)$ | BXSX/BBCCCC 122334 | LXCX/BBBCCC 112234 |
| $(2,1)$ | BXSX/CXBCC 12334 | LXCX/XBBCC 12234 |
| $(3,1)$ | — | CXLXX/CXBBBCC 1233445 |

Para $k=0$ usamos $(1,0)$ o $(2,0)$ según $s_0$ sea impar o par. Para $k>0$ y diferencia impar usamos $(2,1)$. Para $k>0$ y diferencia par usamos $(2,0)$ en la primera columna y $(3,1)$ en la segunda. En la última casilla reflejamos. El inventario de la cola y los empalmes se comprueban igual que en la nota citada.

La frontera ahora disponible, leída desde el lado de $T$ al de $J$, es $T_1,X,J_2,J_1$. Vemos la $X$ distinguida como $T_2,J_3$ y dejamos las otras $s-2$ fijas en su lugar. A partir de la segunda fila queda la frontera $T_1,T_2\mid J_3,J_2,J_1$, donde se inserta el intervalo central de MC. La reserva de parejas permanentes y el pago en auxiliares usan solo esa frontera y las demás parejas puras. Las mixtas fijas pueden estar en cualquier otro lugar, pues todas las ventanas entre las filas superiores son de orden maestro.

La fila inicial no tiene letras $A$. Respecto de la disposición con solo las mixtas fijas, pierde la oportunidad $T_1T_2$ permitida por (3) y mantiene $J_2J_1$. En particular, si se elige esta última pareja para recuperar activaciones puras en un permanente, la primera activación sigue disponible. Las demás filas usan las cuentas ordinarias de MC, con las nuevas cantidades $R_i+2$. Se obtienen así los $Z$ pagos y todas las demás frecuencias sin excepción.

La serie y la pureza en los dos casos se siguen de las filas virtuales de [Todos los tipos](TODOS_LOS_TIPOS.md) y del empalme de [Dos primeras](DOS_PRIMERAS.md). $\square$

[Revisión independiente](REVISION_PERMANENTE_IMPAR.md).
