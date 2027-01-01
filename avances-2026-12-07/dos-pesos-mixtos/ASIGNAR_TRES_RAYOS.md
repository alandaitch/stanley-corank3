# Asignar tres rayos a cada clase

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Construcción

Dividamos los puntos de la simplificación en clases no vacías $F_p$.
El peso individual $a_s$ es entero positivo y arbitrario.
Cada clase tiene masa $W_p$ y la masa total es $n$.
A cada clase asignemos un centro distinto $p=(x_p,y_p)$ en el plano real.
Pongamos $z_p=x_p-y_p$.
Del centro parten tres rayos de recta tropical, numerados así.

| Índice | Dirección | Ecuación |
|---|---|---|
| 1 | izquierda | $Y=y_p$, $X<x_p$ |
| 2 | abajo | $X=x_p$, $Y<y_p$ |
| 3 | noreste | $X-Y=z_p$, $X>x_p$ |

Usamos rayos abiertos. Un punto del plano recibe los rayos que lo contienen.
En cada dirección lleva una lista de los puntos de las clases recibidas.
Fijamos un orden total por dirección y lo restringimos a la lista.

**Teorema candidato ATRX1.** Se admiten las reglas siguientes.

1. En un centro sin rayos recibidos realizamos la clase por
   [Particiones planas](PARTICIONES_PLANAS.md), PPLX2, con los tres órdenes restringidos.
   También se permite una sola hoja colineal, incluso individual.
2. En un centro que recibe rayos pedimos a lo sumo uno por dirección.
   Cada rayo recibido procede de una clase individual.
   Formamos una recta con toda la clase del centro y esos puntos recibidos.
   Esto incluye el caso de una recta ordinaria.
3. En cada cruce fuera de los centros, con las tres direcciones presentes,
   podemos elegir una anticadena en el producto de las tres listas.
   Cada elemento de la anticadena da una recta de tres puntos.

Las parejas restantes son rectas ordinarias.
Cada pareja pertenece a una única recta.
Supongamos que queda alguna terna independiente.
Entonces los datos dan una geometría de rango tres.
El vector $h$ del dual de la expansión es una O-sucesión pura.

En particular supongamos que no hay repeticiones de $x$, de $y$ ni de $z$.
Solo se usan las reglas 1 y 3.
Los cruces triples corresponden a las ternas de centros $(c,a,b)$ tales que
$$
       x_c<x_a<x_b,\qquad y_c<y_b<y_a,\qquad x_a-y_b=z_c .           \tag{1}
$$
En efecto el punto de cruce es $(x_a,y_b)$.
El rayo de $c$ tiene índice 3, el de $a$ índice 2 y el de $b$ índice 1.
Con clases individuales se puede elegir cualquier subconjunto de esas ternas.

## 2. La partición inicial

Sea $T_n=\{u\in\mathbb R^3_{\ge0}:\sum u_i=n\}$.
Usamos las direcciones $v_i=e_j-e_k$ para $(i,j,k)$ cíclico en $(1,2,3)$.
Una arista paralela a $v_i$ se lee siempre en esa dirección.
Para cada centro levantemos los tres vértices de $T_{W_p}$.
Las alturas respectivas son $-W_px_p,-W_py_p,0$.
Sumemos los triángulos levantados mediante suma de Minkowski.

El borde superior de la suma proyecta una partición cara a cara de $T_n$.
En efecto, sobre cada punto se toma la altura máxima.
Su gráfica es una superficie poliédrica cóncava.
Cada cara superior se obtiene maximizando
$Xu_1+Yu_2+\text{altura}$, con $(X,Y)$ real.
Esto vale en las caras bidimensionales por el plano de soporte.
Si la suma es plana basta tomar la cara entera.
La superficie se proyecta inyectivamente por la elección de la altura máxima.
La proyección cubre $T_n$ por la suma de los triángulos sin levantar.

Para el máximo se suman las caras correspondientes de cada sumando.
Basta comparar
$$
                        X-x_p,\quad Y-y_p,\quad 0 .
$$
Un máximo único aporta un vértice de $T_{W_p}$.
Un empate doble aporta el segmento de longitud $W_p$ en la dirección $v_i$
del rayo recibido de índice $i$.
El empate triple aporta el triángulo entero.
Así, salvo traslaciones enteras, las piezas bidimensionales son exactamente las siguientes.

* En cada centro, el triángulo de su clase más los segmentos recibidos.
* Fuera de los centros, la suma de segmentos recibidos en dos o tres direcciones distintas.

Todos los vértices proyectados son enteros.
Los centros y los cruces dependen solo de los datos del plano.

## 3. Cuenta de las parejas

Dos centros distintos intervienen juntos exactamente una vez en uno de estos sentidos.

* El triángulo de uno y un segmento del otro.
* Dos segmentos de direcciones distintas.

Para probarlo, variemos las masas $W_p$ independientemente.
Las caras sumadas para cada $(X,Y)$ siguen siendo las mismas salvo escalas.
Usemos área normalizada por el área de $T_1$.
El área total es $(\sum_p W_p)^2$.
En una pieza sumemos por dirección las longitudes recibidas, con totales $d_i$.
Sea $w$ la masa de su triángulo, cero si falta.
Salvo traslación, la pieza es
$$
        u\in T_M,\qquad u_i\le M-d_i,\qquad M=w+\sum_i d_i .
$$
En efecto las sumas tienen estos máximos y mínimos cero.
Los lados superiores miden $d_i$ y los inferiores $w+d_i$.
No hay otras direcciones de lados, pues toda cara expuesta es suma de caras expuestas.
Por truncamiento el área es $M^2-\sum_i d_i^2$.
El coeficiente de $W_pW_q$ para $p\ne q$ es dos en los dos casos indicados.
En los demás casos es cero.
Comparando el área total queda probada la cuenta.

En particular la regla 2 usa cada pareja entre clases en su pieza correspondiente.
Las clases recibidas allí son individuales y de direcciones distintas.
En la regla 3 un par entre direcciones aparece en una sola pieza.
En ella la anticadena no repite dos posiciones.
Las parejas internas de las clases se resuelven en su centro.
Así las reglas no repiten ninguna pareja.
La condición de rango permite definir las bases como las ternas independientes.
Al quitar un elemento de una base, otra base sale de la recta de los dos restantes.
Esto prueba el intercambio.

## 4. Refinamiento y contactos

En el caso 1 ponemos la partición indicada en el triángulo.
En el caso 2 dejamos una pieza entera.
Fuera de los centros usamos la superficie de PPLX, §3.
Sus listas son las de los rayos recibidos.
En dos direcciones se usa la cuadrícula.
En tres direcciones fundimos las tres caras de cada terna elegida.

Los contactos internos cumplen así la regla de
[Polígonos truncados](POLIGONOS_TRUNCADOS.md).
Comprobemos también los contactos entre piezas iniciales.
Cada arista interior inicial corresponde a un empate común de los sumandos.
En detalle, entre dos caras adyacentes tomemos la media de sus funcionales.
Sus máximos comunes forman la arista.
En cada sumando se toman igualmente los máximos comunes.
Si el aporte común es un segmento, se trata de la misma dirección en las dos caras.
Por tanto ambos lados de la arista reciben las mismas clases en esa dirección,
contando además en el lado inferior la clase del centro si hay triángulo.
En efecto un triángulo aporta su lado inferior y nunca un lado superior positivo.
Un segmento paralelo aporta toda su longitud.
Los demás sumandos no aportan longitud.

En los cruces, PPLX, §4, subdivide cada lado por la lista exacta.
En el caso 1 todo vértice está en un corte de su lista.
En el caso 2 cada lado superior positivo corresponde a un solo individuo.
Los lados inferiores del caso 2 carecen de subdivisiones internas propias.
Los órdenes globales aseguran idénticos cortes de lista en ambas lecturas de una arista.
El lado superior tiene todos esos cortes como vértices.
En el inferior pueden faltar vértices propios.
Así ningún vértice cae dentro de un lado superior.
Sí se permiten cortes adicionales en los lados inferiores.

## 5. Perfil

Escribimos $[d]$ para el símbolo de masa $d$, con $[0]=0$.
Una pieza como en el §3 aporta $[M]-\sum_i[d_i]$.
El perfil requerido para la geometría es
$$
      \sum_s[a_s]+\sum_L\left([w_L]-\sum_{s\in L}[a_s]\right),
      \qquad w_L=\sum_{s\in L} a_s .
$$
El caso 1 da los símbolos individuales y los términos de las rectas internas.
En el caso 2 se obtiene $[M]-\sum_{s\text{ recibido}}[a_s]$.
Eso es la suma de los símbolos de la clase central y el término de su recta.
En cada cruce quedan los términos de pareja y de terna de PPLX.
El §3 garantiza que no falta ni se repite ningún término de recta.
Ahora Polígonos truncados, §§1–4, da los sitios en los vértices interiores.
Esto prueba ATRX1. $\square$

## 6. Una familia sin coloración de la raíz

**Corolario candidato ATRX2.** Para cada entero $m\ge1$ hay un sistema de $9m$ puntos
y $9\lceil 3m^2/4\rceil$ rectas largas, todas de tres puntos, con estas dos propiedades.

* Vale Stanley para el dual con todos los pesos individuales.
* No existe un árbol PPLX2 para sus incidencias, incluso permitiendo hojas colineales.

Usamos estos nueve centros, numerados desde cero.
$$
\begin{array}{c|rrrrrrrrr}
p&0&1&2&3&4&5&6&7&8\\
x_p&0&1&2&3&4&5&6&7&9\\
y_p&0&2&1&7&9&3&8&4&5\\
z_p&0&-1&1&-4&-5&2&-2&3&4
\end{array}
$$
Las siguientes ternas $(c,a,b)$ satisfacen (1).
$$
                 012,035,137,245,346,047,148,567,268 .                  \tag{2}
$$
En cada clase usemos $m$ puntos con etiquetas de cero a $m-1$.
El orden de la dirección 1 es inverso, los otros dos directos.
Tomemos la clase uniforme.
Para realizar los órdenes por PPLX basta dividir cada intervalo no individual
en dos subintervalos sucesivos, hijos 2 y 3.
La fórmula de concatenación de PPLX, §4, invierte solo el primer orden.

En cada cruce de (2) elijamos las ternas de posiciones, desde cero, de suma
$h=\lfloor3(m-1)/2\rfloor$.
Su número es
$\binom{h+2}{2}-3\binom{h-m+2}{2}=\lceil3m^2/4\rceil$,
tomando cero si el índice superior es menor que dos.
En otros cruces no elegimos ternas.
Esto da el recuento y la primera propiedad por ATRX1.
Hay ternas independientes porque hay más de tres puntos y ninguna recta mayor que tres.

### Obstrucción

En un árbol PPLX2 la raíz es interna por el rango tres.
Asigna colores en $\mathbb F_3$.
Son distintos para sus hijos y usan al menos dos valores.
Cada terna larga es monocolor o usa los tres colores.
En particular las ternas internas de una hoja colineal son monocolores.
Por tanto la suma de sus colores es cero.

En cada clase $p$ escribamos $f_p(i)$ para el color de su etiqueta $i$.
En cada cruce de (2) debe cumplirse
$$
      f_c(i)+f_a(j)+f_b(m-1-k)=0,\qquad i+j+k=h .                       \tag{3}
$$
Para $m\ge2$ esto fuerza funciones afines en las tres posiciones,
con igual pendiente al leerlas en los órdenes del cruce.
En efecto para $0\le i,j\le m-2$ comparemos las posiciones
$(i+1,j,k)$ e $(i,j+1,k)$.
Las diferencias sucesivas de las primeras dos funciones coinciden siempre que
$h-m\le i+j\le h-1$.
Estas igualdades conectan todas las diferencias.
Para cada $i$ se admite $j=m-2-i$.
Para $1\le i\le m-2$ se admite también $j=m-1-i$.
En este segundo caso $m\ge3$ y $h\ge m$.
Las mismas comparaciones sirven para cualquier par de funciones del cruce.

En los órdenes directos las pendientes cumplen $\lambda_c=\lambda_a=-\lambda_b$.
Los cruces $012,035,137$ dan
$\lambda_0=\lambda_1$, $\lambda_0=\lambda_3$ y $\lambda_1=\lambda_3$.
Para forzar el signo opuesto usamos también $245,346$.
Dan $\lambda_2=\lambda_4$ y $\lambda_3=\lambda_4$.
Como $012$ da $\lambda_0=-\lambda_2$, todas esas pendientes valen cero.
La lista (2) conecta las nueve clases. Todas las funciones son constantes en su clase.
Esto último vale también para $m=1$.

Por (3), las nueve constantes están en el núcleo de la matriz de incidencia de (2).
La submatriz que omite la fila $137$ y la columna 8 tiene determinante 2.
Aquí las filas siguen (2) y las columnas el orden numérico.
El rango sobre $\mathbb F_3$ es por tanto ocho, pues la constante global está en el núcleo.
Esto contradice el uso de dos colores y completa ATRX2. $\square$

La obstrucción solo concierne a esos árboles para las incidencias indicadas.
No descarta cambiar las incidencias conservando un perfil numérico.

## 7. Comprobación auxiliar

El [programa](asignar_tres_rayos.py) requiere Python 3.10 o posterior,
con las aserciones activas y la opción `-B`.
Véase el [registro](asignar_tres_rayos.log).
Genera los sitios interiores y reconstruye las rectas.
Comprueba las parejas, la cantidad de sitios y el numerador.
Para ello calcula todos los grados de los divisores mediante un barrido de columnas.

* ATRX2, desde $m=1$ hasta $m=16$, con tres ensayos por tamaño.
  En los 48 ensayos se comprueba también el rango $9m-1$ sobre $\mathbb F_3$.
  Se obtuvieron 145 956 maximales.
* Nueve ensayos con tres rayos recibidos en un mismo centro.
  La recta de ese centro mide desde cuatro hasta doce puntos.
  Se obtuvieron 135 maximales.
* Doscientos cuarenta sistemas aleatorios de seis a dieciséis centros.
  Se permiten coordenadas repetidas bajo las condiciones de ATRX1.
  Se prueba cada sistema con capas centrales y con una selección parcial de ellas.
  Los 480 ensayos dieron 59 505 maximales.
  Entre esos ensayos hubo 898 rectas de cuatro puntos o más, contando repeticiones.

La opción `--familia` recibe por la entrada estándar nueve listas de pesos de igual largo.
Por ejemplo, para $m=1$ podemos usar
`[[1],[2],[3],[4],[5],[6],[7],[8],[9]]`.
La opción `--entrada` recibe un objeto JSON con `centros` y `pesos`.
Usa centros de coordenadas enteras y una lista de pesos por centro.
Las clases sin rayos recibidos son uniformes.
La numeración de puntos empieza en cero y concatena las clases.
Se usa el orden inverso en la dirección 1 y el directo en las otras dos.
Se toman capas centrales en los cruces fuera de centros.
El campo opcional `ternas` permite indicar en cambio las ternas de esos cruces,
con la numeración global y respetando la condición de anticadena.
La salida da los pesos, las rectas largas, el vector $h$ y los exponentes máximos.
Los ensayos no intervienen en las pruebas a mano.
