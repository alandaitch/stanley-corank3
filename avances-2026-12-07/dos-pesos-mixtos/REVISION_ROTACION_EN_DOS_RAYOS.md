# Revisión de Rotación en dos rayos con dobles

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](ROTACION_EN_DOS_RAYOS.md).
El teorema y su versión con descomposición son candidatos a mano.

### Transversales y contactos

* Como solo hay dos rayos con dobles, una transversal de cuatro
  o más puntos pesaría al menos diez. Las ternas posibles son
  exactamente de los tres tipos enumerados. Con dos triples exteriores
  en una terna $233$, el primer punto en el orden de rayos sigue
  siendo un triple exterior. El cambio de histograma de esa columna
  es $[3]([5]-[2]-[3])$. La parte posterior ya cuenta su par.
  Esto justifica trasladar la fusión a otra columna de ancho tres
  aunque cambie la procedencia de los puntos.
* Para cada triple exterior bajo la hipótesis inicial, la colección
  de pares que se fusionan es un emparejamiento entre $R,S$.
  Los pares mixtos usan a lo sumo $C$ posiciones. Cada par de dobles
  gasta dos de las $D$ unidades. Así las cotas de la versión ampliada
  cubren la hipótesis original. En el otro sentido solo se requiere
  disponibilidad de masas en las dos últimas franjas.
* Una parte de cinco solo causa dificultades a una llegada de ancho
  tres en su primera posición interior. El prefijo común y los
  bloques de cinco crecientes evitan esa posición. En el caso de
  exceso de dobles, un prefijo con número par de unidades de masa
  dos siempre se puede formar con grupos dobles e individuales,
  porque tras agotar los grupos alcanza la suma de unidades sueltas.
* En el caso cruzado, con $t_R>d_R$ y $d_S>t_S$, al poner una parte
  inicial distinta de cero en $X$, todos los cortes de su tramo de
  cincos tienen ahora residuo dos, tres o cuatro. La llegada de
  ancho tres desde la columna anterior sigue siendo válida. Después
  del tramo, las partes del lado de salida no exceden cuatro.
* En cada rotación de seis por seis hay seis piezas de área seis.
  Al intercambiar sus lados, el producto de los dos intervalos
  se conserva para cada pieza. Los otros rectángulos de la franja
  mantienen sus pares de lados aunque se permute su orden horizontal.
  La condición de edades en contactos interiores resulta de que
  una salida deja a lo sumo dos pasos hasta la marca asignada,
  mientras la entrada en otra pieza y el avance hasta su esquina
  requieren al menos dos. En particular esto no exige que los
  cortes verticales coincidan entre distintas filas.
* Recalculé las distancias de las llegadas en $NPN$ y sus prefijos,
  y en las dos filas normales. Para las rotaciones sobre treses
  el módulo cinco de los cortes de $NPNN$ es $3,0,2,4,2,0$.
  Ninguno es uno. Si se agotan los cincos durante las parejas
  iniciales ya no hace falta rotar sobre doses. En el subcaso de
  solo cincos se cumplen $D=T=C$ y las dos igualdades cruzadas,
  así que las piezas de ambas orientaciones tienen los anchos
  necesarios.

### Control independiente

Escribí y ejecuté [una comprobación propia](revision_rotacion_en_dos_rayos/prueba.py)
antes de consultar el programa y el registro del autor.
Usá Python 3.10 o posterior, con aserciones activas.

~~~sh
python3 -B revision_rotacion_en_dos_rayos/prueba.py
~~~

El [registro](revision_rotacion_en_dos_rayos/prueba.log) cubre
50 360 perfiles del último contacto. Cada rayo final tiene de uno
a siete dobles y de cero a siete triples. Se descartan orientaciones
no usadas y se varían los números de fusiones dentro de las cotas
de la nota. En 347 casos construí todas las marcas del rectángulo
y la columna exterior de llegada al rectángulo. Medí la distancia
directa a las marcas accesibles en 203 536 celdas. El histograma
coincide con el de los rectángulos anteriores a las rotaciones.
Se comprobaron los cuatro casos de rotación sobre treses de ese
recorrido. Los perfiles ensayados pueden no venir de geometrías.

## Segunda vuelta

Verifiqué la precisión «distinto de $p$» al tratar un peso seis.
El centro conserva su peso libre. La elección de los rayos exteriores
impide que haya cincos individuales fuera de los dos rayos finales
en las listas de masas posteriores.

Leí el programa del autor después del control independiente. Los
bloques rotados conservan el multiconjunto de pares de lados hasta
trasposición y se comprueba nuevamente el contacto con la columna
que precede a $X$, incluidas las tres posibilidades de anticipo.
Los 28 casos suplementarios amplían los ensayos con residuo tres.
Reproduje el registro de 11 888 tableros y el del control propio.
No encontré objeciones pendientes. Ambos controles son auxiliares.
