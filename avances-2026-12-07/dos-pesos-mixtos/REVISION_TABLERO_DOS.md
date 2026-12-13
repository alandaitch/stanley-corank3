# Revisión independiente del tablero hasta masa dos

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Verifiqué el argumento de [TABLERO_DOS](TABLERO_DOS.md) contra los Lemas 1 a 3 y la Proposición 4 de [D′](../../continuacion-2026-11-27/informe.md). La extensión con todas las rectas es válida. La prueba es a mano.

## 1. Primer piso libre

Si $k<K$ y $R_1\ge k$, la suma de los $R_i$ está acotada por $\binom k2$. Por eso $k\ge3$. Una secundaria con $k+1$ puntos usaría todos los exteriores. Cualquier otra secundaria tendría a lo sumo uno de ellos y a lo sumo dos puntos en total. Quedaría $R_1=k-1$. Se obtiene $J\le k-2$.

En el tablero reducido, $h=k-1$ y el margen es al menos $\binom k2$ porque $K\ge k+1$. Esto alcanza para $\lfloor h/2\rfloor+\binom{J+1}2$. Hay suficientes copias de $h$ para que la oferta inicial sea máxima en todos los niveles. La cota $R_i-h\le\binom{\beta_i}2$ para $i\ge2$ es la que usa la prueba de vida de D′. Por tanto se puede anteponer el piso de unidades y conservar la serie, como en [GIRO_EXTERIORES](GIRO_EXTERIORES.md).

## 2. Usar todas las rectas

El Lema 2 de D′ solo emplea la identidad de margen, la cota numérica de ese margen, $J_0\le h-1$ y la lista de longitudes inferiores a $h$ sin repeticiones ni huecos. No exige $K$ copias de la máxima. Aquí el área de dos filas de longitud $h=n-2$ y las inferiores suma $\binom n2-1$. Cada recta de tamaño $t$ contribuye $\binom t2-1$ a la demanda ponderada. El margen es $B_0-1$.

En la estimación por Cauchy se cuentan únicamente las secundarias que cortan a la máxima. El numerador es $(Kk)^2$ y el denominador se acota por $k(k-1)+Kk$. La diferencia usada para comparar con el presupuesto tiene segunda derivada negativa, pues el término no lineal de la cota es $-K^2(K-1)/(n-1)$. En el extremo $n=(K-1)(K-2)$ verifiqué $K^2(n-K)-(n-1)^2=2K^3-9K^2+6K-1>0$ para $K\ge5$. Si $K<5$ basta la rama $n\ge(K-1)(K-2)$.

Para el Lema 3, si hay un nivel $i\ge2$, la primera oferta vale $n-1-i$ y queda por debajo de $h$. Por eso la primera ronda ya cuenta en $c$ cuando ese nivel sigue positivo. Sea $B=\beta_i^0$. Si hubiera $B$ o más pagos contados, usando los últimos $B-1$ además del primero, la suma alcanzaría
$$
 n-1-i+(B-1)+(i+1)\binom{B-1}2.
$$
Al restar la cota de incidencias de (3) queda $(i+1)(B-1)+i\binom{B-1}2$. Incluso para $B=1$, con diferencia cero, no puede quedar demanda positiva. Luego $c<B\le\beta_{i-1}^0$. Esto basta para la separación de niveles antes de cada ronda y la asignación de las salidas. Con $K=2$ no hay demandas. Con $K=3$ no se necesita la prueba de vida para niveles superiores.

## 3. Serie y ventanas

No hace falta que en la geometría exista una recta de tamaño dos. En el balance del [Lema 0 de RY](../../avances-2026-11-29/rayos/RESULTADO.md) el término de cierre no interviene para $l\ge3$ cuando la última masa es dos. Las partes de tamaño $l-1$ menos las de tamaño $l$ cuentan las rectas de tamaño $l$. El último término que se necesita comprobar tiene grado $n-3$. La fórmula de una escalera con una parte da cero. Las composiciones posteriores a una de una sola parte tampoco tienen cortes, por la ventana.

La intercalación se hace antes de borrar las últimas unidades de la clase $V$. Al pasar de masa dos a uno, una parte de tamaño dos pierde una unidad de $V$ o se borra una de dos unidades sueltas. Los cortes conservados se desplazan en cero o en $b$ respecto del piso anterior. Esto sigue funcionando con letras de $U$ entre las dos unidades. La misma verificación sirve al borrar la última. Así cada parte inicial admite su propio bloque y los cálculos de capacidad de [PILA_ARCOIRIS](PILA_ARCOIRIS.md) se aplican con los parámetros enunciados.
