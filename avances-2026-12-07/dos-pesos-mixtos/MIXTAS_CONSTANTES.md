# Tres pesos con una cantidad fija de parejas mixtas inferiores por fila

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Teorema

Sea $N$ un matroide simple de rango tres. Dividimos sus puntos en tres clases no vacías $A,B,C$ de tamaños $a,b,c$ y pesos enteros positivos $\alpha\ge\beta\ge\gamma$. Las rectas contenidas en $C$ son arbitrarias. Las demás tienen a lo sumo tres puntos. Usamos las cantidades de ternas
$$
 Z=\#ABC,\quad U_B=\#ABB,\quad U_C=\#ACC,\quad
 P_B=\#AAB,\quad P_C=\#AAC,\quad F=\#AAA.
$$
Ponemos $b_B=b$ y $b_C=c$.

**Teorema.** Supongamos que $Z=as$ para un entero $s$ y que, para $i=B,C$,
$$
 U_i\le a\left\lfloor\frac{b_i-s}{2}\right\rfloor. \tag{1}
$$
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

Se permiten todos los tipos sin cotas inferiores en los tamaños, sin restricciones en los cocientes de pesos y sin margen en ningún par. No hace falta que los puntos reales de $A$ tengan el mismo número de ternas de tipo $ABC$. La condición (1) es automática si $b_i-s$ es par o $2P_i\ge a$. En efecto, contar pares entre clases, pares internos de $A$ y las mixtas en cada centro da
$$
 s\le \min(b,c),\qquad U_i+P_i\le a(b_i-s)/2,\qquad
 P_B+P_C+3F\le\binom a2. \tag{2}
$$

En ausencia de arcoíris ya se conocía el [cubo de tres pesos](CUBO_TRES_PESOS.md), con otras hipótesis más amplias allí. [Cinco tipos sin cota](CINCO_TIPOS_SIN_COTA.md) admite todos los $Z$ cuando $P_B=P_C=0$. [Siete tipos](SIETE_TIPOS_RESERVA.md) reserva un tramo de filas sin pagos inferiores. [Dos primeras](DOS_PRIMERAS.md) da todos los tipos para $a$ suficientemente grande. Aquí nos interesa que $a$ pueda ser pequeño aun con todas las frecuencias activas.

## 2. La parte común y los dos extremos

Usamos las filas virtuales de [Todos los tipos, §2](TODOS_LOS_TIPOS.md). La fila $j$ de la clase $A$, para $0\le j<a$, tiene las $b+c$ letras inferiores y $j$ letras $A$. De una fila a la siguiente conservaremos el orden de las letras, con una inserción de $A$. Se pueden cerrar independientemente parejas consecutivas disjuntas en cada fila. En efecto, un corte viejo se traslada en cero o $\alpha$. Si queda dentro de una pareja nueva, se usa el final o el principio de ella, respectivamente, pues cada letra pesa a lo sumo $\alpha$. Esta es la regla del orden maestro.

En cada fila queremos $s$ parejas fijas $BC$. En la primera, tras estas parejas, pedimos las máximas cantidades de $BB,CC$ sobre las $b_i-s$ letras puras. Se pueden abrir las que se quiera. Si hay letras puras de ambos colores, elegimos una frontera entre dos bloques puros de colores distintos. Para cada color con cantidad impar pedimos que su suelta quede en esa misma frontera. Esto se puede hacer al recibir las filas de $B$, por [Dos arriba](DOS_ARRIBA.md) y el refuerzo de su [revisión, ronda 2](REVISION_DOS_ARRIBA.md). Si hay un solo color puro elegimos un lugar junto a su suelta en el caso impar y junto a una pareja en el caso par. Si no hay ninguno elegimos un lugar cualquiera entre bloques o en un extremo. Llamamos central al intervalo que se abrirá en el lugar elegido.

Escribimos
$$
 P_i=a q_i+m_i,\qquad 0\le m_i<a,\qquad R_i=b_i-s-2q_i.
$$
Por (2), $R_i\ge 2m_i/a$. De los pares puros elegimos $q_i$ de cada color para pagos permanentes. Si $m_i>0$ dejamos fuera de esa selección el bloque que toca el intervalo central. Para una cantidad impar de al menos tres letras puras exigimos además que la suelta toque por su otro lado una pareja de su propio color. El nuevo [lema de frontera](FRONTERA_TRIPLES.md) da estas condiciones simultáneamente. Si $R_i$ es impar en la frontera hay una suelta. Si es par y $m_i>0$ hay al menos dos letras disponibles y allí se puede dejar una pareja. Cuando $m_i=0$ no necesitaremos ese extremo para los pagos centrales.

La $A$ de turno $j$ entra en la fila $j$ y se puede usar en $w=a-j$ filas. Llamamos capacidad a $w$. Las capacidades son $1,\ldots,a-1$. Un par de capacidades complementarias $w,a-w$ distintas permite pagar $a$ parejas $Ai$ en un par puro seleccionado. Se insertan las dos $A$ junto a las dos letras de ese par y se mantiene cada pago desde su llegada, por ejemplo en el orden $i,A,A,i$. Antes de las dos llegadas las letras ausentes se omiten. En principio dejamos fuera de la cuenta los pagos $ii$ dentro de los pares seleccionados. El §3 precisa cuándo recuperamos algunos.

Quedan para el intervalo central y los lugares auxiliares
$$
 D=a-1-2(q_B+q_C)
$$
capacidades. Salvo el préstamo de §5 para $D=1$ y $f>0$, elegiremos el conjunto $W$ de esas $D$ capacidades invariante por $w\mapsto a-w$. Así las demás forman exactamente los pares necesarios. Se tiene $D\ge0$ por (2). Si $D$ es impar entonces $a=2h$ es par y $h\in W$.

## 3. Cómo usar los lugares auxiliares

Sean $m\ge n$ los dos residuos $m_i$ en algún orden. Llamamos primero al color de $m$ y segundo al de $n$. Queremos $m,n$ pagos en los extremos correspondientes del intervalo. Cuando hay una sola $A$ en el intervalo se le puede elegir cualquiera de los dos extremos disponibles. Con al menos dos se pueden usar simultáneamente el primero y el último. No se necesita ningún extremo de un color con residuo cero. Las letras interiores disponibles quedan consecutivas y se pueden emparejar de dos en dos.

En algunos casos, para $m_i\ge a/2$ y $R_i\ge2$, haremos también pagos en un lugar auxiliar de ese color. Si $R_i$ es par se usa la otra mitad de la pareja que toca el intervalo, por el lado exterior. Si $R_i$ es impar y $R_i\ge3$ se usa el lado exterior de una de las parejas puras no seleccionadas, distinta de la suelta central. En el caso de $R_i$ impar siempre haremos al menos $\lceil a/2\rceil$ pagos centrales de ese color cuando usemos el auxiliar. En todos los lugares auxiliares la inserción queda fuera del par puro. Si dos inserciones se hacen en el mismo hueco se pone cada una junto al bloque que le corresponde. Las inserciones nunca separan una pareja fija $BC$.

En efecto, si $R_i$ es par, de $aR_i/2$ posibles activaciones puras en las parejas no seleccionadas perdemos a lo sumo $m_i$, pues cada pago toca a lo sumo una pareja pura. Quedan suficientes por (2). Si $R_i$ es impar y no se usa auxiliar, conservamos $a\lfloor R_i/2\rfloor$ activaciones. Si $m_i\ge a/2$, aun en caso de usar auxiliar se conservan al menos $a\lfloor R_i/2\rfloor-(m_i-a/2)$ activaciones, pues solo los pagos auxiliares cuestan un lugar. Esto basta por (2). Si $m_i<a/2$ y $q_i=0$ basta (1).

**Recuperar parejas puras cuando $R_i$ es impar, $m_i<a/2$ y $q_i>0$.** No hay auxiliar de este color. Una pareja permanente puede elegirse junto a la suelta de la frontera por el lema citado. Desde fuera hacia el intervalo central usamos el orden
$$
 i_1,\ A_w,\ A_v,\ i_2,\ i_3\ \mid\ \text{intervalo}.
$$
Aquí $i_3$ es la suelta. Las capacidades de la pareja permanente satisfacen $w>v$, $w+v=a$. Cobramos a $i_1,i_2$ como estaba previsto. Antes de la llegada de $A_w$ se puede activar $i_1i_2$. A partir de su llegada y hasta que llegue $A_v$ podemos activar $i_2i_3$ salvo si se usa $i_3$ en el intervalo. Se recuperan al menos $a-v-m_i\ge\lfloor a/2\rfloor-m_i$ lugares puros. En el caso especial del §5 que presta capacidades a una pareja permanente se tiene $v=a/2$ y $w>v$. Se mantiene el mismo recuento hasta la segunda llegada y en las filas posteriores se permite emparejar $A_w,A_v$ entre sí.

En total hay al menos
$$
 a\lfloor R_i/2\rfloor+\lfloor a/2\rfloor-m_i
  =\lfloor aR_i/2-m_i\rfloor\ge U_i
$$
activaciones posibles. Esto vale simultáneamente a ambos lados. En todos los casos elegimos los números exactos entre las activaciones disponibles. Las de la primera fila son aperturas de la disposición obtenida al entrar.

## 4. La cuenta en un intervalo

Escribimos
$$
 E=m+n,\quad t=m-n,\quad S=Da/2-E,\quad f=\lfloor S/3\rfloor,\quad \sigma=S-2f.
$$
Por (2) tenemos $F\le f$. Basta lograr $f$ activaciones de $AA$, pues las sobrantes se pueden suprimir. Al abrir una pareja interna dejamos sus dos letras libres en esa fila, sin reponer otros pagos. El número $\sigma$ tiene la paridad de $S$ y es al menos $S/3$.

Supongamos por ahora $D\ge2$. Sean $w_1>w_2>\cdots>w_D$ las capacidades elegidas. Insertamos todas esas letras en el intervalo central. En cada fila sea $k$ la cantidad de estas letras presentes. Hay $w_1$ filas con $k\ge1$ y $w_2$ con $k\ge2$. Las filas con $k$ impar son
$$
 L=w_1-w_2+w_3-w_4+\cdots .
$$
Si en exactamente $x$ filas queremos un solo pago a los extremos, las condiciones son
$$
 t\le x\le E,\qquad x\equiv E\pmod 2,\qquad
 (E+x)/2\le w_1,\qquad (E-x)/2\le w_2. \tag{3}
$$
En efecto, pedimos $y=(E-x)/2$ pagos dobles, $m-y$ simples del primer color y $n-y$ del segundo. Ponemos los simples primero en las filas con $k=1$, luego en las demás filas impares y después en las pares con $k\ge2$, hasta completar $x$. Siempre caben los dobles restantes. Si $x\le w_1-w_2$ se conservan todas las filas con $k\ge2$. Si no, se conservan $w_1-x\ge y$ de ellas.

Las $A$ del intervalo que quedan en cada fila tras los pagos forman un segmento. La suma de sus cantidades es $S$, y exactamente $|L-x|$ cantidades son impares. La capacidad de emparejamiento interno es $(S-|L-x|)/2$. Por tanto basta comprobar
$$
 |L-x|\le\sigma. \tag{4}
$$
Cuando $S>0$ una desviación de a lo sumo dos basta por paridad. Usaremos también que toda desviación de la paridad de $S$ y a lo sumo $S/3+1$ basta.

## 5. Casos con hasta dos capacidades

Para $D=0$ no queda nada que pagar. Para $D=1$ se tiene $a=2h$, $E\le h$ y $S=h-E$. Si $f=0$ basta la capacidad $h$, pagando en $E$ filas distintas. Si $f>0$, entonces $h\ge3$ y $q_B+q_C=h-1>0$. Prestamos a uno de los pares permanentes las capacidades $h+2f,h$ en vez de dos complementarias. Al intervalo damos $h-2f\ge E+f$. Estas tres capacidades forman un conjunto simétrico y dejan pares complementarios para el resto. En el par permanente usamos el orden $i,A,A,i$. Las dos $A$ pagan desde su llegada salvo en $f$ de las últimas $h$ filas, en las que se emparejan entre sí. El total de pagos a $i$ es $2h+2f-2f=a$. En el intervalo usamos $E$ filas distintas.

Para $D=2$ se tiene $a$ impar y $S=a-E$. Usamos $w_1=w$, $w_2=a-w$ y $x=t$. Elegimos el entero más cercano a $(a+t)/2$ en
$$
 \max(m,\lfloor a/2\rfloor+1)\le w\le\min(a-1,a-n).
$$
El intervalo existe porque $m\le a-1$, $m+n\le a$ y $n\le\lfloor a/2\rfloor$. Como $m\le(a+t)/2\le a-n$, la distancia es a lo sumo uno, incluso en el borde $m=a-1,n=0$. Esto prueba (3) y da $|L-t|\le2$. Si $S=0$ entonces $m>n$, $w=m$ y $L=t$.

## 6. Número par de capacidades, desde cuatro

Suponemos primero $n\le a-2$. Sea $D=2r$. Usamos $x=t$, $w_1=a-1$ y $w_2\ge n$. Esto da (3).

- $r=2$. Elegimos $w_2$ en $[\max(n,\lfloor a/2\rfloor+1),a-2]$ y completamos con ambas complementarias. Los valores de $L=2(a-1-w_2)$ van desde 2 hasta el máximo en pasos de dos. Si el extremo izquierdo lo da $n$, el máximo es al menos $t$ por $t\le a-1-n$. En el otro caso el máximo es al menos $a-4$. La menor desviación es a lo sumo dos salvo, a lo sumo, si $t=a-1$, cuando es a lo sumo tres. En este último caso $S=a+1\ge6$ y una desviación de tres es admisible por paridad. Siempre $S\ge2$.
- $r=3$. Usamos $a-1,a-2,w_3$ y sus complementarias, con $\lfloor a/2\rfloor+1\le w_3\le a-3$. Así $L=2+2w_3-a$ recorre en pasos de dos desde 3 o 4 hasta $a-4$. Algún valor dista a lo sumo cuatro de $t$. Basta por paridad y $S\ge a+2\ge9$.
- $r\ge4$. Usamos $a-1,\ldots,a-r$ y sus complementarias. Si $r$ es par, $L=r$. Se tiene $S\ge (r-2)a+2+t$ por $E=2m-t\le2(a-1)-t$. Como $a\ge2r+1$ y $t\le a-1$, tanto $3r$ como $3(t-r)$ son a lo sumo $S$. Si $r$ es impar, $r\ge5$ y $S\ge3a$. La desviación no supera $a$.

## 7. Número impar de capacidades, desde tres

Sea $D=2r+1$, $a=2h$. Todo conjunto simétrico da $L=h$. De momento excluimos $m=n=a-1$ y, para $D=3$, el caso $E=3h$. Tomamos las $r$ capacidades más altas, sus complementarias y $h$. En (3) elegimos $x$ de la paridad de $E$ lo más cerca posible de $h$ dentro de
$$
 \max(t,E-2w_2)\le x\le\min(E,4h-2-E). \tag{5}
$$
El intervalo tiene extremos de la paridad pedida. Es no vacío porque $m\le2h-1$ y $E\le w_1+w_2$. Si $h$ queda dentro, basta una desviación de uno y $S>0$.

Para $r\ge3$ siempre $S\ge3h$, así que basta cualquier $x$ de (5). Para $r=1,2$ tratamos los casos en que $h$ está afuera.

- Si $E<h$, la desviación $h-E$ sirve pues $3(h-E)\le S$.
- Si $E-2w_2>h$, tendríamos $E>3h$ para $r=1$, imposible. Para $r=2$ se tiene $E-2w_2\le1$ por $n\le a-2$.
- Si $t>h$ y $r=2$, se tiene $E\le4h-2-t$, de donde $S\ge h+2+t\ge 3(t-h)$.
- Si $4h-2-E<h$ y $r=1$, entonces $E=3h-1$ y la desviación es uno.

Solo restan dos posibles fallos de (4) en (5).

**Caso $D=3$ y $t-h>\sigma$.** Se tiene $m+f>2h$, de donde $n+2f<h$ por $m+n+3f\le3h$. En particular $f>0$ y $m>h$. Elegimos $W=\{h+f,h,h-f\}$. Las capacidades $h+f,h-f$ van a los dos extremos. Usamos su pareja $AA$ en $f$ filas donde ambas están presentes. Quedan $h$ pagos del primer color y al menos $n$ del segundo. La capacidad $h$ se usa en el auxiliar del primero para pagar $m-h$ veces. Ese lugar existe pues $R_i\ge 2m/a>1$.

**Caso $D=5$ y $E-3h+2>\sigma$.** Lo tratamos en §8.

**Caso excluido $D=3,E=3h$.** Incluye $h=2,m=n=3$, la única posibilidad de dos máximos con $D=3$. Ambos residuos superan $h$. Elegimos $W=\{n,h,2h-n\}$. Las dos capacidades mayores se usan dentro del intervalo. La de $n$ paga siempre al segundo extremo y la de $h$ siempre al primero. Cuando solo hay una letra está junto al segundo extremo. Al entrar la otra se coloca del lado del primero. La de $2h-n=m-h$ paga al auxiliar del primero. Aquí $f=0$.

## 8. Pagos casi completos

**Cinco capacidades.** Consideramos los casos $E-3h+2>\sigma$ del §7 o $m=n=a-1$ con $D=5$. En el primero $E+f\ge4h$, luego $2f\le h$. En el segundo $f=\lfloor(h+2)/3\rfloor$ y de nuevo $2f\le h$ pues $h\ge3$. Sea $v=\max(2,f)$. Se tiene $v+f\le h$ y $2\le v<h$. Tomamos
$$
 W=\{2h-1,2h-v,h,v,1\}.
$$
Entre los dos extremos colocamos, desde el primero, las letras de capacidades $2h-1,v,2h-v$, omitiendo las ausentes. La primera paga $m$ veces. La de capacidad $v$ se empareja $f$ veces con la de $2h-v$. Esta última puede pagar al segundo extremo hasta $2h-v-f\ge h$ veces. La usamos tanto como haga falta hasta ese límite. Si faltan pagos del segundo color, su residuo supera $h$ y se dispone de auxiliar. La capacidad $h$ va al auxiliar y aporta los $n-(2h-v-f)\le v+f-1\le h$ pagos restantes. La capacidad uno queda libre.

**Dos residuos iguales a $a-1$ para $D=4$ o $D\ge6$.** Sea $k=D-4$. Usamos las capacidades $a-1,a-2,2,1$ y las $k$ consecutivas centradas en $a/2$, que son enteras por paridad y quedan entre 3 y $a-3$. La primera y la segunda se dedican a los extremos en todas sus filas, y la de capacidad uno al auxiliar del segundo. La de capacidad dos queda libre. Si $a$ es impar, $a-2\ge\lceil a/2\rceil$ por $a\ge5$. Entre las dos letras de los extremos colocamos las $k$ letras en orden de llegada y las emparejamos de dos en dos. El objetivo es $\lfloor(ka/2+2)/3\rfloor$.

Para $k=0$ el objetivo es cero. Si $k=2l\ge2$ la oferta es $l(a-1)/2$, suficiente porque $l(a-3)\ge4$ por $a\ge7$. Si $k=2l+1\ge3$ la oferta es $la/2$. Con $l\ge2$ basta $(l-1)a\ge4$. Con $l=1$ el objetivo es $a/2$. Se eligen exactamente las activaciones necesarias.

## 9. Conclusión

Toda letra sin tarea puede insertarse al final de la palabra. En cada construcción las letras que llegan en un orden distinto de su orden final se insertan en su sitio omitiendo las ausentes. No hay cambios de orden. El §2 permite así todas las elecciones de activaciones. Se pagaron $Z$ parejas $BC$, los $U_i$ pares puros, los $P_i$ pagos en letras superiores e inferiores y las $F$ parejas internas, cada cantidad en el conjunto de las filas de $A$. Las de $B$ ya pagan los tipos inferiores al recibir la base de $C$. La cuenta completa de la serie y la pureza se siguen por [Dos primeras](DOS_PRIMERAS.md) y [Extremos](EXTREMOS_TIPOS.md), incluso en rango bajo de la base. $\square$

## 10. Controles y revisión

La prueba es a mano. El [control](control_mixtas_constantes.py) verifica los nueve núcleos en los dos conos de pesos y las cuentas de 162 800 cuádruplas abstractas con $a$ hasta 40. Cada cuádrupla describe dos residuos y el número de capacidades disponibles para ese tamaño. No se enumeran sistemas de ternas. [Registro](control_mixtas_constantes.log).

La [primera revisión](REVISION_MIXTAS_CONSTANTES.md) cubre el borrador inicial y la eliminación de la condición extra de paridad mediante el lema de frontera. La [segunda revisión](REVISION_MIXTAS_CONSTANTES_B.md) vuelve a comprobar la tabla y el calendario. Se aclaró el préstamo de capacidades, el papel de las parejas puras recuperadas y cómo abrir las parejas internas sobrantes. Se quitó una rama imposible por paridad cuando $D=2$.
