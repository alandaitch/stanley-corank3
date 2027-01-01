# Cambios en cuadrados finitos con separación arbitraria

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usemos [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md), abreviado DMB.
Fijemos enteros $a\ge2$ y $B\ge b=2a-2$.
En una marcación admisible las edades no superan $B$.
Los triángulos iniciales son internos y disjuntos.
Son los desplazamientos de cada marca hacia abajo e izquierda en menos de $a$ pasos.
Llamemos regular al cuadrado de lado $a$ con solo la esquina superior derecha marcada.
El histograma cuenta las edades desde cero.

**Teorema candidato a mano.**
Sea
$$
  \mathcal L_{a,B}=\left\{v\in\mathbb Z^{B+1}:
    \sum_{j=0}^B v_j=0,\quad v_j=(j+1)v_0\ \ (0\le j<a)\right\}.
$$
Existen pares de marcaciones admisibles en cuadrados de un mismo lado fijo.
Sus diferencias de histogramas generan todo $\mathcal L_{a,B}$.
Se puede tomar cualquier lado suficientemente grande múltiplo de $a$.
En cada par ambas opciones coinciden cerca del borde.
Podemos exigir un margen regular común de cualquier espesor fijo múltiplo de $a$.
Los cambios de histograma se conservan dentro de cualquier tablero marcado que contenga esos cuadrados.
Se requieren $O_{a,B}(\|v\|_\infty)$ cambios para obtener $v$, usando ambos sentidos.
Se hacen en cuadrados disjuntos.

En particular, la generación en [Cambios enteros](CAMBIOS_ENTEROS_EN_LA_CARA.md) también admite piezas finitas.
Aquí la prueba no depende de aquella nota.
No se exige un procedimiento general para pegar dos patrones periódicos.

En los §§2–3 trabajamos con edad máxima $b$.
La unión de rectángulos admisibles disjuntos sigue siendo admisible por DMB.
Se pueden acortar distancias en la unión.
Un cuadrado regular conserva todas sus edades.
En efecto, las sumas de coordenadas de las marcas alcanzables dan las distancias por resta.
Desde un cuadrado regular, las marcas alcanzables de otro rectángulo tienen suma mayor.
Para verlo, tomemos el origen en la esquina inferior izquierda del cuadrado regular.
Otro rectángulo disjunto y alcanzable empieza en alguna coordenada de valor al menos $a$.
Sus marcas avanzan al menos $a-1$ más en esa coordenada.
La suma de coordenadas de cualquier marca alcanzable allí supera $2a-2$.

## 2. Cambiar la cantidad de marcas

**Un rectángulo de ocho marcas.**
Tomemos ancho $2a+1$ y alto $4a-1$.
Usemos coordenadas desde cero.
La tabla da las marcas, agrupadas por abscisa.

| Abscisa | Ordenadas |
|---|---|
| $a-1$ | $a-1,3a-2,4a-2$ |
| $a$ | $2a-2$ |
| $2a-1$ | $3a-1$ |
| $2a$ | $a-1,2a-1,4a-2$ |

Cada marca tiene ambas coordenadas al menos $a-1$.
Para la separación basta verificar que toda diferencia $(u,v)$ cumple
$\max(|u|,|v|,|u+v|)\ge a$.
En efecto, dos desplazamientos iniciales no pueden diferir en tal vector.
En una misma abscisa las ordenadas distan al menos $a$.
Entre abscisas distintas solo requieren atención las parejas de filas consecutivas de la tabla.
La primera y la última transición admiten la diferencia $(1,a-1)$.
Las otras diferencias entre filas consecutivas alcanzan $a$ en valor absoluto vertical.

Para comprobar la cobertura, escribamos $(x,y)$ para la celda.

- Si $x\le a-1$, usemos la primera abscisa para $y<a$ o $y\ge2a-1$.
  Alcanzamos la primera marca disponible allí en $b$ pasos como máximo.
  Para $a\le y\le2a-2$ usemos $(a,2a-2)$.
- Si $x\ge a$ e $y\le2a-1$, usemos la abscisa $2a$.
  Para $x=a$ e $y\le2a-2$ usemos en cambio $(a,2a-2)$.
  Las dos alturas inferiores de la última abscisa cubren los demás casos.
- Si $a\le x\le2a-1$ y $2a\le y\le3a-1$, usemos $(2a-1,3a-1)$.
  En los restantes casos usemos $(2a,4a-2)$.
  En efecto allí $x=2a$ con $y\ge2a$, o $x\ge a$ con $y\ge3a$.

Todos los caminos indicados tienen longitud a lo sumo $b$.

**Dos diferencias coprimas.**
Tomemos un bloque de ancho $w$, alto $h$ y $m$ marcas.
Pongamos $a$ copias en cada dirección.
En el mismo rectángulo de lados $aw,ah$ cabe una partición en cuadrados regulares.
Respecto de esa partición el cambio de cantidad de marcas es $a^2m-wh$.
Para el bloque de DMB, (1), con $r=1$, resulta $1-a$.
Para el rectángulo de ocho marcas resulta $1-2a$.
La segunda diferencia menos dos veces la primera da $-1$.
Estos rectángulos mayores caben en cuadrados con el resto regular, por divisibilidad.
Los cambios en las demás edades se tratarán por separado.

## 3. Transferencias entre las edades desde $a$ hasta $b$

Escribamos $e_j$ para el vector unitario de índice $j$.
Si $a=2$, solo hay una edad en este intervalo.
Supongamos $a\ge3$.
Fijemos $1\le d\le a-2$.
Construiremos dos cuadrados cuya diferencia de histogramas es
$$
                            e_{a+d}-e_a.                         \tag{1}
$$

Llamemos $B_r$ al bloque de DMB con ancho $a+r$ y alto $2a-r$.
Sus dos marcas son $(a-1,a-1)$ y la esquina superior derecha, en coordenadas internas.

### Disposición

Tomemos $N$ de DMB1.
Sea $P$ cualquier múltiplo de $a$ suficientemente grande.
Separamos el cuadrado de lado $P$ en tres franjas verticales consecutivas.

- A la izquierda usemos ancho $U$, múltiplo de $a(a+1)$, mayor que $N+10a$.
- En el medio usemos ancho $V$, múltiplo de $a(a+d)$, mayor que $N+10a$.
- A la derecha usemos el resto $P-U-V$, mayor que $N+10a$.

La abscisa cero es la primera de la franja central.
Tomemos una fila de ordenada cero a distancia al menos $N+20a$ de ambos bordes horizontales.
En cada franja describiremos un intervalo vertical central.
Encima y debajo usemos DMB1 con las mismas marcas en ambas opciones.
Esos rectángulos tienen ambos lados al menos $N$.
Todos los intervalos se leen con extremo derecho excluido.

**Izquierda.**
En $[0,2a-1)$ pongamos una fila de copias de $B_1$.
Añadamos debajo y encima capas regulares de altura $6a$ cada una.

**Medio.**
Pongamos $h=2a-d$.
Elijamos $\epsilon=0$ en la primera opción y $\epsilon=a$ en la segunda.
En $[1-h-\epsilon,1-\epsilon)$ pongamos una fila de copias de $B_d$.
Completemos con cuadrados regulares hasta ocupar el intervalo fijo
$$
                          [1-h-6a,1+6a).
$$
Las alturas de las capas regulares son $6a-\epsilon$ y $6a+\epsilon$.

**Derecha.**
En $[1-6a,1+6a)$ usemos solo cuadrados regulares.
En esta región regular las marcas tienen ordenadas múltiplos de $a$.

### Comparación

Solo cambian marcas de la franja central con ordenadas entre $-3a$ y cero.
Los rectángulos cubiertos por DMB1 quedan a distancia mayor que $b$ de esos cambios.
Las celdas de cuadrados regulares conservan las edades de su propia pieza.
En la franja central hay igual cantidad de cuadrados regulares en ambas opciones.

Las dos filas de bloques $B_d$ también tienen el mismo histograma.
Comparemos sus celdas mediante la traslación vertical de $-a$.
Los caminos de longitud hasta $b$ solo consultan marcas de las siguientes regiones.

- La propia fila de bloques $B_d$.
- La capa regular de la franja central que está encima.
- La parte regular de la franja derecha.

En efecto esos caminos no alcanzan la parte superior de las capas regulares.
Las tres regiones tienen las mismas marcas bajo la traslación, en todo el entorno consultado.
Así coinciden las edades correspondientes.
No afirmamos que coincidan con las edades de bloques aislados.

Falta comparar la fila $B_1$ de la franja izquierda.
Solo las celdas de ordenada cero pueden alcanzar marcas modificadas.
En la franja central las primeras marcas con ordenada cero tienen abscisas
$$
          a+d-1\quad(\epsilon=0),\qquad a-1\quad(\epsilon=a).
$$
Toda otra marca alcanzable de esa franja tiene suma de coordenadas al menos $a-1$.
La última copia de $B_1$ tiene marcas $(-2,a-1)$ y $(-1,2a-2)$.
En las demás copias todas las marcas tienen suma de coordenadas menor que $a-1$.
Por tanto las celdas de ordenada cero y abscisa a lo sumo $-2$ no cambian.

Solo queda $(-1,0)$.
En la franja izquierda su marca más próxima es $(-1,2a-2)$.
Cualquier marca superior de la misma franja queda más lejos.
En la franja central las marcas indicadas requieren $a+d$ y $a$ pasos respectivamente.
Ninguna marca de ordenada positiva en esa franja mejora esos caminos.
En efecto tiene ordenada al menos $a$ y abscisa al menos $a-1$.
La franja derecha está demasiado lejos.
Como $a+d\le 2a-2$, las dos edades son $a+d$ y $a$.
Esto da exactamente (1).

## 4. Mayores edades y conclusión

Para cada $b<l\le B$, tomemos [Islas de cola convexa](ISLAS_DE_COLA_CONVEXA.md), §1.
Su cuadrado se compara con un cuadrado regular subdividido en piezas de lado $a$.
La diferencia tiene última coordenada no nula en $l$, con valor uno.
Los lados son múltiplos de $a$.
Podemos ampliar los cuadrados con piezas regulares, conservando las cuentas altas.

En todos los pares usemos un mismo lado final, múltiplo de $a$ suficientemente grande.
Basta completar con piezas regulares.
Dejemos en cada caso un margen regular común de espesor al menos $3B$.
Entonces los cambios de marcas ocurren lejos del borde.
Ninguna celda exterior puede ser afectada.
Desde cualquier celda de entrada alcanza una marca interna en $B$ pasos como máximo.
Las marcas alteradas quedan más lejos.
Solo las celdas internas a distancia máxima $B$ de esas marcas pueden cambiar edades.
Desde esas celdas tampoco se alcanza el exterior en $B$ pasos.
Así la diferencia del par es independiente del tablero circundante.
Para las celdas exteriores se supone que tenían edad finita antes del cambio.

Todo cambio pertenece a $\mathcal L_{a,B}$ por el área y los triángulos iniciales.
Para generar $v$ eliminemos primero las coordenadas superiores a $b$, desde la más alta.
Usemos después el §2 para eliminar la coordenada cero.
Con ella se anulan las coordenadas hasta $a-1$.
Solo quedan las edades de $a$ a $b$, con suma cero.
Las transferencias (1) completan la eliminación.
Las diferencias usadas son fijas e independientes de la amplitud del margen adicional.
La cantidad de operaciones es lineal en la norma del vector inicial.
Esto prueba el teorema. $\square$

## 5. Comprobaciones auxiliares

El rectángulo del §2 surgió explorando $a=3,5,7$ con Z3.
La prueba exhibe todas las marcas y no depende de esa búsqueda.
El [programa](control_cambios_en_cuadrados_finitos.py) comprueba los siguientes casos con filas binarias.

- Para $2\le a\le70$, comprueba las ocho marcas, las distancias y las cuentas iniciales.
- Para $3\le a\le12$, ensaya cada $1\le d\le a-2$.
  Construye ambos cuadrados completos.
  Usa anchos múltiplos de $a(a+1)$.
  Rellena directamente los rectángulos fijos con filas regulares y filas de bloques $B_1$.
  Esto permite usar dimensiones menores que las del argumento de existencia.
  Verifica todas las cuentas en cada cuadrado y la diferencia (1).
  Repite la comparación con todas las celdas exteriores inmediatas marcadas.

El [registro](cambios_en_cuadrados_finitos.log) incluye las áreas.
Ejecutá con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_cambios_en_cuadrados_finitos.py
~~~
