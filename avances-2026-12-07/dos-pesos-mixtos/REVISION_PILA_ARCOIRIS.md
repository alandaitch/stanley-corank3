# Revisión independiente de la pila intercalada

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano leyó ni revisó este texto.

**Dictamen favorable.** Revisé a mano [PILA_ARCOIRIS](PILA_ARCOIRIS.md), incluidas la cota de los bloques y la condición más amplia de §5. No usé los controles finitos para la prueba.

## 1. Serie y bordes

La composición $B_s$ conserva las partes del piso de [D′, §4](../../continuacion-2026-11-27/informe.md), multiplicadas por $b$. Los pisos añadidos tienen escalera vacía antes de intercalar $U$. Para calcular la serie de $C_s$ podemos poner $B_s$ primero porque la serie de una escalera depende solo de sus partes. El corte en $F_s=(n-s)b$ da el rectángulo de lados $F_s,L$. A sus lados quedan las escaleras de $B_s$ y de $U$, trasladadas en $L$ y $F_s$. Para $s=n$ queda solo la de $U$.

Al sumar con el factor $u^{(s-1)b}[b]$, los rectángulos dan $[L]H_{E_b}$. La contribución de las escaleras de $U$ tiene exponente $(s-1)b+F_s=W-b$ en todos los pisos. La de $V$ es $u^L H_{G_V}$. Con el traslado de $G_U$ son los cuatro términos de §2. Cada soporte mixto de al menos tres puntos de $T$ genera porque una terna arcoíris pierde el punto de $Q$ al restringir.

La cara de $G_U$ cabe en la escalera final. En la letra de índice $j$ desde cero, el grado unitario limita la altura a $(m-2-j)a$ donde haya puntos. La escalera permite $(m-1-j)a$. Toda esquina maximal del piso $s$ tiene grado plano $D-sb-2$ y su última coordenada en $x$ vale $sb-1$. El total es $D-3$. Las piezas de rango menor se toman vacías. Si $n=1$ solo se usa la escalera de las letras de $U$. Si $m=1$, la última escalera vacía concuerda con $G_U$ vacío.

## 2. Cadenas y transición al piso de una parte

Una cadena persistente empieza con etiqueta $k$, pues las etiquetas decrecen salvo empates en $k$. Una salida del nivel uno paga menos que su oferta, a lo sumo $k-1$. Por tanto, en una ronda persistente el nivel uno fue regular y retiró dos filas de largo $k$.

Antes de la última ronda persistente quedan al menos dos de esas filas. En toda ronda persistente anterior las $q+1$ filas regulares medían $k$. Si alguna midiera menos, al retirar las mayores se agotarían las de largo $k$. Las rondas persistentes anteriores consumieron así a lo sumo $K-2$ filas regulares. El tamaño inicial de cada parte es $q+1$ más la cantidad de salidas positivas de esa ronda. Estas salidas suman a lo sumo $J-p$ antes de la última ronda persistente, que comienza con $p$ niveles y aporta a lo sumo $p+1$. Se obtiene $K+J-1$ sin suponer que todas las rondas sean persistentes.

D′ permite ordenar libremente el primer piso. Entre pisos, cada cadena pierde a lo sumo una unidad, pues solo puede repetirse la etiqueta $k$. El reemplazo por $(w-1,1)$ conserva la suma y añade un corte anterior menos $b$. La última pérdida desplaza el resto de los cortes en $b$. Si no hay pérdidas, existe una unidad suelta de $V$ porque la composición siguiente admite los mismos ladrillos con una unidad menos. No se borra ninguna letra de $U$. Los cortes de las letras intercaladas obedecen la misma regla.

En el piso $k$ las únicas partes mayores que $b$ corresponden a las cadenas persistentes. Siguen sin letras de $U$ entre ellas. Con $r$ letras de $U$ antes de su tramo, el inicio del tramo es al menos $ra$ y el final es a lo sumo $ra+Kb$. Los cortes del prefijo nuevo están a la izquierda del tramo. Para todo corte desde el fin de la nueva parte grande, la ventana llega al menos a $ra+Kb$. Si ese corte ya pasó el tramo, los saltos posteriores miden a lo sumo $b$. Esto verifica el paso a $k+1$. Cuando no hay persistentes, todos los saltos son de a lo sumo $b$. Si $k=0$, solo se acorta la parte única hasta eliminarla.

## 3. La cara y el color exterior

La capacidad de §5 permite asignar exactamente $\min(m,n-1)$ letras porque las capacidades locales son enteras y se permite usar cero. Bajo la hipótesis de §1, $K\le h+1$ y $K+J-1\le 2h-1$. El caso colineal usa $n-1\le h$.

Abrir un bloque ficticiamente añade cortes, de modo que comprobar esos cortes alcanza. En el primer tramo $pa\le a+b$ y cada aumento hasta el siguiente múltiplo de $a+b$ es a lo sumo $b$. En el último tramo $q\le h-1$, luego $qa\le b$. Al concatenar no hay desfase porque las masas locales coinciden. El tramo adicional cuando $m\ge n$ aumenta cada corte positivo en $b$. Si $m<n$, añadir la última letra $b$ conserva los cortes anteriores. Para un corte propio de $C_1$ la ventana no alcanza los extremos $0,D$ de $P$. El testigo es propio.

Por anidamiento, la proyección de la base es la escalera del primer piso. Abrir parejas de $P$ solo agranda esa escalera receptora. Al aumentar el número de parejas cerradas por columna, las escaleras decrecen por inclusión. Así se cumple (V) de [REDUCCION_PESOS, §2](REDUCCION_PESOS.md) para todo $A\ge1$. La comparación no usa $A>b$. Todas las fusiones restan el mismo término de serie y la cantidad total se conserva. La hipótesis sobre las ternas permite aplicar la cuenta por soportes. Si $A$ es máximo, las cotas del nuevo invariante también valen en caso de empate.

## 4. Obstrucción al separar las cadenas persistentes

Tomemos en $V$ una recta de cuatro centros y otros seis puntos, etiquetados por $\infty$ y los residuos módulo cinco. A cada centro asignamos un índice distinto $i$ entre cero y tres. Por él ponemos las tres ternas formadas con las parejas
$$
 \{\infty,i\},\qquad\{i-1,i+1\},\qquad\{i-2,i+2\}.
$$
Cada lista es un emparejamiento. Las parejas finitas determinan su índice por el punto medio módulo cinco. No hay pares repetidos. Completamos con rectas de dos puntos.

Se tiene $K=4$, $k=6$, $J=1$ y $R_1=12$. D′ paga dos veces seis. Las dos cadenas conservan partes de tamaño dos hasta el piso seis. Con $b=2$ y una sola letra de $U$ de peso $a=1$ entre ellas, $C_6=(4,1,4)$. Al pasar a una única parte de $V$ de masa seis solo caben $(1,6)$ y $(6,1)$. Ninguna de las ventanas $[1,3]$ y $[6,8]$ contiene un corte viejo de $\{0,4,5,9\}$. Esto refuta esa colocación separada y confirma la necesidad de cuidar el orden en este argumento.
