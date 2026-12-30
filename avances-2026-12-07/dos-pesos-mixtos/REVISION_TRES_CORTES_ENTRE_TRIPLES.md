# Revisión de Tres cortes para los triples de rango tres y masa desde 48

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura de las cotas

Revisé [Tres cortes para los triples de rango tres y masa desde 48](TRES_CORTES_ENTRE_TRIPLES.md), en adelante TC. Usé la notación de TC en estas comprobaciones. Escribí el [control independiente](revision_tres_cortes_entre_triples/prueba.cpp) antes de consultar el del autor.

Por [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), §4, $W\le4u+2$, de modo que $u\ge11$ bajo las hipótesis. En particular alguna recta contiene dos unitarios. Así $2t+b\le u+7$ y la cota superior de $i$ se siguen de [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md), §2. Las dos cotas inferiores sobre $\tau$ y la superior por pares se aplican sin exigir el tamaño de ese teorema. Para la recta con $m$ triples el mínimo $b_*$ procede de [Filas con dos cortes](FILAS_CON_DOS_CORTES.md), abreviado FC, §2, con la demanda mínima cero por las demás incidencias. La cota inferior de $D$ es la de [Bandas de triples](BANDAS_DE_TRIPLES.md), §2, con $K$ y $\tau$ exactos. En particular $D>0$.

En el §2 el recuento por uniones de dos rectas permite un solo exceso de una unidad. Una tercera recta puede compartir con esas dos y sumar a lo sumo tres repeticiones al contar todas las intersecciones por pares. Los cinco saldos de parejas se obtienen descontando exactamente las parejas de las rectas etiquetadas. Para cada recta restante el cociente de dos veces el recuento de parejas de triples entre la contribución a $T$, cuando es positiva, vale $p$. Esto da $T\le Q$ y $2Q\le p'T$. El último término en el mínimo para $C$ sigue de que $c-s_L$ es cero sin triples, $l$ con un triple y $3p+2l-4$ con más de uno.

Verifiqué (4) separando $0,1$ y más triples y descontando para cada recta no etiquetada la parte del área que requiere su corte. En $p\ge2$ vale
$$
      P(3p-3)=9P(p)-6(p-1).
$$
Desde ese mínimo, agregar un doble aumenta $P(c+1)$ en al menos $p$. Para el segundo renglón de (4) se puede sumar $ic\le(C+4)s_L$ o usar $i'\sum c\le i'e$ fuera de las etiquetas. El último renglón usa el ahorro limitado por las parejas de exteriores en las direcciones que ven los $i$ unitarios etiquetados.

En (5) una recta sin triples que se cuenta en $R'$ gasta al menos una pareja mixta, una de dobles o tres de unitarios. En una recta con algún doble se tiene $il\le l's_L$ salvo que no haya triples y $l=1$. En esta excepción se necesitan como máximo dos unidades adicionales, y para la segunda cota de $m_0$ bastan $[w=3]+2P(i)$ adicionales. Para cada etiqueta la otra cota de $m_0$ suma rectas ordinarias con exactamente un exterior. Los dos tipos de pareja de esa cuenta son disjuntos. Para (6) los mínimos de $2P(i)+5il+12P(l)$ en masa tres sin triples son cinco y seis. Desde masa cuatro se alcanza doce separando $l=0,1$ y $l\ge2$. Para el descuento en $F_3$ el factor $2p/(p-1)$ decrece, de modo que alcanza usar $p'$ sobre $Q-T$.

La desigualdad (8) sale con igualdad antes de reemplazar $i+3$ por $\alpha$ para $p=0$, $w\ge4$. En masa tres vale $P(i)+il\le3\mu_L-2$ para ambas posibilidades. Con triples y dobles basta $i+2l-1\le\min(C,i'+2l'-1)$ porque $3p\ge3$ y $i\le s_L$. Los dos descuentos en (7) usan respectivamente
$$
       \Lambda\ge\sum(\mu_L+s_L)-n+2,\qquad
       \Lambda\ge\sum\mu_L+b-2\tau-bt.
$$
Sumando (8), el factor de $s$ tras multiplicar todo por seis es $-(\alpha-6)_+$ en la primera y $-\alpha$ en la segunda. Para (10) se retienen las $4m_1$ unidades en el numerador o se usa la cota con $\mu_L+4[p=0,w\ge3]$, junto con el primer descuento. En esta última opción el factor de $s$ es $-(\alpha-2)/2$. Las identidades (1) y (2) dan los extremos de (11) por $D=y-\sigma$.

## 2. Comprobación de las piezas

Cuando $y\le0$, (9) da $F\ge W+K-2$ y $F-3y\ge2(W+K)-7$. Por el §2 de [Nueve unitarios](NUEVE_UNITARIOS.md) con cero zonas, estos márgenes alcanzan. Así se usa solo el criterio de colores, que requiere las identidades y el signo indicados. Para $y>0$ la omisión inicial del rango $\sigma\le-\lfloor W/3\rfloor$ está amparada por (4) de Bandas bajo la cota de $L$ de TC.

Para (12), el límite de $L_p$ viene de [Ajustes de sombras](AJUSTES_DE_SOMBRAS.md), §2, guardando el corte mayor a la derecha. En el caso impar
$$
      |o-\delta-1|\le o+\delta+1\le W-2(\tau+t-1)+1 .
$$
En el caso par se usa $\delta\le S$ de FC. Cuando $d>0$, la desigualdad de $f$ de (12) implica $\Lambda+4\lfloor y/8\rfloor\ge L_p+9$, de donde $8p\le y$. Cuando $d=0$ se usa $p=0$.

La pérdida al agrupar en cada pareja de columnas es de hasta dos cuadrados, ocho celdas. Tras separar un rectángulo a la derecha por banda ocupable quedan al menos
$$
              12Q_0\ge 3y+12d+9
$$
celdas disponibles por (12). Se necesitan $36p+12\lceil(y-8p)/4\rceil\le3y+12p+9$. En la primera banda las ocho filas tienen o bien ancho $K$ por $B\ge8$, o bien ancho al menos $W-7-B$ por la longitud máxima de cualquier corte. Esto permite las piezas de seis por seis con las protecciones y el eventual resto de dos columnas. Las tres guardas por banda y las tres superiores por pieza suman a lo sumo $3h_0+3p\le-\sigma-4p$. Si arriba de las piezas hay franjas, estas cubren parejas completas de columnas y sus filas inferiores carecen de marcas. El resto se coloca a la izquierda de esas piezas y solo en la banda inferior. En particular no hay una marca sobrante a la derecha de la última columna activa de otra franja. Los cuadrados ordinarios protegen su esquina de edad dos por sí mismos. La cuenta del área dentro de cuadrados completos usa $4p\ge L_p+9-\Lambda$, y las contribuciones dan $D=y-\sigma$, $J=y-2\sigma$.

En el §5, un dos solo necesita ver un uno en un paso y no tener marca en sus sucesoras. Eso lo aseguran los tres modos, incluido el modo 2 cuando el bloque se alinea a la derecha y todas las columnas de la pieza terminan en la caída exacta. Las filas garantizadas de la cola tienen la cota de FC aunque se fijen tres cortes. Las combinaciones de franjas de FC y de los rectángulos del §5 suman intervalos enteros. Descartar uno de dos intervalos separados mantiene realizables todos los valores guardados.

## 3. Control y segunda lectura

El control recorre los límites de (3) generando desde $K$ máximo a mínimo. En cada corte obtiene las etiquetas eligiendo $i$, luego $p$ de la paridad de $c+4-i$ y por diferencia $l$. Se exige (3) en las etiquetas. Al estimar $i'$ se parte de $u$, permitiendo una cota más débil que la de (3) hasta aplicar las intersecciones y los cortes. En la segunda etiqueta se requieren los tres máximos que da la primera. Para las pruebas por orden de cortes se calculan las diferencias y sus intervalos antes de construir los bloques y se omiten los resueltos por (12).

La recurrencia de los rectángulos codifica la fila superior como la cifra ternaria menos significativa y avanza celda a celda. Para la combinación de bloques el programa añade primero las opciones de FC y luego las de los rectángulos. No se necesita que el orden de recorte de intervalos coincida entre programas, pues las coberturas retenidas se justifican por separado.

El [registro de la revisión](revision_tres_cortes_entre_triples/prueba.log) se reproduce desde su carpeta con las aserciones activas.

~~~sh
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~

Repetí la lectura de TC con la precisión del §2 sobre $i'$ y contrasté los dos códigos. Para los cortes tercero y cuarto se usa en las dos rectas correspondientes el límite $\min(t-1,2p'-2)$ sobre la suma de las contribuciones a $T$. Así se aplica el descuento del §6 y no se descarta ninguna longitud necesaria. La cota superior de área actualizada con el tercer corte vale porque se conocen tres términos de la suma de pérdidas.

| Etapa | Cantidad |
|---|---:|
| Perfiles con primera etiqueta | 894 767 |
| Sin necesidad de ensayos de bloques por el intervalo inicial o $Y<1$ | 733 853 |
| Primer corte suficiente en el resto | 143 268 |
| Desgloses por segundo corte | 17 646 |
| Casos de doble etiqueta ensayados | 8 170 |
| Desgloses por tercero | 251 |
| Longitudes del tercero ensayadas | 2 001 |
| Tablas distintas de bloques de filas | 17 027 |

Los recuentos coinciden entre los dos programas y reproduje el registro del autor. No quedaron objeciones en la segunda lectura.
