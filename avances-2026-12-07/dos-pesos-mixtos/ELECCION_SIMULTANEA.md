# Elección simultánea de sectores y relleno

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado candidato a mano

Use el problema de [Relleno del trípode](RELLENO_DEL_TRIPODE.md), §1.
Esta vez también se eligen los sectores.
Sea $G$ un ideal de orden puro no vacío de grado $d=D-3$.
Se dan las masas positivas $r_1,\ldots,r_p$ de suma $D$, con $p\ge2$.
Ponga
$$
           K=\max_j r_j,\qquad L=d+1,\qquad M=D-K.
$$
Se tiene $M\ge1$.
Escriba $R$ para la serie de la escalera de esas masas.
Buscamos sectores monótonos del ortante, con etiqueta $s$ y desplazamiento $\psi(v)=v+e_{s(v)}$.
Llame $Y$ al complemento de la imagen.
Para ellos buscamos un ideal puro $J$ de grado $L$ con
$$
                 J\setminus Y=\psi(G),\qquad H_{J\cap Y}=R.           \tag{1}
$$
Opcionalmente exija que los máximos de $J$, desplazados $w-1$ veces, certifiquen
$$
              t^w H_G(t)+(1+t+\cdots+t^{w-1})R(t)
$$
para todo peso entero $w\ge1$.

**Teorema.**
Ambas decisiones y la recuperación de un testigo admiten tiempo
$$
                       2^{O(K)}D^{K+O(1)}.
$$
Se cuentan operaciones sobre índices y contadores de tamaño polinómico en $D$.
En particular el algoritmo es polinómico en $D$ para $K$ acotado.
No se fijan centros ausentes ni se exige pureza en $J\cap Y$.
Se mantiene la condición completa (1).
El algoritmo no cubre los pasos definidos solamente por una firma sobre las caras.

## 2. Pruebas locales

Basta trabajar en el cubo entero $[0,L]^3$.
Las etiquetas se extienden al ortante truncando las coordenadas en $L$.
Solo decidimos pertenencias hasta el grado $L$.
Llame $F$ a los ausentes de $G$ hasta grado $d$.

Para cada posición $v$ decidiremos un bit $B(v)$ de pertenencia a $J$.
Las reglas son las siguientes.

- En la imagen, $B(\psi(u))$ es uno exactamente cuando $u\in G$.
- Todo punto de $G$ debe tener bit uno.
- Para cada grado $l$ la cantidad de ceros en $Y$ debe ser
  $$
                          q_l=\sum_j(l+1-D+r_j)_+ .                    \tag{2}
  $$
- Al bajar un paso desde un bit uno debe obtenerse otro uno.
- Cada $v\in F$ con bit uno necesita algún sucesor inmediato con bit uno.
  Para admitir el inflado exija además la misma etiqueta en ese sucesor.

La cuenta (2) sigue de $|Y_l|=l+1$ y del perfil de rango dos.
En grados menores que $M$ todos los puntos de $Y$ son obligatorios.
Solo quedan $K-1$ contadores para los grados de $M$ a $L$.
Puede no quedar ninguno.

Estas reglas son equivalentes al objetivo por los §§2 y 3 de Relleno del trípode.
En efecto, los puntos de $G$ quedan bajo sus imágenes.
Cada otro punto presente de grado inferior está en $F$.
Seguir los sucesores exigidos da pureza.
Al conservar su etiqueta hasta un maximal se obtiene la condición de inflado.
La necesidad, incluso para el peso dos, está demostrada en esa referencia.

Llamaremos débiles a las pruebas para el primer paso.
Las fuertes exigen además el inflado.

## 3. Construcción de la caja

Use las palabras de [Tres cadenas](TRES_CADENAS.md), §2, leídas al revés.
El estado contiene una esquina $b$ de la caja
$$
                          \prod_i [0,b_i].
$$
Se empieza con las tres coordenadas en $-1$.
Un intervalo hasta $-1$ es vacío.
Cada paso aumenta una coordenada $i$ en uno, hasta alcanzar $L$ en todas.
La nueva cara, de coordenada $i$ igual a $b_i+1$, recibe íntegramente la etiqueta $i$.
Aquí $b$ siempre denota la esquina anterior al paso.
Las posiciones ya incorporadas nunca cambian de etiqueta.
Se obtienen todas las particiones monótonas del cubo.

Guarde por eje la esquina inmediatamente posterior a su último aumento, si lo hubo.
Así, para una posición nueva $u$, se sabe si $u-e_i$ tiene etiqueta $i$.
Esto ocurre exactamente cuando existe y pertenece a la cara del aumento anterior por $i$.
Una preimagen de $u$ solo podría ser esa posición, por monotonía.
Por tanto se decide si $u$ pertenece a $Y$ antes de elegir su bit.
Las esquinas anteriores y $b$ tienen $D^{O(1)}$ posibilidades.

Para $j\ne i$, considere el sucesor $u+e_j$ cuando su grado no supera $L$.

- Si $u_j<b_j$, está en la misma cara y tiene etiqueta $i$.
- Si $u_j=b_j$, llegará en el próximo aumento por $j$.
  Tendrá etiqueta $j$ y pertenecerá a $Y$.
  En efecto, su única preimagen posible sería $u$, que tiene etiqueta $i$.

Llamaremos futuros a los sucesores del segundo caso.
Por ahora solo interesan los dos ejes transversales a $i$.

## 4. Información guardada en la frontera

La frontera $r$ de una caja no vacía consiste en los puntos $v_r=b_r$.
En las tres fronteras guarde los siguientes datos.

1. Para $\max(0,M-2)\le |v|\le L$, guarde las etiquetas.
2. Para $M\le |v|\le L$, guarde $B(v)$ si $v\in Y$ y $s(v)\ne r$.

Esto permite leer $B(v)$ en la frontera $r$ cuando $|v|\ge M-1$ y $s(v)\ne r$.
En efecto, sea $j=s(v)$.
El posible predecesor $v-e_j$ está en la misma frontera si existe.
Su etiqueta permite reconocer una imagen.
Entonces basta consultar $G$.
En $Y$ se usa el bit guardado o la obligatoriedad bajo $M$.

**Tamaño de la información.**
Fije $r$ y un grado.
Los otros dos ejes son $j,k$.
Al recorrer la diagonal aumentando $v_j$ disminuye $v_k$.
Por monotonía la etiqueta $k$ ocupa un tramo inicial y $j$ uno final.
El resto tiene etiqueta $r$.
Puede haber tramos vacíos.

El primer valor de $v_j$ con etiqueta $j$ indica el tramo final.
Si está vacío use el máximo permitido más uno.
Entre dos grados consecutivos con diagonal, ese umbral sube cero o una unidad.
En efecto, subir por $j$ conserva su etiqueta.
Bajar por $k$ también la conserva.
La primera operación acota el incremento por uno, salvo al tocar el borde $v_j=b_j$.
En ese borde basta la convención del tramo vacío.
Si el tramo anterior era vacío, el máximo permitido también sube a lo sumo uno.
La segunda operación impide un descenso.
Un valor menor que el umbral anterior tendría $v_k>0$ en la nueva diagonal.
El mismo razonamiento sirve leyendo el tramo de $k$ desde el otro extremo.
Las diagonales no vacías ocupan grados consecutivos.
Bastan dos umbrales iniciales y $O(K)$ bits por frontera.

En cada diagonal quedan como máximo dos puntos de $Y$ con etiqueta distinta de $r$.
Si dos tuvieran etiqueta $j$, tome el de menor coordenada $j$.
Desde él se llega al otro menos $e_j$ subiendo por $j$ y bajando por $k$.
Ese otro tendría preimagen, contradicción.
Lo mismo vale para $k$.
Por tanto los bits de pertenencia adicionales también cuestan $O(K)$ por frontera.
Sus posiciones se deducen de las etiquetas guardadas.

Al aumentar por $i$, la frontera $i$ recibe solo etiqueta $i$.
Las demás conservan sus datos y agregan los puntos nuevos que les corresponden.
No se necesita recuperar ningún bit descartado.

## 5. Transición

Al incorporar la cara de eje $i$ se imponen las primeras tres reglas del §2.
Las pertenencias forzadas son explícitas.
Las demás se eligen por el barrido del §6.

### Cierre por divisores

Verifique los predecesores transversales dentro de la misma cara.
Considere además cualquier posición nueva $u$ de bit uno con $u_i>0$.
Su predecesor $v=u-e_i$ pertenece a la frontera anterior $i$.

Si $s(v)=i$, la regla de la imagen ya exige $v\in G$.
En otro caso $u\in Y$.
Si $|u|\ge M$, la memoria del §4 proporciona $B(v)$.
Exija que sea uno.
Si $|u|<M$, se usa la siguiente comprobación anticipada.

**Comprobación anticipada.**
Al crear posiciones con sucesor futuro de grado menor que $M$, exija bit uno.
Es necesario porque dicho sucesor estará en $Y$ y será obligatorio.
Esto comprueba exactamente los cruces inferiores restantes.
No hace falta guardar sus etiquetas ni sus bits para ese fin.

### Sucesores

Para cada posición nueva $u\in F$ presente, su sucesor por $i$ está excluido.
Es su imagen.
En la modalidad fuerte exija que algún sucesor transversal de la propia cara esté presente.
Solo esos pueden conservar la etiqueta.

En la modalidad débil, pruebe lo mismo si no hay sucesor futuro.
Si lo hay y su grado es menor que $M$, servirá automáticamente.
En otro caso difiera la prueba hasta la llegada del último sucesor futuro.
No se guarda una lista de pruebas pendientes.

En efecto, considere una posición recién llegada $u$ de grado al menos $M$.
Para $u_i>0$ tome $v=u-e_i$.
Solo hay una prueba diferida posible desde $v$ cuando $v\in F$, $B(v)=1$ y $s(v)=j\ne i$.
La frontera anterior $i$ informa esos datos.
Llame $k$ al eje distinto de $i,j$.
Si $v_k=b_k$, aún falta $v+e_k$ y se mantiene la espera.
Si $v_k<b_k$, ese otro sucesor ya existe en la frontera anterior $i$.
Su etiqueta no puede ser $i$.
En efecto, bajar por $k$ impondría esa etiqueta a $v$.
Lea el bit del otro sucesor por el §4.
Exija que alguno de los dos bits, el suyo o $B(u)$, sea uno.
Esta prueba ocurre exactamente al llegar el último sucesor transversal pendiente.

## 6. Barrido de la cara y costo

Las reglas anteriores solo dejan condiciones individuales y relaciones entre vecinos en la nueva cara.
Para las pruebas de sucesores se pueden necesitar dos vecinos de una misma posición.
Los vecinos necesarios están en su propia columna o en una columna adyacente.
Recorra las columnas por valores crecientes de una coordenada transversal.

Una columna tiene a lo sumo $K-1$ bits libres.
En efecto, corresponden solo a grados entre $M$ y $L$.
Pruebe sus elecciones y efectúe las comprobaciones cuando estén disponibles las columnas necesarias.
Basta conservar las dos últimas columnas al elegir la siguiente.
Conserve también los bits que deberán quedar sobre las otras dos fronteras.
Son $O(K)$ en total por el §4.
Actualice los contadores de ceros en $Y$ y descarte excesos sobre (2).

Al terminar la cara, solo se guardan las esquinas, las fronteras y los contadores.
Cada comprobación futura depende únicamente de ellos.
Se pueden fusionar prefijos con esos datos iguales.
Cada posición se incorporó una sola vez y todas las pruebas quedaron resueltas al terminar.
Así, cualquier ejecución aceptada da una solución, extendiendo las etiquetas por truncamiento.
Recíprocamente, toda solución proporciona una palabra y sus bits, que pasan todas las pruebas.

Los $K-1$ contadores llevan valores entre cero y $L+1=D-1$.
Los umbrales, las esquinas y las posiciones del barrido tienen $D^{O(1)}$ posibilidades.
Los demás bits y elecciones por transición contribuyen $2^{O(K)}$.
Las pruebas de una transición se pueden realizar por recorrido en tiempo polinómico en $D$.
En total basta el tiempo anunciado, conservando además un predecesor para recuperar el testigo.

## 7. Más ejes

La misma prueba permite otra cota en dimensión fija $c\ge4$.
Suponga que se pide (1) con un perfil dado sobre $Y$.
Sea $L$ el grado siguiente al del ideal anterior.
Suponga que el perfil usa todo $Y$ salvo posiblemente en los últimos $k$ grados.
Tome $1\le k\le L+1$.

En cada frontera y grado, fije una etiqueta transversal $j$.
Fije todas las coordenadas salvo $j$ y otra transversal.
El §4 admite como máximo un punto libre de etiqueta $j$ por recta.
Hay $O((L+1)^{c-3})$ rectas.
Guarde las letras de la palabra de construcción de la caja, con $O(L+1)$ bits.
Así se recuperan todas las etiquetas sin usar umbrales.

Al llegar el último sucesor transversal, consulte los demás en la frontera del mismo eje.
Ninguno tiene etiqueta de ese eje, como en el §5.
El barrido de la cara ahora usa cortes de dimensión $c-2$.
Cada corte contiene $O(k(L+1)^{c-3})$ bits libres por la restricción de grados.
Los contadores necesitan $O(k\log(L+2))$ bits.
La palabra, los cortes, las fronteras y los contadores dan tiempo
$$
                         2^{O(k(L+1)^{c-3})}.
$$
Aquí el número de ejes se considera constante.
Esta extensión no da tiempo polinómico para $c\ge4$.

## 8. Programa y control

El [programa](control_eleccion_simultanea.py) produjo este [registro](eleccion_simultanea.log).
Se usó Python 3.12 con aserciones.
La función `resolver(G, masas, fuerte)` recibe todos los puntos de $G$ y las masas positivas.
Elija `True` para exigir el inflado y `False` para pedir el primer paso.
La respuesta positiva incluye la palabra de construcción y el conjunto $J$.
La respuesta negativa es `None`.

Se implementó el recorrido por cajas con memoria de fronteras.
El programa conserva explícitamente las etiquetas de frontera indicadas en el §4.
Los umbrales acotan la cantidad de listas posibles sin exigir su compresión.
Guarda también un testigo parcial por estado.
Reemplazar esta copia por un predecesor basta para reconstruir la misma respuesta.
Para entradas grandes puede ser necesario implementar la búsqueda sin recursión.

Por separado enumeré las etiquetas distintas hasta grado $d+1$.
Para cada una probé todas las selecciones no vacías de marcas de ese grado.
Generé los divisores de las marcas y las imágenes de las caras anteriores.
Verifiqué (1) y la condición de inflado por divisibilidad.
La comparación incluyó todas las particiones de $D$ en dos o más partes.
Probé todos los ideales puros no vacíos de grados cero y uno.
En grado dos tomé todos salvo permutaciones de ejes.
No exigí que procedieran de geometrías.
Contrasté además cada testigo obtenido.
Para el inflado comprobé directamente las series de pesos dos y tres.

| $d$ | Etiquetas | Ideales | Perfiles | Ninguno | Solo primero | Ambos |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 12 | 1 | 2 | 0 | 0 | 2 |
| 1 | 54 | 7 | 4 | 1 | 0 | 27 |
| 2 | 276 | 19 | 6 | 16 | 0 | 98 |

Las tres últimas columnas cuentan parejas de ideal y perfil con elección libre de sectores.
Para probar separadamente ambas modalidades repetí el contraste con palabras fijadas.
En grados cero y uno se usó una palabra por cada etiquetado distinto.
En grado dos tomé seis palabras.
Corresponden a los índices $0,50,100,150,200,250$ del enumerador de etiquetas.

| $d$ | Ninguno | Solo primero | Ambos |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 24 |
| 1 | 132 | 345 | 1035 |
| 2 | 206 | 171 | 307 |

No hubo diferencias.
Estos cálculos no intervienen en la prueba.

## 9. Firmas definidas solo en el simplex

**Extensión candidata a mano.**
La misma cota del §1 vale si se permite cualquier firma monótona en $B_L$.
Aquí $B_L$ consta de las ternas no negativas de grado a lo sumo $L$.
No se exige extensión de la firma al ortante.
Elija sectores y relleno simultáneamente.

Use [Sectores del simplex](SECTORES_DEL_SIMPLEX.md), §§1 y 6.
Las reglas del §2 siguen siendo exactas.
Enumere las ternas $b$ de suma $L+1$.
Un eje $i$ está activo en $v$ cuando $v_i\ge b_i$.
Distinga la caja sin activos de las regiones con activos.
Denote por $A_i$ aquellas con solo $i$ activo.
Escriba $A_{ij}$ para aquellas con $i,j$ activos.
Estos símbolos denotan regiones del dominio, independientemente de los bits elegidos.

### Caja sin activos

Detenga la construcción de los §§3 a 6 en la esquina $b-(1,1,1)$.
Si algún $b_i$ es cero, omita esta caja vacía.
Desde una posición interior, activar un eje $j$ produce necesariamente etiqueta $j$.
Así, los sucesores transversales futuros al salir de la caja conservan la descripción del §3.
En particular valen la comprobación anticipada de cierre y la prueba fuerte.
Se conservan los datos de frontera del §4 y los contadores.

En la modalidad débil quedan pedidos desde la caja hacia las regiones $A_i$.
Solo se difieren los que usan sucesores de grado al menos $M$.
Cada pedido pendiente nace en una frontera $i$ con etiqueta distinta de $i$.
Sus datos se leen por el §4.
Si el otro sucesor transversal está en la caja, también se lee en esa frontera.
En efecto, no puede tener etiqueta $i$, pues bajar impondría esa etiqueta al punto anterior.
Cuando ambos sucesores salen de la caja, sus bits se fijan previamente.

### Regiones de un eje activo

En $A_i$ todas las etiquetas son $i$.
Si $v_i>b_i$, hay preimagen $v-e_i$ y el bit queda determinado por $G$.
Si $v_i=b_i>0$, consulte si su predecesor tiene etiqueta $i$ en la caja anterior.
La esquina guardada para el último aumento por $i$ basta en cualquier grado.
Si $v_i=b_i=0$ no hay preimagen.
Por tanto solo hay bits libres en la cara $v_i=b_i$ y desde grado $M$.

Fije antes del barrido todos los bits libres de los dos bordes de esa cara.
Son los puntos con $v_j=b_j-1$ para algún $j\ne i$.
Cada borde aporta a lo sumo un punto por grado.
Así se resuelven los pedidos desde la caja que tocan dos regiones distintas.
Los que tocan una sola imponen condiciones individuales.

El cierre al bajar hacia la caja se prueba como en el §5.
Los bits de imagen requieren pertenencia del predecesor a $G$.
Para los otros, bajo $M$ ya se exigió cierre y desde $M$ sirve la memoria.
Dentro de $A_i$ exija cierre y sucesores por el barrido del §6.
Solo quedan por comprobar los pedidos y el cierre que tocan alguna región $A_{ij}$.

Cada prueba interior a $A_i$ usa solo columnas contiguas de la cara libre.
Las posiciones con $v_i>b_i$ tienen bits determinados, incluso en los bordes.
Un pedido hacia $A_{ij}$ parte de una posición con $v_j=b_j-1$.
Si el otro sucesor transversal sigue en $A_i$, mantiene esa misma igualdad.
Por tanto **todos** los bits de $A_i$ necesarios después del barrido quedaron fijados antes.

### Regiones de dos ejes activos

En $A_{ij}$ llame $k$ al eje restante.
Si $b_k=0$ esta región es vacía.
En otro caso escriba
$$
          x=v_i-b_i,\qquad y=v_j-b_j,\qquad l=x+y,\qquad
          0\le l\le b_k-1,\quad 0\le v_k\le b_k-1-l .
$$
Elija un camino de longitud $b_k$ en el plano $i,j$.
Llame $p_l$ a su primera coordenada, con $p_0=0$.
Los incrementos son cero o uno.
Gana $i$ si $x\ge p_{l+1}$, y $j$ en otro caso.

El punto está en $Y$ exactamente cuando $x=p_l$.
En efecto, si $x>p_l$ hay preimagen por $i$.
Si $x<p_l$ hay preimagen por $j$.
Para $x=p_l$ ninguna resta que mantenga dos activos sirve.
Una resta que desactive un eje deja como ganador al otro.
El eje inactivo no puede dar preimagen.
Por tanto en cada nivel $l$ solo hay una posición libre por grado.
Las demás pertenencias se calculan por $G$.

Antes de recorrer las regiones, fije el primer paso de cada camino no vacío.
Fije también el bit en $x=y=0$, $v_k=b_k-1$, si es libre.
Esta anticipación resuelve todo pedido que pueda tocar dos regiones de dos activos.
En efecto, solo puede originarse en $A_i$ con $v_j=b_j-1$ y $v_k=b_k-1$.
El grado de partida es menor que $L$.
Así se impone $v_i=b_i$, pues $\sum b_i=L+1$.
Ambos sucesores transversales tienen excesos cero.
Sus etiquetas también quedaron fijadas, como requiere la modalidad fuerte.

Recorra cada región $A_{ij}$ por valores crecientes de $l$.
Elija el paso siguiente y los bits del nivel, respetando las elecciones anticipadas.
Compruebe las reglas locales cuando se conozcan sus datos.
Los vecinos internos están en el mismo nivel o en uno contiguo.
Un vecino en una región de un activo tiene información ya fijada.
Esto incluye las pruebas de sucesores desde esas regiones.
En ellas compare también las etiquetas para la modalidad fuerte.
Un cruce entre uno y dos activos puede conservar la etiqueta original.
Conserve dos niveles anteriores de camino y bits al elegir el siguiente.

### Costo

Las elecciones anticipadas cuestan $2^{O(K)}$ por cada estado de la caja.
Procese las regiones sucesivamente y mantenga los mismos contadores globales.
Dentro de cada recorrido, el número de bits y decisiones locales es $O(K)$.
Las posiciones de caminos y barridos cuestan $D^{O(1)}$ posibilidades adicionales.
No queda ninguna interacción pendiente al terminar las tres regiones de dos activos.
Toda solución da una elección enumerada y toda aceptación satisface las reglas del §2.
Se obtiene de nuevo tiempo $2^{O(K)}D^{K+O(1)}$, con recuperación de un testigo.

## 10. Control de los límites entre regiones

Este [programa adicional](control_simplex_simultaneo.py) produjo el [registro del simplex](simplex_simultaneo.log).
Importa las utilidades del programa del §8.
El control prueba las interacciones entre regiones.
No implementa la búsqueda dinámica completa del §9.

Para $1\le L\le5$ enumeré todas las ternas $b$ de suma $L+1$.
Para cada una recorrí las palabras de la caja y los tres caminos independientes.
Las descripciones pueden repetirse.
El número antes de eliminar repeticiones es $6^{L+1}$ por el teorema multinomial.

Comprobé la monotonía y la descripción de $Y$ en cada región.
Señalé las posiciones exteriores a la caja que podrían exigir decisiones después de las anticipaciones.
En las regiones de dos activos incluí también las posibles decisiones del camino.
Para cada prueba local verifiqué que esas posiciones requieren como máximo una región pendiente.
Dentro de una región de dos activos verifiqué además la contigüidad de niveles.

| $L$ | Descripciones | Firmas distintas |
|---:|---:|---:|
| 1 | 36 | 12 |
| 2 | 216 | 60 |
| 3 | 1296 | 336 |
| 4 | 7776 | 1968 |
| 5 | 46656 | 11712 |

Hasta $L=3$ comparé las firmas con las restricciones de sectores del ortante.
Para las firmas sin extensión recorrí todos los ideales previos puros no vacíos.
Ensayé todas las selecciones no vacías de marcas superiores.
Retuve las que cumplían (1) para alguna partición con dos o más partes.
Verifiqué los sucesores de igual etiqueta contra los perfiles de pesos dos y tres.
La tabla cuenta ternas de firma, ideal y selección de marcas.
No se exige origen geométrico del ideal.

| $L$ | Firmas sin extensión | Solo primero | Con inflado |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 6 | 102 | 174 |
| 3 | 60 | 14700 | 22236 |

No hubo discrepancias.
