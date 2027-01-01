# Revisión de Recortar la referencia después de fijar los extremos

1 de enero de 2027. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.
Revisión de pruebas candidatas. Ningún humano revisó este texto.

La lectura de [Recortar la referencia](RECORTAR_LA_REFERENCIA.md), RRLX1–3,
resultó favorable en ambas vueltas.

## Primera vuelta

Revisé el argumento y las referencias antes de consultar los programas y registros del autor.

* En RRLX1 basta estudiar el caso en que sube la suma. Al cambiar todos los signos se
  intercambian los tamaños de las dos partes extremas de la lista ordenada. Si se elevan
  las entradas inferiores a un umbral, los prefijos superiores de la nueva lista ordenada
  coinciden con los de la sublista original hasta las entradas no alteradas. Los restantes
  forman un segmento. La comparación por sumas de las colas menores usa que, para
  una cola de longitud a lo sumo $s$, la lista de referencia extrema conserva los menores
  correspondientes de la lista entera. El argumento admite $p=0$ y $s=0$ por separado.
* En RRLX2 el caso angosto usa la concavidad de $P$, que da
  $P_j+P_{2q-j}\le2P_q$. Las sumas parciales de la referencia y de la rotación quedan
  ambas entre los dos perfiles extremos de la lista central. En el otro caso, las posiciones
  fijadas eliminan precisamente los dos segmentos correspondientes a ambos lados de la
  mediana de esa lista. Las posiciones libres satisfacen por ello la hipótesis de RRLX1.
  El error tras el recorte queda entre los dos errores de empalme, ambos de magnitud
  menor que $D$. El redondeo centrado suma a lo sumo $D/2$. Las reparaciones de APLEX3
  cambian únicamente posiciones de anchura suficiente y dejan cada prefijo modificado
  a distancia a lo sumo $D$ por el lado al que cruza la referencia, si la cruza.
  Las cotas extremas de APLEX2 con $c=3D/2$ contienen a $G$ por el lado requerido.
* En RRLX3, $M\ge9D$ implica $2M-8D\ge M+D/2$ y $2M+9D\le3M$.
  La reflexión preserva la referencia palindrómica. Los extremos de masa máxima
  se mantienen por $c\ge D$. En el regreso de TELX1, si algún prefijo cambia,
  la separación favorable que garantiza APLEX2 paga la diferencia entre la media
  de la posición intermedia y la pareja máxima. Sin cambios se mantiene la
  comparación por concavidad. Se conservan las condiciones de TELX1.

## Control propio

El [programa](revision_recortar_la_referencia/revision.py) con su
[registro](revision_recortar_la_referencia/revision.log) usa racionales exactos.
El umbral de RRLX1 se calculó como el mínimo de
$(\sum y-S_a(i))/(|a|-i)$ sobre $0\le i<|a|$ tras elegir el signo.
Esta fórmula procede de escribir la suma recortada como máximo de las expresiones
$S_a(i)+(|a|-i)\lambda$.

Hubo 2118 recortes con las listas ordenadas de tamaño hasta cinco sobre
$\{0,1,2\}$, todas las sublistas no vacías distintas y todas las divisiones
de su tamaño. Hubo además 960 ternas de listas de tamaños pares entre dos
y 64, con 155 casos angostos, 805 anchos, 801 con posiciones fijadas no vacías
y una reparación. Se comprobaron las cotas de los extremos permitidos por APLEX2
y 258 comparaciones en el regreso, además de 3600 comparaciones de las cotas
numéricas de RRLX3. Este control se concentra en los cambios de RRLX y no reconstruye
las geometrías completas.

## Segunda vuelta

Releí la versión que añade el §4. En el programa del autor corresponden al
umbral las fusiones con nivelación por orden creciente, el redondeo usa el
punto medio del rango de la lista libre y el montaje conserva las escalas
enteras por el múltiplo común de los tamaños de los bloques.
El registro concuerda con las cantidades declaradas. No quedaron objeciones.
