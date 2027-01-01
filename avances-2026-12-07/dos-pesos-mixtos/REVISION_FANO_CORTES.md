# Revisión independiente de FANO_CORTES

19 de diciembre de 2026. Codex, instancia distinta de la autora. Ningún humano revisó este texto. No leí código del autor. No hay prueba general de Stanley.

## Ronda 1. A mano

Dictamen favorable. No hallé objeciones al criterio ni a las consecuencias.

1. A partir de las ternas armé las tres palabras previas. En las tres filas, el centro 3 empareja $l,x$, el 4 empareja $l,d$, y el 5 empareja $x,d$ y $3,4$. Se cumple $a_l\le a_x$ incluso cuando $d<l$. Cada pareja final sin 5 tiene masa al menos $a_x+a_d$ porque el compañero alto domina al otro rótulo bajo. La cota superior $c+a_5$ vale también para $[l\,5]$. La masa total en 6 es $S+H+a_5$.
2. Para una ventana propia no sirven los extremos: los pesos positivos dejan masa no nula tanto antes como después. Al invertir se complementa la masa respecto del total de cada palabra, y la diferencia entre totales es la amplitud de la ventana. Si $q<\min(H,S)$, el corte $H$ no se sirve ni con una pareja ni con dos. Por inversión $D_5$ queda fijada con $J$ al medio y $C$ primero.
3. Si $D_4$ deja una letra suelta $y$ al final, el corte anterior supera a $c$ por $a_l+a_3-a_y>0$. Para llegar al segundo corte exige $a_l\ge a_y\ge a_x$. Si deja $B$ al final, el mismo corte queda a distancia $a_4+a_d>a_4$ del segundo. El primero solo sirve si $a_3\le a_d$. El argumento acepta las igualdades sin afirmar desigualdades estrictas por orden débil.
4. Verifiqué las ventanas de las construcciones desde $D_2$. El rótulo $d$ nunca excede 2. Para $D_4$ bastan $a_d\le a_3$ y $a_l\le a_3$. Si $q\ge H$, siempre se puede reservar otra pareja sin 5 para el final, incluso si hay varias parejas máximas. La pareja intermedia pesa al menos $a_l$ y la última pesa al menos $c$. Para $q\ge S$, el segundo corte con pareja máxima al final cae en la intersección de las ventanas, incluidos sus extremos. Las dos opciones con empate utilizan el primer corte en $[c,c+a_5]$ y el segundo exactamente en $c+H$. El peso del punto 6 no interviene.
5. Los antecedentes citados en G2, Criterio sin pesos y su revisión, la concordancia C7, el puente y Pegados son los correctos. Con pesos estrictos casi iguales, las dos parejas sin 5 pesan menos que $H$ y $S>H$. La reducción a $e_l+e_5\ge e_3+e_4$ es válida. El ejemplo de la revisión tiene $a_2=a_3$ en la segunda fila, así que $[24]$ iguala a $H$. El ejemplo $(1,2,3,4,5,6)$ de la primera fila tiene las tres parejas de masa 7 y permite usar un mismo corte para dos ventanas.

## Pruebas de las hipótesis

En la primera fila, cada alternativa puede ser la única. Doy $(a_0,\ldots,a_5)$ y las masas $(q,H,S)$.

- Solo $q\ge H$ con $(3,4,4,5,5,7)$, masas $(10,10,11)$.
- Solo $q\ge S$ con $(1,2,2,3,3,3)$, masas $(5,6,5)$.
- Solo $a_x=a_l$ con $(2,2,2,3,3,3)$, masas $(5,6,6)$.
- Solo $a_3=a_d$ con $(2,3,4,4,5,5)$, masas $(8,9,9)$.

En la segunda y la tercera fila, $a_3=a_d$ implica $a_2=a_3$ y entonces $[24]$ pesa $H$. La redundancia es correcta y útil para la fórmula común.

Fuera del orden de pesos, $(1,1,1,3,3,1)$ contradice la extensión literal en las tres filas. Se tendría $q=4\ge S=3$ y $a_l=a_x$. Las masas de los bloques en 5 son $6,2,1$ y en 6 son $4,4,2$. Por inversión bastan los órdenes $6,2,1$ y $6,1,2$ y $2,6,1$ en 5. En los dos primeros, la ventana de 6 obliga a un segundo corte de masa 6, sin posibilidad de servir luego el corte de 8 o 7. En el último, la primera ventana exige 2 y el segundo corte no puede superar 6. Todas las ventanas finales tienen amplitud 1.

## Control independiente de ejemplos

Implementé una búsqueda propia con las ternas literales. Para cada centro generé las permutaciones de las masas de los bloques. Conservé las listas de sumas parciales que sirven todos los cortes de alguna lista alcanzable anterior, sin fijar qué corte sirve a cuál. Verifiqué por separado el criterio. Para cada fila recorrí los 5005 sextetos no decrecientes de enteros de 1 a 10, con repeticiones. Coincidencia en los 15 015 casos. Es un control privado de ejemplos y la prueba no depende de él.

## Ronda 2. El §3 y la clasificación hasta siete puntos

Dictamen favorable. No leí código del autor. La extensión a las tres filas con una terna menos es válida. No hay parejas en $W_2,W_3$, de modo que borrar 3 después de abrir los bloques y luego borrar 2 da un inicio de pila para cualquier $D_4$. Confirmé de manera independiente la clasificación completa. El cómputo solo hace falta para aislar los 14 sistemas sin pila de dominancia en el orden puro. En los ocho casos restantes doy construcciones a mano.

**Antecedentes.** Pegados y dominancia, §9, ya tenía el total de 5596 sistemas y las 14 fallas con siete puntos. El puente, §6, y R3B, §13, tratan los seis fallos del criterio de parejas. R3B, §14, deja libre el primer centro de borrado. El resultado de orden prescrito para todo peso no se deduce de aquella libertad. No encontré la clasificación en la búsqueda por sistemas, fallas, Fano y orden por peso. El Lema 5 y su corolario de la raíz se aplican leyendo las letras de mayor a menor. El último peso se omite pues nunca es letra ni ancho de ventana.

**Cómputo independiente.** Construí todos los sistemas añadiendo el punto mayor. Sus ternas eligen un emparejamiento parcial de pares que aún no aparecen juntos en otra terna. Generé esos emparejamientos por índice decreciente de par, de modo que cada sistema aparece una vez. Para cada palabra permuté sus bloques y probé extensiones en profundidad. Una transición exige para cada corte propio anterior un corte propio nuevo tal que al contar por encima de cada umbral, el exceso de letras nuevas sea cero o uno. Esto equivale a la dominancia de dos lados pues la letra añadida es la más pesada. No se requieren los extremos para servir cortes propios. En tamaños 1 a 7 conté 1, 1, 2, 5, 26, 271 y 5596 sistemas. No hay fallas hasta seis puntos. Las 14 de siete se dividen en las seis del enunciado y las ocho siguientes.

**Seis más con la terna 345.** Son estas tres filas completas y las mismas sin la terna que termina en 3.

| Ternas | $l$ | $x$ | $d$ |
|---|---:|---:|---:|
| $013,025,046,124,156,236,345$ | 1 | 0 | 2 |
| $015,023,046,124,136,256,345$ | 2 | 0 | 1 |
| $015,024,036,123,146,256,345$ | 2 | 1 | 0 |

Con la notación del §2, ahora $a_l\ge a_x$. Ponemos $[l\,5]$ al final en $D_6$. Su primer corte cae en $[c,c+a_5]$ porque una letra de la pareja pertenece a $\{x,d\}$ y la otra a $\{3,4\}$. El segundo corte es $c+H$.

- Si $a_3\le c$, tomamos $D_4=3\ B\ x$ y $D_5=C\ J\ l$. El corte $c$ sirve a $a_3$ pues $c\le H$. El corte $c+H$ sirve a $a_3+b$ porque $0\le b-c=a_l-a_x\le a_4$. Ambos cortes de $D_5$ quedan servidos en $D_6$.
- Si $a_3>c$, tomamos $D_4=3\ x\ B$ y $D_5=J\ C\ l$. El corte $H$ sirve a los dos de $D_4$. El corte $c+H$ de $D_6$ sirve a los dos de $D_5$ puesto que $c\le a_5$.

Para las filas completas se empieza con $D_2=0\ 1$ y $D_3=d\ [l\,x]$. En ambas ramas, $a_3$ sirve a $a_d$. En las filas incompletas se abren las parejas y se borran las letras como en la extensión del §3.

**Los últimos dos, con la terna 456.** Son $015,026,034,124,136,235,456$ y $015,024,036,126,134,235,456$. Tomamos $(r,s)=(0,1)$ en el primero y $(1,0)$ en el segundo. Usamos
$$D_4=[s\,2]\ [r\,3],\qquad D_5=[23]\ [01]\ 4.$$
La palabra de 3 es libre. Para el paso a $D_4$ se abren las parejas y se borra 3, colocado último. Cada corte interior se sirve completando la pareja. Para $D_2$ se borra 2. Sea $E=a_2+a_3$, $R=a_0+a_1$. El corte $E$ sirve al de $D_4$ porque $0\le a_3-a_s\le a_4$.

- Si $R\le a_5$, tomamos $D_6=[r\,2]\ [s\,3]\ [45]$. El corte $E+R$ sirve a los dos de $D_5$.
- Si $R>a_5$, tomamos $D_6=[45]\ [r\,2]\ [s\,3]$. El primer corte $a_4+a_5$ sirve a $E$, pues $a_4<R\le E$. El segundo sirve a $E+R$ porque la diferencia es $a_4+a_5-(a_s+a_3)$, entre 0 y $a_5$ por $a_4<R\le a_s+a_3$.

La verificación por disyunciones descrita en la nota es otra vía válida. No audité su programa ni dependí de su salida.
