# Tres colores con dos puntos del color inferior

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con tres clases no vacías $A,B,C$ de tamaños $a,b,c$ y pesos enteros positivos $\alpha\ge\beta\ge\gamma$. Las rectas internas de $A,C$ pueden ser arbitrarias. Las de $B$ tienen a lo sumo tres puntos.

**Teorema.** Supongamos que cada recta mixta de al menos tres puntos es una terna de alguno de los tipos
$$
 ABB,\quad ABC,\quad ACC,\quad BCC .
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura. La prueba es a mano.

No se pide divisibilidad ni se limita el promedio de ternas $ABC$. Se permite que el mínimo de parejas mixtas en las columnas de $A$ sea grande. La idea es conservar ese mínimo en todas las columnas y reservar desde el principio la posibilidad de emparejar todas las letras de $C$ menos a lo sumo una.

## 2. Separar las parejas comunes

En cada contracción por un punto de $A$, consideremos las parejas sobre $B,C$ de los tres tipos $BB,BC,CC$. Son disjuntas. Sea $r_i$ la cantidad de parejas $BC$ en la columna $i$ de peso $\alpha$. Conservamos los totales de cada tipo y permitimos un reparto virtual.

Por [ESCALONES, §3](ESCALONES.md) podemos suponer que el máximo de los $r_i$ menos el mínimo es a lo sumo dos. En efecto, si dos cantidades difieren al menos en tres transferimos dos de la mayor a la menor. Conservamos las paridades, el rango de cero a $\min(b,c)$ y la suma. Disminuye la suma de cuadrados. Las capacidades totales para $BB$ y $CC$ se mantienen porque son las sumas de $\lfloor(b-r_i)/2\rfloor$ y $\lfloor(c-r_i)/2\rfloor$. Los dos tipos se reparten por separado.

Ponemos $r=\min_i r_i$ y ordenamos las columnas por $r_i$ no creciente. Separamos en cada columna las mismas $r$ parejas $BC$. En el tramo restante quedan $b-r$ letras de $B$ y $c-r$ letras de $C$. Las ordenamos como en ESCALONES. Primero las de $C$ solas o de a dos, luego las $r_i-r$ parejas mixtas restantes y por último las letras de $B$ solas o de a dos. Entre columnas sucesivas la caída del número mixto está entre cero y dos. Alcanza la cota de [ESCALONES, §2](ESCALONES.md) porque $2\le 1+\lfloor\beta/\gamma\rfloor$. Si falta un color en ese tramo, las masas en unidades del otro son unos y doses, de modo que la misma ventana vale directamente. También se admite el tramo vacío.

Las $r$ parejas separadas van **antes** del tramo. Forman partes iguales de peso $\beta+\gamma$. Sus cortes coinciden en todas las columnas. Se conserva así la ventana de ancho $\alpha$ en toda la lista. La última columna ya no tiene parejas mixtas dentro del tramo restante.

## 3. Entrada en la clase intermedia

Abrimos las parejas de la última columna. En las $r$ parejas iniciales podemos elegir libremente el orden interno. Si $r$ es par hacemos bloques $B,C,C,B$. Si es impar hacemos esos bloques con las primeras $r-1$ parejas y terminamos con $B,C$. A continuación se tienen $c-r$ letras consecutivas de $C$ y luego $b-r$ de $B$.

Quedan disponibles $\lfloor c/2\rfloor$ parejas de $C$ disjuntas y consecutivas. En efecto cada bloque inicial aporta una. Si hay una última letra de $C$ en el prefijo impar la agregamos a la serie de $c-r$ letras. Esto cubre también el caso $r=c$.

Sea $Y$ el número de ternas $BCC$. Es a lo sumo $b\lfloor c/2\rfloor$ por los emparejamientos de los $b$ puntos de $B$. Usamos las parejas disponibles en cantidades crecientes en los pisos de $B$, hasta completar $Y$ usos. Cada pareja se cierra en un sufijo de pisos, posiblemente vacío. Las ternas internas de $B$ se reparten en composiciones de unos y doses de masas $b-1,\ldots,0$ como en [CUATRO_COLORES_SIN_PISO_LIBRE, §3](CUATRO_COLORES_SIN_PISO_LIBRE.md).

Aplicamos el lema de entrada del §2 de esa nota, distinguiendo las letras de $B$. Las parejas disponibles de $C$ ya eran consecutivas antes de quitar la primera letra de $B$. Las dos letras de cada una viajan juntas al mismo corte, aun si no las fusionamos todavía. La ventana de entrada respalda la lista respecto de la última columna **con las fusiones originales**. En los pisos internos se usa [CORTES_EN_DOS_SENTIDOS, §2](CORTES_EN_DOS_SENTIDOS.md) y se cierran las parejas pendientes en los momentos indicados.

Al terminar queda una lista de letras de $C$ con algunas parejas fusionadas. El ideal unitario de $C$ por [D′](../../continuacion-2026-11-27/informe.md), dilatado por $\gamma$, cabe en su escalera. En efecto si $C$ tiene rango tres, en las dos coordenadas $z,y$ se tiene $\lfloor z/\gamma\rfloor+\lfloor y/\gamma\rfloor\le c-3$. Entre $\lfloor z/\gamma\rfloor+1$ y $c-1-\lfloor y/\gamma\rfloor$ hay dos enteros consecutivos. Uno es corte en unidades porque las partes son unos y doses. Si no hay rango tres la pieza es vacía.

## 4. Pegado y límites

Usamos el pegado de [CUATRO_COLORES_INTERNAS, §§3 y 4](CUATRO_COLORES_INTERNAS.md) con base $B\cup C$ y clase exterior $A$. La entrada de §3 da la inclusión necesaria. Las columnas superiores pagan las correcciones por $ABB,ABC,ACC$. Los pisos de $B$ pagan las de $BCC$ y sus ternas internas. Las dos piezas monocromas de $A,C$ dan las correcciones internas restantes. La cuenta por parejas depende solo de los pesos y de las frecuencias totales, que se preservaron. Las ventanas y el pegado dan cierre por divisores y pureza. $\square$

Si todas las parejas iniciales se abrieran como $B,C$ en una palabra alternante con $b=c=r\ge3$, al borrar la primera $B$ no quedaría siquiera una pareja $CC$ consecutiva. La orientación por bloques evita esa dificultad. La prueba no asigna todavía las ternas $BBC$ ni las mixtas con dos letras de $A$.

[Revisión independiente](REVISION_TRES_COLORES_PARES_INFERIORES.md).
