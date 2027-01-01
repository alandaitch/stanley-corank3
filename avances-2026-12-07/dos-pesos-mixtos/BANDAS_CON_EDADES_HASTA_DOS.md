# Bandas con edades hasta dos en una recta larga

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Usamos las hipótesis y la notación de
[Mezclas en rectas largas](MEZCLAS_EN_RECTAS_LARGAS.md), MR, §1.
En particular $N$ tiene rango tres sin lazos, los pesos de su
simplificación están entre uno y tres, $r$ es el rango del dual y
$h$ corresponde al complejo de independencia del dual. Escribimos
$W=r-2$, $B=\max_L(w_L-5)_+$ para las masas de rectas $w_L$,
$K=W-B$, $k=h_{r-3}-h_{r-2}$ y $H=h_{r-3}$.

**Teorema candidato a mano.** Suponga
$$
 \delta=h_{r-3}-h_{r-4}\ge0,\qquad K\ge6,\qquad
 W\ge10^{12}K^4,\qquad 0<k<10^6K^2 .
$$
Suponga que los puntos fuera de una recta de masa máxima $A_0$
tienen un peso común $b$. Si $b=2$ pedimos además $V<H/16$,
donde $V$ cuenta las rectas de masa cuatro sin triple.
Entonces $h$ es una O-sucesión pura. Se admite la ausencia de triples.

Para lo que sigue se puede sustituir la condición sobre $b,V$ por
cualquiera de las tres alternativas del §2. El interés de las bandas
está en que, alrededor de la barra de uno por tres, los recuentos de
unos y doses varían de a uno en ambos sentidos sin cambiar el área.

## 2. Las áreas

En el tablero B de [Reserva de edades](RESERVA_DE_EDADES.md), §2,
las celdas tienen edad igual al mínimo de pasos arriba o a la derecha
hasta una marca. Queremos las frecuencias $(T,J,C,k)$ de cero a tres,
de suma $H$, donde $T=h_r$, $J=h_{r-1}-T$ y $C=h_{r-2}-h_{r-1}$.
Cada marca $(x,y)$ da un maximal $(x,y,r-x-y)$. El tablero consta
del rectángulo de ancho $K$ y alto $B$, y encima una parte de área
$E\le K(K+1)/2$, al dejar el corte máximo en último lugar.
En particular $H\ge WK/2$.

Sean $s$ el número de rectas de masa cuatro con triple, $L_0$ la
suma de los números de rectas de masa tres y de masa cinco sin
triple, $D_+$ el de rectas de masa al menos seis sin triple.
Con $t$ triples en total y $h_L$ en cada recta, sea
$\tau=1-t+\sum_L(h_L-1)_+$. Por MR, §1, con $X=2T-J-s-L_0$,
$$
\begin{aligned}
 C&=2k+s+V+\delta,\qquad J=C+L_0+V+D_+-\tau,\\
 H&=6k+X/2+2L_0+3s+4V+\tfrac52\delta+\tfrac32(D_+-\tau),\\
 X&\ge-1,\qquad 0\le D_+\le K+1,\qquad 0\le\delta,\tau\le K .
\end{aligned}                                                        \tag{1}
$$

Son suficientes, por separado, estas alternativas.

1. $s\ge H/16$.
2. $L_0\ge H/16$.
3. $X\ge H/16$, $V\le K^2$ y $L_0+D_+\ge\tau$.

En efecto, si $b=2,3$, todos los unitarios están en $A_0$. En
$2T-J=\sum i_L-u$, donde $i_L$ cuenta los unitarios de $L$ y
$u$ los totales, se anula el aporte de $A_0$ con $-u$. Cada
otra recta con un unitario que solo contenga un exterior se cuenta
en $s+L_0$. Las demás por un unitario contienen una pareja de
exteriores. De ahí $X\le\binom K2$. Para $b=1$ se tiene
$\tau=[t=0]\le D_+$ por $A_0$. Además para $b=1,3$ cada recta de
$V$ tiene una pareja de exteriores, luego $V\le\binom K2$.
Por tanto en la situación del teorema $V<H/16$, y si fallaran las
tres alternativas se tendría $X,s,L_0<H/16$. Esto contradice
(1) porque $6k+5K<H/4$ y $(1/2+2+3+4)/16<3/4$.

## 3. Un ajuste de una unidad en dos coordenadas

En las tablas se dan las filas de arriba abajo y en cada fila las
columnas de izquierda a derecha. Un cero es una marca. Se comprueba
en cada celda positiva que su valor es uno más el mínimo de los
valores de sus sucesoras presentes. Se indican piezas para el extremo
derecho de una banda. El borde de arriba tiene edades a lo sumo uno,
de modo que admite cualquier sucesora exterior.

### Sobre un fondo de barras

Usamos bandas de alto seis. El fondo son barras verticales de tres
con una marca arriba. Las dos piezas siguientes se ponen en las
últimas cinco o seis columnas.

~~~text
 00000    101000
 00111    212111
 11222    210222
 22210    021210
 21021    121021
 21002    221002
~~~

Tienen $(C,J)$ iguales a $(10,9)$ y $(13,13)$. El borde izquierdo
tiene edad positiva en filas cero y tres contando desde abajo. Es
lo que piden las barras a su izquierda. Una tercera pieza ocupa dos
columnas y tres filas, con las tres filas iguales a 10. Se deja el
fondo en las otras tres filas. Las diferencias de $(C,J)$ respecto
del fondo son entonces
$$
             a=(0,-1),\qquad b'=(1,1),\qquad c=(-2,1).
$$
Con bandas separadas tenemos
$$
 (1,0)=b'+a,\quad (-1,0)=b'+c+2a,\quad
 (0,1)=2b'+c+2a,\quad(0,-1)=a .
$$
Cada cambio usa a lo sumo cinco bandas. El orden es libre.

### Sobre un fondo de dominós

Para variar solo $J$ en una banda de cuatro filas de dominós
verticales con marca arriba, se puede perder un uno cambiando un
dominó por dos marcas. Se gana un uno con la siguiente pieza
en las tres columnas de la derecha.
~~~text
100
011
110
101
~~~
Tiene siete unos y ningún dos. No hay que proteger los dominós
adyacentes porque sus edades son a lo sumo uno.

Las piezas se encontraron generando las filas desde arriba, celda
a celda desde la derecha. Se ensayaba un cero y, de existir, la
edad positiva que permite la regla local. Con la misma fila final
solo se guardaba un prefijo de puntuación máxima, usando $3C-J$
en la búsqueda de las dos primeras piezas y $J$ en la última,
aquí sin admitir doses.

## 4. Bandas comunes y errores

Marcamos las $E$ celdas superiores y usamos debajo $3k$ filas
como en MR, §4. Cada tres filas llevan una barra de dos por tres
con marca en la esquina superior derecha al extremo derecho del
tablero y el resto de celdas marcadas. Aportan en conjunto
$2k$ doses, $2k$ unos y $k$ treses. Su borde superior tiene
edades a lo sumo uno. El área gastada es
$$
                        E+3Kk\le4\cdot10^6K^3.
$$
En el resto se toman como referencias las áreas
$$
       A_1=\max(X,0)/2,\quad A_2=2L_0,\quad A_3=3s,\quad A_4=4V .
$$
El tipo correspondiente es, en orden, marcas, dominós verticales,
barras verticales de tres y cuadrados. Las contribuciones por unidad
de área a $(C,J)$ son
$$
            (0,0),\ (0,1/2),\ (1/3,1/3),\ (1/4,1/2).
$$
Por (1), descontadas las filas y celdas de arriba, la diferencia de
área efectiva respecto de la suma de referencias es a lo sumo
$D=5\cdot10^6K^3$ en valor absoluto. En $C,J$ las diferencias son
$\delta,\delta+D_+-\tau$, respectivamente.

Usamos bandas completas de doce filas, redondeando hacia abajo el
área de cada tipo que se indique. En el tipo cuatro con $K$ impar se
usa la pieza de doce por siete de
[Dos diagonales](DOS_DIAGONALES_Y_EDAD_CUATRO.md), §4, con
$F=\xi=k=0$, equivalente a 21 cuadrados, y cuadrados ordinarios en
lo demás. Las bandas de este tipo van en la base, contiguas entre sí.
Para proteger su borde superior, que puede tener edades dos, se deja
encima una banda de dominós o barras verticales con todas las edades
de su base positivas. Si hace falta, se destinan expresamente dos
filas de dominós a esa protección. Los demás tipos tienen edad a lo
sumo uno en su borde superior. En adelante se cuentan las dos filas
de protección como un gasto separado incluso si no hay cuadrados.

### Cuando abundan las barras de tres

En la primera alternativa redondee los tipos uno, dos y cuatro. Deje
las dos filas de protección y use todas las filas restantes como fondo
de barras de tres, salvo un resto de a lo sumo dos filas de marcas.
Este fondo tiene área al menos $3H/16-D-4K$. La diferencia de su
área con $A_3$ tiene valor absoluto a lo sumo $D+40K$. Por tanto
los errores en $C,J$ valen a lo sumo $2D$ cada uno, sumando los
redondeos de menos de $12K$ por tipo, las dos filas y las diferencias
anteriores en (1). Bastan $20D$ bandas de seis filas por el §3,
disponibles porque
$$
                     H/16>200KD
$$
por los umbrales del teorema. Se conservan el área y los treses, de
modo que las marcas quedan también ajustadas.

### Cuando abundan los dominós

En la segunda alternativa redondee los tipos uno, tres y cuatro.
Después de las dos filas de protección quedan por hacer
$$
              n=C-2k-C_{\rm bandas},\qquad 0\le n\le\delta+7K
$$
doses, pues el redondeo de los tipos tres y cuatro pierde menos
de $4K$ y $3K$, respectivamente. Use $n$ grupos de tres filas con
una única barra vertical de tres al extremo derecho y el resto de
marcas. El gasto es a lo sumo $24K^2$. Cubra el resto por dominós
verticales, salvo a lo sumo una fila de marcas.
El fondo de dominós tiene área al menos $2H/16-D-24K^2-3K$
y difiere de $A_2$ en a lo sumo $D+39K+24K^2$. Así el error en
$J$ es a lo sumo $2D$. Se corrige con las bandas de cuatro filas
del §3, conservando $C$ y los treses.

### Cuando abundan las marcas

En la tercera alternativa redondee solo el tipo tres. No use bandas
del tipo cuatro ni las filas de protección. En cambio ponga cada uno
de los $V$ cuadrados ordinarios en el extremo derecho de un grupo de
dos filas con marcas a la izquierda. Se gastan a lo sumo $2K^3$
celdas. Quedan a lo sumo $\delta+4K$ doses, siempre en cantidad no
negativa. Colóquelos mediante barras individuales como antes.
Entonces quedan por hacer
$$
                           j=L_0+D_+-\tau\ge0
$$
unos, pues las barras dan $J=C$ y los cuadrados dan $J=2C$.
Se usan $\lfloor j/K\rfloor$ bandas de dos filas de dominós y, si
hay resto, una banda más con esa cantidad de dominós y el resto de
marcas. El gasto para los unos es a lo sumo $2L_0+4K+2$. Todo cabe
porque $X/2\ge H/32>D+2K^3+15K^2+4K+2$. Las filas libres se cubren
de marcas. Se completan así los recuentos en las tres alternativas.
$\square$

## 5. Comprobación auxiliar

Se puede reproducir el [registro](bandas_con_edades_hasta_dos.log) con
el [programa](control_bandas_con_edades_hasta_dos.py), desde la carpeta
de la nota, con Python 3 y las aserciones activas.

~~~sh
python3 -B control_bandas_con_edades_hasta_dos.py | diff - bandas_con_edades_hasta_dos.log
~~~

Para cada ancho de 6 a 42 se prueban trece opciones de banda o de
grupo de bandas. Se incluyen los ajustes de una unidad y el tipo
cuatro con dos filas de protección. Se contrastan con la regla
local y se comprueba la suma de histogramas en las 6253 parejas
ordenadas, con 2 655 120 celdas. También se contrastan cotas
numéricas para 500 valores de $K$. La prueba es independiente de
estos ensayos. La primera versión de la identidad de $(0,1)$ omitía
dos copias de $a$. El control detectó el error y se corrigieron la
identidad y las cuentas de bandas.
