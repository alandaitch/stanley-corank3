# Cinco tipos mixtos sin la cota del prefijo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con tres clases no vacías $A,B,C$ de tamaños $a,b,c$ y pesos enteros positivos $\alpha\ge\beta\ge\gamma$. Las rectas internas de $A,C$ pueden tener cualquier tamaño. Las de $B$ tienen hasta tres puntos. Toda recta mixta de tres o más puntos es una terna con alguno de los cinco tipos
$$
 ABB,\quad ABC,\quad ACC,\quad BBC,\quad BCC .
$$

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura. No se imponen cotas adicionales a las frecuencias.

En particular, para tres pesos y rectas de hasta tres puntos basta que ninguna terna tenga exactamente dos puntos de la clase superior. La demostración usa una tabla finita de catorce filas. Se incluye un control por cómputo de todas sus ventanas simbólicas. No se enumeran los matroides.

Usamos [CINCO_TIPOS_TRES_COLORES](CINCO_TIPOS_TRES_COLORES.md), abreviada CT, y [TRES_COLORES_PARES_INFERIORES](TRES_COLORES_PARES_INFERIORES.md), abreviada PI. Mantenemos los pisos y las cantidades de CT. Solo cambia la preparación de las primeras parejas mixtas en la clase $B$.

## 2. Cuántas parejas hay que preparar

Sea $H$ la cantidad de ternas $BBC$. Sea $r$ el mínimo de parejas $BC$ entre las columnas de $A$ equilibradas por PI, §2. Conservamos ese reparto por columnas. Ponemos $S(t)=bt-t(t+1)/2$ para $0\le t\le b$. Si $H\le S(r)$ sirve CT. En otro caso elegimos $k$ mínimo con $S(k)\ge H$. Siempre se tiene
$$
 r<k\le\min(b-1,c),
$$
pues $H\le\binom b2$ y, para $c<b$, $H\le c\lfloor b/2\rfloor\le S(c)$.

Usamos los valores $h_s$ de CT, §2, donde $s$ es el número de letras de $B$ después de cada borrado. Empiezan en $h_{b-1}=k$, suman $H$ y bajan en cero o uno por paso. La prueba de las dos capacidades (2) de CT solo usó ese reparto y los límites por pares de puntos. No necesitó $k\le r$. Desde la segunda bajada ya no hay letras de $B$ fuera de las parejas activas al producirse la bajada.

Hay $r$ partes comunes $BC$ al principio de todas las columnas de $A$. Las usamos también al principio del primer piso de $B$. Para los tramos restantes escribimos
$$
 p=b-r,\qquad q=c-r,\qquad l=k-r .
$$
Necesitamos tratar todo $1\le l\le\min(p-1,q)$. Una columna superior tiene $e$ parejas mixtas adicionales con $e=0,1,2$ y $e\le q$. En el primer piso inferior necesitamos $l$ parejas mixtas adicionales.

## 3. Tabla de palabras

En las columnas de $A$ denotamos $BB$ fusionada por L, $CC$ fusionada por S y $BC$ fusionada por X. B y C son letras individuales. La lista $P_e$ tiene $e$ partes X. En las demás letras incluye el máximo número de parejas puras de cada clase. Para dar las cantidades reales podemos **abrir** cualesquiera de las L y S. Las X se mantienen. Ordenamos las columnas por $e$ decreciente. El último valor es cero.

La lista $R$ del primer piso de $B$ tiene $p-1$ letras B y $q$ letras C, contando las que participan en sus $l$ parejas X. Dejamos inicialmente abiertas las parejas puras de $R$. El guion indica una columna que no puede pedirse.

~~~text
 p q l   P2      P1      P0      R
 2 1 1   -       BX      CL      X
 2 2 1   XX      BCX     SL      CX
 2 3 1   XXC     BXS     CLS     XCC
 3 1 1   -       LX      BCL     XB
 3 2 1   BXX     LCX     BSL     XCB
 3 3 1   BXCX    LSX     BCSL    XCCB
 3 2 2   BXX     LCX     BSL     XX
 3 3 2   BXXC    LXS     BCLS    XXC
 4 2 2   LXX     BLCX    LSL     XXB
 4 3 2   XLCX    BXSL    CLSL    XXCB
 4 3 3   XLCX    BXSL    CLSL    XXX
 4 4 3   LXXS    BLCXS   LSLS    XXXC
 5 3 3   BXLCX   LXSL    BCLSL   XXXB
 5 4 3   BXXSL   LCXSL   BSLSL   XXXCB
~~~

La propiedad verificada para **cada** fila es la siguiente.

- Desde $P_e$ con todas las parejas cerradas hasta $P_f$ con todas las L y S abiertas, para todo $e\ge f$ presente, cada corte nuevo tiene un corte anterior a distancia hacia adelante de a lo sumo $\beta$. Incluimos $2\to0$ y los pasos con $e=f$.
- Vale lo mismo de $P_0$ cerrado a $R$. En este caso la masa disminuye en $\beta$.

En ambos casos contamos ambos extremos. Se comprueba sumando los dos índices de cada prefijo por separado. Para una diferencia vieja menos nueva $i\beta+j\gamma$ pedimos $0\le i\le1$ y $0\le i+j\le1$. Al escribirla como $i(\beta-\gamma)+(i+j)\gamma$ se obtiene la ventana para todo $\beta\ge\gamma$. El [verificador](control_cinco_sin_cota.py) comprueba esas comparaciones enteras sobre la propia tabla. Por ejemplo en la segunda fila $P_0$ da $0,2\gamma,2\gamma+2\beta$ y $R$ pide $0,\gamma,\beta+2\gamma$. Sirven los tres cortes en ese orden. Para la transición superior basta la ventana de ancho $\alpha\ge\beta$. Abrir menos parejas en la lista nueva o abrir más en la anterior conserva los testigos.

## 4. Reducción a la tabla

Se permiten estas operaciones.

1. Aumentar $p,q,l$ en $2,2,2$. Anteponemos LS a todas las listas superiores y XX a la inferior. Los prefijos tienen igual masa total. Arriba, cualquier corte de las parejas abiertas alcanza el final de su pareja. Abajo, el corte $\beta+\gamma$ alcanza $2\beta$ con holgura $\beta-\gamma$. El resto se traslada en todas las listas por la misma masa.
2. Aumentar $p$ en dos. Añadimos al final L arriba y BB abiertas abajo.
3. Aumentar $q$ en dos. Añadimos al final S arriba y CC abiertas abajo.

En 2 y 3 el comienzo del tramo añadido en $P_0$ supera al de $R$ en $\beta$. El corte interior nuevo llega al comienzo viejo porque la letra añadida pesa a lo sumo $\beta$. El final tiene también la ventana. Entre columnas superiores añadimos simplemente una pareja con sus posibles aperturas. Se preservan los máximos de parejas puras en todos los casos.

Si $l\ge2$ lo reducimos de a dos hasta $l_0=2$ o $3$ quitando también dos de $p,q$ en cada paso. Después reducimos $p$ de a dos hasta $l_0+1$ o $l_0+2$ y $q$ hasta $l_0$ o $l_0+1$. Siempre se conserva la posibilidad de pedir $e=2$. Son las ocho últimas filas. Para $l=1$ reducimos $p$ a 2 o 3 y $q$ a 2 o 3 si $q\ge2$. Si $q=1$ se deja uno. Son las seis primeras filas. Por tanto nunca hay que crear una lista $P_2$ a partir de un guion.

## 5. Conservar los cupos inferiores

Tras reponer las $r$ parejas comunes, en la primera lista de $B$ las $k$ parejas X están al principio. Hay una única variante, procedente de la segunda fila. Allí aparece una C suelta inmediatamente antes de la última X. Detrás hay una cola de letras individuales. Sus B se pueden emparejar consecutivamente dejando a lo sumo una suelta. Lo mismo vale para las C, contando en su caso la C excepcional. Si sobra una C está al comienzo de la cola o es la C excepcional. Esto se ve en la tabla y se mantiene porque las operaciones añaden dos letras de la misma clase al final o dos X al principio. En la variante excepcional la cola posterior a la última X siempre tiene cantidad par de letras de cada clase.

Cuando $h_s$ se mantiene, quitamos una B no usada en X. Si hay una B suelta en el reparto en parejas, quitamos esa. Si están todas emparejadas, quitamos una de cualquier pareja. La otra queda suelta y las demás parejas permanecen. Así no necesitamos que la posible B suelta sea la última.

Cuando $h_s$ baja quitamos la B de la última X. En la primera bajada la C liberada puede emparejarse con la C suelta si la había, pues son adyacentes después del borrado incluso en la variante excepcional. Si no la había, la C nueva queda suelta. Desde la segunda bajada no quedan B fuera de X y todas las C de la cola están juntas. Esto conserva las dos capacidades de CT. Se asignan las parejas $BB,CC$ independientemente hasta pagar los totales necesarios. Basta mantener una palabra abierta fija salvo por la letra retirada, como en CT, §4.

El pegado y la serie son los de CT. Se pagaron las cinco frecuencias exactas. Las ventanas dan la inclusión y la pureza. $\square$

## 6. Intento fallido y alcance

Exigir también en la segunda fila $R=\mathrm{XC}$ pierde el test uniforme de §3. Con $P_0=\mathrm{SL}$, si $\beta>\gamma$ el primer corte $\beta+\gamma$ supera $2\gamma$ y queda a distancia $\beta+\gamma$ del final. Invertir a CX permite la salida. El cambio debe conservar además las parejas posteriores, de ahí la precaución de §5.

La prueba no cubre las ternas $AAB,AAC$ ni geometrías arbitrarias dentro de $B$. El caso general de corrango tres sigue abierto.

[Revisión independiente](REVISION_CINCO_TIPOS_SIN_COTA.md).
