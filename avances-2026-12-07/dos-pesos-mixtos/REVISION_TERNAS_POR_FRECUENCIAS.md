# Revisión de los cupos por tipo de terna

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [TERNAS_POR_FRECUENCIAS](TERNAS_POR_FRECUENCIAS.md) y la aplicación de [ALTURAS_POR_INTERVALOS](ALTURAS_POR_INTERVALOS.md), §4.

En una celda elegida la letra $j-1$ tiene peso $v_c$ y es interior. Luego $D_{ij}=v_c\le I_{ij}$. Como $j-1$ nunca termina un bloque, $D_{i,j-1}=0$. El orden del prefijo libre y de los mínimos de los bloques da $w_{i+1}\ge v_c$, también si $i=j-2$. Así el mínimo de (6) vale exactamente $v_c$ sin importar qué otras celdas se elijan.

Conté las letras disponibles antes de un bloque $(c,b)$ numerado con $k$ desde el final de su tipo.

- Para $a>b$ solo faltan las destinadas a segundos lugares con mínimo menor que $c$. Los bloques $(c,a)$ ya pasaron. Esto incluye $b=c$.
- Para $a=b>c$ faltan además los $k$ segundos lugares de su tipo desde ese bloque inclusive. Todos los bloques con primera letra $b$ ya pasaron.
- Para $a=b=c$ faltan además $2k$ letras. Los bloques de primera letra $c$ y segunda mayor ya pasaron.

Al sumar se obtienen las restas $0$, $t_{bc}(t_{bc}+1)/2$ y $t_{cc}(t_{cc}+1)$. Cada celda pertenece a un solo tipo. La reutilización de una posición izquierda en bloques distintos da celdas distintas. Cada terna real aporta un único producto por sus extremos, de modo que igualar los conteos da (5) incluso con pesos repetidos.

Con $t_{bc}=t$ se gastan $(r+1)t$ letras de cada índice. La peor resta es $t(t+1)$ y el cupo común es al menos $t(m-rt-1)$, como en el corolario. El ejemplo final muestra que el reparto no siempre es posible. No usé enumeración.
