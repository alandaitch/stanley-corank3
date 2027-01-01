# Revisión de Tramos sucesivos con dos centros auxiliares

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

## Ronda 1. Una objeción en el cambio de media

Revisión independiente en papel, sin consultar código del autor. En el primer texto del §4 se usaba $x_{m-1}\le b+\sigma+d+R$ y se afirmaba
$$
 |k(x_m-x_{m-1})|\le\sigma+d+2R\qquad(0\le k\le m).
$$
Ambas desigualdades pueden fallar al pasar de $m_0$ a $m_0+1$. Tomemos una base uniforme de seis puntos, de pesos $2,2,2,2,2,1$. Agregamos auxiliares de pesos 42 y 84, un tramo de dos centros de peso 86 y un centro final libre $f$. Las únicas ternas colineales son $fJq_1$ y $fHq_2$ con los dos primeros puntos de la base. Es un sistema de rango tres válido porque las ternas solo se cortan en $f$. La entrada inicial es la uniforme y $K=2$.

Tras normalizar se tiene $J=21$, $H=42$, $b=43$, $L=\sigma=0$ y $d=R=2$. En las filas del tramo se obtiene $D_1=11/2$, $D_2=7/2$, luego $m_0=1$. Resultan $x_1=b+11/2>b+4$ y $2|x_2-x_1|=15/2>6$. La objeción afecta a una estimación auxiliar. En la segunda fila de ese tramo ningún activo puede tener dos activos delante.

## Ronda 2. Corrección y zonas interiores

Propuse restringir la estimación a $k\le m-1$ y usar directamente $D_{m-1}<md+R$. Comprobé la versión corregida. Incluso en el enlace,
$$
 |k(x_m-x_{m-1})|
 \le \frac{(m-1)(\sigma+R)+md+R}{m}
 \le \sigma+d+R.
$$
La comparación con el corte antiguo de $k+1$ activos utiliza este mismo $k$, restando luego $x_{m-1}$. Nunca hace falta $k=m$. Con las constantes del texto,
$$
 L+1+2E+\sigma+d+2R=8\sigma+21+5L=C.
$$
Los cortes antiguos con $k$ activos no pasan del inicio nuevo. Los de $k+1$ quedan por delante al menos en $b-\delta-C\ge1$. Los índices menores y mayores quedan resueltos por orden, pues en la parte antigua hay cortes para cualquier número de activos de cero a $m-1$. Las igualdades se permiten porque las zonas son abiertas.

Comprobé los extremos que no están dentro de $A_{m-1}$. En la lectura desde el nuevo lado $H$, antes del sector viejo se llega a su comienzo, ya protegido por la comparación. Después del sector está el antiguo auxiliar $H$. Incluso en el último activo nuevo queda al menos la masa del nuevo $J$ y, si corresponde, la de los nuevos bloques de $P$. La suma cubre lo que había después del antiguo $H$ porque la diferencia entre las masas de $P$ es a lo sumo $L\le J$. El extremo final de la zona puede alcanzar como máximo al borde exterior de aquel auxiliar. Así se cubre $k=m-1$ sin exigir un corte posterior inexistente.

## Ronda 3. Abundancia, entrada y cambio de tramo

En las filas iniciales la masa pedida por los dos sectores no supera la disponible al restar las masas activas de ambos lados. En cada sector la separación de objetivos deja al menos una unidad tras descontar el bloque activo. Al recorrerlos sucesivamente se llega por defecto a distancia máxima uno, sin dividir ningún grupo. El sobrante se puede dejar entre ambos. Si un sector es vacío la misma cuenta usa una sola posición final. Las cotas de desplazamiento de los índices comunes y de los índices desfasados caben en $[0,b-1]$ por $\delta,J\ge C$ y $b\ge H+1$. Para el primer activo del lado $J$ la zona queda en el antiguo $H$, aun incluyendo la variación de $P$ a izquierda.

En $m=m_0\ge1$ el error inferior de los sectores es a lo sumo $d+\sigma+1+\tau\le E$. Para el último hueco sirve la cota inferior por el lado opuesto. Funciona con un solo activo. En las filas posteriores la rotación mantiene la oscilación de las sumas parciales de suma total cero. Al medir desde cualquiera de los extremos, el error absoluto se acota por esa misma oscilación. Si $m_0=0$ esta regla sirve desde la primera fila. Si $m_0$ supera el tamaño del tramo no hace falta enlazar los dos métodos.

La entrada exige exactamente la condición inicial de Masa media por centro, §2, con el bloque ligado al segundo centro en un extremo si existe. En la fila de $H$ el grupo de su recta con el primer centro del tramo, de existir, es distinto del bloque con $J$ por la exclusión de tres centros colineales. Se lo puede situar en el extremo opuesto. En la entrada al tramo solo puede producir zona el nuevo activo. Desde el extremo derecho con $H$ antiguo, la nueva zona cabe en ese auxiliar. Con $J$ antiguo, inmediatamente sigue un antiguo activo de masa al menos $H+1$. La nueva zona empieza entre $H$ y $H+1$, termina a más tardar en $H+2$ y cabe en ese activo porque el auxiliar viejo mide al menos $J\ge1$ y a lo sumo $J+1\le H$. La exigencia de adyacencia se cumple incluso si el tramo precedente tenía una sola fila. En este cambio no se usa la variación de $I_m$ entre tramos.

Dictamen favorable para la versión corregida. No quedan objeciones pendientes.
