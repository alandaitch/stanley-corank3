# Revisión de Dos diagonales nuevas y una edad cuatro

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura de la modificación del tablero

Revisé [Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md), abreviado DD, junto con [Diferencias](DIFERENCIAS.md), [Centros colineales](CADENAS_DE_CENTROS_COLINEALES.md), abreviado DC, y [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md). En DD, (1), las masas dos y tres explican $J=2T$ y la corrección $-F_3$ en $J-2C+k$. Al contar las rectas que tocan a los triples se usa cada una una vez más una contribución de $(h_L-1)_+$. La resta de las identidades da $J-C=m_4+D-\tau$.

Una marca dominante que se alcanza en edad $a$ deja toda la columna de exponentes de $Z$ desde cero hasta $r-x-y-a$. Por tanto basta comparar las series por diagonales. En $W+1$ la única celda posible es máxima y en $W$ cualquier celda tiene edad a lo sumo uno. Al truncar en $r-2$ se quitan $q$ celdas, y en $r-3$ se quitan $p+3q$. La frecuencia de edad cuatro compensa las $g$ recuperadas. Para $\epsilon=1$ el hueco único tras el primer corte tiene la altura de éste. El incremento de $v_2$ afecta solo a las columnas anteriores y el de $u_1$ incluye precisamente ese hueco.

Con $A=3T+C+k+g+p+3q$ se obtiene
$$
 \xi=(D-\tau-\delta)/2-g+p+q,\qquad
 A-6k'=4m_4+3(D-\tau)/2+5\delta/2+g-5p-9q .
$$
La sustitución de $2p+3q$ da (3). Si $t\le K/10$, la cota de $F_3$ deja al menos $WK/5-12{,}9K-12$ para $A-6k'$. Si $m_4\ge252K$ basta usar $g\le K+1$ y $\tau\le K$. Para (5), la estimación de $2F_3$ separa una sola recta que puede contener más de $(t+1)/2$ triples. Para $t\ge14$ la pérdida por $\tau$ y $g_1$ no supera $5K/2+3/2$. Para $t$ menor la sustitución por parejas de triples da los márgenes indicados.

## 2. Piezas, grupos y reserva

Verifiqué las tablas con la convención de filas de arriba abajo. En esta representación trasponer geométricamente equivale a trasponer la matriz e invertir el orden en ambos ejes. Las dos orientaciones dan los mismos recuentos. Una sucesora que viene de otra pieza tiene edad positiva. Una celda que la ve tiene edad a lo sumo dos, con una sucesora interna de edad exactamente una menos cuando no es marca. Por tanto no cambia su distancia.

Los 25 grupos de longitudes pequeñas que llegan por primera vez a seis cumplen la desigualdad de barras, incluida la exclusión de los cruces internos de una misma longitud cinco. En un grupo con un resto adosado a un corte grande se puede quitar de la altura cualquier múltiplo de seis dejando entre dos y siete filas. Así en el cruce grande se usan barras solo en el área final de a lo sumo $6\cdot7$. La suma del área interna no supera $20K$ y los restos entre grupos ocupan a lo sumo $17^2(K/6+2)\le50K$. Para el coste absoluto en $\xi_0$ basta $20K/9+12(K/6+2)\le6K$.

De las franjas de doce, cada pieza mayor garantiza control sobre un área de a lo sumo $12(7+2+2)=132$, contando las tiras de dos. Se obtienen al menos $930K/132>5K$ piezas mayores. La pérdida de capacidad para los treses por la reserva queda cubierta por (4). La cota (5) deja sitio para $2g$ treses tras descontar los fijos, pues $0{,}49K\ge K/3+300$. Al detener un prefijo antes de sobrepasar la meta, cada pieza siguiente aporta a lo sumo catorce. Completado este resto, la definición de $\xi$ garantiza que la última diferencia sea múltiplo de cuatro.

## 3. Concentración y dos cadenas

Para $h_*\le5$ el conteo de parejas da $t(t-1)\le 5W$. Si se tuviera $4b<K<10t$, la derecha sería menor que $40t$, incompatible con $t>25000$. Para $h_*\ge6$, la cota $(h_*-3)(t-h_*)\le2b$ ya da $4b\ge K$. Con este dato el presupuesto restante de cortes para dobles implica $d<2026$. También $m\le3+2d$ por las parejas cruzadas de triples. En la estimación de $h_*$ desde abajo el numerador $t(t-1)-m(m-1)$ alcanza $24t^2/25-t$ y $2d+3e\le16t/5$. Por ello $h_*\ge t/5$. Al descontar la posible pérdida de $(m-1)_+$ parejas sobre $A_0$ quedan a lo sumo $2d+5$ para $(h_*-3)(t-h_*)$, forzando $t=h_*$.

Para los conos de la cara $X=0$, el intervalo de $Y$ ocupado en grados hasta $b-3$ es precisamente $[a,a+j-3]$. La cota (7) deja espacio para los de la composición y los adicionales. El cono de $A_0$ fija $X\ge d$ y su mínimo común múltiplo con cualquiera de los otros tiene grado al menos $b-1$. No puede haber un maximal permitido de grado menor que $b-3$, pues multiplicarlo por $X$ y por $Y$ obligaría a un múltiplo común de grado a lo sumo $b-2$. Para $m=1$ la parte grande empieza en $d$ y el generador es $X^d$ como requiere la segunda cara.

El núcleo dilatado queda cubierto por el paso de $U$ en la primera cara y, una vez trasladado, por el de $V$ en la segunda. La escalera de $U$ deja $Z<2s$ y sus tres pisos tienen $X<3$. Así el corte $2g_*+3$ de $V$ los cubre también. Las filas siguientes refinan las partes y aumentan cada corte en tres. Para $d=0$ el núcleo inicial es vacío y se aplica la misma recurrencia de DC, §4.

## 4. Controles y segunda lectura

Escribí el [control independiente](revision_dos_diagonales_y_edad_cuatro/prueba.py) antes de consultar el programa del autor. El [registro](revision_dos_diagonales_y_edad_cuatro/prueba.log) se reproduce desde esa carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

Además de las piezas y los 25 grupos se verifican siete tableros con 1 930 352 celdas y 456 402 marcas. En los siete se reservan exactamente $5K$ piezas mayores. Hay dos ejemplos con el hueco único, otro con 190 edades cuatro y uno con un resto de longitud cinco reunido con un corte grande. Se comprobaron la regla local en el tablero entero y los 9 902 coeficientes por el numerador de todas las rectas.

Para el §7 se construyeron seis ideales completos por alturas, con y sin parte grande, usando $d=0,8,10$. Se verificaron sus inclusiones y la pureza en cada paso y se compararon todas las series finales, con 369 288 monomios en conjunto. Los ejemplos son pequeños respecto de los umbrales del teorema y no intervienen en la prueba.

En segunda lectura comprobé las precisiones sobre la longitud seis en un grupo exceptuado y el núcleo vacío al tener $d=0$. Reproduje ambos registros y revisé las cuentas de reserva y la dilatación de ambas caras. No quedaron objeciones.
