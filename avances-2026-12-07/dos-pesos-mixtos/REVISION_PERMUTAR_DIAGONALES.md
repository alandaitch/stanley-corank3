# Revisión de Permutar las diagonales

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Permutar las diagonales](PERMUTAR_DIAGONALES.md), PDIA,
incluida su [tabla de marcas](marcas_permutar_diagonales.txt).
No encontré objeciones a PDIA1 ni a PDIA2 en dos vueltas.
Ambos resultados siguen siendo candidatos asistidos por cómputo.
Tomo como antecedentes los resultados previos citados allí.

## Primera vuelta

### Reducción y listas

Revisé la aplicación de [Contacto](CONTACTO_Y_TRES_CAIDAS.md) a dos
rayos ligeros y de [Un unitario](UN_UNITARIO_ENTRE_TRIPLES.md) a cero
o un unitario fuera de $p$. El paso que permite cambiar las alturas en
[Intercalar los triples](INTERCALAR_LOS_TRIPLES.md) usa exactamente la
igualdad de multiconjuntos de las sumas y su cota superior.
La nueva primera altura sigue siendo $s$, de manera que el borde con
las columnas no ligeras conserva la condición que se necesitaba.
Cada parte vertical de altura tres en la última columna retirada consume
una transversal ligera distinta de masa tres. Es lícito reservar
$f\le M$ posiciones, con $3f\le G$. La descomposición (1) se obtiene
directamente emparejando unitarios dentro de cada transversal. Los mínimos
cuatro y dos en la cota con $D$ se alcanzan con tres dobles o con
dos dobles y un unitario.

Para $G$ par la receta de los dos caminos contiene las dos copias de
cada entero hasta $w$ y una de los mayores hasta $v$.
El único desnivel de cada bloque es el de las entradas consecutivas $w$.
La variante elimina dos copias iniciales de $r,r-1$ de los caminos
restantes y agrega cuatro a la pérdida. La cota de $B$ por incidencias
se puede sumar por puntos del rayo elegido, pues una transversal lo toca
una sola vez. Si se puede perder una posición requerida al comienzo, se
tiene $s\ge4$ y $f\ge\lceil s/3\rceil$. Al cancelar las dos masas máximas
iguales queda $L_0\le h+v_3-1$ si existe $v_3$ y $L_0=h$ en otro caso.
La cuenta de PDIA alcanza entonces $L_0+4$.

Para $G$ impar además de revisar las cargas de los tipos $12,122,1112$,
comprobé la tabla pequeña del §3 sumando un techo separado para cada
unitario de la transversal escogida. Solo se dan diferencias negativas
para $B$ cuando $l=0$ y $t=u$ vale tres o cinco. El ajuste con $\eta$
o el tipo $111$ puro las cubre. Sustraer las cargas iniciales permite
reponer $2d_e$ unidades en $K$ y $d_e$ en $B$.
En particular $E/2+\eta\le2Q$ alcanza para (5).

### Rectángulos

En cada nivel solo el extremo puede impedir el uso de la regla (7).
La pareja de protección de la última pieza ocupa dos filas si se necesita.
Si en el mismo nivel se agrega una pieza de altura cuatro allí, sustituye
el cuadrado provisional. Por nivel se pierde a lo sumo la altura de un
rectángulo, incluso contando huecos bajo las cimas. Esto da (8).
En las pilas de alturas tres hay a lo sumo un desnivel que impediría
el contacto. Si se desplaza la pila, se evita ese lugar en todas las
bases, porque el desplazamiento no es múltiplo de tres.
Se mantiene la capacidad de plazas al trasladar dos filas o el único
sobrante. El consumo total y la condición (9) salen al contar los
ahorros por parejas y por las primeras piezas sobre alturas impares.
En la partición de dominós se reservan todas las celdas que requieren
protección, incluidas las de la primera columna. Las piezas de altura
cuatro tienen las protecciones por cuadrados o por otras piezas altas.

### Casos grandes y corolario

Comprobé las desigualdades de (11) con los residuos de $n_i$ módulo seis
y el efecto del descuento cuando $3\mid n_i$. Al sustituir las cotas
de $8\alpha+6\beta$ y $8\alpha$ se obtienen los dos umbrales indicados.
Para $k=1$ y $G$ impar hay al menos dos masas pares, de modo que la
última consume a lo sumo la mitad de sus parejas. Para $k\ge3$ la
escalera contribuye otras $h-1$ oportunidades. Esto verifica la cota
de $O$. En el rayo muy grande la longitud inicial protege las piezas
y las oportunidades de las masas exteriores quedan libres si $s$ es
par y $G$ impar. En $s=4$ verifiqué los descuentos de $U+2V-J$ por
tipos con masa hasta seis. Si hay un unitario exterior, $r-24$ supera
la pérdida. En caso contrario quedan dos dobles exteriores, con una
posible coincidencia de tipo $122$.
La aplicación de PDIA1 cuando hay peso seis o más usa la condición
no estricta en el lado previo al máximo. En el otro caso $n\le5m$
permite aplicar el corolario de [Tiras](TIRAS_CON_SEIS_EXTERIORES.md)
con la desigualdad estricta en el lado siguiente.


### Verificación independiente

Antes de ver el código o registro del autor escribí y ejecuté un
[programa independiente](revision_permutar_diagonales/prueba.cpp).
Calcula las capacidades de nuevo para cada valor de $\alpha$, sin
actualizaciones parciales. Examina cada perfil de masas una sola vez
y en él trata las opciones ordinaria y modificada del §3.
Para las tuplas aún pendientes enumera multiplicidades de cada tipo
de transversal y exige coincidencia de los tres conteos de pares, las
cotas de rayos y los mínimos por omisión. Las opciones de unitarios y
dobles de rayos de igual masa se ordenan por simetría. Para la tabla
mide cada edad recorriendo todas las marcas alcanzables y tomando la
mínima diferencia de sumas, sin recurrencia entre vecinas. También
comprueba (3) y la multiplicidad exacta de los certificados pedidos.

Recorrió 996 339 perfiles, con 47 541 084 valores de $\alpha$ antes de
duplicar las variantes. Hubo 119 tuplas pendientes de la prueba exacta,
237 al incluir las opciones de $M$. Solo sobrevivieron 40 y se compararon
sus 1 640 celdas. El primer programa esperaba al final el conteo preliminar
de 37, de la primera redacción. El barrido dio 40 y confirmó la tabla
actualizada. Repetí la ejecución con la cifra final corregida.

## Segunda vuelta

Releí las partes con cotas de incidencia y el uso de (9), en particular
el cambio de lista cuando $B\ge L_0+4$. Inspeccioné entonces el
[programa del autor](control_permutar_diagonales.cpp). El barrido usa
la segunda lista de límites únicamente para $G$ impar, como pide la nota.
Al fijar los tres conteos de pares, el último paso del autor permite usar
el mismo reparto de puntos de los rayos para todas las pruebas requeridas.
La búsqueda no exige realizar la geometría de una tupla admisible.
El [registro](permutar_diagonales.log) del autor se reprodujo íntegramente.

Añadí al control propio la tabla de incidencias pequeñas y los conteos
con variantes para contrastar ambos barridos.
La nueva ejecución dio 1 021 601 tableros con 49 056 863 valores de
$\alpha$ incluyendo variantes, coincidentes con el autor.
Los 40 certificados permanecen sin cambios.
El [registro propio](revision_permutar_diagonales/prueba.log) se reproduce
desde la carpeta de esta revisión con C++17 y aserciones activas.

~~~sh
cd revision_permutar_diagonales
c++ -std=c++17 -O3 prueba.cpp -o prueba
./prueba ../../marcas_permutar_diagonales.txt | diff - prueba.log
~~~
