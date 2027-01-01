# Revisión de la salida máxima de MA y NF

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. Revisión matemática independiente. No hay prueba general.

Revisé [Salida máxima NF](SALIDA_MAXIMA_NF.md) en papel, sin consultar programas del autor ni revisiones de este borrador. Usé [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), en adelante MA, y [Número de franjas](NUMERO_DE_FRANJAS.md), en adelante NF.

## Primera ronda. Elección de los dos primeros y entrada

En la palabra final de $f$ ningún bloque con centro contiene dos centros, y toda la masa adicional es de un grupo de base. Las masas individuales de los centros no libres exceden estrictamente la masa de cualquier ordinario por los umbrales de ambas referencias. Por tanto basta maximizar $w_i+v_i$ sobre las letras de centro. Si empatan se puede fijar cualquiera de ellas como $g$. La elección se conoce a partir de la geometría ponderada antes de construir la proyección inicial.

El primer o el segundo centro sí puede cambiar respecto de una lista de pesos no decrecientes. Por eso se necesita la entrada para los dos del orden después de mover $g$, tal como dice §1. La zona del único bloque de centro de la primera palabra positiva mide exactamente el aporte de base de la recta de esos dos centros. Se lo coloca en el extremo protegido, también si el régimen de promedios comienza en esa fila. Si la recta no aporta masa, no hay zona que atender. En particular no se necesita identificar la reserva inicial con el bloque protector. Con un solo centro no libre los dos elegidos son $g,f$, y esa primera transición ya da el máximo en un extremo.

## Segunda ronda. Longitudes, reordenamiento y dos sectores

En la escala de la aplicación actual, una longitud estrictamente mayor que la de $g$ implica un peso mayor que $W+1$. Esto se sigue de la separación $(U-E)/K>1$, incluso con las longitudes divididas por el denominador de NF. Ese centro superaría al bloque de $g$ en la palabra de $f$. Por tanto la última longitud es máxima. Las longitudes siguen siendo no decrecientes y los pesos hasta el paso anterior sí están ordenados. Dentro de las longitudes menores, la misma separación excluye zonas en la transición final. Para todos los bloques de longitud máxima, aunque alguno de sus pesos individuales exceda $W$, su masa no supera $W+r_{m-1}$, con $r_{m-1}\le1$. La reserva antigua de la recta $gf$ existe como bloque ordinario si es positiva.

En el régimen de dos sectores el cambio de media satisface
$$
 |k(\mu_m-\mu_{m-1})|\le |W-c\mu_{m-1}|\le M\sigma .
$$
La cota usa los residuos y no el signo de la diferencia. Desde el lado bajo antiguo, el nuevo inicio alto avanza entre $6Md-M\sigma-2$ y $6Md+M\sigma+2$, que dejan lugar a una zona de longitud uno dentro del bloque antiguo. En la dirección contraria se añade al prefijo antiguo una letra de longitud $c$, igual a la del bloque que puede tener zona. El máximo avance es $cL+c(d+\sigma)-6Md+M\sigma+2\le cL-1$ y el mínimo es positivo por el umbral de $L$. La reserva del lado alto anterior asegura el propio bloque de $g$ en el nuevo extremo bajo. No se usa una reserva final adicional.

## Tercera ronda. Última fila posterior

Para $m\ge2$ la cantidad $C'=C_{m-1}$ es positiva. Si la última fila no es inicial, la anterior ya satisface (4) de MA, incluso si es la de enlace. Que el último centro pueda no ser máximo en peso no modifica el enlace, pues la cota de la masa sobrante allí usa la longitud $c\le M$ y el fallo del umbral inicial en la fila final.

Al apartar $g$ con todo su grupo, la masa restante es $S_{m-1}-r_{m-1}=C'x_{m-1}$. Se puede elegir $\lambda=x_{m-1}$, sin tomar el máximo con $x_m$, porque solo se necesita ahora (5) de MA. No se ha borrado la reserva antigua de ninguna fórmula, se la ha contado dentro del bloque de $g$.

Para cada longitud restante $c_i\le\min(C',M)$, la desigualdad $D<d(C'+c)+7Md$ da
$$
 c_i(\lambda-L)
 \le M\sigma+c_iD/C'
 \le M\sigma+Md+cd+7Md
 \le 10Md .
$$
Vale también si hay una sola letra anterior y $C'$ es mucho menor que $c$. Los centros y ordinarios centrados se encuentran en $[-10Md,\sigma+1]$. El orden por signos tiene oscilación a lo sumo $11Md$ y acumulados no negativos. En el inicio del propio $g$ el exceso es exactamente cero. Para todo inicio con zona el índice previo $k$ no supera $C'$. En la lectura nueva, un corte antiguo de índice $j\le k$ no excede al inicio. Para $j>k$ alcanza al menos una unidad más, pues incluso en la variante de NF se dispone de $x_{m-1}/a\ge100Md$ y se consumen como máximo $30Md+11Md$ en los dos errores. En la versión original de MA sirven $L\ge100M^2d$ y $R=30M^2d$. El corte total antiguo está siempre servido.

## Cuarta ronda. Grupos de NF

En la separación por referencias de NF, un centro inferior pesa con su adhesión final a lo sumo $(1+\eta_s)A+K\le3A$, donde $A$ es la referencia inferior máxima. El primer peso del grupo superior alcanza $3F(H_j)A>3A$, luego $g$ está en el grupo superior. Al moverlo, los grupos inferiores permanecen ordenados y se sigue conociendo el primer centro del grupo siguiente en cada enlace. El peso del último libre provisional no interviene en los umbrales de ese paso.

La reserva para pasar de una aplicación a la otra solo contiene base original, por la prohibición de tres centros en una recta. La última aplicación sobre la base ampliada respeta sus umbrales con la masa máxima local de grupo de NF. El bloque de $g$ con $f$ no cambia de masa porque no contiene centros inferiores. Los antiguos bloques con centro inferior que pasaron a ordinarios tampoco se fusionan con otros centros de la palabra de $f$. Se conserva el máximo original. El caso de un solo grupo usa directamente la tercera o la segunda ronda, según corresponda.

**Dictamen favorable.** No encontré objeciones pendientes. Es importante pedir la entrada después de fijar $g$ y las dos primeras posiciones.
