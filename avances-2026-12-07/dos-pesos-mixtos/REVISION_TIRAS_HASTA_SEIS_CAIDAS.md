# Revisión de Tiras para el caso de hasta seis caídas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.
Revisó otra instancia de la misma familia de modelos.

## 1. Primera lectura

Revisé [TSCX1 y TSCX2](TIRAS_HASTA_SEIS_CAIDAS.md). Usé
el [certificado de piezas](piezas_tiras_hasta_seis_caidas.txt)
y completé mi propio control antes de consultar el programa y
el registro del autor.

### La reducción de TSCX2

Por EXCF1 con $k=6$ quedan acotados los exteriores de una recta
con la mayor cantidad de puntos, en cualquier sucesión de
contraejemplos con $m\to\infty$. Se puede pasar a una cantidad
fija y suponer que vale al menos seis por el resultado citado sobre
cinco exteriores.

La posición $r-6$ corresponde a $z=8$ en Diferencias.
La diferencia en esa posición no puede ser negativa porque entonces
también lo serían las seis siguientes. Con un punto de peso al menos
ocho se aplica (2) de Diferencias. Toda recta ajena a él tiene masa
a lo sumo ocho. La recta de centros tiene entonces que contenerlo
y cualquier otro punto aparece en alguna recta que lo evita, pues
el rango es tres. Las cotas del §1 se siguen de esas rectas.
Con pesos menores que ocho se aplica en cambio (1) de Diferencias
sin correcciones positivas. El descuento de la recta de centros deja
exceso total a lo sumo $K$. Las rectas que pasan por un exterior
máximo y un centro son distintas entre sí, así que hay a lo sumo
$K$ excepciones de peso $d$ con $d+b>8$.

Esto justifica fijar la lista exterior y disponer por subsucesión
de un peso $d\le8-b$ de multiplicidad divergente. Las aplicaciones
de PET1, CPDO1 y TEG1 tienen sus hipótesis. TEG1 incluso pide solo
una cota por el segundo mayor peso exterior.
La desigualdad $3\le d<b$ con $d+b\le8$ deja solo los pares
$(3,4),(3,5)$ y basta TSCX1. El umbral de $m$ es cualitativo.

### Las trece ternas y la reserva

Con $e\ge6$ y segundo mayor peso al menos cuatro se pueden tomar
los índices de mínimo y de los dos mayores distintos, aun con
empates. Las ternas de la nota son exactamente las posibles.
Cada período altera solo las dos primeras columnas de anchos
respectivos $u,b$. La fila superior contigua a la zona alterada
y la columna contigua a la derecha tienen edades ordinarias si
se deja el margen indicado. El máximo $B$ de estas edades permite
usar $B+1$ filas intactas como margen. La fila inferior restituida
basta para proteger la zona inferior. Los períodos se concatenan.

El grupo de cambios de suma cero y empates iniciales se parametriza
por las coordenadas $0,a,\ldots,B-1$, pues la coordenada $B$ sale
de la suma. Los menores de orden máximo de máximo común divisor
uno dan el grupo entero por los adjuntos y Bézout. En particular
hay rango completo. Si el cono no fuera todo el espacio, un
funcional de soporte no nulo podría llevarse hasta anularse en
un sistema de rango uno menos que la dimensión, como en TSX, §3.
Esto contradice el control de los signos. El paso del cono y el
grupo al monoide por racionalidad y eliminación de denominadores
es correcto.

### Casos de separación uno y dos

En (2), para $j>B$, la contribución de los pesos exteriores
individuales al desarrollar desde las potencias altas es nula.
El único descuento posible es $(d-j-1)_+$. Se obtiene la fórmula.
Los déficits se leen desde el extremo opuesto del numerador.
En separación uno se usan las bandas de centros no simples y
rectas libres de PET, §5, con las cuentas altas válidas ya para
$j\ge b$. La reserva unitaria de otros pasos de PET no es necesaria.
En separación dos se cumple $B\ge\max(3,b)$ como pide el argumento
de RPC, §3. Los rellenos de dos y tres por lado y las bandas de
déficit están disponibles para los anchos de esta rama.

## 2. Auditoría de la separación tres y del cierre

Encontré en primera vuelta un problema en el alto de la banda
para $d<3$. Con pesos $3,3,3,4,4,4$, un grupo de todos los
exteriores y $d=2$ se tiene $l=K=21$, $B=5$, $V=16$.
Quedan cinco columnas a la izquierda y se proponía altura 41.
La construcción citada para ese ancho con $B=5$ usa alturas
múltiplos de cuatro. El autor cambió la altura en esa rama a
$4\lceil(K+20)/4\rceil$. Verifiqué la corrección.

Los demás rellenos usan pares de alturas $(3,4)$ o $(3,5)$, que
generan todos los enteros desde ocho. En ancho cinco como peso
exterior necesariamente $B=6$, de modo que admite tres y cuatro.
Todo ancho al menos seis se descompone en tres y cuatro. Al
engrosar la escalera por debajo se evita la cuestión de los
cuadrados de cuatro por cuatro con edad máxima cinco.

En cada grupo de peso $w$ para $d\ge3$, una primera marca de
abscisa local $x$ tiene ordenada $l-x\ge d-1$. Su triángulo
inicial es interno a la columna. La marca más próxima de un
relleno superior gana al menos tres en ordenada y pierde a lo
sumo dos en abscisa frente al extremo derecho. Al avanzar a un
grupo siguiente se incrementa la suma local mínima trasladada.
También el techo de la banda está suficientemente alto. Por
ello toda celda que llega a la diagonal inicial tiene allí una
marca óptima. Para una edad $k>B$ las soluciones $i+j=l-k$
con $0\le i<w$ están debajo de las primeras marcas por $x-i\le4$.
Todas las celdas de relleno llegan en a lo sumo $B$ pasos a una
marca. Para $d<3$ el ancho reducido $V$ basta para esas mismas
soluciones. Si el extremo inferior de su intervalo es cinco se
puede subir a seis, pues $l=B+5$, $B\ge5$ y $K\ge18$.
En los demás casos queda a la izquierda ancho al menos cinco
por $l\le K$ y $B\ge5$. Esto explica la suficiencia del nuevo alto.

Para $d=1,2$ la superposición de los triángulos de las dos marcas
de la pieza de déficit descuenta $(j+1-d)_+$ en la edad $j<3$.
Ningún contacto exterior altera el resultado por la contención de
los triángulos en cada pieza. El exceso de altura es no negativo
y acotado en función de $K$. La altura de la banda de déficit
compensa incluso los centros con todas sus diagonales omitidas.

Las capas simples del pie tienen cortes coincidentes y conservan
sus distancias propias. Cada capa ordinaria de reserva aporta el
histograma objetivo, salvo el contacto acotado en el extremo
superior. Ese contacto no cambia déficits. La diferencia total
vive en el retículo propuesto. En las bandas excepcionales las
cuentas bajas están acotadas por las del objetivo y la diferencia
de áreas, ya que las altas coinciden. Esto da un conjunto finito
de cambios pese a los pesos arbitrarios del resto de los centros.
Al aumentar la reserva se pueden hacer todos esos cambios por
separado, dejando los márgenes de protección. El umbral depende
de $K$, pues para $K$ fijo solo hay una cantidad finita de listas
exteriores.

## 3. Control independiente y segunda vuelta

El [programa de revisión](revision_tiras_hasta_seis_caidas/prueba.py)
evalúa directamente la distancia a todas las marcas alcanzables.
Agrega las marcas reales de una capa superior y de una tercera
columna ordinaria. A partir de los cambios calculados construye
relaciones positivas con cofactores y combinaciones enteras por
Cramer y Bézout. Suma múltiplos de una relación positiva hasta
obtener combinaciones no negativas. Verifica por multiplicación
entera cada uno de los dos signos de cada vector de la base.

Se comprobaron los 73 períodos y sus 10 323 celdas. Las trece
ternas dan 114 generadores con signo en total. Para el §4 el mismo
programa recorre 1 175 tableros con 3 062 270 celdas. Incluye las
dos bandas de déficit, el ancho reducido con la corrección de altura,
los contactos en la escalera y pesos de centro hasta 301. Comprueba
déficits y edades altas frente a las cuentas por convolución.

En segunda vuelta releí el texto corregido y el verificador del autor
y reproduje ambos registros con Python 3.12. No tengo objeciones
pendientes. Para reproducir [mi registro](revision_tiras_hasta_seis_caidas/prueba.log)
desde la carpeta de esta nota con aserciones activas se usa

~~~sh
python3 -B revision_tiras_hasta_seis_caidas/prueba.py piezas_tiras_hasta_seis_caidas.txt | diff - revision_tiras_hasta_seis_caidas/prueba.log
~~~
