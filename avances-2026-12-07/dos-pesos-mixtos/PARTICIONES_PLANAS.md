# Particiones planas y ternas de pesos individuales

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Tres clases

Trabajamos con una simplificación de rango tres y pesos enteros positivos arbitrarios.
Una recta larga tiene al menos tres puntos.

**Teorema candidato PPLX1.** Separemos los puntos en tres clases ordenadas no vacías.
Cada clase es uniforme de rango hasta tres o colineal.
Toda recta larga entre clases es una terna con un punto por clase.
Pidamos que las ternas entre clases formen una anticadena en el orden producto.
Entonces el vector $h$ del dual de la expansión es una O-sucesión pura.

En particular, podemos usar cualquier subconjunto de una capa $i+j+k=s$.
Aquí $i,j,k$ son posiciones en las respectivas listas, sin relación con los pesos.
Para $m$ puntos por clase una capa central contiene $\lceil 3m^2/4\rceil$ ternas.
No necesitamos pesos iguales dentro de una clase.
El §5 permite mezclar varias escalas en un árbol.

## 2. Particiones del triángulo

Usamos el criterio a mano de [Polígonos truncados](POLIGONOS_TRUNCADOS.md), §§1–4.
Escribamos $T_n=\{x\in\mathbb R_{\ge0}^3:\sum x_i=n\}$ para la masa total $n$.
Escribamos $[s]$ para un símbolo por entero positivo y $[0]=0$.
Usaremos estas piezas, también trasladadas dentro de $T_n$.

* Un triángulo $T_a$ aporta $[a]$.
* Un paralelogramo de lados $a,b$ aporta $[a+b]-[a]-[b]$.
* Un hexágono de lados opuestos iguales $a,b,c$ aporta $[a+b+c]-[a]-[b]-[c]$.

Usamos las direcciones $v_i=e_j-e_k$, donde $(i,j,k)$ es cíclico en $(1,2,3)$.
Los hexágonos son sumas de tres segmentos, uno por dirección.
En efecto, la suma de segmentos $[0,d_i]v_i$, trasladada hasta tener mínimos cero,
es el polígono
$$
           x\in T_D,\qquad x_i\le D-d_i,\qquad D=\sum d_i .
$$
Esto vale también si un $d_i$ se anula.
Para verlo, sus máximos son los indicados.
En cada extremo de una coordenada queda un lado de longitud $d_i$.
Son todos los lados del polígono escrito arriba.
Así se obtienen exactamente los truncamientos de la referencia.

Exigimos vértices enteros y que ningún vértice subdivida un lado superior.
Un lado superior corresponde al máximo de una coordenada.
Los lados inferiores pueden recibir varios contactos.
Para una geometría $Q$ usemos el perfil
$$
 P(Q)=\sum_{p\in Q}[a_p]+\sum_{L}
                  \left([w_L]-\sum_{p\in L}[a_p]\right).
$$
La suma recorre las rectas de la restricción, incluidas las de dos puntos.
Aquí $a_p$ es el peso individual y $w_L$ la masa de la recta.
En una clase colineal el perfil es el símbolo de su masa.
Lo mismo vale para un solo punto.

Basta que los aportes de las piezas sumen $P(Q)$.
Entonces los vértices interiores dan las ternas buscadas.
Los exponentes máximos se obtienen restando uno en cada coordenada.

## 3. La superficie de una partición plana

Demos a las clases masas $W_1,W_2,W_3$, de suma $n$.
Admitamos también una clase vacía.
Reservemos la esquina $x_i\ge n-W_i$ para la clase $i$ no vacía.
Es un traslado de $T_{W_i}$.
Queda un hexágono, o un paralelogramo con dos clases.
Es la imagen de $B=\prod_i[0,W_i]$ por
$$
                       \pi(u)_i=W_j-u_j+u_k.
$$
Se tiene $\pi(u)=\pi(0)+\sum_i u_i v_i$.

Subdividamos cada eje de la caja por los pesos de su lista ordenada.
Con tres clases, tomemos el ideal inferior generado por las ternas elegidas.
Sus elementos son celdas tridimensionales indexadas por posiciones de intervalos.
Sus alturas en el tercer índice forman una partición plana.

Fijemos dos intervalos en dos direcciones distintas.
En la columna de celdas correspondiente se ocupa un segmento inicial.
Tomemos como cara el rectángulo inmediatamente después del segmento.
Puede ser la base de la columna o su tapa.
Hagamos esto para todas las parejas de intervalos de clases distintas.

**Lema.** Las imágenes de las caras forman una partición cara a cara del hexágono.
Cada par de puntos de clases distintas aporta un paralelogramo con sus dos pesos.

**Prueba.** Prolonguemos los índices con un intervalo exterior por cada extremo de cada eje.
Asignemos valor uno si algún índice queda por debajo del primer intervalo.
Entre los restantes, asignemos cero si algún índice supera el último.
En los índices internos usemos el indicador del ideal.
En todo el producto el valor es decreciente en sentido débil.
Las caras escogidas separan valores distintos, incluso en el borde de la caja.

Cada fibra de $\pi$ es paralela a $(1,1,1)$.
En una fibra genérica que atraviesa $B$ hay una única caída de uno a cero.
Ocurre en una cara escogida, al entrar, dentro o al salir.
Por cierre y finitud se cubre toda la imagen.
Además dos puntos distintos de las caras no pueden compartir imagen.
De lo contrario, el primero sería estrictamente menor en las tres coordenadas.
Habría puntos de valor cero próximos al primero y de valor uno próximos al segundo.
Seguirían estrictamente ordenados, contradicción.
Esto incluye las caras de borde por la prolongación.
La proyección es por tanto inyectiva en la unión de las caras.
Como estas son caras de la misma cuadrícula, queda probado el lema. $\square$

Con una clase vacía se proyecta directamente el rectángulo cuadriculado.
También hay un paralelogramo por par de puntos de clases distintas.

Cada terna elegida corresponde a una celda maximal ocupada.
Sus tres caras superiores fueron escogidas.
Sus imágenes llenan la proyección de la celda entera.
En efecto, cada fibra que corta la celda sale por alguna de ellas.
Reemplacemos esos tres paralelogramos por el hexágono proyectado.
Sus seis lados son las seis aristas exteriores de los paralelogramos.
Dos reemplazos no usan la misma cara.
De hecho, dos ternas de una anticadena no pueden coincidir en dos posiciones.
Se conserva la partición cara a cara, con vértices enteros.

## 4. Uniones y órdenes de los lados

En cualquier triángulo leemos el lado inferior $i$ en dirección $v_i$.
Pidamos una lista por lado con los puntos de la geometría y sus pesos.
Las longitudes se miden en pasos del vector $v_i$.
La lista es admisible si todo vértice del lado está en un corte.
Los cortes son las sumas parciales, incluidos cero y total.
Podemos tener cortes sin vértice.

En el polígono central, los lados inferior y superior $i$ son paralelos a $v_i$.
Ambos se subdividen exactamente por la lista usada en el eje $i$ de $B$.
Para el inferior tenemos $u_j=W_j,u_k=0$.
Para el superior tenemos $u_j=0,u_k=W_k$.
En ambos casos corre $u_i$ de cero a $W_i$.
Las aristas se proyectan enteras, una por intervalo.
En efecto, las caras cubren el contorno y usan solo aristas de la cuadrícula.
La reunión de tres caras conserva sus aristas exteriores.

Usemos en cada esquina $i$ una partición de su clase con perfil correcto.
Pidamos que la lista usada en el eje $i$ sea admisible en su lado inferior $i$.
Este lado se apoya en el superior $i$ del polígono central.
Ningún vértice de la esquina cae dentro de una arista superior.
A la inversa, los cortes adicionales solo subdividen lados inferiores de la esquina.
Su interior queda separado de las demás piezas por $x_i=n-W_i$.
Dos esquinas solo pueden tocarse en un extremo común.
Así se respeta la regla de contacto del §2.

Los perfiles de las esquinas suman los términos internos.
Por cada pareja entre clases queda el término $[a+b]-[a]-[b]$.
Si la pareja pertenece a una terna, desaparecen los tres términos de pareja.
Los sustituye el término de la recta $[a+b+c]-[a]-[b]-[c]$.
Esto prueba la igualdad de perfiles para la unión.

Sean $Q_1,Q_2,Q_3$ las clases y $O_i(Q_l)$ sus listas admisibles.
En el eje $i$ usemos $O_i(Q_i)$.
La lista siguiente es admisible para el lado $i$ del triángulo mayor,
$$
       O_i(Q)=O_i(Q_k)\ O_i(Q_i)\ O_i(Q_j).                         \tag{1}
$$
En efecto, al aumentar $x_j$ se recorren esquina $k$, tramo central y esquina $j$.
Las listas de clases vacías se omiten.
La condición sobre contactos y (1) también valen con solo dos clases.

Una clase colineal se realiza con un único triángulo.
Todas las listas son admisibles.
Un uniforme admite cualquier lista en un lado prescrito.
Para comprobarlo usemos inducción, empezando con un solo punto.
Para prescribir el lado $i$ repartamos la lista en dos partes sucesivas no vacías.
Usemos las esquinas $k,j$ en ese orden y la clase $i$ vacía.
En cada hijo prescribamos su parte en el lado $i$.
Las listas enfrentadas al centro son las otras que proporciona la construcción.
No se precisan ternas entre las clases.
Entonces (1) da la lista pedida.
Esto completa PPLX1. $\square$

## 5. Árboles

**Teorema candidato PPLX2.** Distribuyamos los puntos en hojas no vacías de un árbol.
Cada nodo interno tiene dos o tres hijos numerados con índices distintos elegidos entre $1,2,3$.
Cada hoja es colineal y admite tres órdenes arbitrarios.
En cada nodo calculemos los tres órdenes por (1).
Las rectas largas permitidas son las hojas de tamaño suficiente y las ternas siguientes.
En cada nodo de tres hijos elijamos ternas entre sus hijos.
Las ternas elegidas allí forman una anticadena para
$O_1(Q_1),O_2(Q_2),O_3(Q_3)$.
Supongamos rango tres.
Entonces vale Stanley para el dual con pesos individuales arbitrarios.

Cada pareja aparece en una única recta.
Dentro de una hoja está determinada.
Fuera de ese caso, solo puede intervenir en el menor nodo que contiene ambos puntos.
En él, ningún par se repite por la anticadena.
Los pares sobrantes forman las rectas ordinarias.
Estos datos definen una geometría de rango tres cuando queda alguna terna independiente.
En efecto, las ternas no contenidas en rectas satisfacen intercambio de bases.
Al retirar un punto de una base, la otra base sale de la recta restante.
La construcción de §§3–4 aplicada desde las hojas prueba el resultado. $\square$

**Ejemplo.** Usemos $m=3^r$ puntos, $r\ge2$, en hojas individuales.
Tomemos el árbol ternario completo con todas las hojas a profundidad $r$.
En cada nodo con $s$ puntos por hijo elijamos la capa central.
En índices desde cero su suma es $h=\lfloor 3(s-1)/2\rfloor$.
La cantidad de ternas vale
$$
       \binom{h+2}{2}-3\binom{h-s+2}{2}=\lceil 3s^2/4\rceil
$$
por inclusión y exclusión, también para $s$ par.
Aquí usamos binomios nulos si el índice superior es menor que dos.
Como $s$ es impar en el árbol, el total de rectas largas es
$$
   \sum_{\ell=0}^{r-1}
       3^\ell \frac{3(3^{r-\ell-1})^2+1}{4}=\frac{m^2-1}{8}.
$$
Ya en la raíz quedan parejas entre clases fuera de las ternas.
Se tiene rango tres.

## 6. Uso numérico

Para pesos fijados basta igualar el perfil de la geometría.
Por ejemplo, con todas las rectas largas de tamaño tres, partamos del uniforme.
El cambio por cada terna de pesos $a,b,c$ es
$$
 [a+b+c]-[a+b]-[b+c]-[c+a]+[a]+[b]+[c].
$$
Basta reproducir la suma de estos cambios con otro sistema de ternas admisible.
Esto permite cambiar las incidencias al cambiar los pesos.

Por ejemplo, para siete puntos de peso uno y cuatro rectas de tres puntos
podemos usar clases uniformes de tamaños $2,2,3$ y la capa de suma dos.
Sus índices desde cero son $(0,0,2),(0,1,1),(1,0,1),(1,1,0)$.
Los pesos individuales arbitrarios requieren comprobar la igualdad numérica de nuevo.
Esta posibilidad de sustitución no asegura que siempre exista un árbol.

## 7. Comprobación auxiliar

El [programa](control_particiones_planas.py) se ejecuta con Python 3 y la opción `-B`.
Véase el [registro](particiones_planas.log).
Recorre todas las anticadenas en tres productos.

| Tamaños | Anticadenas |
|---|---:|
| 2, 2, 2 | 20 |
| 2, 2, 3 | 50 |
| 2, 3, 3 | 175 |

Cada anticadena se ensaya con tres elecciones de hojas y pesos.
Se agregan 320 árboles aleatorios y los ejemplos completos de 9 y 27 puntos.
Se comprueban la cobertura por triángulos unitarios y la regla de contacto.
Se reconstruyen las rectas y se controlan las parejas.
Las alturas de los divisores permiten comparar todos los coeficientes del numerador.
En total hubo 1 057 ensayos y 24 290 sitios, sin discrepancias.
La prueba a mano no depende de estos ensayos.
