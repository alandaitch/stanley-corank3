# Revisión de Centros de peso dos con pesos exteriores arbitrarios

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.
Revisión por otra instancia de la misma familia de modelos.

## 1. Primera lectura de CPDO1 y CPDO2

Revisé [la prueba candidata](CENTROS_DE_PESO_DOS.md) y preparé y
ejecuté mi propio cálculo antes de consultar los archivos de control
de su autor. No encontré objeciones.

### Selección de índices

Para cinco o menos exteriores se invoca el resultado asistido citado.
En las demás ramas se tienen al menos seis. La excepción de un peso
impar en RPDG2 se admite con $c=2$. Fuera de esta rama, si la masa es
impar hay al menos tres índices impares. Tras reservar dos posiciones
de mínimo y máximo aún se puede retirar una impar. Así hay al menos
cinco posiciones activas, con los mismos valores extremos.

Para mínimo uno, la distribución de RPC1 asigna masa entera a una
configuración. Cumple las dos restricciones de media porque no repite
índices ni usa el mínimo reservado. La holgura es de cuatro sobre $b$,
antes de descontar el margen $s\le2$. Si $b=1$, $W\ge5$ da igualmente
el ancho pedido.

Con mínimo $l\ge2$, el máximo es al menos tres porque hay impares.
Para $l=b$, el ancho de PDP1 es suficiente por $W\ge5l$ y la paridad.
En otro caso, la hipótesis de RPC2 para $c=l$ incluso impar se cumple
por $W\ge\max(8,2l+2,b+2)$. El cambio vive hasta $b$ y está en el
retículo indicado allí. Primero se elige el número suficiente de
productos altos y luego el de bajos. Ambos se pueden completar hasta
el mismo múltiplo $U$ de $M$ con bandas ordinarias independientes.
Los demás índices tienen $U/M$ bandas cada uno. La altura es
$U W/M=2U$ y los contactos de apilamiento se protegen por la fila
de edad a lo sumo uno. Así se justifica CPDO2 para todo $U$ suficientemente
grande en la progresión.

### Uso de RPC, §3

En la rama $l\ge2$, al expandir (3) desde el grado alto, para $j>b$
solo hay una corrección posible a $(w+d-1-j)_+$, la del peso $d$.
Da exactamente la truncación en $w$. Desde el grado bajo, el déficit
$2q_0-q_1$ de una recta vale la cantidad de unitarios. Entre los grupos
excepcionales solo puede haber uno y corresponde a $d=1$.

La construcción diagonal de RPC funciona para $l>2$. Para $d\ge2$,
el menor valor vertical de una marca es $d-1\ge1$. La primera abscisa
de marca está en uno o dos. Los triángulos de edades cero y uno son
internos y disjuntos. En la banda de altura $d+K$ quedan al menos dos
filas sobre cada grupo. El relleno tiene suma local mínima de marca
al menos $w+d-2$. Un grupo siguiente aporta suma aún mayor por el
desplazamiento horizontal. Las edades que no usan la diagonal inicial
son a lo sumo tres. Las bandas de $d=0,1$ solo necesitan ancho
$\max(2,w+d-2-b)$ cuando $w+d-2>b$. Quedan al menos dos columnas
a la izquierda y las bandas de altura dos para los déficits tienen
al menos dos columnas disponibles tras las tres primeras. Todos los
rellenos y la escalera admiten subdivisiones en dos y tres por lado.
La hipótesis que se necesitaba aquí era $b\ge3$, no la presencia efectiva
de un peso exterior dos.

### El residuo

Las capas simples conservan sus cuentas incluso si sus alturas son
uno o arbitrariamente grandes. Los cortes coinciden y por la protección
se requieren $b-1$ pasos o más desde su fila superior. Vale el mismo
argumento vertical en la columna apartada. Su borde derecho necesita
a lo sumo un paso, suficiente para protegerlo horizontalmente.

Las bandas excepcionales aciertan en las edades mayores que $b$. Sus
cuentas bajas están acotadas uniformemente porque las requeridas lo
están y la diferencia total de áreas es acotada. Aquí se usa que toda
recta excepcional está en un conjunto de tamaño acotado en función
de $K$, por unicidad de las parejas y por el número de grupos por
centro. Tomado $\lambda$ mayor que lo necesario y completados los
sobrantes, queda un residuo entero de área y déficit cero, con soporte
hasta $b$. Las $U$ copias por índice se cancelan, luego el conjunto
posible de residuos es finito, incluso variando los demás pesos de
centros. Es lícito aplicar CPDO2 simultáneamente y fijar después el
umbral de centros simples. Esto completa mi primera lectura de CPDO1.

## 2. Control y segunda vuelta

El [control independiente](revision_centros_de_peso_dos/prueba.py)
recorrió 46 618 listas de pesos ordenados entre uno y nueve con seis
a nueve exteriores. Para la rama sin unitarios construyó además 116
instancias dobles de incidencias, 48 con índice apartado. Se llega
hasta 231 en los pesos de centros. Por conveniencia se incluyen
también centros con grupos todos individuales entre las bandas
excepcionales. Se calcula el objetivo por convolución y las edades
por las dos sucesoras inmediatas. Se verificaron los mismos cambios
para $U=M$ y $U=3M$, su soporte, área y déficit. Se recorrieron
5 136 658 celdas. Es una prueba auxiliar hasta la entrada de CPDO2.

En segunda vuelta releí la prueba, confronté las dos formas de
calcular el objetivo y reproduje el registro del autor y
[el propio](revision_centros_de_peso_dos/prueba.log) con Python 3.12.
El autor usa dos sumas acumuladas del numerador y calcula la menor
suma de coordenadas alcanzable. Las cotas de los índices y las
cuentas del §6 coinciden con su registro. No tengo observaciones
pendientes. Para reproducir esta revisión con aserciones activas se usa

~~~sh
cd revision_centros_de_peso_dos
python3 -B prueba.py | diff - prueba.log
~~~
