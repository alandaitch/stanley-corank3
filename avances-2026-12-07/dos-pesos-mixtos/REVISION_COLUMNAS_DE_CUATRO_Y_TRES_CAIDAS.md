# Revisión de Columnas de cuatro y tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Columnas de cuatro y tres caídas](COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md), CC. Al pasar en [Diferencias](DIFERENCIAS.md), §2, de $z=5$ a $4$ se suma $1-m_{\ge5}$ a la diferencia y se obtiene $-k$. Al pasar a $3$ se suma $1-m_{\ge4}+F_4$. En el último paso se agrega $1-m_{\ge3}+F_3+F_4$. Para contar $J-C$ se separan las rectas que contienen pesados. Su cantidad es $F_3+F_4+1-\tau$, pues en la suma de los grados de los pesados se contó de más $\sum(e_L-1)_+$. Las demás de masa al menos tres son las de $L_0,V,D_+$. La misma cuenta con los cuádruples da $F_4-R$. Al apartar la recta de corte máximo se pierde a lo sumo $m-1$ en la suma de excesos de incidencia de pesados, y por cada recta restante se gasta a lo sumo su corte. La conexión da la cota inferior. En las hipótesis de CC hay unitarios y cuádruples. Aun si no hubiese pesados o cuádruples la cantidad de tipo $\tau$ correspondiente valdría uno.

Verifiqué (3) con $2H=F+3J+2C+2k$. El área total en grado $r-3$ y las cuentas de las diagonales anteriores salen del numerador con restas de las rectas. En efecto, para una suma $d<W$ cada corte $c$ quita $(d+1-W+c)_+$ celdas. La primera corrección de un punto solo podría intervenir en grado $r-1$. Para los grados finales la condición sobre el tercer exponente de un divisor de una marca se traduce en la cota de edad. La condición sobre la suma se cumple para toda celda cuando el grado es al menos $r-3$.

En las nueve piezas de CC, §3, comprobé las frecuencias y los bordes. Las pendientes permitidas en las filas de índice $d$ módulo cuatro impiden que el contacto con el fondo rebaje la edad de la última celda de una fila de pieza o la de la celda de fondo anterior al inicio de otra. Las seis sumas dan los cambios pedidos. Sugerí que al invocar [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md) se indique explícitamente la segunda pieza de doce filas por siete columnas. Se ha incorporado esa precisión.

## 2. Segunda lectura

Recalculé los márgenes de los §§4–5. Las cantidades de referencia de doses y unos son respectivamente
$$
      C_0=2k_0+s+V+R,\qquad J_0=C_0+L_0+V .
$$
Por tanto $|C-C_0|\le2(K+1)+2K+1$ y $|J-J_0|$ queda acotado por esa suma más $K+1$. El error de área se acota por
$$
  6(K+1)+1/2+5(2K+1)/2+3(K+1)/2\le30K .
$$
Se mantienen los márgenes de CC al redondear. Los sobrantes superiores por columna son menores que 24. Los rectángulos demasiado estrechos para el ensayo inicial o para la corrección se restringen en cada caso al tramo que sobresale de las primeras $B$ filas y a lo sumo una banda que cruza el límite. La monotonía del tablero y la ordenación de tipos justifican las cinco posibles interfaces entre tipos distintos.

Revisé el paso de contar el error tras la unión y la posibilidad de correcciones simultáneas. Un camino interno que alcanza una marca sigue existiendo después de juntar los rectángulos. Cualquier mejora exige al menos una arista cuyo origen tenga edad interna estrictamente mayor que uno más la edad interna de su destino. Esto no ocurre en una unión de bandas del mismo tipo. En el fondo, las celdas de la primera fila de cada pieza tienen edad cero o uno. No cambian por la banda de encima y tampoco se necesita su valor para proteger el fondo siguiente por debajo. La columna de fondo inmediata a la derecha de cualquier pieza está a distancia mayor que dos de las marcas de prolongación o no tiene tales marcas hacia su derecha en esa banda. Por ello el cambio de frecuencias se calcula exactamente como en la pieza aislada. La cuenta de plazas de CC da el margen indicado. Tras la segunda lectura no quedan objeciones.

## 3. Corolario con factor menor

**Refuerzo.** Bajo las demás hipótesis de CC, basta $R\ge10^6 K$.

Con ese umbral se mantiene el reparto de CC, §4, pues $4R$ sigue siendo mayor que $210K$. El error por cada frecuencia positiva antes de juntar bandas es a lo sumo
$$
                12K+5\cdot24K/2+210K/4\le125K .
$$
En efecto la densidad de esa frecuencia en los primeros cinco tipos es a lo sumo $1/2$ y en el fondo es $1/4$. El §4 de CC cuenta a lo sumo $48K$ celdas apartadas. Bastan entonces $(2\cdot48+5)K=101K$ celdas señaladas. Un camino que acorta una edad tiene a lo sumo dos pasos **incluyendo** la arista que viola la condición local. Así llega al origen de esa arista en a lo sumo un paso. Hay a lo sumo tres posibles puntos de partida por celda señalada. El error en cada frecuencia positiva queda acotado por $(125+3\cdot101)K=428K$.

Para $w\ge10$ y $j=\lfloor(w-3)/7\rfloor$ se tiene $j\ge1$ y $w\le7j+9\le16j$. La cota de posiciones $w/16$ también vale si se usa una en una banda de ancho de seis a nueve. Descartando las bandas de CC, §5, caben al menos
$$
       \frac{4R-210K-9(K+24)}{16\cdot24}
           \ge\frac{4\cdot10^6-255}{16\cdot24}K
           >8\cdot3\cdot428K
$$
posiciones. Alcanzan para aplicar todos los cambios unitarios de CC. $\square$

## 4. Control independiente

Escribí el [programa](revision_columnas_de_cuatro_y_tres_caidas/prueba.py) antes de consultar el del autor. Para reproducir su [registro](revision_columnas_de_cuatro_y_tres_caidas/prueba.log), desde la carpeta del programa, con Python 3.12 y aserciones activas, ejecutar

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Se leen las piezas de CC y se busca para cada celda una marca a distancia mínima de cero a tres. Se verifican las cuentas, las combinaciones para los cambios, los 162 contactos ordenados de dos piezas en horizontal o vertical y la pieza de doce por siete para los cuadrados.

Para $6\le K\le120$ se ensayan $q=10^6+(K\bmod6)$ cuádruples colineales y $K$ unitarios libres. Todas las demás rectas tienen dos puntos. Así $B=4q-5$, $\delta=K$, $R=qK$. El numerador hasta grado $r$ es
$$
     1-y^K-qKy^{n-5}-\binom K2 y^{n-2}+qKy^{n-4},
     \qquad n=4q+K .
$$
Se toma el objetivo de los coeficientes tras dividir por $(1-y)^3$. Resulta $J=C=k=qK-K$. En cada tablero se aplica el reparto del §4 de CC. Para estos datos solo se utilizan áreas de marcas y de fondo. Se computan directamente las distancias de la parte superior irregular y de las bandas modificadas. Las demás bandas completas de ancho $K$ se cuentan por sus repeticiones, posibles porque el borde superior está protegido. Se obtienen los histogramas requeridos, con 187 954 piezas en 25 005 bandas modificadas en total. Se reprodujo también el registro del autor, incluidas las pruebas con prolongaciones de marcas y las 1 560 geometrías para las identidades.
