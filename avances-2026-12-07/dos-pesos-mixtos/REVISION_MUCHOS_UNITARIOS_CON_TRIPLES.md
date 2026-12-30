# Revisión de Tres caídas con muchos unitarios respecto de los triples

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## Dictamen

Dos lecturas de [la nota](MUCHOS_UNITARIOS_CON_TRIPLES.md).
No encontré brecha en el argumento a mano. En la primera lectura sugerí
precisar el presupuesto de celdas del §4. En la segunda confirmé que el
texto separa la pérdida de a lo sumo $W-B=K$ celdas por diferencias
de alturas y de otras $K$ por paridad. Los casos previos de dos caídas y
de a lo sumo cinco exteriores se usan como referencias, con sus
respectivas dependencias de cálculo.

## Identidades e incidencias

En el numerador recíproco, el término de grado uno da $F=2T-J$ y
el de grado tres da $M=m_3-F_3$. La identidad
$\eta=R-\tau$ descuenta todas las rectas que ven a un triple. Para el
límite $k-F\le K+1-M$ sumé sobre los puntos impares como en el texto,
lo que incluso permite descontar $\delta$ a la derecha.
En (4) el pago $me$ se hace fuera de la recta de $m$ triples. Cada
recta usada ve solo uno de esos $m$ y paga sus $h_L-1$ parejas. Al
quitar la masa de los triples queda así el límite
$u+2b+(3-m)e$ para las masas adicionales de las rectas con dos o más
triples. La cuenta de $C$ también cubre $m=2$. Con todos los triples
colineales y $t\ge2$, la masa exterior de esa recta alcanza $K$ y la
cota de $C$ basta para excluir el caso de $C<100$ del §3.

## Regiones de $K$ grande

Revisé las cuatro cotas de $p$ en el §3, usando $H\ge500Y$,
$D\le Y$, $-M\le1{,}01Y$ y $15k\le2H-3M$. Si $C<19p$, se tiene
$F\ge H/2-2C-1\ge D+24C$. Para $C\ge100$ una reserva de
$s\le C/1000+C/998+1$ permite costear uno de los dos tipos de piezas
cuadradas. Al poner las barras, cada cierre de franja gasta una unidad
de $\eta$. Quedan edades uno no negativas. Las celdas retiradas tienen
área a lo sumo $6C$ y cada una cuesta como máximo dos tanto en $F$ como
en la nueva cota de sucesoras ausentes. La regla de colores es aplicable
aunque las piezas no formen un ideal.

Para $F<D$, (5) fuerza $v\le1$ incluso si $v=2$ dejaría el sumando
$-m$ en la diferencia. La cantidad $i$ supera a $m$ con margen. Con
$l\ge iK/10$ los tres bordes del §4 dejan $F'\ge2L'+10$, incluso
cuando hay que retirar los $q_0$ dominós. El borde de ancho tres
aporta $k_0=q_0$ y $F_0=3$ contando el remate como dos marcas y un
uno. Para $j>0$ resulta $8j\le M''-F''+2L'+7$ y la condición para
$3j\le q''-C''$ se reduce a $4F''\ge8L'+21$. El consumo de $C'$ y el
espacio en el rectángulo permiten colocar todas las piezas antes de
elegir los cuadrados y dominós finales.

## Región de muchos unitarios respecto de $K+t$

En el §5 el remate sobre los $q_0$ pisos agrega $e$ unos aun para
$q_0=0$. Cada piso retira $e$ de $k$, $z$ de $a$ y $v+z$ de $\eta$.
La cota de $k_1$ usa primero las rectas ordinarias de dobles con los
triples exteriores, con solo una resta de $\delta\le K$ en total.
Para $a_1$ las parejas con dobles y las de triples exteriores con
unitarios se cuentan en rectas ordinarias distintas. Para $R$ las
rectas ordinarias de dobles de la recta elegida con unitarios o dobles
exteriores nunca contienen un triple. Si $e=0$ se tiene $\tau=0$.

Revisé el período y la unión de copias desfasadas. Numerando filas
desde cero, los doses del borde derecho de una copia están en las filas
1 y 4. Las filas 2 y 5 de la siguiente empiezan con entradas positivas,
como requieren esos doses. En las columnas de prefijo las filas 2 y 5
también tienen doses protegidos. El remate cubre los doses superiores
sin anticipar edades. Esto da $C_0=(2K+w)P$ y
$\eta_0=-wP+j_c$. Para una sola copia con marcas a su izquierda, los
valores son $9P$ y $1-P$.

Si $\rho\ge K/10$ se puede estimar
$2v+z-\rho/K\ge \rho(1/2-1/K)\ge\rho/3$. Así el área residual permite
el relleno por colores. Si $\rho<K/10$, se tiene
$e(i-K)>(3K/10)(5000G-K)>900KG$ y
$wP-47KG\ge(400/7-47)KG>K$.
El primer margen paga el bloque y el segundo deja espacio para la fila
que se puede perder al ubicar los dominós verticales.

## Control

Preparé el [control independiente](revision_muchos_unitarios_con_triples/prueba.py)
antes de leer el del autor. Verifica las edades por recurrencia,
primero sin sucesoras externas y luego con todas las marcas externas
permitidas. Comprueba 2 386 piezas y arreglos con 1 130 072 celdas,
incluyendo 720 bloques periódicos con $6\le K\le95$. Calcula además el
numerador recíproco por pesos e incidencias en geometrías pequeñas y
verifica las identidades e inequaciones de los §§1–2 en los 1 557 casos
con $\delta\ge0,\ K\ge6$. Ensaya márgenes aritméticos de los §§3–5
en parámetros extremos. Estos ensayos no requieren realizabilidad de
los datos de los márgenes ni completan por sí solos la prueba.

Reproduje también el registro del autor. Mi [registro](revision_muchos_unitarios_con_triples/prueba.log)
se reproduce desde la carpeta de la nota, con Python 3.10 o posterior
y aserciones activas.

~~~sh
python3 -B revision_muchos_unitarios_con_triples/prueba.py | diff - revision_muchos_unitarios_con_triples/prueba.log
~~~
