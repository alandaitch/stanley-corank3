# Rayos superpuestos y haces colineales

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Un punto elegido en cada dirección

Usamos las clases $F_p$, centros $p$ y tres rayos de
[Asignar tres rayos](ASIGNAR_TRES_RAYOS.md), abreviado ATRX.
Las direcciones en el plano de los centros son izquierda, abajo y noreste, en ese orden.
La clase $F_p$ tiene masa $W_p$.
Abreviamos [Particiones planas](PARTICIONES_PLANAS.md) como PPLX.
Los pesos individuales $a_s$ son enteros positivos arbitrarios.
En cada dirección $i$ llegan a $p$ los puntos de todas las clases
cuyo rayo abierto de dirección $i$ contiene $p$.
Puede llegar cualquier cantidad por dirección.

**Teorema candidato HCLX1.** En cada centro $p$ elijamos a lo sumo
un punto entre los recibidos por cada dirección.
Sea $L_p$ la unión de $F_p$ y los puntos elegidos en $p$.
Formemos una recta $L_p$ si tiene al menos dos puntos.
Las parejas restantes son ordinarias.
Si alguna terna queda independiente, hay una geometría de rango tres.
Vale Stanley para el dual con los pesos individuales indicados.

La elección se hace separadamente en cada centro.
El mismo punto puede ser elegido en varios centros del mismo rayo.
En el §4 admitiremos también varias entradas de una dirección.

## 2. Listas a lo largo de los rayos

Partimos de la partición inicial de ATRX, §§2–3.
El triángulo de cada centro tiene lado $W_p$.
Cada rayo recibido en dirección $i$ aporta un segmento paralelo a $v_i=e_j-e_k$,
donde $(i,j,k)$ es cíclico en $(1,2,3)$.
Subdividiremos cada segmento en los pesos individuales de su clase.
Permitiremos intercalar puntos de clases distintas.

En cada recta soporte ordenemos los centros según el sentido del rayo.
Llevemos una lista de individuos, inicialmente vacía.
Al pasar un centro, insertemos su clase como bloque en la lista de su dirección.
Si se eligió un individuo por esa dirección, insertemos la clase junto a él.
La ubicación es libre cuando no se hizo elección.
El orden interno de la clase es libre en cada dirección.

Estas operaciones se realizan independientemente en las tres direcciones.
En un cruce fuera de los centros no se altera ninguna lista.
En particular, dos piezas iniciales adyacentes leen la misma lista en su arista común.
En efecto, esa arista corresponde al tramo de rayo entre dos eventos,
según la comparación de máximos de ATRX, §4.
Antes de llegar a un centro se lee el lado superior de su pieza.
Después del centro se lee el lado inferior, que incluye la clase añadida.
Los órdenes se leen en el sentido de $v_i$ en ambos lados.

En cada cruce fuera de los centros formamos la partición de PPLX, §3,
con las listas recibidas, sin fusionar ternas.
Cada pareja de direcciones distintas aporta su paralelogramo.
Queda por explicar el refinamiento de las piezas de los centros.

## 3. Refinamiento de un centro

En el centro $p$ tenemos un triángulo $T_{W_p}$ y los segmentos de los individuos recibidos.
Omitimos una traslación entera.
Realizaremos otra partición por alturas, exclusivamente dentro de esta pieza.

El triángulo tiene altura cero.
Al segmento de longitud $a$ en dirección $v_i$ le asignamos un número $\delta$.
Tomamos altura cero en su inicio y $-a\delta$ en su fin.
En cada dirección elegimos los números en orden creciente estricto de la lista recibida.
Si hay elegido, le damos cero.
Si no lo hay, reservamos el lugar del cero para insertar la clase.
Tomemos como valores absolutos restantes potencias de cuatro.
Usemos exponentes enteros distintos entre todas las direcciones de este centro.
Así una suma de tres números de direcciones distintas solo se anula
si los tres son cero.

Como en ATRX, §2, tomamos el borde superior de la suma levantada.
Maximicemos la altura más el producto escalar por $\lambda=(\lambda_1,\lambda_2,\lambda_3)$,
módulo las constantes.
El triángulo elige las coordenadas máximas de $\lambda$.
Un segmento de dirección $i$ cambia de inicio a fin al cruzar
$$
                         \lambda_j-\lambda_k=\delta .                   \tag{1}
$$
En la igualdad se usa el segmento entero.
En $\lambda=0$ se obtiene la pieza central del refinamiento.
Es la suma del triángulo y de los segmentos elegidos, salvo traslación.

En los demás puntos solo pueden concurrir dos direcciones distintas de empate.
En efecto las tres diferencias cíclicas suman cero.
Una igualdad del triángulo se incluye con umbral cero.
Fuera del origen, la cara del triángulo es un vértice o una arista.
Esta última puede coincidir en dirección con el segmento del elegido.
Por tanto toda pieza bidimensional restante es un paralelogramo.
Si un lado incluye la arista del triángulo, subdividámoslo por los individuos de $F_p$.
Si además incluye el segmento de un elegido, ubiquémoslo junto a la clase
según el orden decidido en el §2.
Tomemos la cuadrícula correspondiente en cada paralelogramo.

En la frontera del refinamiento se obtienen los órdenes del §2.
Para el lado superior en dirección $i$ la coordenada $\lambda_i$ domina las otras dos.
Al aumentar $\lambda_j-\lambda_k$ se recorren los segmentos en orden de umbral.
En el inferior domina el máximo de $\lambda_j,\lambda_k$ frente a $\lambda_i$.
Además de los segmentos aparece la clase central en el umbral cero.
En este caso $\lambda_j-\lambda_k$ aumenta también en la lectura según $v_i$.
El mismo argumento sirve en cada arista interna de los paralelogramos.
Cada empate paralelo aporta el mismo intervalo en las dos lecturas.
Si hay varios individuos en ese intervalo usamos la misma subdivisión en ambas.
En la pieza central los lados superiores positivos corresponden a elegidos individuales.
Los lados inferiores pueden recibir varios contactos.
Todo vértice propio en la frontera está en un corte de la lista.
Todo lado superior positivo expuesto por el refinamiento es un intervalo individual.
Esto da la regla de contacto de [Polígonos truncados](POLIGONOS_TRUNCADOS.md).

### Cuenta

Por ATRX, §3, cada pareja de puntos de clases distintas interviene una sola vez.
Lo hace entre triángulo y segmento o entre segmentos de direcciones distintas.
En el refinamiento de cada centro vuelve a valer la misma cuenta.
Para comprobarlo varíense independientemente los pesos.
La partición no cambia de combinatoria porque todos los empates son independientes de los pesos.
En el área normalizada, cada coeficiente mixto de dos individuos que intervienen vale dos.
En cada pieza del refinamiento vale dos si intervienen allí y cero en otro caso.
Los pares internos de $F_p$ se cuentan únicamente en la pieza central.
Así, fuera de $L_p$, todos los pares que intervienen en ese centro son ordinarios.
Ninguna pareja se repite.
La existencia de una terna independiente da intercambio como en ATRX, §3.

La pieza central aporta al perfil
$$
                    [w(L_p)]-\sum_{s\in L_p\setminus F_p}[a_s],
                    \qquad w(A)=\sum_{s\in A} a_s .
$$
Esto incluye el símbolo individual si la clase es un punto sin elegidos.
En los demás casos equivale a los símbolos de la clase y el término de su recta.
Las cuadrículas aportan los términos de los pares restantes.
Así se obtiene todo el perfil y queda probado HCLX1. $\square$

## 4. Unir haces completos

Dibujemos las semirrectas de ATRX.
Un evento es un centro o un cruce de direcciones distintas.
Un haz entrante en una dirección consta de todos los individuos recibidos por ella.
Permitamos las operaciones de HCLX1 y también la siguiente.

**Extensión candidata HCLX2.** En ciertos centros $p$ elijamos todos los individuos recibidos,
aunque haya más de uno por dirección.
A estos centros los llamaremos completos.
Si un haz elegido en $p$ tiene al menos dos individuos en dirección $i$,
exijamos estas condiciones.

1. En sentido contrario a ese rayo, el evento anterior es un centro $q$.
   El segmento abierto desde $q$ hasta $p$ no contiene eventos.
2. El centro $q$ es completo y solo recibe individuos por la dirección $i$,
   o no recibe ninguno y se declara completo.
   El haz es por tanto exactamente $L_q$.
3. Cada $L_q$ de al menos dos individuos se consume así a lo sumo una vez.

Sustituyamos las rectas consumidas por las correspondientes rectas mayores.
Las rectas restantes y las parejas ordinarias dan la conclusión de HCLX1
si queda una terna independiente.

En efecto, en un centro completo dejamos entera la pieza inicial de ATRX.
Todo lado superior que mide un solo individuo sigue cumpliendo la regla de contacto.
En el caso de un haz mayor, su lado superior se apoya en un lado inferior entero de $q$.
El lado de $q$ tiene esa longitud por la segunda condición.
No hay vértices intermedios por la primera condición y porque $q$ tampoco se refina.
Los lados inferiores restantes aceptan cualquier subdivisión de las listas.
En particular se pueden adjuntar listas en los otros lados para continuar el §2.

En la cuenta de áreas, las parejas internas de un haz no intervienen en el nuevo centro.
Ya están en su recta anterior.
La pieza completa reúne las parejas entre haces distintos,
las de cada haz con $F_p$ y las internas de $F_p$.
Al consumir las rectas previas, se obtiene exactamente la recta $L_p$.
Cada cadena de consumo avanza en una sola dirección hasta su unión final.
En efecto, un centro que recibe por varias direcciones no puede ceder su recta después.
Así no hay ciclos y la tercera condición impide bifurcaciones.

El perfil de la pieza completa es
$$
                     [w(L_p)]-\sum_{i}[w(H_i)],
$$
donde $H_i$ es el haz entrante de dirección $i$.
Para un haz mayor que un individuo, el símbolo restado cancela el de $L_q$.
Para un individuo es exactamente el término de HCLX1.
Al final se obtiene el perfil de las rectas no consumidas como se pedía. $\square$

## 5. Cuadrículas y grados

Tomemos centros en $\{1,\ldots,m\}^2$ con $m\ge5$.
En cada centro usemos una clase de tamaño $s$, con $1\le s\le3$.
En cada centro interior $p$, elijamos un individuo de cada clase situada en
$$
               p+(1,0),\quad p+(0,1),\quad p-(1,1).
$$
Son direcciones 1, 2 y 3 respectivamente.
Para la elección por dirección $i$ usemos el individuo de índice $(i-1)\bmod s$,
desde cero.
En los centros del borde no hagamos elecciones.

HCLX1 da $(m-2)^2$ rectas de tamaño $s+3$.
Hay además rectas internas del borde de tamaño $s$ si $s\ge2$.
Todo individuo cuya clase esté en $\{3,\ldots,m-2\}^2$ pertenece
al menos a $1+\lfloor3/s\rfloor$ rectas de tamaño $s+3$.
En particular con $s=1$ todos esos puntos tienen cuatro rectas de cuatro.
Con $s=3$ cada uno tiene dos rectas de seis.
Para $m$ grande estas condiciones alcanzan una fracción de puntos que tiende a uno.
La superposición de rayos crece sin cota en cada dirección.

## 6. Una recta repartida en tres direcciones

Fijemos $m\ge2$.
Tomemos el origen y los $3m$ centros
$$
                (r,0),\quad (0,r),\quad (-r,-r),\qquad 1\le r\le m ,
$$
todos con un individuo.
Declaremos completos estos $3m+1$ centros.
Se puede añadir una cuadrícula de centros $(r,-2m-t)$ con $1\le r,t\le m$.
También tienen un individuo.
En cada centro añadido elijamos al individuo de $(r,0)$.
Si $r,t<m$, elijamos además a los de
$(r+1,-2m-t)$ y $(r-1,-2m-t-1)$ cuando sus índices estén en la cuadrícula.

En los tres brazos que llegan al origen solo hay eventos en sus centros.
Los rayos exteriores de cada brazo se alejan de los otros dos segmentos.
Los centros de la cuadrícula tienen ordenada menor que $-2m$ y diferencia $x-y>2m$.
Sus rayos no cortan ningún brazo.
El origen recibe tres haces de $m$ individuos cada uno.
HCLX2 produce una recta de $3m+1$ puntos.
Sus $m$ puntos de la forma $(r,0)$ participan además en las elecciones de la cuadrícula.
Para $2\le r<m$ cada uno de ellos pertenece a $m-1$ rectas adicionales de cuatro puntos.
Las incidencias quedan fijas. Los pesos siguen siendo independientes.

## 7. Cruces fuera de los centros

**Corolario candidato HCLX3.** En HCLX1 y HCLX2 se admiten también
ternas en los cruces fuera de los centros con las tres direcciones presentes.
En cada cruce se puede elegir cualquier anticadena en el producto de sus tres listas.
Se usan los órdenes ya propagados.

En efecto, PPLX, §§3–4, permite las fusiones sin cambiar el contorno ni sus cortes.
La cuenta de parejas garantiza que ninguna pareja de esas ternas se usa dos veces.
El perfil queda ajustado por las fusiones como en ATRX.
Esto prueba el corolario. $\square$

### Rectas de cuatro y muchas ternas

Usemos la cuadrícula $\{1,\ldots,8m\}^2$, con $m\ge1$.
Quitemos los centros con ambas coordenadas impares.
Tomemos un punto por centro, en total $N=48m^2$ puntos.
En cada centro de $[3,8m-2]^2$ seleccionemos el anterior más cercano en cada dirección.
Su distancia en pasos del rayo es uno o dos por paridad.
En los demás centros no elijamos ningún punto.
Por HCLX1 se obtiene una recta de cuatro por cada centro que selecciona.
Cada punto de $[5,8m-4]^2$ pertenece a cuatro de esas rectas.
En efecto, es seleccionado por el siguiente centro en cada una de sus tres direcciones.
Las excepciones están en la franja de borde, con $O(m)$ puntos.

En cada hueco con ambas coordenadas impares de $[2m+1,6m]^2$
llegan al menos $m$ individuos por cada dirección.
En la fila hay al menos $m$ posiciones pares a la derecha.
En la columna hay al menos $m$ posiciones pares hacia arriba.
Hacia el sudoeste tenemos al menos $m$ posiciones de ambas coordenadas pares.
En los primeros $m$ individuos de cada lista usemos la capa central de PPLX.
Corresponde a suma $\lfloor 3(m-1)/2\rfloor$ de posiciones desde cero.
Con $4m^2$ huecos se obtienen
$$
             4m^2\lceil3m^2/4\rceil\ \ge\ N^2/768
$$
ternas adicionales, con todos los pesos individuales libres.

## 8. Ensayos

El [programa](haces_colineales.py) se ejecuta con Python 3.10 o posterior y `-B`.
Requiere [el programa de ATRX](asignar_tres_rayos.py) en la misma carpeta.
Mantenga activas las aserciones.
Véase el [registro](haces_colineales.log).

El programa recorre los eventos de la partición inicial.
En cada centro no completo usa los umbrales del §3.
Obtiene los vértices y conserva los interiores.
Reconstruye el numerador de sus divisores en todos los grados por columnas.
Lo compara con el de la geometría y comprueba las parejas.

* Cuadrículas del §5 con $5\le m\le9$ y $1\le s\le3$.
  Se comprobaron también los grados interiores.
  Quince ensayos dieron 99 888 maximales.
* Tres haces del §6 con $2\le m\le11$.
  Se comprobaron las rectas de $3m+1$ y las incidencias adicionales.
  Diez ensayos dieron 31 754 maximales.
* En 160 ensayos aleatorios de HCLX1 se usaron entre seis y dieciocho centros.
  Cada clase tenía hasta cuatro individuos.
  Se obtuvieron 75 806 maximales y hubo rectas de hasta siete puntos.
* Cuadrículas con huecos del §7 para $m=1,2,3$.
  Se comprobaron también las cantidades de ternas y los grados interiores en rectas de cuatro.
  Los tres ensayos dieron 110 327 maximales.

En un primer ensayo falló el control de cantidad de maximales.
El programa ordenaba al revés los umbrales negativos.
Se corrigió su generación para que crezcan a lo largo de cada lista.
Los ensayos informados corresponden al programa corregido.
Las pruebas a mano no dependen de esos ensayos.

La opción `--entrada` recibe un objeto JSON con los campos siguientes.

* `centros` contiene pares de coordenadas enteras.
* `pesos` indica una lista de pesos individuales por centro.
  Los individuos se numeran desde cero concatenando las clases.
* `elegidos` da una lista por centro con los individuos seleccionados según HCLX1.
* `completos`, opcional, contiene los índices desde cero de los centros completos.
  Para estos centros se ignora su lista de elegidos y se usan todos los recibidos.
* `capas`, opcional, indica triples $[X,Y,h]$ para cruces del §7.
  En cada uno se toma la capa central de los primeros $h$ individuos por dirección.
  El programa inserta cada clase antes del elegido y al final si falta.

La entrada debe cumplir las condiciones del teorema correspondiente.
La salida da los pesos, las rectas largas, el vector $h$ y los exponentes máximos.
