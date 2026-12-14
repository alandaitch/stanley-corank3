# Agregar el tipo BBC a las cuatro frecuencias mixtas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Conservamos las clases $A,B,C$, tamaños $a,b,c$ y pesos $\alpha\ge\beta\ge\gamma$ de [TRES_COLORES_PARES_INFERIORES](TRES_COLORES_PARES_INFERIORES.md), abreviada PI. Las rectas internas de $A,C$ son arbitrarias y las de $B$ tienen hasta tres puntos. Las rectas mixtas largas son ternas de cualquiera de los cinco tipos
$$
 ABB,\quad ABC,\quad ACC,\quad BBC,\quad BCC .
$$

Sean $H,Y$ las cantidades de $BBC,BCC$ y $F$ la de ternas internas de $B$. Para las columnas de $A$ hacemos el reparto de PI, §2, y escribimos $r$ para el mínimo de parejas $BC$ después de equilibrar. Podemos usar cualquier reparto de esas columnas con amplitud a lo sumo dos y los totales correctos.

**Teorema.** Basta que
$$
 H\le S(r),\qquad S(t)=\sum_{s=0}^{b-1}\min(s,t)
 =bt-\frac{t(t+1)}2\qquad(0\le t\le b). \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. No se exige divisibilidad. La prueba es a mano.

Para $r=\min(b,c)$ la condición es automática. En efecto $H\le\binom b2$ y $H\le c\lfloor b/2\rfloor$. Si $c<b$ entonces $S(c)\ge bc/2$. También con $r$ menor sirve la cota de pares mixtos $2H+2Y+\#ABC\le bc$ para verificar (1).

## 2. Las cantidades en los pisos de B

Usamos $s$ para el número de letras de $B$ que quedan después del borrado de un punto de $B$. Recorremos $s=b-1,\ldots,0$. Queremos pagar $h_s$ parejas $BC$ en cada piso. Para $H=0$ tomamos todas cero. En otro caso sea $k$ el menor entero con $S(k)\ge H$, de modo que $1\le k\le\min(r,b-1)$. Ponemos
$$
 u=H-S(k-1),\quad 1\le u\le b-k,\qquad
 h_s=\min(s,k-1)+\mathbf1_{s\ge b-u}.
$$
El máximo $h_{b-1}=k$ aparece en los primeros $u$ pisos. Las $h_s$ suman $H$. Al bajar $s$ de a uno, $h_s$ se mantiene o baja uno. Hay a lo sumo una bajada de $h_s$ que ocurra mientras todavía quedan letras de $B$ fuera de las $h_s$ parejas. En efecto, después de pasar de $k$ a $k-1$ la fórmula es $\min(s,k-1)$. Para $H=0$ usamos $k=0$.

Afirmamos que las capacidades restantes alcanzan simultáneamente para las otras dos cantidades.
$$
 F\le\sum_s\left\lfloor\frac{s-h_s}2\right\rfloor,\qquad
 Y\le\sum_s\left\lfloor\frac{c-h_s}2\right\rfloor . \tag{2}
$$

Para la primera, $3F+H\le\binom b2$ por los pares de $B$. En la lista de $s-h_s$ aparece el uno a lo sumo dos veces. En efecto al recorrer $s$ hacia arriba los valores positivos crecen de a uno salvo a lo sumo una repetición. Para todo entero $d\ge0$ se cumple $3\lfloor d/2\rfloor\ge d$ salvo por un déficit de uno en $d=1$. Así el triple de la capacidad es al menos $\binom b2-H-2\ge3F-2$, lo cual basta por integralidad.

Para la segunda, $Y\le b\lfloor c/2\rfloor$ y $Y+H\le bc/2$. Si $c$ es par, respecto de $bc/2$ perdemos $\sum_s\lceil h_s/2\rceil\le H$. Si $c$ es impar y $H\le b-1$, todos los $h_s$ son cero o uno y no perdemos nada respecto de $b\lfloor c/2\rfloor$. En otro caso $c$ es impar y $H>b-1$. Hay $b-1$ valores positivos de $h_s$, y
$$
 \sum_s\lfloor h_s/2\rfloor\le H-(b-1)\le H-b/2 .
$$
La última desigualdad usa $b\ge2$, forzoso con $H>0$. Queda al menos $bc/2-H$. Esto prueba (2).

## 3. Preparar el primer piso

Usamos las columnas de $A$ de PI con las $r$ parejas comunes al principio. La última lista abierta empieza con esas parejas y termina con $c-r$ letras de $C$ y $b-r$ de $B$. En sus primeras $k$ parejas ponemos $B,C$, en ese orden. Ese prefijo no se toca al entrar en el primer piso de $B$. El resto se llama cola.

En la cola hay $p=b-k\ge1$ letras de $B$, $q=c-k$ letras de $C$ y $d=r-k$ parejas mixtas al principio. Elegimos las orientaciones de esas $d$ parejas para que las letras de $C$ queden agrupadas de dos en dos consecutivas. Si $q$ es impar pedimos que la letra sobrante de $C$ sea la **primera letra de la cola**.

- Si $q$ es par formamos bloques $B,C,C,B$ y, si sobra una pareja, terminamos con $B,C$. Las letras siguientes de $C$ completan el reparto.
- Si $q$ es impar y $d>0$, la primera pareja es $C,B$. Con las $d-1$ parejas restantes aplicamos la regla anterior, pues ahora quedan $q-1$ letras de $C$ por emparejar.
- Si $q$ es impar y $d=0$, la cola empieza directamente con las $q$ letras de $C$.

En esta cola retiramos una letra de $B$ por el transporte de [CUATRO_COLORES_SIN_PISO_LIBRE, §2](CUATRO_COLORES_SIN_PISO_LIBRE.md), con la siguiente elección. Para las $p-1$ letras restantes de $B$ tomamos inicialmente todas las unidades. Enviamos cada corte $j$ de $0,\ldots,p$ al mayor par que no supere $j$, salvo que si el resultado supera $p-1$ usamos $p-1$. Cada destino es $j$ o $j-1$. No se intercala ninguna letra de $C$ entre la primera y segunda $B$ restantes, ni entre la tercera y cuarta, y así sucesivamente. El único destino impar posible es el final. Las parejas de $C$ permanecen consecutivas y la letra sobrante inicial, si la había, sigue al principio.

Por tanto en el piso $s=b-1$ podemos cerrar las $k$ parejas $BC$ del prefijo y cualquier cantidad de parejas disjuntas $BB,CC$ hasta las dos capacidades de (2) de ese piso. La ventana de ancho $\beta$ vale contra la última columna de $A$. En la cola abierta cada corte nuevo tiene un testigo en su posición o esa posición más $\beta$, por el transporte. Si dividía una pareja vieja se usa su final o su inicio respectivamente. El prefijo no cambió. Todas las fusiones nuevas solo quitan cortes.

## 4. Conservar las capacidades

En cada piso mantenemos un prefijo de $h_s$ parejas $B,C$. En la cola, las $s-h_s$ letras de $B$ contadas desde la izquierda están juntas la primera con la segunda, la tercera con la cuarta y así sucesivamente. Puede sobrar la última. Las $c-h_s$ letras de $C$ también se pueden emparejar consecutivamente dejando a lo sumo una libre.

Si $h_s$ no baja al pasar al piso siguiente, borramos la última letra de $B$ de la cola. Existe porque $h_{s-1}\le s-1$. Se conserva la condición de las letras de $B$ y no se separa ninguna pareja de $C$.

Si $h_s$ baja, borramos la letra de $B$ de la última pareja del prefijo. Su $C$ se incorpora al principio de la cola. En la primera bajada, si la cantidad previa de $C$ en la cola era impar, la letra sobrante estaba al principio por §3. Forma pareja con la nueva. Si era par la nueva queda suelta. Desde la segunda bajada la cola ya no tiene letras de $B$ al producirse la bajada. Entonces todas las letras de $C$ están juntas.

Así tenemos en todos los pisos las capacidades de (2). Elegimos los números de parejas $BB,CC$ independientemente hasta pagar $F,Y$ en total. En cada paso se ha borrado una sola letra de peso máximo $\beta$ de la palabra abierta. Toda elección de fusiones nuevas disjuntas y consecutivas cumple la ventana. En efecto cada corte nuevo se encuentra antes del borrado en la misma posición o después en la posición más $\beta$. Si partía una pareja anterior, se usa el final o el inicio respectivamente.

Al acabar queda la palabra de $C$ con algunas parejas. Se pega su pieza dilatada de D′ y se usa la cuenta de PI, §§3 y 4, agregando las $H$ fusiones de tipo $BC$ en pivotes de $B$. Cada una paga exactamente la corrección por una terna $BBC$. Esto demuestra el teorema. $\square$

## 5. Límite del prefijo

Si $H>S(r)$ ningún prefijo de a lo sumo $r$ parejas mixtas puede pagar toda la demanda, aun si se ignoran las ternas $BBB$ y $BCC$. Por ejemplo con una sola letra de $A$ sin incidencias y una terna $BBC$ se tiene $r=0$ y $H=1$. Es una limitación de esta orientación. Para mínimos pequeños conviene usar [ESCALONES](ESCALONES.md) en lugar de imponer (1).

[Revisión independiente](REVISION_CINCO_TIPOS_TRES_COLORES.md).
