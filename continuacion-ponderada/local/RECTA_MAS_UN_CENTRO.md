# Pesos independientes sobre una recta y en un centro exterior

Sea $p$ un centro de peso $a$. Todos los demás puntos iniciales tienen peso uno.
Supongamos que el [tablero D″](../raiz/TABLERO_DE_RAYOS.md) inicial termina con éxito.
Sea $L$ una recta futura que evita $p$.
Su intersección con el núcleo puede tener cualquier cardinal, incluso cero.
Agregaremos sobre $L$ puntos $q$ de pesos enteros positivos arbitrarios.

**Teorema.** Supongamos que cada recta por algún $q$, diferente de $L$ y $pq$, contiene hasta dos puntos iniciales.
Existe un certificado puro para el espacio completo, con todas las multiplicidades indicadas.
Se admiten cualquier cantidad de puntos añadidos y cualquier peso $a$ del centro.

**Dos cotas simultáneas.** Denotemos por $W$ la cantidad inicial de puntos exteriores.
Sea $r$ el tamaño del mayor rayo de $p$ y $K$ la mayor exterior.
El tablero tiene altura $k=W-r$ y $J=K-2$ niveles demandados.
Con $J>0$, su primera cadena alcanza los $J$ niveles, incluyendo las posibles salidas.
En el piso inicial, su parte tiene tamaño $J+1=K-1$.
Pongamos esa parte última en la composición inicial. Pongamos primera la parte distinguida de $p$.
En las transiciones, la última parte pierde hasta una unidad por piso, mientras siga activa.
Si se achica, es la última pérdida. Por tanto permanece última sin desprender una unidad posterior.
Si ninguna parte disminuye, sólo se elimina una unidad suelta.
Al desaparecer como parte distinguible, ya alcanzamos $s\ge K-1$.
Así, en el piso $s$, el tamaño de la última parte siempre alcanza $K-s$.
Cuando $K=2$, cualquier parte alcanza esa cota desde el inicio.

Los cortes $c$ del piso $s$ dan cajas de anchuras $(c,a+W-s-c,s)$.
Todas satisfacen
$$X\le a+W-K,\qquad Z\le W-r.$$
Para una recta futura con $l$ puntos iniciales, vale $l\le K$.
Esto también vale si $l\le1$.
Pongamos $U=W-l$. Así $X\le a+U$.

**Paso de inserción.** Escribamos $N$ para la masa total anterior.
Sean $g$ los puntos iniciales del rayo $pq$ que evita los puntos previos de $L$.
Cuando $L$ ya contiene puntos previos, ninguno puede pertenecer a $pq$.
Ordenemos los grupos de la contracción poniendo primero el grupo $pq$, de masa $a+g$.
El grupo de $L$ va último, omitiéndolo si aún es vacío.
Los intermedios tienen masas uno o dos. Su masa total es $U-g$.
El primer corte candidato vale $a+g$ y el último $a+U$.
Cuando falta el grupo de $L$, ese último extremo es el total $N$.

Una caja anterior requiere un corte $c\in[X,N-Z]$.
Como sus anchuras suman $N$ y $Y\ge1$, la ventana contiene dos enteros consecutivos.
Si $Z\le N-a-g$, su extremo superior alcanza el primer corte, $a+g$.
Su extremo inferior no supera $a+U$.
En caso de solapamiento parcial con el tramo, sirve el extremo cruzado.
Si la ventana queda dentro, dos enteros consecutivos encuentran un corte.
Los saltos tienen longitud máxima dos.
El extremo impropio $N$, cuando aparece, nunca pertenece a la ventana porque $Z\ge1$.
El primer corte es propio, pues el núcleo previo tiene rango tres.

Apilemos $w_q$ copias de la escalera de contracción según $Y$.
Traslademos además el certificado antiguo esa distancia.
La cara verificada asegura inclusión y pureza.
La identidad ponderada de eliminación y contracción proporciona el polinomio correcto. [Pegado](../raiz/MARCAS.md)
Las cajas nuevas tienen $(X,Y,Z)=(c,w_q,N-c)$.
Al terminar, todas respetan $X\le a+U$ y $Z\le N-a-g$.
También tienen $Y\ge w_q$, por la traslación de las antiguas.

Para el primer punto, $N=a+W$ y $Z\le W-r\le W-g$.
Ordenemos los puntos nuevos por $g$ decreciente.
Los rayos son distintos, así sus masas iniciales $g$ quedan disponibles sin otros puntos añadidos.
Después de sumar el peso $w_q$, el siguiente paso requiere $g'\le g+w_q$.
El orden elegido garantiza esa condición. Esto concluye la inducción. $\square$

**Versión ordenada.** Fijemos un orden cualquiera, con $g'\le g+w_q$ en cada transición.
En el primer paso, los grupos intermedios deben contener hasta dos unidades.
Después pueden tener hasta $w_q+1$ unidades en el paso posterior a $q$.
En efecto, la ventana siguiente incluye $Y+1\ge w_q+1$ enteros consecutivos.
El mismo argumento encuentra un corte en su intersección con el tramo intermedio.

La prueba combina el nuevo control horizontal con la [restauración por secantes](../geometry/RESTAURAR_SECANTES.md).
El [programa](recta_y_centro.py) genera espacios auténticos y comprueba cada grado tras cada inserción.
Una secante intermedia con tres puntos previos prolonga una recta previa existente. [Registro](recta_y_centro.log)

## Núcleo ponderado con cotas de dos coordenadas

Sea ahora $S$ cualquier núcleo ponderado de rango tres y masa $N$.
Sean $K_1\ge K_2$ las dos mayores masas de sus rectas, contando empates.
Supongamos que un certificado puro admite simultáneamente dos anchuras acotadas por
$$N-K_1,\qquad N-K_2.$$
Podemos orientar esos ejes según la siguiente inserción.

Agreguemos nuevamente los puntos sobre una recta futura $L$.
Para cada $q$, elijamos un grupo no vacío $G_q$ de su contracción fuera de $L$.
Su masa $g_q$ sólo usa puntos del núcleo, pues todos los agregados yacen sobre $L$.
Sea $V$ la masa exterior a $L$.
Los grupos restantes fuera de $L$ pesan hasta dos en el primer paso.
Después pueden pesar hasta uno más que el peso inmediatamente anterior.
Supongamos además $g_{q'}\le g_q+w_q$ para puntos consecutivos.

En el primer paso necesitamos $X\le V=N-w(L)$ y $Z\le N-g_q$.
Las masas $w(L)$ y $g_q$ están dominadas por masas de dos rectas distintas de $S$.
Un grupo con al menos dos puntos determina su recta. Dos tales grupos determinan rectas distintas.
Un grupo individual permite escoger cualquier recta incidente, evitando la otra designada.
Hay dos opciones por el rango tres. El grupo de masa cero no exige reducción.
Así podemos asignar las dos cotas de semilla entre los ejes $X,Z$.
En cada paso se colocan primero $G_q$, luego los grupos restantes y al final $L$.
Los cortes propios respetan $X\le V$, y las nuevas anchuras satisfacen $Z\le N-g_q$.
El argumento anterior prueba la extensión con todos los pesos indicados.

**Una clase doble, incondicionalmente.** Supongamos un único peso dos en el núcleo simple restante.
La [demostración de la clase doble](../raiz/UNA_CLASE_DOBLE.md) proporciona las dos cotas necesarias.
En su rama firmada, el número de pisos es $N-K_1$.
La primera cadena ocupa los $K_2-2$ niveles demandados, positivos por la segunda recta.
Colocándola última obtenemos $X\le N-K_2$, como antes.
Si los dos mayores rayos cubren el núcleo en la rama de igualdad,
el certificado alternativo tiene ejes acotados por sus dos cardinalidades exteriores.
Son exactamente $N-K_1$ y $N-K_2$.
Por tanto no hace falta comprobar el algoritmo del tablero de rayos en esta semilla.
El resultado permite todas las multiplicidades sobre $L$ y una clase doble afuera.

La misma prueba sirve para varios pesos dos cuando funciona el criterio firmado citado.
El [control](recta_y_centro.py) implementa ambas semillas por separado. [Registro](recta_y_centro.log)

La [segunda implementación](../hall/rev_recta_y_centro.py) reconstruyó 622 inserciones en 160 espacios.
Veintisiete primeras inserciones tenían grupo inicial vacío en la recta portadora. [Registro](../hall/rev_recta_y_centro.log)
