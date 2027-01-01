# Revisión independiente de Insertar pesos tres

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Dos lecturas de [Insertar pesos tres](INSERTAR_PESOS_TRES.md).
Tras la corrección del §4, sin objeciones. Es una revisión por otra
instancia de Codex. Ningún humano revisó esta nota.

## Primera lectura

La reducción de pesos cuatro y cinco es válida porque cualquier
triple comparte rayo con ellos y las masas de uno y dos de los
demás rayos se conservan. La diferencia de los numeradores de
[Contacto](CONTACTO_Y_TRES_CAIDAS.md), (1), al insertar un triple
es $(1-t^3)(1-t^c)$ donde $c$ es la masa restante de la transversal,
incluso si solo había un punto. Al retirar triples no se altera ninguna
otra contribución. Se pueden intercambiar las partes entre pasos si
los anchos se ajustan y se verifica el invariante.

Revisé los contactos internos y entre tiras del §2. La pieza especial
de dos unos solo tiene una marca en el borde inferior y está en el
extremo izquierdo de la tira. Al nivel de esa marca los dos índices
antiguos son cero, imposibles para la edad dos por el residuo del
ancho. Al pasar de una tira a otra, los anchos uno y dos dan las
únicas interacciones en edad dos y están protegidos. Los segmentos
que incorporan tres edades nuevas terminan en $2,1,0$ y al limitar
su longitud conservan la congruencia. La variante del primer rayo fijo
no usa la congruencia del primer segmento horizontal porque nunca
se necesita la pieza especial allí.

En (3), una vez pagadas las capacidades unitarias que siempre dan
resto impar, cada tres hasta $p_0$ permite corregir exactamente una
imparidad. Hasta $T$ se mantiene el mínimo absoluto o se agrega uno
por paridad. Después hay que exceder el máximo que respeta cada
paridad local tantas veces como treses faltan, y se puede. Esto
también trata capacidades uno y dos.

Encontré que en la primera versión del §4, si el rayo libre se abría
desde cero, aparecía un segmento vertical nuevo en el anterior primer
rayo. Las posiciones $0,3,\ldots$ de los doses podían dar allí el
residuo incorrecto. La observación fue comunicada al autor con la
corrección de poner las alturas tres juntas arriba en ese caso.

## Segunda lectura

Verifiqué en el texto corregido las posiciones $H-3t,\ldots,H-3$ en
pasos de tres para el nuevo rayo. Los índices del segmento vertical
recién creado se obtienen restando $H-g_j$, por lo que cumplen (2).
Si todos los anchos antiguos son uno la única celda de desnivel
en la primera pareja está a altura $H-2$ y no se usa. Cuando ya
había puntos en el rayo libre se conserva el orden desde abajo.
Los siguientes triples de ese rayo siempre ven una primera columna
sin marcas y no vuelven a crear segmentos de los demás rayos.

Contrasté el uso de [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md)
con sus §§3–5. En la rama con una única masa impar y $B<L$ se puede
trasponer. Para el reparto de unitarios $(2,1)$ hay a lo sumo dos
posiciones que proteger. Si $\alpha=0$ las dos primeras parejas con
altura impar admiten una copia de altura tres cada una, y si
$\alpha>0$ las dos posiciones están protegidas por el inicio de la
construcción de altura cuatro. El caso de un único unitario en total
no tiene posiciones exigidas en esa rama.

En el §5, reservar los dominós en el desnivel no interfiere con los
de las alturas comunes. La cota de sueltas adicionales usa un hueco
más que el número de reservas y la paridad original. La estimación
$S\ge n/2+1$ para $k=1$ se sigue de la pareja exterior forzada por
una segunda unidad en un mismo rayo cuando hubiera igualdad en
$S\ge n/2$. Para $k=2$ revisé en particular que con $l=2$ las parejas
que quedan fuera de los haces del primer unitario suman al menos
$(b-1)^2$ y por tanto aportan al menos $b-1$ sueltas. Los otros
tramos usan directamente el número de parejas entre rayos o la
paridad. Todo ello da (6) con la reserva requerida.

## Control

Escribí [el control propio](revision_insertar_pesos_tres/prueba.py)
antes de leer el del autor. El [registro](revision_insertar_pesos_tres/prueba.log)
se reproduce en su subdirectorio con Python 3 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

* Enumeré los llenados por capacidad hasta masa total 24, obteniendo
  348 545 consultas y 233 591 afirmativas en acuerdo con (3).
* Calculé las edades por sombras sucesivas desde los ceros tras 2940
  inserciones y verifiqué (2), los histogramas y las edades antiguas.
  Hubo piezas especiales en anchos 2, 5, 8, 11, 14 y 17.
* Verifiqué 29 607 conjuntos de márgenes del §5 y construí siete
  ejemplos con transversales de tipo $1113$ usando ternas disjuntas
  de unitarios exteriores. Incluí un primer rayo nuevo con $H=172$ y
  57 rectángulos de altura tres, así como casos con un unitario
  inicial y hasta 33 reservas en el desnivel. El objetivo se cotejó
  con el numerador antes de añadir dos triples ordinarios más en
  cada ejemplo, verificando de nuevo las edades.

Después leí el programa del autor y reproduje su registro completo,
incluidos los casos de apertura con $H=86,179$ y la trasposición.
Ningún control sustituye la demostración.
