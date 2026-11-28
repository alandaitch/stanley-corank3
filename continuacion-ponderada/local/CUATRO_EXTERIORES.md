# Pesos arbitrarios con cuatro clases exteriores a una recta

**Teorema.** Supongamos que una recta $L$ contiene todas salvo cuatro clases del dual simplificado.
El $h$-vector admite una realización pura para multiplicidades positivas arbitrarias e independientes.
Con MARCO_SIN_INTERIOR.md, la conclusión vale con hasta cuatro excepciones.

## Escaleras y ventanas

Una composición de los grupos de una contracción tiene peso total $V$.
Cada corte interior $b$ determina una esquina $(V-b-1,b-1)$.
Estas esquinas generan su escalera bidimensional.
Su polinomio realiza el dual de la contracción de rango dos.
Esto sigue sumando rectángulos según los grupos sucesivos.

Borramos sucesivamente clases con sus pesos completos.
Los pesos exteriores de la escalera inferior suman $V+w$.
Los de la escalera superior suman $V$, donde $w$ pesa su centro.
Una esquina superior cabe bajo la inferior de corte $c$ exactamente cuando
$$b\le c\le b+w.$$
La condición para cada corte superior garantiza contención de escaleras.

Con esta contención, apilamos bajo el antiguo ideal tantas escaleras como copias del centro inferior.
La unión es un ideal porque su proyección superior cabe en la escalera inferior.
Todos los máximos antiguos suben por igual.
Los máximos nuevos alcanzan el último piso inferior sobre una esquina.
Ambos tipos tienen el grado total requerido.
Los polinomios satisfacen la identidad de borrado y contracción ponderados.
Si $x$ pesa $a$, dicha identidad es
$$H_N(t)=t^aH_{N\setminus x}(t)+[a]_t H_{N/x}(t).$$
Aquí $N/x$ suprime las copias restantes de $x$.
La identidad vale cuando borrar $x$ preserva el rango.
Se obtiene separando soportes generadores según contengan $x$.
Si al borrarlo queda rango dos, empezamos directamente con $[a]\times E_{N/x}$.
Esto corresponde al producto directo de la clase y la restricción restante.
Así basta verificar las ventanas entre filas sucesivas.

## Una ordenación común de las anclas

Cada recta determinada por exteriores encuentra $L$ en, como máximo, una clase.
Llamamos ancla a esa clase cuando existe.
Representamos cada ancla por un bloque.
Cuando dos rectas exteriores comparten ancla, ocupan el mismo bloque.
Una recta exterior sin ancla recibe su bloque propio, de peso base cero.
Los puntos de $L$ sin incidencias exteriores múltiples reciben bloques individuales.
Cada uno de estos últimos tiene su peso efectivo.

Ordenamos los bloques, poniendo primero los individuales sin incidencias, en cualquier orden.
Fijamos también una sucesión de centros exteriores.
En la fila con centro $x$, cada bloque conserva el peso de su ancla.
Para cada exterior futuro $y$, agregamos $w_y$ al bloque de la recta $xy$.
Los bloques positivos son exactamente los grupos de la contracción correspondiente.
Una fila puede contener bloques vacíos, que se omiten.
La última fila contiene únicamente las clases de $L$.

Comparamos cortes correspondientes al mismo prefijo de bloques.
Las contribuciones de las anclas y los puntos adicionales coinciden en cada fila.
Sólo cambian las sumas de los exteriores futuros.
Sean $P,Q$ los conjuntos exteriores correspondientes, en la fila anterior y la actual.
Para el centro actual $x$ exigimos
$$0\le w(P)-w(Q)\le w_x.$$
La exigencia se impone incluso en los prefijos con ceros.
Para un corte superior interior $b$, el corte inferior correspondiente también es interior.
En efecto, $b>0$ y $b+w_x<V+w_x$.

Escribamos $v_0,\ldots,v_3$ en orden de pesos no crecientes.
En cada prefijo $A$ de este orden basta verificar
$$0\le |P\cap A|-|Q\cap A|\le {\bf1}_{x\in A}.\tag{1}$$
Para demostrarlo, escribimos los pesos como suma ponderada de indicadores de prefijos.
Sus coeficientes son los saltos sucesivos entre pesos vecinos, incluyendo el último peso.
Todos son no negativos.

## Cuatro exteriores en posición general

Numeramos los exteriores por peso no creciente, con desempate arbitrario.
Cada pareja de exteriores determina una arista de $K_4$.
Dos aristas incidentes nunca comparten ancla.
Una identificación sólo puede emparejar aristas opuestas.
Denotamos por $A,B,C$ los emparejamientos $01/23$, $02/13$, $03/12$, respectivamente.

La tabla exhibe los órdenes de centros y bloques.
Cada par de aristas entre paréntesis constituye un solo bloque.
En cada fila se verifica (1) directamente, para cada prefijo y centro sucesivo.

| Identificaciones | Centros | Bloques |
|---|---|---|
| Ninguna | 0123 | 01, 13, 23, 03, 12, 02 |
| A | 0123 | 02, 12, (01 23), 13, 03 |
| B | 0123 | 01, 12, 23, (02 13), 03 |
| A B | 3012 | (02 13), 12, (01 23), 03 |
| C | 0123 | 01, 13, 23, (03 12), 02 |
| A C | 2013 | 02, (01 23), 13, (03 12) |
| B C | 0123 | 01, (03 12), 23, (02 13) |

Con tres identificaciones, los cuatro exteriores y sus tres anclas forman el plano de Fano.
Los demás puntos de $L$ se agregan mediante la extensión descrita abajo.
Fano admite una pila con primer centro en $L$ sobre cada orden de sus siete pesos.
El certificado finito se detalla en la última sección.

## Tres exteriores colineales

Supongamos que $T=012$ son colineales, y que $3$ evita esa recta.
Ordenamos $0,1,2$ por peso no creciente.
Hay cuatro bloques distintos $T,03,13,23$.
Diferentes rectas de estas cuatro comparten un exterior y por tanto nunca comparten ancla.

| Orden de pesos | Centros | Bloques |
|---|---|---|
| 0123 | 0123 | T, 23, 13, 03 |
| 0132 | 0132 | T, 23, 13, 03 |
| 0312 | 1032 | T, 23, 03, 13 |

Estos tres renglones verifican nuevamente (1).
Resta el orden con $3$ de peso máximo.
El número de enlaces anclados entre $03,13,23$ pertenece a $\{0,1,2,3\}$.
Además, la recta $T$ puede tener ancla o carecer de ella.
Hasta renumerar $0,1,2$, esto da ocho núcleos.
Conservamos todas las anclas y suficientes puntos adicionales para retener dos clases sobre $L$.
Por tanto cada núcleo tiene entre seis y ocho puntos.
Nuevamente, el certificado finito da un primer centro sobre $L$, para todos los órdenes requeridos.

Si los cuatro exteriores son colineales, el soporte está cubierto por dos rectas.
Aplicamos el caso de dos rectas de MARCO_SIN_INTERIOR.md.

## Recuperación de los puntos restantes

Sea $y$ el primer centro de una pila del núcleo, con $y\in L$.
Añadimos otra clase $x$ sobre $L$ sin incidencias exteriores múltiples.
Todas las demás rectas por $x$ son ordinarias.
En la composición correspondiente a $y$, el grupo $L\setminus y$ está presente.
Le agregamos $y$ y refinamos los otros grupos en puntos individuales.
Resulta una composición válida de los grupos de la contracción por $x$.
Cada corte antiguo $c$ reaparece como $c$ o como $c+w_y$.
Así la escalera nueva contiene la proyección antigua.
Apilamos $w_x$ escaleras debajo y obtenemos un certificado con centro $x\in L$.
La inducción permite recuperar todos los puntos restantes.

## Certificado finito

Numeramos los exteriores $0,1,2,3$ y las clases de $L$ desde cuatro.
Para Fano se usan las rectas
$$456,014,234,025,135,036,126.$$
Para cada núcleo triple, asignamos su ancla primero, cuando existe.
Luego asignamos las anclas de los enlaces $30,31,32$, hasta completar su cantidad.
Los pares restantes generan rectas ordinarias.

Cada registro de cert_nucleos_cuatro.txt.gz identifica un núcleo y un orden de pesos.
Sigue una lista de centros y grupos ordenados, usando máscaras binarias.
verifica_nucleos_cuatro.py comprueba los siguientes hechos mediante enteros.

1. Cada orden requerido aparece exactamente una vez.
2. Los grupos listados coinciden con todas las intersecciones de rectas activas.
3. El primer centro pertenece a $L$.
4. Cada corte superior tiene un corte anterior que cumple (1), sobre todo el núcleo.
5. La última extracción deja rango dos, y todas las anteriores preservan rango tres.

| Núcleo | Órdenes comprobados |
|---|---:|
| Fano | 5040 |
| Triple sin ancla; 0, 1, 2, 3 enlaces anclados | 180, 180, 180, 1260 |
| Triple con ancla; 0, 1, 2, 3 enlaces anclados | 180, 180, 1260, 10080 |
| Total | 18540 |

Los registros son testigos explícitos por desigualdades válidas en cada cono cerrado.
Permiten pesos arbitrariamente grandes y empates.
La verificación finita completa la demostración. ∎

cert_nucleos_cuatro.cpp regenera el certificado.
orden_anclas.py busca las ordenaciones de bloques según (1).
La revisión independiente reconstruyó los 18.540 casos y los patrones de anclas.
Sus controles son dominancia_etiquetas.cpp y rev_anclas_k4.py del directorio geometry.

## Cualquier cantidad de exteriores sin anclas compartidas

**Corolario.** Supongamos que ningún trío exterior es colineal.
Cada ancla de $L$ pertenece a lo sumo a una secante exterior.
Entonces hay una realización pura para todos los pesos y cualquier cantidad de exteriores.

**Demostración.** Numeremos los exteriores $0,\ldots,m-1$ por pesos no crecientes.
Usamos ese mismo orden para los centros.
Cada arista $ij$, con $i<j$, lleva un bloque propio.
Ordenamos por $j$ creciente y, a igual $j$, por $i$ decreciente.
Colocamos los puntos genéricos de $L$ antes de esos bloques.

Fijemos un prefijo de bloques y un prefijo de pesos $A=\{0,\ldots,k\}$.
Las columnas de aristas anteriores a cierto índice $r$ están completas.
La columna $r$ contiene un sufijo de sus posibles primeros índices.
Las columnas posteriores están vacías.
Sea $I_i$ el indicador de inclusión de la arista $ir$, para $i<r$.
Se cumple $I_i\le I_{i+1}$ cuando $i+1<r$.

Compare las filas con centros $i$ e $i+1$.
Si $k<i+1$, ambas sumas de exteriores futuros en $A$ son cero.
Si $i+1<r$ y $k\ge i+1$, las columnas completas aportan diferencia uno.
Para $k\ge r$, se añade $I_i-I_{i+1}$, que vale cero o menos uno.
Para $i+1=r$, la diferencia vale $I_i$ cuando $k\ge r$.
Para $i+1>r$, ambas cantidades son cero.
Así resulta (1) para todo prefijo.
Las ventanas y la construcción de escaleras demuestran el corolario. ∎
