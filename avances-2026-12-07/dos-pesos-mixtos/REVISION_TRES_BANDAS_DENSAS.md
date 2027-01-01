# Revisión independiente de las tres bandas para perfiles densos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [TRES_BANDAS_DENSAS](TRES_BANDAS_DENSAS.md). No usé enumeración. La conclusión da dos constantes existenciales y conserva las cotas del enunciado sobre los perfiles. No trata el caso general.

## 1. Filas y márgenes

La negación del teorema da una sucesión con $n$ creciente y desvío relativo de $t$ respecto de $n/3$ tendiendo a cero uniformemente entre los centros grandes. Se tiene $t\le s\le(n-t)/2$. Cada centro de este tipo cuesta $s+2t=n+o(n)$ pares. La cota inferior de [RESERVAS_CENTROS](RESERVAS_CENTROS.md) y la cuenta de pares dan el intervalo indicado para $p_0$. Como hay $o(n)$ valores posibles de $t$, alcanza para retirar $100K$ con un mismo $t$ cuando hace falta. Sus perfiles son comparables y el de tipo $(1,1)$ se obtiene por refinamiento.

En §4, la primera meseta impide $L+4$ incrementos y cada una de las otras dos impide $2b$. Por tanto $S-E\ge1996n$. Da $1-c\ge2000/n$ con margen. Como $c\ge 1/3$ y $cf_r\le2pr/n+O(1)$, el recorte por $2p$ afecta solo $O(1)$ lugares con pérdida total $O(1)$. En el intervalo de corrección, cuando $n/6\le r\le n/5$ el primer límite supera el valor actual en al menos $(1-c)(r-\alpha)-1$ y el segundo en al menos $c(\beta-r)-1$. Ambos superan cien desde cierto índice. Hay más de $2n$ incrementos disponibles. La subida de una posición al final de una meseta respeta las dos diferencias vecinas. Mientras quede déficit se puede escoger tal posición porque el objetivo conserva los extremos, es no decreciente y sube a lo sumo una unidad por paso. El crecimiento de $q$ ocurre dentro de la primera meseta. Así $R,A,B$ y $A+k$ tienen incrementos admisibles.

## 2. Ceros y doses

Para $X$ conté los ceros como
$$
 m_1-D_{1i}+m_2-D_{2i}+d(1-x_{hi}).
$$
Para $Y$ conté los doses como $D_{2i}+D_{3i}+d(x_{Hi}-1)$. El otro extremo de cada clase se aloja en una única banda. Esto recupera las demandas de §5. Las sumas de las dos medias por banda, divididas por $n$, tienden a $27/96,24/96,45/96$. Los valores impuestos $1/24$ para $Y$ en la primera y $1/3$ para $X$ en la tercera dejan $23/96$ y $13/96$ respectivamente. Las demandas del centro resultan $5/96$ y $19/96$. Los errores por redondeo al repartir son acotados y las diferencias entre columnas de una misma clase son $o(n)$ uniformemente.

Recalculé en §6 los extremos de $X$. La primera integral extrema es la de $\min(1,4v)$ entre cero y $3/8$. Da $1/4$. Las dos siguientes dan $1/32$ y $11/32$. Los promedios equilibrados son $9/64,1/8,15/64$. Las tres metas están estrictamente entre los correspondientes extremos. La mezcla mantiene por eso una fracción positiva de la elección equilibrada. En cada intervalo central de longitud $\lfloor n/16\rfloor$ esa elección tiene ambas coordenadas separadas de cero y uno. Las correcciones son $o(1)$, con suma por clase cero en la fila. Dan todas las demandas exactas.

## 3. Orden, redondeo y paredes

Verifiqué la prueba de §7 por vértices. Al normalizar la suma de los incrementos en los ceros, la dirección hacia los unos da objetivo positivo. Las entradas fraccionarias quedan determinadas por independencia. Una segunda dependencia permitiría anular la suma sobre los ceros y variar en ambos sentidos. La dirección de soporte mínimo en el óptimo usa así a lo sumo nueve posiciones en dimensión ocho. La llegada a una cara de la caja rompe la dependencia. El orden por llegada a uno tiene discrepancia a lo sumo $8+9=17$.

Con esa cota, las dos coordenadas activas de corrección cuestan a lo sumo $680$ en prefijos de parejas completas. Las repetidas usan una sola coordenada. Una pareja incompleta y el sobrante alteran el error por menos de diez porque las entradas valen entre cero y dos. En cada comparación larga con un borde hay $b$ incrementos consecutivos de $R$ cerca de él. Así tanto $A$ como $B$ ganan más de dos mil. El margen de $A$ cubre el error inferior de prefijo. Para el superior se usa $r=A+k+B+q$ con $q$ no decreciente. En las comparaciones cortas bastan las mismas entradas y el crecimiento de $A$.

En §2, el flujo con cotas enteras sobre prefijos conserva el final de cada fila y los totales por columna y banda. Al alternar los unos distintos en filas vecinas se reemplazan los dos prefijos con $A$ incluido por piso y techo de la media. Los extremos finales ya tenían ese orden. Para las cotas inferior y superior de cada borde los dos límites consecutivos difieren en cero o uno. Por ello se conservan ambas cotas. El segundo objetivo elimina el caso de una diferencia de menos uno cuando no disminuye la suma de cuadrados. Las copias próximas a $h,H$ admiten las bases de cualquiera de las dos bandas incidentes. Tras dejar fijas solo esas dos filas, los demás totales de columna por banda siguen enteros. Como cada banda abierta usa dos valores consecutivos, sus sumas fijan también las multiplicidades.

En §9 el bloque derecho admite las cargas binarias y las columnas unitarias de relleno. Su capacidad total supera $Cn$ en el caso ajustado. Para los primeros $j\le K$ términos la cota $j(n-K-2)$ cubre $jn/2$. El número de unos libres basta porque $F-2V\ge F/3>Ln$, descontando en ambos lados el mismo coste de los centros binarios retenidos. La desigualdad para las parejas usa $F\ge3(L+2)n$. Esto se sigue de $F\ge90Kn$ en el caso ajustado y de $F\ge Cn$ en el libre. La fusión de dos unidades elimina un solo corte. Si servía como testigo, el otro candidato está en un extremo de esa pareja y queda disponible.

En el caso libre, una primera parte de al menos $w$ en toda fila positiva sirve para la cadena binaria. La pareja en el borde opuesto de la fila máxima sirve a la cadena de tipo $(1,1)$. La compatibilidad de las dos paredes es la de [VIAJE_HUECOS, §3](VIAJE_HUECOS.md). En el caso ajustado los inicios de ternas corresponden a filas de índice al menos dos y los de pares a índices positivos. Emparejar desde la izquierda permite imponer esas fusiones sin perder capacidad. La cantidad $V$ alcanza porque cuenta las ternas del mayor perfil retirado. El refinamiento posterior da las inclusiones de [PARED_LATERAL, §2](PARED_LATERAL.md). El número de centros que quedan garantiza al menos dos partes positivas por escalera.
