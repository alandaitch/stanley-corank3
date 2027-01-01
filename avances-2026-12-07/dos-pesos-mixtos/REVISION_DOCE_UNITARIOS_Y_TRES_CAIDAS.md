# Revisión independiente de Doce unitarios y tres caídas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Dos vueltas de [Doce unitarios](DOCE_UNITARIOS_Y_TRES_CAIDAS.md) sin
objeciones, incluido el corolario por
[Trece unitarios](TRECE_UNITARIOS_Y_TRES_CAIDAS.md). Es una revisión
por otra instancia de Codex. Ningún humano revisó este texto.

## Primera lectura

En el §2, cuando $i\le8$, el recuento de unitarios en intersecciones
obliga a que dos rectas de al menos cinco unitarios cubran los doce.
Con sus cantidades $i,j$ de suma trece, los coeficientes $i-2,j-2$
son al menos tres y suman nueve. Sobre $2W$ aportan a lo sumo
$3(b_1+b_2)+3B$, lo que fuerza $5B>2W$. Esto hace estricta la
contradicción final con $F<D$. Cuando $i\ge9$, al aplicar
[TC](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md), (8), con masa exterior
$K_A$ se emplea que la recta ya tiene corte positivo y que las demás
disponen de cortes de suma a lo sumo $K_A$. Para $i=11$ el límite de
$l$ también da la maximalidad de la recta.

Revisé $l_0$, $g$, las pérdidas y el uso de $k\le9p+2$. El resto
módulo tres puede sumarse incluso a una pieza de nueve treses, al
alcanzar las de diez y once los mismos $M$ y el nuevo $F_0$ requeridos.
Al sustituir $2L\le2W+K-3$, $F\ge10+l+g$, $M\ge l-d+1$ sale la
cota de $8(C-q)$. El límite de $J_0$ para $K\ge400$ sigue de las
dos ramas del máximo de $f_m$. Ambas diferencias finales son
crecientes y positivas desde 400.

En el §3 las pilas de altura par forman tras reordenar un ideal de
cuadrados completos. La ganancia total es entera y alcanza
$\lceil k/4\rceil$ cuando se obtienen los $k$ treses. Para el §4
contrasté el cambio del umbral con
[Franjas](FRANJAS_PARA_TRES_CAIDAS.md), §§3–5. En el único borde
$W=13,K=8$ se dispone incluso de las ocho columnas a altura cinco.
Si la primera franja no alcanza altura seis y se agota antes de poner
uno en la siguiente, tomó exactamente dos. La pieza de seis por cuatro
para tres, alineada desde el origen, consume seis cuadrados y seis
unidades de $C$, se mantiene el ideal y queda la terminación por
colores. Cuando la cota de capacidad viene del área se usan las
alturas reales. En los otros órdenes se mantienen las cotas de
[PS](PIEZAS_DE_SEIS_COLUMNAS.md) y de Trece unitarios.

## Control independiente

Adapté mi [control previo](revision_piezas_de_seis_columnas/prueba.cpp)
antes de consultar el código del autor. En ancho ocho comprobé la
existencia de las 16 piezas mediante estados de fila, sin leer ninguna
palabra de ese catálogo. Se guardan los números de marcas alcanzables
por cada fila final y número de treses. Se prohíben las marcas en
los bordes izquierdo e inferior y que dos sucesoras de la misma
celda sean marcas. Así cada marca paga exactamente dos edades uno.
Se verifica además la edad máxima uno en los otros dos bordes.
Para las 394 distribuciones ajustadas del §2 fijé los cuadrados
y maximicé las piezas de altura catorce. Para el barrido usé
mochilas por cada franja y convoluciones para reunir sus resultados.

El [programa](revision_doce_unitarios_y_tres_caidas/prueba.cpp)
y su [registro](revision_doce_unitarios_y_tres_caidas/prueba.log)
se reproducen en su carpeta con aserciones activas.

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~

Coinciden los 1 333 280 pares de $F<D$, las 68 844 099 ternas y
los 52 094 y 2 256 825 casos de los niveles uno y dos, incluidos
los 16 187 y 108 869 resueltos por otros órdenes. Coinciden los
1936 del último nivel y las 186 737 particiones admisibles.
Las pilas de ocho logran 320 442 terminaciones. No quedó ninguna
partición sin cubrir.

## Segunda lectura

Verifiqué la nueva cota de $F$ al etiquetar las particiones.
Descontar diez por cada recta restante de masa cinco es válido para
los pares $(I,J)=(5,0),(3,1),(1,2)$. En las de corte positivo el
cociente $c_L/(c_L+4)$ se acota por $t/(t+4)$, lo que da la mejora
después de redondear. Usarla solo para descartar particiones conserva
la suficiencia del resto. En el quinto orden las posiciones insertadas
antes de cada corte se descuentan de la cantidad de libres. El ancho
y la altura resultantes dan el área y la pérdida real por parejas.

Leí el control del autor después del independiente. Los certificados
corresponden a las dimensiones del catálogo y sus verificaciones
comprueban los márgenes para cada pieza. Compilé y reproduje el registro
del autor sin diferencias. El corolario cubre los tamaños mayores por
los resultados anteriores, manteniendo las restantes hipótesis.
