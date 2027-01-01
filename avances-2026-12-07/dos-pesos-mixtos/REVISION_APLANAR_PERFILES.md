# Revisión de Aplanar perfiles por mayoración y cubrimiento de intervalos

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [APLEX1–4](APLANAR_PERFILES.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano.
Usé [TELX1 y TELX2](TERNAS_Y_LINEAS.md),
[CUDX1](COTA_UNIFORME_DE_DUPLICACIONES.md) y
[DANX1](DUPLICACIONES_ANIDADAS.md).
La revisión incluye la mejora del §3 que permite $M\ge30\Delta$.
Para una capa comprobé también la cota $M\ge10\Delta$.

## Primera vuelta

### Redondeo y cobertura

Cada activo tiene un representante disponible.
Al retirar un activo exacto, también se retira su representante.
Al fusionar dos, el menor representante queda como mínimo de la unión completada.
La diferencia entre la suma emitida y la suma prescrita
es la suma de los activos pendientes menos la de sus representantes.
La cota conjunta es la longitud de la unión de intervalos de valores, a lo sumo $D$.
Los extremos compartidos por empates no añaden longitud.
Pedí explicitar que los intervalos de índices pueden dejar espacios.

Al sustituir dos activos adyacentes $p>u>q$ por $p+q-u$,
las sumas de los mayores cambian solo desde la posición de $p$.
Allí se puede comparar una selección pendiente junto con $u$
contra la selección anterior con una entrada más.
La misma cuenta justifica la eliminación de un activo igual a $u$.
Al deshacer las fusiones, los dos posibles órdenes de $p,q$ dan
los dos promedios complementarios usados en el paso fraccionario.

En un nivel binario de $k$ unos, los déficits entre las primeras $k$ posiciones
igualan los excesos posteriores.
Mover masa entre esas posiciones produce un intervalo de aumento del perfil.
Los movimientos parciales preservan las capacidades individuales y la suma de cada nivel.
Por eso la lista modificada sigue mayorada por la original.

Sugerí recortar los intervalos uno por uno desde la cobertura completa.
Un índice que alcanza su demanda no puede perder más cobertura.
Para una posición cubierta, reúna los intervalos cuyas igualdades elegidas quedan a su izquierda.
Todos contienen la igualdad elegida más próxima a esa posición.
Su peso agregado no supera $c$.
El mismo argumento cubre el lado derecho, asignando los empates a un solo lado.
Así se justifican $2c$ y el error adicional $D$ de APLEX1.

### Comparación de tres perfiles

Tras centrar, el perfil de la lista central rotada satisface TELX2.
Las contribuciones superior e inferior a $W_j$ alcanzan por separado
$C\min(j,m-j)/q$ por concavidad.
Si $W_q<D$, el ancho máximo es menor que $2D$ y sirve la rotación sin modificaciones.
En otro caso los dos tramos de ancho menor que $D$ quedan separados.
Los pasos de sus extremos reunidos en orden derecho e izquierdo forman
una porción consecutiva de la lista central no creciente.
La suma acumulada describe primero un ascenso y luego un descenso.
Está en $[-D/2,D/2]$ en esos extremos, con paso por cero al unirlos.
Cada clase de signo aporta masa absoluta a lo sumo $D$.
En particular esto vale para cualquier subconjunto de entradas retiradas en los huecos.

En una componente donde $Z>U$, la ausencia de un descenso entre entradas contiguas
haría convexo el perfil hasta los dos índices exteriores.
Quedaría por debajo de la cuerda entre ellos y esta por debajo de $U$.
Un intercambio en un descenso altera un solo valor y lo reduce a lo sumo en $D$.
Como el ancho en ese índice alcanza $D$, no aparece una infracción opuesta.
La suma de infracciones disminuye estrictamente.
La finitud de las permutaciones basta aun con entradas reales.
El argumento inverso corrige las infracciones inferiores.

## Segunda vuelta

En la versión final cotejé también [Redondeo de permutaciones](REDONDEO_DE_PERMUTACIONES.md), §1.
Su enunciado con $t=0$ da APLEX1.
El margen $D$ usado aquí puede ser mayor que la amplitud efectiva.

### Nueva elección de entradas en los huecos

Comprobé las precisiones del §1 y el recorte finito del §2.
En el ejemplo del factor dos, los índices $2k$ y $6k$ exigen los extremos ordenados.
Quedan obligados los $4k$ valores interiores de $1/2$.
Al índice $4k$ corresponden sumas $3k$ y $k$, de diferencia $2k$.
Así un término fijo por $D$ no compensa una rebaja del coeficiente de $c$.

En la nueva versión del §3, $\delta=Z-G^0$ empieza y termina
el tramo intermedio con valores entre $-2D$ y $D$.
En una entrada desde un valor no positivo a uno positivo el salto es a lo sumo $D$.
Mientras se coloquen entradas no positivas, el aumento posterior no supera
la masa de las negativas retiradas, a lo sumo $D$.
Si luego se usa un positivo con $\delta$ ya positiva, todos los restantes son positivos.
Desde ese paso conviene comparar con el final.
La caída neta no puede superar la suma de los positivos retirados, a lo sumo $D$.
Resulta $\delta\le2D$.
En la dirección contraria la cota de ingreso es $-2D$ al inicio y $-D$ después de un salto.
Se pierde a lo sumo $D$ antes de agotar los no negativos.
Desde entonces se recupera a lo sumo $D$ hasta el extremo final.
En consecuencia $\delta\ge-3D$.
Junto con $0\le G^0-B\le D$, esto da la banda de radio $3D$.
Al corregir un exceso sobre $U\ge B$, un intercambio no puede bajar de $B-D$.
Lo mismo vale en sentido opuesto.
El perfil final conserva la banda y los dos extremos de APLEX2 para $c=3D$
lo encierran a distancia del perfil de referencia a lo sumo $7D$.

### Geometría

La referencia por medias de capas es palindrómica porque se intercala por mitades.
Toda lista exterior la mayora mediante permutaciones dentro de las capas.
Al invertir una palabra se invierte el signo del error en el índice complementario.
La primera preparatoria de CUDX1 permanece debajo de la referencia.
Por tanto sobreviven las comparaciones de TELX1 al cambiar de bloque.

Con $D=2\Delta$ y $M\ge15D$, se tiene $2M-14D\ge M+\Delta$ y $2M+15D\le3M$.
En el paso de regreso se necesitan además los extremos de masa máxima
y la cota inferior de $K_{j+1}-H_j$.
Si ambas sumas permanecen sin cambio se aplica la concavidad original.
Si alguna cambió, su ganancia favorable es al menos $3D$ sobre la referencia.
La otra no pierde.
Así la diferencia es al menos $b_{j+1}+3D$, suficiente para cualquier máxima de pareja.

En una capa, un máximo centrado superior a $D$ queda positivo tras intercambiar sus pasos vecinos.
No se atraviesa el límite inferior.
La operación opuesta vale en los mínimos.
En los perfiles extremos, cualquier valor alterado desde más de $2D$
queda aún a más de $D$ en la dirección favorable.
Los valores de los índices $1,m-1$ no requieren alteración.
Se mantienen los órdenes relativos y en el regreso basta la ganancia $D$.
Las otras comparaciones usan $4D$ y $5D$, de donde basta $M\ge5D$.

## Control independiente

El [programa](revision_aplanar_perfiles/revision.py)
y su [registro](revision_aplanar_perfiles/revision.log) usan Python 3.12.
Reutilicé factorizaciones del [control DANX1](revision_duplicaciones_anidadas/revision.py)
y la intercalación del [control CUDX1](revision_cota_uniforme_de_duplicaciones/revision.py).
Terminé el control antes de consultar el programa o registro del autor.

* Para APLEX1 probé 16 530 pares admisibles.
  Incluí todas las listas objetivo de longitudes uno a seis con entradas de cero a tres.
  Para cada una usé todas las listas ordenadas que la mayoraban en ese alfabeto.
* Para APLEX2 usé 150 combinaciones de una, dos o cinco permutaciones.
  Mantuve por separado todas las palabras binarias y varié los emparejamientos de posiciones.
  En 92 ejemplos la demanda se truncó en algún índice.
* Para APLEX3 generé 480 ternas con una referencia común.
  En 433 hubo empalme, con 463 huecos en total.
  Elegí una entrada disponible del signo preferido cuando existía.
  El argumento solo usa esa propiedad de los mínimos y máximos indicados en la nota.
  La reparación hizo 80 descensos y cinco ascensos.
* Para APLEX4 construí 18 sistemas con una recta interior de siete o diez centros.
  Hubo seis casos de cada cantidad de capas de una a tres.
  Los pesos alcanzaron las fronteras $M=10\Delta$ para una capa y $M=30\Delta$ para las demás.
  Verifiqué las incidencias, las esquinas y sus inclusiones y los numeradores de las cajas.
  Se obtuvieron 21 004 sitios.
  Este control no incluye cambios de bloque.

Después del control, advertí en el programa de la nota un problema de inicialización.
En la construcción del empalme se calculaba la diferencia inicial
después de sobrescribir los extremos, lo que daba siempre cero.
Verifiqué la corrección.
Ahora se calcula antes de sobrescribirlos y se mantiene durante el relleno.
Reproduje el registro corregido del autor, cuyas cuentas no cambiaron.
Las pruebas a mano no requieren los ensayos.

~~~sh
python3 -B revision_aplanar_perfiles/revision.py | diff - revision_aplanar_perfiles/revision.log
~~~

## Comprobación adicional del montaje de bloques

Al reutilizar el programa de la nota detecté otra discrepancia.
En el montaje de los centros la variable de amplitud de parejas
se reemplazaba por la masa de fila al terminar el primer bloque.
Las llamadas posteriores podían recibir una cota mayor que la prevista.
Comprobé que la corrección separa ambas variables
y verifica al comenzar cada bloque el valor original de la amplitud usada.
Reproduje de nuevo el registro.
Cambian las cuentas internas de operaciones en las geometrías.
Se mantienen los 27 sistemas, 40 308 inclusiones y 40 983 maximales.
La prueba a mano no cambia.
