# Revisión de las rondas y torres de Tres colas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y primera revisión a mano

Revisé los §§1 a 5 de [Tres colas](TRES_COLAS.md), incluidas las
aplicaciones de [Torres](TORRE_POR_CORRIDAS.md), [Dos colas](DOS_COLAS.md)
y [Dos prefijos](PREFIJOS_DOBLES.md). La justificación numérica de (11) y
(12) y la recuperación mediante paridad pertenecen a otra revisión.

La cuenta por parejas para (3) omite los cruces entre rayos del mismo centro.
Las dos rectas de $S$ activas en el primer fallo dan la mejora $2(e+1-v)$.
Para (8) se pueden elegir cuatro rectas distintas incluida la final aunque
haya que sustituir la de $P$ por otra de $S$. Restando incluso los seis
cruces posibles queda la cota publicada.

En el lema de capacidad se comparan todas las filas con tres lotes
auxiliares además de las colas simples. Si $a=0$, un pedido de cada lote
cubre la duplicación de cada primera etiqueta positiva. Para $x\le K-3$
basta la cuenta total. Para $x\ge K-2$ y $x\le h_{a+1}+1$, el índice
$i\ge e$ de un pago de esa altura de las dos primeras colas requiere
dos rayos, de modo que $2i\le y$. Para $i<e$ se tiene directamente.
El último pago de la tercera queda por debajo del umbral. Quedan, con
los auxiliares, a lo sumo $y+u+2$ pedidos. Para $x>h_{a+1}+1$, si
$y=a$ se cuentan hasta $s+a+2\le K+y$, y si $y<a$ basta
$a+w+3\le K$ por $a<s$. El intercambio de la menor fila suficiente
mantiene estas garantías para los auxiliares aún pendientes.

Las salidas de la primera ronda pueden usar las propias $f_i$.
Para la segunda quedan $a+1$ filas mayores que $h_{a+1}$ incluso
si la primera retiró sus mayores filas posibles. El descenso unitario
de $h$ y la falta de repeticiones por debajo de $k$ garantizan
$f'_i\ge h_i$. La compresión desde $l$ usa solo $l+1$ filas y
conserva el orden en el enlace. En ambas paredes el exceso de una etapa
de ajuste respecto de los pagos de la lista de rayos baja lo necesario
hasta anularse. La fórmula de corridas de Torres da tanto cobertura como
coincidencia de los defectos. Las etapas completas forman el tramo final.

Para (9) los retiros regulares son prefijos de las mayores filas libres.
Si se posponen, no pueden abaratar una salida posterior, que por hipótesis
tenía ya una fila suficiente. Las listas de reservas no repiten un valor
dentro de la misma cadena. La espera (10) cuenta el coste exacto.
En las rondas ordinarias cada pago inferior a $k$ en $i$ deja la cota
$i+d$ sobre la cantidad de filas antes de pagar, también para la ronda
comprimida desde $l$. Las pérdidas en diferencias son por tanto las
indicadas en §5. En (13), al descontar $f_i$ y $\nu_i$ se absorben
$U_{i+1}(P)$ y $h_{a+1}$. Para el conteo de costes, una reserva cargada
al comprimir desde $l$ tenía a lo sumo $l$ filas mayores todavía libres,
todas retiradas en esa misma ronda. Las demás se rigen por el argumento
de Dos colas con $l$ niveles. Esto prueba la terminación suponiendo los
dos márgenes aritméticos indicados.

## 2. Control propio y segunda revisión

[Programa independiente](revision_tres_colas_a/afines.py) y
[registro](revision_tres_colas_a/afines.log). Python 3.12 con aserciones.
Usé tamaños de rectas realizables sobre los puntos del plano afín de orden
primo $q$ entre 11 y 97, en los órdenes del registro. Se reservan dos
direcciones para rayos de los centros. Cada recta utilizada puede acortarse
a cualquier subconjunto, completando las parejas sin cubrir con rectas de
dos puntos y los rayos faltantes con unitarios. Se mantiene una recta
completa fuera de esas direcciones. Cuando el máximo de los rayos es menor
que $q$ se conserva otra completa para la final. Hay lugar porque se usan
a lo sumo $q(q-2)+1$ rectas fuera de las dos direcciones disponibles
para los centros. Las pruebas usan la lista de tamaños.

En 1.355 perfiles que satisfacen las hipótesis del §1 se validaron el
emparejamiento de todos los pedidos auxiliares por orden de tamaño, las
reservas, los pagos y las dos torres ficha por ficha. Hubo cuatro casos
con $a=0$ y 1.092 con $l>0$. Se verificaron 6.368 rondas ordinarias.
En esta muestra no hubo rebajas. Las pruebas ilustran los argumentos
anteriores y no los sustituyen.

Tras terminar el programa propio leí los controles del autor, repetí los
tres registros y comprobé la versión final de los apartados indicados.
Sin objeciones pendientes dentro del alcance de esta revisión.
