# Clases excepcionales colineales que pesan al menos el peso común

Sea $L$ la recta de las clases excepcionales. Sus pesos son $a_i\ge b$.
Las demás clases tienen un mismo peso $b$.
Para cada especial, sus rectas distintas de $L$ particionan los puntos exteriores a $L$.
Supongamos que cada bloque contiene hasta tres exteriores.

**Teorema.** El dual ponderado tiene un certificado puro.
Las rectas restantes admiten longitud arbitraria.
Este resultado amplía la segunda condición de COLINEALES.md.

**Demostración.** Usamos el primer pegado y la transición demostrados en COLINEALES.md.
En rango exterior bajo aplica el producto o MARCO_SIN_INTERIOR.md, según el caso.
Para núcleo de rango tres, el primer centro admite el orden exterior prescripto.
Para las incorporaciones sucesivas, basta una condición de cortes.
Si $t$ es un corte viejo relativo al grupo central, buscamos un corte nuevo $u$.
Ambos se miden en unidades de $b$, desde el comienzo de la lista exterior.
Basta $0\le b(t-u)\le a_i$, donde $a_i$ pesa el centro incorporado anteriormente.
El cero relativo está disponible en la escalera nueva por el grupo central positivo.

Ordenamos los centros por cantidad decreciente de bloques exteriores triples.
En cada centro ponemos los triples al comienzo de la lista exterior.
El orden de unos y doses que quedan puede elegirse libremente.
Para un corte antiguo $t$ en el nuevo prefijo de triples, también $t$ es corte nuevo.
En efecto, el prefijo antiguo tenía al menos tantos triples y presenta los mismos cortes.
Para un $t$ posterior, el grupo correspondiente tiene tamaño hasta dos.
Por tanto existe $u=t$ o $u=t-1$ entre los nuevos cortes relativos.
Así $b(t-u)\le b\le a_i$. La transición se puede repetir hasta el último centro.

**Generalización de la transición.** Fijemos enteros $D\ge r+2$ y $r\ge0$.
Supongamos que cada bloque exterior tiene tamaño $D$ o a lo sumo $r+1$.
Ordenamos por cantidad decreciente de bloques de tamaño $D$ y los ponemos primero.
La misma prueba produce un corte $u$ con $0\le t-u\le r$.
Con $a_i\ge rb$ prosigue cualquier primer certificado que admita el orden elegido.
Para $D>3$, la existencia de ese primer certificado requiere otro argumento aplicable al núcleo.

`colineales_prefijo.py` verificó 1.044.140 pares de particiones y 140 sistemas de incidencia.
`../geometry/rev_prefijos_de_tres.py` proporciona la revisión independiente.
