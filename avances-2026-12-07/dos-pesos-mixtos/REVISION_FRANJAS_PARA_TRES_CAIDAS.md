# Revisión independiente de Franjas para tres caídas desde veinte unitarios

29 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Dos lecturas sin objeciones** a [Franjas para tres caídas](FRANJAS_PARA_TRES_CAIDAS.md).
Verifiqué las deducciones y escribí un programa independiente antes de
leer el de la nota. En la segunda vuelta comparé ambos recorridos y
reproduje ambos registros.

## 1. Cotas y colocación

El umbral $W\ge21$ usa $b\ge3$ en la rama $u\ge20$, y en la otra
rama $W\ge70$ está supuesto. Si $F<D$, el máximo de unitarios $i$
supera ocho porque $D\le2W$. Con $i\ge9$ la cota de incidencias de
[Tres caídas con unitarios y dobles](TRES_CAIDAS_CON_UNITARIOS_Y_DOBLES.md),
§6, fuerza $v=1$ y luego $i\ge15$. En particular $K=2d-1\ge11$ y
$F-W/2\ge(i-3)K/4+i/2+3/2$. Las dos cotas de $l$ se obtienen con las
dos estimaciones de $F$ y la desigualdad estricta $F<D$.
En (3), al sustituir $i=15$ queda a lo sumo $k+2K+9/2$.
Al descontar $p$ piezas el valor de $M'$ es exactamente
$M+8p-\lfloor k/3\rfloor$. Con la definición de $J_0$ se conserva el
margen de (4). Para $K\ge104$ las diferencias de las cotas respectivas
en (4), en el sentido favorable, son
$$
 \frac{83}{576}K^2-\frac{25}8 K-44,\qquad
 \frac{41}{288}K^2-\frac{15}4 K-\frac{211}8 .
$$
Las dos son positivas y crecientes desde 104.

En el §3 cada franja de cuatro columnas da tantas unidades de $C$
como cuadrados alineados ocupa. Para $j$ impar y $j\ge3$, tras reservar
las columnas extremas de la fórmula quedan $j-2$ copias de $0123$.
Las edades de una de esas columnas no se acortan junto a otra igual.
Las tres columnas finales dan las edades indicadas y mantienen la
protección. La primera franja tiene altura par al menos seis, suficiente
para absorber el gasto de dos unidades de $C$ por encima del doble
cuando la última toma uno. En el método mixto, las piezas de ocho por
ocho cubren ese sobrecosto. En la demostración de (8) el defecto de
altura de dos filas no se acumula. Si se ha heredado un límite activo,
este es múltiplo de ocho y su diferencia con el nivel de base también,
luego la capacidad de la franja no crea otro defecto. Al terminar
quedan al menos $k-12j$ plazas. Si se usan las alturas garantizadas
para la colocación explícita se verifica que entren todas las piezas
antes de aplicar la cuenta adicional.

Para $W\ge21K$ las desigualdades $3M\ge D$ y $8(C-q)\le k$ permiten
$p=\lceil k/9\rceil$. Con $K\ge8$ vale
$\lfloor K/8\rfloor\ge K/15$. Para $C<19p$ se usa $M\le F$ y basta
sustituir el menor $B$, pues $K/2>2$. Con $K=6,7$ se tiene $v\ge5$ por
$d\ge6$. Las dos disposiciones finitas conservan un máximo a la derecha.
Para la segunda, dado $x,y$, la factibilidad de las longitudes restantes
equivale a que quepan entre $y-x+1$ y $B$ por parte, condición que
también contempla $y=K$. De ahí el límite de altura usado en el programa.

## 2. El recorrido finito

El máximo de los unitarios por recta es al menos dos. En la función afín
de $x$ para $f_*$ el coeficiente después de multiplicar por cuatro es
$i-1-2(u_0-i)$. A partir de $i=u_0-1$ basta usar un solo exterior unitario
y el límite crece con $i,x$. La cota de $k$ se sigue eliminando $F$
mediante $F=M+k+2S$ y luego usando $m=0$, $s=u_0-3-K$ y $C\ge2k$.

En las incidencias sobre la recta máxima, las dos sumas para $m$
cuentan parejas mixtas ordinarias de clases disjuntas. Para $c$ la
pérdida al agrupar las parejas entre los dobles de dentro y fuera se
cobra a lo sumo una vez por pareja exterior. En la desigualdad local
para $s$, con $I>5$ basta $(I-1)(I-5)\le(j'-1)(w-5)$. Sin unitarios
el único gasto negativo es de cinco para masas de al menos seis.
Para la última cota de $f$, si $I>0$ y $w\ge5$ la diferencia se reduce
a $I-1+2J(J-2)$, no negativa incluso para $J=1$ pues entonces $I\ge3$.
Si $I=0$ se usa $J\ge3$ y el costo de corte. Al sumar, la diferencia
entre $m_{\ge5}-1$ y $k$ es $\delta\ge0$, con el signo favorable.
Finalmente $H\le H_+-K+\delta$ y $C\ge2k+\delta$ implican
$15k+3m+x\le2(H_+-K)$, como requiere el último filtro.

## 3. Control

El [programa independiente](revision_franjas_para_tres_caidas/prueba.cpp)
comprueba las franjas con $2\le j\le500$ por sombras desde marcas
internas y desde franjas exteriores marcadas. En los 23 406 pares de
(4) por debajo de $K=104$, los márgenes mínimos son 118 y 43.
Para $F\ge D$ recorre primero $W$, después $K$ y luego $k$. En la
segunda disposición obtiene la cota de altura buscando el extremo
desde el más lejano. Usa (6) sin divisiones y combina los dos techos
anidados de (7) sobre $C-q$ en una división con denominador 24.

El resultado coincide en las 137 685 053 ternas y en las 7 075 que
necesitan desglosar la recta máxima. De las 600 754 opciones compatibles
con los filtros del desglose, 1 032 precisan el segundo orden y todas
se resuelven. Se reproduce el [registro](revision_franjas_para_tres_caidas/prueba.log)
con C++17 y las aserciones activas.

~~~sh
cd revision_franjas_para_tres_caidas
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba | diff - prueba.log
~~~
