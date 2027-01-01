# Revisión independiente de BANDAS_ROTATIVAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [BANDAS_ROTATIVAS](BANDAS_ROTATIVAS.md), incluido el uso de [TRES_BANDAS_DENSAS](TRES_BANDAS_DENSAS.md) §§2 y 7. El resultado es un lema asintótico sobre tablas. El dictamen no cubre la construcción de los datos $k,A$ para un matroide.

## Márgenes y fronteras

De $\tau\le\sigma$ y $2\sigma+\tau\le1$ sale $3\eta\le\mu\le1$. Para $\mu>1/2$ se tiene $2\mu-1\le3\tau$ y $(2\mu-1)/(4\mu)\le1/4$, de modo que $U\le3\tau/4$. En el otro extremo $W-\tau=\sigma/2\ge\eta/2$. La combinación es estricta de manera uniforme. Si $q\le1/2$ da $a=\theta$ y $d=(1-\theta)q/(1-q)$. Si $q\ge1/2$ da $d=1-\theta$ y $1-a=(1-\theta)(1-q)/q$. Esto justifica las separaciones que se usan después.

La media de los valores sobre las dos bases es $q(1+a)+(1-q)d=2q$. La de los ceros es $1-2q+f$. En cada intervalo los desplazamientos recorren el ciclo completo por columna. Entre intervalos, el salto también avanza un paso y el cambio adicional de umbral cuesta a lo sumo $R/M+1$. La concentración solo se pide para un número fijo de bandas y fronteras. Los errores se hacen uniformes sin relacionar los ritmos de $p$ y $n$.

En el borde interior, la unión y la intersección difieren de cualquiera de los conjuntos de bases uno en a lo sumo el número de cambios. Los márgenes normalizados antes de errores son $\lambda v_j$ y $1-\lambda v_j$. En el primer borde bastan $\lambda\epsilon$ y $1-2\lambda\epsilon$. En el último, si todas pasan a base uno, bastan $2\lambda(1-\epsilon)-1$ y $1-\lambda(1-\epsilon)$ con $\lambda>3/4$. Todos son positivos para $\epsilon$ fijo en el rango elegido. Si se conserva la base anterior alcanza el control interior en la frontera y en la banda extrema el residuo no supera $(3/4)(1+\epsilon)+o(1)+O(1/M+1/R)$.

## Correcciones de columna

Cada columna encuentra ambos tipos de base en una fracción uniforme de $J$. Sirve la cota $\eta/100$ respecto de $n$ porque la longitud relativa de $J$ tiende a $1/8$ y $3\eta/4\le q_i\le3/8$ allí. Para dos filas, la intersección de bases cero ocupa al menos $p/5$ posiciones.

Después del primer reparto se cumplen ambas demandas por columna. El exceso total de filas vale cero pues el peso de la columna es $n+t_i-z_i$. La suma de los traslados para una fila $r$ es $\sum_{s\in J}(e_s-e_r)/|J|=-e_r$. Por entrada, cada pareja cuesta a lo sumo $10\rho/(c_\eta |J|)$. Al sumar todas las parejas y la primera corrección resulta la cota $11\rho/c_\eta$. Los traslados usan solo bases cero en común y conservan ambas demandas. Dentro de una banda las filas reciben idénticos ajustes por columna. Es esencial que la separación en $J$ sea independiente de $\epsilon$. Esto permite elegir primero $\epsilon$, luego $M,R$ y finalmente tomar $n,p$ grandes.

## Prefijos y redondeo

Al quitar la media de cada fila quedan a lo sumo $N+(N-1)$ vectores distintos. Dividir las coordenadas por dos permite usar el lema de orden de TB. El error de comparar dos prefijos con sus medias es a lo sumo $2D=16N+4<b/3$. La media con $A$ es una combinación convexa de $A$ y $A+k$, incluso si $k$ baja en algunos pasos. Una mitad completa del intervalo repetido da margen en ambos sentidos. En su interior basta la repetición. Se obtienen todas las desigualdades (5).

La generalización del flujo de TB es válida. Una fuente por columna y base puede distribuir su demanda en varias bandas. Las filas centrales quedan fijas y las demás tienen bases determinadas. El flujo residual de base uno cuenta los doses restantes y el de base cero cuenta sus posiciones libres menos los ceros restantes. Por tanto ambas cargas son enteras. Al encadenar las posiciones de cada fila se imponen simultáneamente todas las cotas de (5) por intersección de intervalos enteros. El flujo fraccional garantiza factibilidad y la integridad de la red da valores binarios para las entradas residuales.

En el ajuste entre filas consecutivas libres, cada columna usa en ellas la misma base. La alternancia de los unos residuales preserva la carga de cada fuente. Los nuevos prefijos son el piso y el techo de la media y satisfacen cada frontera por separado. El extremo derecho conserva las sumas por la condición de $A+k$. Si el incremento era negativo y de módulo uno, mejora el segundo objetivo. Si tenía módulo mayor que uno, mejora el primero. En los pasos que tocan una fila fija se aplica directamente (5). Así se obtiene el orden y se mantienen todas las multiplicidades.

No se deduce la versión que permite $\tau_i\to0$. La separación uniforme empleada en el reparto de defectos puede perderse.
