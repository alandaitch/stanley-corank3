# Revisión del giro sobre dos rectas

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen favorable.** [GIRO_DOS_RECTAS](GIRO_DOS_RECTAS.md) prueba el resultado con pesos enteros positivos arbitrarios, incluso si $A$ es el menor.

El giro es una biyección que conserva el grado y mantiene separadas las regiones por $z=L$. En la junta basta comparar la nueva altura máxima $(n-1)b$ con la altura anterior en $z=L-1$. Esta última la supera en $a-b\lfloor y/b\rfloor>0$ para $0\le y<a\le nb$. La igualdad $a=nb$ está incluida. Si $m=1$ desaparece la junta. Si $n=1$ la franja girada es vacía. La inversión de la composición refleja cada corte $l$ en $D-l$ y permite intercambiar los dos papeles.

El corte entre $L$ y $ma$ recibe la región fija. El penúltimo corte está entre $D-c$ y $D-a$ y recibe la franja. Si $a>nb$ o $b>ma$, la extensión menor de la cuadrícula inicial mide menos de $c$ y la altura es a lo sumo $D-c$. Orientadas sobre los ejes del corte extremo, estas dos cotas bastan. Con $m=n=1$ la base queda vacía incluso si la composición final consta de una sola pareja.

Para $R=0$ alcanza el corte $nb$ con los ejes orientados como en la nota. Para $R>0$, si quedan letras libres de peso $a$, una de ellas puede ir al final y una pareja al principio. Si solo quedan letras de peso $b$, se invierten esos papeles. Cada apertura agrega cortes. Por ello el [paso común](REDUCCION_PESOS.md) funciona aun con descuento cero en la transición. Cada pareja reduce la serie en $u^{D+dA-A-a-b}[A][a][b]$, de modo que conservar el total de ternas alcanza.

Repetí el [control](control_giro_dos_rectas.py) por la cola y obtuve los recuentos publicados de 59 ideales, 831 980 monomios finales y 207 363 en las bases. En 14 ejemplos adicionales comprobé la inclusión de cortes y la serie por [clausuras de subconjuntos de copias](segmentos/control_rayos.py). Incluí $d=1$, clases unitarias, masas desiguales en ambos sentidos y los dos bordes de igualdad. Pasaron los 14 controles.
