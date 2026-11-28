# Auditoría del descuento por prefijos anidados en tres clases dobles

Adoptamos las rondas contadas del [argumento para dos dobles](../local/DOS_CLASES_DOBLES.md).
Se cuentan solamente rondas con ofertas distintas en los dos primeros niveles.
Denotemos por $q$ el número de niveles regulares de una ronda.
Los valores de $q$ nunca aumentan en el tiempo.
Sea $T$ la cantidad de rondas contadas antes de la falla hipotética.
Pongamos $X_j=\#\{q\le j\}$ entre ellas, y $X_0=0$.

Supongamos conocidas cotas $X_s\le U_s$ para $s<j$.
Consideremos la alternativa $X_j=x$ con $T\ge T_*$.
Si $x\ge1$, descartemos la primera de esas $x$ rondas.
El nivel $j+1$ se agotó antes de terminar esa ronda, o ya estaba agotado.
Hasta entonces, cada ronda contada con $q>j$ redujo una unidad cada diferencia adyacente hasta $j$.
En efecto, sus ofertas regulares descienden exactamente una unidad por nivel.
Las demás rondas nunca incrementan estas diferencias mientras ambos niveles permanecen activos.
Por eso, al terminar la ronda descartada, la necesidad en $m\le j$ queda hasta
$$ \sum_{s=m}^j D_s-(j-m+1)(T_*-x)^+.$$
La misma cuenta admite cualquier cota superior previamente demostrada para la primera suma.

Recorramos el sufijo en orden temporal inverso.
Consideremos la ronda cuando faltan $t$ contadas, incluyendo ella.
Entre esas $t$, a lo sumo $U_s$ tienen $q\le s$.
Cada una consume hasta su cierre al menos dos filas.
Para cada $s<j$ aparecen además al menos $(t-U_s)^+$ filas del nivel $s+1$.
Son cargos diferentes para cada ronda y nivel.
Antes del pago subsisten por tanto al menos
$$ B_t=2t+\sum_{s=1}^{j-1}(t-U_s)^+$$
filas libres. Si $t>U_{m-1}$, la ronda actual llega a $m$ por monotonía.
Su oferta regular es menor que $k$, pues pertenece a una ronda contada.
La cota de vida según filas distintas da oferta al menos $B_t-m$.
También es positiva.
Así el saldo debe pagar al menos
$$ \sum_{t=U_{m-1}+1}^{(x-1)^+}\max(1,B_t-m).$$
Cuando esa suma es vacía, el programa simplemente omite el intervalo.
Esto sólo relaja el filtro.

Nuestra [segunda implementación](rev_rondas_anidadas.py) usa los parámetros de la fase previa auditada.
Calcula las diferencias $B_t-B_{t-1}$ y acumula costos en el orden temporal inverso.
Inspeccionó 109.860 escenarios y reprodujo todos los máximos y conteos.
Quedan $J\le12$ y hasta 124 unitarios. [Registro](rev_rondas_anidadas.log)
