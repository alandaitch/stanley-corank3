# Distancias noreste en una pared de dos columnas

Se usa el [método del rayo separado](../local/CILINDRO_DE_UN_RAYO.md).
Escribimos [s]=1+t+⋯+t^(s−1).
La placa tiene dos columnas y k filas.
Una casilla mide su distancia noreste mínima hasta una marca dominante.
La esquina superior derecha debe estar marcada.

**Caracterización.** Los segmentos terminados en marcas derechas tienen longitudes s₁,…,sₘ y suman k.
Cada segmento derecho aporta [s].
En sus s casillas izquierdas elijamos una lista de enteros t₁,…,tⱼ≥2.
Es posible aportar
$$\sum_i[t_i]+(s-\sum_i t_i)[1]$$
exactamente para las listas con Σtᵢ≤s+1.
La lista vacía también vale. Toda pared marcada admite esta descripción.

**Prueba.** Las marcas izquierdas del segmento lo dividen en tramos consecutivos terminados allí.
Leídos desde sus bases, esos tramos aportan [t], incluyendo [1] si tienen longitud uno.
Queda un último tramo de d casillas sin marca, posiblemente vacío.
Desde él, alcanzar la marca derecha superior da distancias d,d−1,…,1.
Una marca izquierda superior ajena al segmento queda al menos igual de lejos.
Por eso el último tramo aporta [d+1]−[1], también para d=0.
Descartando las longitudes unitarias, la suma restante vale a lo sumo s+1.
En sentido contrario, ubiquemos los primeros j−1 tramos terminándolos en marcas.
Reservemos arriba tⱼ−1 casillas sin marca, y marquemos enteramente el espacio sobrante.
La desigualdad garantiza espacio. Para lista vacía marcamos toda la izquierda.
Las comparaciones anteriores prueban la fórmula, independientemente de los segmentos adyacentes. □

**Obstrucción representable.** Sean a,b impares con a+1<b<2a−1.
Tomemos k=ab puntos racionales en una grilla de a filas y b columnas.
Sean A₁,A₂ los puntos al infinito de las dos direcciones de la grilla.
Sea p otro punto racional al infinito.
En la contracción de p, A₁,A₂ forman juntos un rayo.
Las rectas que tocan ese rayo y la grilla son las filas y las columnas.
La placa para dicho rayo pide el histograma a[b]+b[a].

La expresión en la base [1],[2],… es única por diferencias de coeficientes.
Todas las contribuciones con longitud superior a uno son no negativas.
Así, cada segmento derecho tiene longitud uno, a o b.
Una cadena izquierda de longitud a o b exige un segmento derecho de longitud superior a uno.
Cada segmento admite hasta una cadena izquierda larga, porque b+1<2a.
Además, una cadena b necesita un segmento derecho b, pues a+1<b.
Por tanto hay al menos (a+b)/2 segmentos derechos largos.
De ellos, al menos (a+1)/2 deben tener longitud b.
La masa derecha necesaria asciende por lo menos a
$$a(a+b)/2+(b-a)(a+1)/2=ab+(b-a)/2>k.$$
No existe el marcado. Con a=5,b=7 hacen falta 36 filas en una placa de 35.

Para longitudes consecutivas a,a+1, sí existe un marcado explícito.
Partimos la derecha en a+1 segmentos de longitud a.
En la izquierda marcamos completamente un segmento y dejamos los demás sin marcas.
El perfil izquierdo es a[a+1], y el derecho es (a+1)[a].
Estas dos geometrías distinguen la insuficiencia rectangular del método general de Stanley.

## Clasificación de todas las grillas

**Teorema.** Sean 1≤a≤b enteros.
La placa de la grilla anterior admite su perfil exactamente en los siguientes casos.

- b=a+1.
- a divide b o b+1.
- Ambos números son pares.

**Prueba.** Si a divide b, ponemos todos los segmentos b en la derecha.
Cada uno acepta b/a segmentos izquierdos de longitud a.
Si a divide b+1, cada segmento derecho b admite hasta (b+1)/a cadenas a.
La capacidad combinada alcanza las b cadenas pedidas. La suma de las áreas fija los ceros.
Para a=1 basta marcar toda la columna izquierda con un único tramo derecho b.
Para ambos pares, repartimos por mitades cada tipo entre las columnas y alineamos sus tramos.
El caso consecutivo quedó construido arriba.

Falta probar necesidad cuando b≥a+2 y b tiene resto r entre 1 y a−2 módulo a.
Así a≥3. Escribamos b=qa+r.
Sean x,y las cantidades de segmentos derechos de longitudes a,b.
Los demás son unitarios y no pueden alojar ninguna cadena izquierda no unitaria.
Por masa, ax+by≤ab.
Las a−y cadenas izquierdas de longitud b requieren segmentos derechos b distintos.
Luego y≥a/2. Aquellos segmentos gastados no admiten además una cadena a.
De los segmentos derechos b quedan 2y−a libres.
Cada uno acepta hasta q cadenas a, pues a no divide b+1.
Cada segmento derecho a admite una cadena a.
Resulta b−x≤x+q(2y−a).
Usando el límite de masa obtenemos
$$
 b≤2\lfloor b(a-y)/a\rfloor+q(2y-a)
   =qa+2\lfloor r(a-y)/a\rfloor .
$$
Como y≥a/2 y r>0, necesariamente y=a/2 y r es par.
Entonces a y b son pares. Esto completa ambas implicaciones. □

El [control exhaustivo de placas pequeñas](dos_columnas_revisar.py) recalcula cada distancia desde sus marcas.
Verificó todos los histogramas posibles hasta altura siete. [Registro](dos_columnas_revisar.log).
