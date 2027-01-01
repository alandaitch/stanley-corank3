# Revisión independiente de las bandas binomiales

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [BANDAS_BINOMIALES](BANDAS_BINOMIALES.md). Revisé a mano el modelo, los bordes de transición y el redondeo. El dictamen abarca el lema de tablas con $H,\eta$ fijos.

## 1. Distribución de una entrada

La probabilidad de elegir $d$ es la fracción de puntos en grupos de tamaño $d+1$. Cada uno de los valores del grupo recibe en la integral $\lambda_d/(d+1)$. Es exactamente la cantidad de esos grupos dividida por $n$. Así se recuperan las frecuencias con sus multiplicidades y el coste total es $nm/2$.

Para $d>0$ la base tiene esperanza $(d-1)v$. Para $d=0$ es cero. En conjunto la esperanza de la base es $(m-\alpha)v$. La probabilidad conjunta de residuo uno y base cero es $v(q_0-\lambda_0)$ porque la última prueba es independiente de las anteriores cuando $d>0$. Para bases positivas el residuo medio es $v$. Se recupera la media completa $mv$. Esto incluye $h=1$, con base cero y residuo medio $\alpha v$.

En un intervalo $[u,1-u]$ interior, la contribución de $d=h$ a cada base permitida es al menos $(h+1)\eta u^{h-1}$. La misma cota se aplica a $q_0-\lambda_0$. Así se tiene la separación necesaria de los dos límites del residuo. En el intervalo de corrección $I$ se puede usar $u=1/(8H)$ independientemente de $\epsilon$.

## 2. Turnos y techo final

El movimiento reflejado de cada cuantil usa una distribución uniforme e impide el salto de extremo a extremo. De una banda a la siguiente se avanza un paso módulo $2R$, aun al cambiar el intervalo principal. La distancia entre cuantiles no supera $1/R$. El desplazamiento de cada frontera de probabilidad es $O_H(1/L)$. Cuando ambos errores sumados son menores que la separación de las fronteras, se cruza a lo sumo una. El cambio de base requiere un cuantil en una de esas vecindades. La suma de sus longitudes es $O_H(1/R+1/L)$.

El error de frecuencia por columna dentro de los turnos completos es $O(1/R)$. Para cada banda los desplazamientos de columnas distintas son independientes y todas las magnitudes se acotan en función de $H$. Con un número fijo de controles se obtienen simultáneamente errores $o(p)$ frente a las esperanzas. En $I$ la cantidad de posiciones de base positiva es a lo sumo la suma de bases, de media a lo sumo $p/4$. Se obtiene el mínimo de $2p/3$ bases cero por fila. Los turnos dan por columna una cantidad proporcional a $n$ de cada base en $I$.

Con los mismos uniformes para las primeras pruebas, aumentar $v$ a uno solo puede aumentar la base. De ahí la comparación de cuantiles $f\ge j_+$. El déficit de $p+\sum f$ frente a $\lceil M\rceil$ es a lo sumo $o(p)+1$ pues $A_*\le p$. Hay capacidad hasta $\sum h_i$, entero no menor que $M$. Se puede corregir sin alterar la estimación de la suma y los $H$ cambios de base son suficientes incluso después del ajuste.

## 3. Ventanas de valores en los bordes

Dos bases consecutivas dan intervalos enteros con intersección no vacía, y las sumas admitidas llenan el intervalo entre los dos extremos indicados. En el interior los márgenes principales son $A_*v_j$ y $p-A_*v_j$. En la entrada el menor margen inferior principal es
$$
 \epsilon(A_*-M/(4H))\ge3\epsilon A_*/4 .
$$
El margen superior usa $M\epsilon<p$. En la salida el inferior es al menos $A_*-M\epsilon$. El margen superior de los bordes es al menos
$$
 p-A_*(1-\epsilon)-M\epsilon/(4H)\ge3\epsilon p/4 .
$$
En cada caso se pueden absorber los errores de malla y concentración. Después del último borde las filas ordinarias pueden llegar hasta el techo entero de $M$. La hipótesis sobre $k_r$ es la que garantiza esta última cota.

## 4. Corrección y paso entero

La integral de cada probabilidad de superar un nivel da el número prescrito dividido por $n$. En el interior los errores de malla y de frecuencia de bases, más la constante por fila, dan la estimación de (1). La modificación de las bases finales solo afecta al extremo ya contado en $2\epsilon$. Corregir el residuo de una base $j$ cambia exclusivamente la dosis de su nivel. Por eso las correcciones por nivel son compatibles. En cada fila de $I$ el exceso queda acotado por $O_{H,\eta}(\epsilon)p$ y su suma es cero. Las posiciones de base cero comunes a dos filas son al menos $p/3$. El intercambio tiene suma $-e_r$ en cada fila y no altera ninguna suma residual por base en cada columna. Sus errores caben eligiendo primero $\epsilon$ según $H,\eta$ y después $L,R$ suficientemente grandes.

Las filas centradas siguen siendo constantes en cada banda ordinaria porque el ajuste de sumas inicial fue común a toda la fila y los ajustes posteriores son constantes por columna en cada banda. Hay a lo sumo $2N$ vectores de filas contando los bordes. La cota de Steinitz da $D=H(4N+1)$ y $b/3>2D$. La comparación de prefijos de [BANDAS_ROTATIVAS, §6](BANDAS_ROTATIVAS.md) se mantiene. Al fijar únicamente las filas centrales, la dosis total menos la fija y menos el número de bases libres superiores es la suma residual entera requerida. La integralidad del flujo y la alternancia binaria entre filas vecinas de la misma banda conservan esas sumas. Las dosis de todos los niveles determinan la bolsa completa.

La prueba no requiere que todas las alturas máximas sean iguales. Sí exige una fracción positiva uniforme de grupos de altura máxima en cada columna.
