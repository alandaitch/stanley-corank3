# Dos semienteros consecutivos y el desdoblamiento de una altura

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

La excepción de [Partes consecutivas](PARTES_CONSECUTIVAS.md) se realiza.
Hay pesos enteros que excluyen las relaciones cortas y un certificado real con
$r=4$, $d=5$, $\operatorname{rg}D=4$, donde las coordenadas no enteras son semienteras.
Dos sitios comparten la única altura no entera del eje elegido.

Es una obstrucción a dividir directamente por dos un certificado para pesos dobles.
No lo es para la conjetura de Stanley. Los mismos pesos tienen un certificado
entero de cuatro alturas. Además se puede redondear el certificado semientero
manteniendo la suma de cada sitio, a costa de pasar a seis alturas.

## 2. Geometría y pesos

Usamos la misma letra para un punto y su peso.
Las rectas de más de dos puntos son
$$
 L=\{A_1,\ldots,A_8\},\qquad U=\{A_8,p,x,u,v\}.
$$
Los otros pares no cubiertos forman rectas ordinarias.
Así $m=12$, $K=8$ y $h=28$.
Ponga $B=\sum A_i$, $H=p+x$, $n=B+H+u+v$.
Parta $x$ en
$$
 I=(x-p+u+v)/2,\qquad J=(x+p-u-v)/2.
$$
Se tiene $p+I=J+u+v$.

En el orden $x,p,u,v,A_1,\ldots,A_8$ use el vector de referencia
$$
             W=(9,11,9,9,12,13,7,5,21,21,19,1).
$$
En él $I=8$, $J=1$, $H=20$ y $B=99$.
Los pesos del ejemplo son
$$
         C^{12} W+(1,C,\ldots,C^{11}),\qquad C=10^{30}.
$$
Son enteros y $I,J$ son semienteros no enteros.
No hay relación entera no nula de norma máxima hasta $12!\,29^{12}<C$.
En efecto, una relación módulo $C$ obliga a anular el primer coeficiente.
Se divide por $C$ y se repite.

## 3. Cinco filas

Usamos los espesores $p,I,J,u,v$ en ese orden.
En una fila con masa previa $M$ igual a $B$ más los espesores anteriores,
damos los huecos $G_l$ y edades $\delta_l$.
Empezando con $X_0=0$ se calculan
$$
       Y_l=M-X_{l-1}-G_l,\qquad X_l=M-Y_l-\delta_l .
$$
El último hueco lleva a $Y_l=0$ y no da esquina.
Las edades omitidas son cero.
Las esquinas de edad cero dan los sitios $(X_l,Y_l,n-M)$.
Numeramos las posiciones desde uno.

1. Huecos $A_1,\ldots,A_8$. Todas las edades son cero.
2. Huecos
   $p,A_1,A_2,A_3,A_4,p,A_5,A_6,A_7,A_8+p$.
   Edad $p$ en las posiciones $2,7$.
3. Huecos
   $J+u,v,A_1+I,A_2+I,A_3+I,A_4+I,u,J+v,A_5+I,A_6+I,A_7+I,A_8+p+I$.
   Edad $I$ en $2,4,5,6,8,10,11$ y $p+I$ en $3,9$.
4. Huecos
   $2J+u,A_4,A_1,A_2,A_3,2J+v,A_5,A_6,A_7,A_8+H$.
   Edad $J$ en $1,5$ y $H$ en $7$.
5. Huecos
   $2J+2u,A_2,A_4,A_3,u,A_1,A_7,A_6,A_5,A_8+H+u$.
   Edad $J+u$ en $1,6$ y $u$ en $9$.

Damos los controles de posición para que la construcción se pueda verificar a mano.
En $W$, cada hueco supera sus dos edades vecinas, considerando los extremos
de edad cero. La siguiente tabla asigna a cada esquina de una fila una esquina
de la siguiente que la domina débilmente en ambas coordenadas.
Las diferencias se dan en el mismo orden.

| Paso | Posiciones de destino | Aumentos en $W$ |
|---|---|---|
| 1 a 2 | $2,3,4,5,7,8,9$ | $(0,0),(0,11),(0,11),(0,11),(0,0),(0,11),(0,11)$ |
| 2 a 3 | $2,3,4,5,6,8,9,10,11$ | todos $(0,0)$ |
| 3 a 4 | $1,2,2,3,4,4,5,6,7,8,9$ | $(0,0),(4,5),(3,17),(2,7),(8,1),(3,6),(0,0),(9,0),(0,0),(0,9),(0,9)$ |
| 4 a 5 | $1,2,3,5,6,7,7,8,9$ | $(0,0),(8,1),(1,8),(4,5),(0,0),(8,1),(7,22),(7,2),(0,0)$ |

Los ceros de la tabla son identidades al sustituir las fórmulas.
Los pares $(0,0)$ corresponden exactamente a las esquinas heredadas.
El último $Y$ de cada fila es idénticamente cero.
Los aumentos estrictos siguen siéndolo para los pesos del ejemplo.
En efecto, al dividir por $C^{12}$ cada peso difiere de la referencia a lo sumo
$1/C$. Cada hueco y edad como forma lineal tiene suma de módulos de coeficientes
a lo sumo seis. Hay a lo sumo doce huecos por fila y cada $M$ tiene suma de
módulos a lo sumo catorce. Por las fórmulas anteriores, cada diferencia de
coordenadas cambia en menos de $400/C$ en esta escala.

Así las proyecciones maximales son las indicadas.
Nacen $7,7,2,6,6$ sitios, todos positivos y de suma $n$.

## 4. Los caminos

Un paso de masa $b$ en una fila baja de $G+b$ a $G$ y consume el hueco $G$.
Aplicamos la identidad de [Espesores independientes](ESPESORES_INDEPENDIENTES.md).
Las fuentes son las masas de las rectas y las duraciones de las esquinas.
Los destinos son $B$ y los pesos de los puntos con multiplicidades $f_q-1$.

- $L$ termina en $B$ sin pasos. $U$ termina en $A_8$ usando $v,u,J,I,p$.
  Cada recta ordinaria termina en su punto de $L$, usando el peso del exterior
  o los pasos $J,I$ si ese exterior es $x$.
- Entre las siete duraciones iniciales, cinco valen $p$ y terminan en $p$ sin pasos.
  La de posición 1 vale $H$ y usa $u,J,J$ para terminar en $v$.
  La de posición 5 vale $H+u$ y usa $v,u,J,J$ para terminar en $u$.
- Las siete de la segunda fila valen $x$ y terminan en $x$ sin pasos.
  Las dos de la tercera valen $J+u+v=p+I$ y usan $I$ para terminar en $p$.
- Cinco de la cuarta valen $u$ y terminan en $u$ sin pasos. La de posición 9
  vale $u+v$ y termina en $u$ usando $v$. Las seis de la quinta valen $v$
  y terminan en $v$ sin pasos.

Estos caminos consumen exactamente todos los huecos anteriores.
Se obtiene cada destino con la multiplicidad requerida.
Las rectas ordinarias producen los cuatro unitarios exteriores en las filas
de $D$. El resto de las filas está en su espacio porque los puntos de $L$
se cancelan en cada ecuación. De aquí $\operatorname{rg}D=4$.

Los dos sitios nacidos en la tercera fila tienen altura $J+u+v$, no entera.
Las otras alturas son enteras. En el camino de fuente $H$ el primer paso $u$
deja $H-u=2J+v$. Esta igualdad y $I+J=x$ impiden redondear conservando
los mismos caminos con los mismos espesores sin partir filas.

## 5. Redondear separando la altura común

Aumente en $t=1/2$ las abscisas no enteras y disminuya en $t$ las ordenadas
no enteras. Ajuste cada altura para conservar suma $n$.
En la tercera fila nacen las posiciones 1 y 7.
La primera tiene abscisa $J+u$ y ordenada $B+v$. La segunda tiene abscisa
$A_1+\cdots+A_4+u$ y ordenada $B-(A_1+\cdots+A_4)+J+v$.
La primera altura baja en $t$ y la segunda sube en $t$.
En los otros sitios con coordenadas no enteras ambas coordenadas horizontales
son semienteras no enteras, así que sus alturas no cambian.
Todos los sitios se vuelven enteros.

Los espesores pasan a ser
$$
                   p,I-t,2t,J-t,u,v .
$$
Las proyecciones en las filas originales conservan las comparaciones necesarias
por el margen del §3 y las igualdades entre coordenadas se conservan.
Entre las filas 2 y 3 se inserta la esquina de posición 7 antes que la de posición 1.
Ambas estaban entre esquinas consecutivas de la segunda fila o en un extremo,
manteniendo todas las anteriores. El mismo orden vale al insertar solo una.

Los huecos fuera de la antigua tercera fila se conservan.
En la cuarta y quinta, en cada hueco, o bien las dos coordenadas que se restan
son enteras o bien ambas son no enteras y sus cambios se cancelan.
Los huecos de la tercera fila se reemplazan por los siguientes.

- Fila de espesor $2t$. Los huecos con punto de $L$ pierden $t$.
  En lugar del primer par $J+u,v$ se usa un único $p+I-t$.
  El par $u,J+v$ pasa a $u,J+v-t$.
- Fila de espesor $J-t$. Los huecos con punto de $L$ ganan $t$.
  Los otros pares pasan a $J+u+t,v$ y $u+2t,J+v+t$.

Para las rectas sustituya los pasos $J,I$ por $J-t,2t,I-t$.
Las duraciones de la segunda fila conservan longitud $x$.
Las de la tercera, de longitudes $p+I-t$ y $p+I+t$, pasan a usar
$I-t$ y $2t,I-t$ respectivamente, terminando en $p$.
La fuente $H$ usa ahora $u,J-t,2t,J-t$ y termina en $v$.
La fuente $H+u$ usa $v,u,J-t,J-t,2t$ y termina en $u$.
Los otros caminos siguen igual. Esto explica la conservación del numerador.

Si se invierten los incrementos horizontales, se inserta primero la posición 1.
En la fila de espesor $2t$ quedan $J+u-t,v$ y $p+I-t$.
En la de espesor $J-t$ quedan $J+u+t,v+2t$ y $u,J+v+t$.
La fuente $H$ usa $u,J-t,J-t,2t$ y la fuente $H+u$ usa $v,u,J-t,2t,J-t$.
Las dos duraciones de la tercera fila intercambian sus papeles.
Los huecos con punto de $L$ cambian igual que antes. También funciona este redondeo.

Por otra parte, para cualesquiera pesos de esta geometría se tiene un certificado
entero si los pesos son enteros. Use cuatro filas con espesores $p,x,u,v$.
En cada fila ponga los huecos $A_1,\ldots,A_7$ y $A_8$ más la suma de los
espesores anteriores, sin edades positivas. Cada proyección sube en ordenada
sin cambiar abscisa. Las rectas consumen todos los huecos con los mismos caminos
del §4, sustituyendo $J,I$ por $x$. Cada duración termina en el exterior
de su fila sin pasos.

## 6. Control

Ejecute `python3 control_dos_semienteros.py`.
Vea `dos_semienteros.log`.
El programa trabaja con pesos y coordenadas duplicados.
Agrupa las intersecciones de cajas por sus mínimos coordenada a coordenada
y compara el numerador por inclusión y exclusión con el de las rectas.
Comprueba también los 512 redondeos que mantienen las coordenadas enteras
y redondean las otras dos de cada sitio en sentidos opuestos.
Los únicos dos que funcionan son los del §5.
Esta enumeración es auxiliar a la construcción.
