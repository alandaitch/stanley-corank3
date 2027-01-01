# Revisión de Dos diagonales sin triples y una cota absoluta

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Revisé en dos vueltas [el artículo](DOS_DIAGONALES_SIN_TRIPLES.md).
Entre ambas hice un [control propio](revision_dos_diagonales_sin_triples/prueba.py)
antes de leer el del autor. La segunda vuelta incluyó comparar y
reproducir el registro del autor. Sin objeciones al resultado candidato.

## Argumentos comprobados

* En §2 se usa solo conexión para el defecto de uno de las incidencias
  unitarias. Si no están todas en una recta, cada corte se cobra a lo
  sumo $u-1$ veces. Si lo están, cada corte fuera de esa recta se cobra
  una sola vez. Para $u$ pequeño, cada incidencia en corte uno tiene al
  menos otro unitario por paridad. Esto da el descuento $u(u-1)$.
  Revisé la rama $F\ge D$ con TC, §4. El cambio en el término de
  $M$ admite los márgenes del texto y $H\ge64D$.
* En §3 la disminución de $G$ en uno conserva $P\ge0$ y aumenta
  $j$ a dos. De $j\le4F/9+10/3$ y $F\ge64$ queda $F\ge j+31$.
  Comprobé las frecuencias exigidas con el descuento diagonal de DD
  y DU, incluida la paridad del posible hueco. Resulta (6).
* En §4 puede haber un grupo irregular de longitud a lo sumo dieciséis,
  o un único cruce estrecho contra un índice grande por falta de grupos
  de iguales. En este cruce las partes largas de seis atraviesan cada
  parte estrecha con cuadrados, sin barras mixtas. El hueco aislado
  entre dos grupos no afecta los interiores porque no queda ninguna
  pareja o terna de huecos. Si se junta a los unos, el valor original de
  $G$ era a lo sumo dos y $m_{\ge5}\le6$. Con $K\ge256$ hacen falta
  al menos dos cortes de longitud grande, luego $z\le5$.
* Para $z\ge6$ no hay hueco. En el grupo inicial, para $b=5$, el
  cruce tiene una franja de alto dos formada por tres cuadrados y otra
  de alto tres formada por dos cuadrados. Antes de acortamientos,
  el conjunto de triángulos y cruce del primer grupo tiene valores
  de $F_0$ iguales a $6,9,8,9,10,13$ según $b=0,\ldots,5$.
  Un contacto con una marca expuesta puede cambiar un dos a uno,
  y esto no tiene efecto en sus predecesores de edad a lo sumo dos.
  Por §5 las dos esquinas que tocan el interior de un grupo de
  longitud $t$ lo protegen por completo. Una tiene ancho $t$ y la
  otra altura $t$ o $t+6$. Las variaciones imputadas a los grupos
  irregulares no afectan las piezas libres. El argumento conjunto
  de contar las marcas que pagan los unos de las regiones fijas es
  válido incluso si se producen todos esos contactos.
* En §6 verifiqué la capacidad por bloques y los redondeos. Para ancho
  impar $n$ se obtienen todas las cantidades pares hasta $2n$ usando
  la parte de tres con cero o seis barras. Si falta una unidad impar
  la pieza de DD o DU admite el ancho que corresponde. Fijar el área,
  $F$ y los treses da diferencia en $\psi$ divisible por cuatro.
  Contando los bloques parciales, la suma es a lo sumo
  $55W+1100+42W+9+21(W+18)+528=118W+2015$, que cabe en $H$.

## Controles

El [registro propio](revision_dos_diagonales_sin_triples/prueba.log)
se reproduce desde su carpeta con Python 3 y aserciones activas,
ejecutando `python3 prueba.py ..`. El programa lee los tres textos DD,
DU y el artículo revisado. Reconstruye las edades desde las marcas,
comprueba piezas y costes de las 144 esquinas, 41 grupos irregulares,
870 cruces estrechos y 302 ensayos de triángulos con 13 acortamientos.
Prueba además 132 060 ternas numéricas para la decisión de omitir
cortes y las opciones de los seis anchos. Los ensayos parciales no
sustituyen los argumentos generales.
