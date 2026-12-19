# Revisión de Un umbral que depende solo del número de franjas de centros

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. Revisión matemática independiente en papel sin consultar programas ni registros. No hay prueba general.

Dictamen favorable para [Un umbral que depende solo del número de franjas](NUMERO_DE_FRANJAS.md).

## Ronda 1. Longitudes auxiliares

Al dividir los índices por $a$ e introducir $L'=aU/K$ se conservan las masas $cU/K+e$. Las nuevas longitudes están en $[1,M]$ con $M=b/a$, que puede ser real. La prueba lineal de [la revisión de Múltiplos aproximados](REVISION_MULTIPLOS_APROXIMADOS.md), ronda 3, solo estima cada longitud a lo sumo por $M$ y por la suma de las que siguen disponibles. Las cotas con $C'\ge1$, el cambio de media, el error de los sectores y las desigualdades en el enlace siguen valiendo con esas longitudes reales. La asociación de los centros de un borde a los del otro usa el orden de las longitudes y da la misma desigualdad $H\le C_m/2$ de Múltiplos aproximados.

Para una longitud propia menor que la incorporada, el salto en la parte principal del peso es al menos $L'/a=U/K$. El error $E/K$ y el grupo inferior de masa a lo sumo uno no lo consumen. Por eso todo bloque con zona conserva la longitud de la incorporación y su inicio tiene índice a lo sumo $C_{m-1}$. En la comparación de ventanas, los índices son sumas de múltiplos enteros de $1/a$. Incluso si la diferencia es exactamente $1/a$, el margen $L'/a-2R\ge40Md$ excede uno. No se divide ningún bloque ni se requiere la existencia de cortes en todos los índices. En los sectores iniciales la comparación directa de bloques propios solo mejora con $L'\ge U/K$.

## Ronda 2. Aproximación simultánea

Si hay $r\le s$ referencias no vacías, las coordenadas distintas de la referencia mínima se distribuyen en $P^{r-1}$ cajas semiabiertas. Entre $P^{s-1}+1$ vectores hay dos de la misma caja. Al restar en el orden que hace $q>0$ se obtiene $|qA_i/B-p_i|\le1/P$, incluyendo $q=1$ si solo hay una referencia. Los extremos $q,Hq$ son enteros y el error es menor que uno. Por ello $q\le p_i\le Hq$ aun si el redondeo de dos referencias coincide.

La desviación relativa del intervalo, medida en unidades $V=B/q$, está entre cero y $qH\eta(H)\le1/P$. El cambio de $V$ a $U$ añade $p_i/(qP)\in[1/P,H/P]$, compensando aun el peor error de signo negativo. De ahí $0\le w-p_iU\le V(H+2)/P$. Como $V/K\ge10^4(H+1)$, el coste de (1) dividido por $V$ es menor que $0.004+0.12<1/2$ porque $H(H+2)<(H+1)^2$. Por otro lado $U/V=1-1/(qP)>1/2$. Se cumplen las condiciones de la ronda anterior. La cuenta incluye $H=1$ y $s=1$.

## Ronda 3. División y empalme

Al reasignar un peso a la mayor referencia no superior a él, el extremo superior del intervalo no disminuye. Esto conserva la cobertura, incluso con solapamientos y empates. Tras quitar referencias vacías y repetidas, el orden creciente de los pesos da grupos consecutivos. El argumento descendente mantiene la razón entre mayor y menor referencia del grupo de $j$ elementos a lo sumo en $H_j$. Cuando falla la condición de cierre, la razón respecto de la nueva mínima es estrictamente menor que $3H_jF(H_j)=H_{j+1}$. Cuando se cierra por igualdad, la cota no estricta basta en la aplicación correspondiente. $F$ es creciente y $\eta$ decreciente para $H\ge1$.

La primera base usa la entrada prescrita. En un grupo posterior, la masa de cualquier bloque de base es a lo sumo $K+(1+\eta_s)A$ porque por la recta de un centro puede haber a lo sumo uno inferior, aunque haya muchas letras de $Q$. Esta suma no supera $3A$, ya que $K\le A$ y $\eta_s\le1$. Esto también vale para el centro libre de cada aplicación. El umbral del grupo depende de su propia cantidad de referencias, precisamente la usada al cerrarlo.

La reserva en el enlace se calcula sobre una recta por dos centros de la lista global. Por tanto solo puede involucrar letras de $Q$ y, cuando existe, es un bloque ordinario real de la fila de enlace. Es distinto del bloque del centro recién incorporado y cabe en cualquiera de los dos procedimientos de reserva de Múltiplos aproximados. Si un grupo tiene una sola letra, su centro siguiente sigue siendo el primer punto del grupo posterior o el último libre original. La última fila de una aplicación queda como primera de la siguiente, manteniendo el ideal anterior a la inserción de esa letra. No se exige uniformidad en las bases ampliadas ni se inserta dos veces un centro. Con un único centro global basta la entrada, como afirma la nota.

No encontré objeciones pendientes.
