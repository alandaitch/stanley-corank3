# Revisión de Una reserva de edades para tres caídas con pesos hasta tres

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](RESERVA_DE_EDADES.md), incluyendo en
la segunda el control del §7. No encontré brechas. El resultado
con sus umbrales se prueba a mano. Revisé las dos ramas del
enunciado sin presuponer que cubran todos los casos.

## Geometría y contactos

Con las definiciones de MU, la cantidad de rectas sin triple de
masa al menos tres vale $L_0+V+D_+$. Toda recta contada por $s+L_0$
contiene un unitario, de modo que la suma de excesos de incidencia
da la cota $X\ge-1$. Rehice (2) directamente con $2T=F+J$ y
$A=T+J+C+q+k'+G$. Las celdas de suma $W+1$ y $W$ hacen las
correcciones de DD. Si hay un hueco aislado su columna tiene
exactamente la altura de las del primer corte.

Los grupos de longitudes pequeñas suman a lo sumo $46+23+1$ en
cada dimensión. En la unión especial los nuevos rectángulos tienen
área total a lo sumo $5(l+1)$ y hay todavía un corte posterior de
longitud al menos $l$. El máximo final empieza en $K$ cuando es
grande. Para $x<K/8$ la suma de los dos límites inferiores para
la altura de franja grande da $2v\ge W-x-2$ y la unión inicial
da $2v\ge W-7$. El intervalo en que un borde podría impedir
algún $U$ mide 70, con bordes separados por 24 o más. Así la
reserva cabe y el posible rectángulo adicional tiene ancho al
menos seis. La estimación de $E$ cuenta a lo sumo una esquina
por grupo e incluye la unión especial.

Revisé el orden de las sucesoras. En un resto superior, las
celdas de la esquina que comparten altura con un bloque están
a su derecha. No pueden precederlo y los bloques de la franja
siguiente terminan más abajo. Entre barras de tipo 3 con la misma
orientación solo importa la fase de la sucesora paralela, que
coincide por los múltiplos de doce. Si se cambia la orientación,
la anterior en el contacto es marca o la sucesora tiene edad dos.
El lado entrante de los tipos 4 y 5 siempre tiene edad positiva.
En A esto también vale para las regiones de (3). En B, una marca
en esas regiones solo puede acortar un dos de un bloque a uno.
Ese cambio no produce otro, ya que no hay treses en los bloques.
En el marco de A y el exterior de la reserva de B basta la
protección de edades cero y uno. En ambos casos se modifica
un ideal de orden y los cambios interiores no afectan afuera.

## Márgenes

El marco de A usa $144(2N_0+j-1)$ celdas. Con $D\ge10^5$ esto
no supera $100D$. El caso $X=-1$ permite descontar una unidad
de $s$ o de $L_0$ porque $F\ge0$. El coste de redondeo en $F$
no pasa de $1+4\cdot204$. La pérdida para las dos estimaciones
restantes de (6) queda cubierta incluso cargando toda $E$ al
error de $\xi$ y $E/6$ al de treses. Después de pagar $G$
cuatros faltan al menos $24M-50D-2P$ treses, una cantidad positiva.
La corrección final en múltiplos de cuatro resulta de la
definición de $\xi$. El exceso de dos treses por casilla de MU
respecto de las barras deja $M/13$ casillas frente a los errores
en $D$, suficientes por $M\ge9000D$.

En B, $UR\le\min(s,X)/25$ y $E\le D\le UR/1440000$ garantizan
las tres no negatividades de (7) y área suficiente en los
primeros tres tipos. La identidad de área formal también prueba
la integridad de $n_1$. La variación de un dos a uno altera
$(C,\eta)$ en $(-1,2)$. Sumando los dos costes absolutos de
redondeo y los de contactos se obtiene $1224+6E$. Había por
lo menos $n$ casillas disponibles de cada uno de los tres
tipos que se modifican, conservando el total de casillas.

## Comprobaciones

Preparé el [programa independiente](revision_reserva_de_edades/prueba.py)
antes de consultar el del autor. Calculé distancias a todos los
ceros accesibles para las piezas y comparé los perfiles de bordes
para ambos sentidos y desplazamientos, con las fases de las
barras de tipo 3. El [registro](revision_reserva_de_edades/prueba.log)
contiene 116 bloques, 1 801 531 comparaciones de celdas de borde,
70 164 verificaciones de (2) y 13 512 ejemplos de los márgenes.
Después reproduje los dos registros, incluido el de los 96
tableros pequeños del autor. Estos ensayos son auxiliares.
