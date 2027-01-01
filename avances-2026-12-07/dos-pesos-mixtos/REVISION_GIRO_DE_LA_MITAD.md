# Revisión de Giro de las capas superiores y dos proyecciones iguales

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [GMIX1 y GMIX2](GIRO_DE_LA_MITAD.md) en dos vueltas.
No encontré objeciones matemáticas pendientes.
Hice el control antes de consultar los resultados del autor.

## Primera vuelta

En [Dos mitades de rayos](DOS_MITADES_DE_RAYOS.md)
ambas listas tienen longitud a lo sumo $p$.
La desigualdad $pC\le D+C$ evita cualquier ajuste final
y $t\le u$ implica $t+j\le q$, sin auxiliares en esas filas.
La fila de contacto es de hecho la de $t=u$.
En $z=pC$ la suma de las anchuras es $qD+uC+pC=qS$
y por tanto cortar el ideal allí no crea maximales de grado menor.

La rotación consiste en intercambiar dos coordenadas locales.
Se preserva la suma total, la serie y la propiedad de ideal dentro del tramo.
En la región superior, al disponer del primer permiso,
la segunda coordenada queda a lo sumo $D$ por la hipótesis sobre $L$.
Con el segundo permiso la fila cero y el núcleo requieren
la anchura $(q-1)D$, disponible en la segunda esquina
porque $D\le uC$. Su segunda coordenada es a lo sumo $S\le2D$.
Para las demás filas de la región superior basta $(u-1)C\le D$
por $u\le p$ y $pC\le S$.
Así las proyecciones giradas entran en la sección de contacto.
Pedí dejar explícitos los tres límites tras el giro.

En GMIX2, las líneas externas a $v$ de la geometría inicial
son los rayos y las $q(q-1)$ transversales que no pasan por $v$.
Al incluir otro punto de su rayo crecen $q$ transversales,
y al incluir el cruce crece cada rayo de la base.
La serie invertida de rango dos aumenta por un producto de corchetes
al añadir un punto, como se verifica poniéndolo al comienzo de la palabra.
Esto da exactamente (3). Si el peso de $o$ es cero,
se omite la subcolumna correspondiente y desaparece la condición sobre el máximo.

El pegado de derecha a izquierda admite un camino que atraviese varias piezas.
La franja inmediatamente siguiente ya mantiene sus edades al pegar las posteriores,
así que basta comprobar el primer contacto.
Para la parte derecha, en cada sitio maximal se tiene
$x+y+z=qS$ y algún múltiplo de $S$ entre $y$ y $qS-z$
por la proyección en $yz$. De ahí sale el desfase máximo exigido por el contacto.

## Segunda vuelta

La versión revisada precisa los límites en la región girada.
Con $t+p\le q-1$ se obtiene $z\le(q-1)S$;
El mismo límite para el núcleo girado se sigue de $p\le q-1$.
En la parte inferior basta $z\le pC\le S$ y el límite de $y$
en la proyección ya conocida.
Las dos proyecciones pedidas quedan comprobadas.

En §4 la construcción desde un rayo de peso 26 y otro de peso uno
da un certificado con tercera coordenada a lo sumo cinco.
El permiso primero admite el rayo de peso diez,
pues $5+2\cdot10\le27$.
En el orden $26,10,1$ los cortes $37,74,111,148$
deben avanzar $93,56,19,32$ respectivamente para encontrar un múltiplo
de cinco de la lista $130,180,185$. Por tanto el peso 100 del ejemplo basta.

## Control independiente

El [programa](revision_giro_de_la_mitad/revision.py) requiere Python 3.10
o posterior con aserciones activas.
Véase el [registro](revision_giro_de_la_mitad/revision.log).

~~~sh
python3 -B revision_giro_de_la_mitad/revision.py
~~~

* Reconstruí los sitios de grado máximo por las dos listas sin ajuste,
  comprobé la junta de sus cajas antes y después del giro
  y verifiqué las dos proyecciones. Hubo 217 giros del primer permiso
  y 24 del segundo, con núcleo no vacío en doce de estos últimos.
* En las aplicaciones de GMIX2 generé todas las líneas de las geometrías
  usando cuerpos primos y el de orden cuatro y comprobé la cobertura de cada par.
  Para dos rayos bastan las parejas transversales, sin exigir cuerpo.
  Construí los sitios a partir de todas las marcas del tablero
  y comparé el numerador global por barrido de cajas con el de las líneas.
* Se probaron 99 casos con cruce y 79 sin cruce.
  El ejemplo del §4 se incluyó con pesos de cruce $0,1,17,100$.
  Contando también las series antes y después de cada giro hubo
  660 verificaciones de series y 37 783 maximales.
