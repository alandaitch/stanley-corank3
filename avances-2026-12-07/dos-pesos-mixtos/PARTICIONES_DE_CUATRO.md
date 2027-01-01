# Particiones en grupos de hasta cuatro dobles

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Pruebas candidatas asistidas por cómputo. No hay prueba general.
Ningún humano revisó este texto.

## 1. Enunciados

Sea $N$ un matroide sin lazos de rango tres.
Cada punto de su simplificación tiene peso igual a su multiplicidad.
Una recta $A$ contiene tres puntos unitarios y $g\ge2$ puntos dobles.
Quedan $y>0$ puntos exteriores, todos dobles.
Las rectas distintas de $A$ por cada unitario particionan los exteriores.
Llamamos grupos a las partes de estas tres particiones.
Llamamos libres a las rectas sin unitarios.
Contamos también las rectas de dos puntos.

Escribimos $(s,p,t,b)$ para las cantidades totales de grupos de tamaños uno a cuatro.
No admitimos grupos mayores.
Definimos
$$
 L=\binom y2+2y-p-3t-6b.
$$

**Teorema PCTT1.** Supongamos que todos los grupos tienen tamaño tres o cuatro.
Cada recta libre contiene dos o tres puntos.
Sea $q$ la cantidad de rectas libres de tres puntos.
Entonces el vector $h$ de independencia de $N^*$ es una O-sucesión pura.

**Teorema PCTT2.** Admitimos grupos de tamaños uno a cuatro.
Pedimos que toda recta libre tenga dos puntos.
Entonces se cumple la misma conclusión.

Ningún enunciado impone una cota sobre las caídas.
Los dos amplían el [ejemplo de masa treinta y uno](EJEMPLO_DE_MASA_TREINTA_Y_UNO.md).
El paso principal agrega las cantidades de grupos.
Los bloques de la construcción pueden carecer de geometría propia.

## 2. Criterio formal

Sean $n=3+2g+2y$ y $d=g-2$.
Las masas de las rectas, con repetición, son las siguientes.

| Origen | Masa | Cantidad |
|---|---|---|
| Recta inicial | $3+2g$ | $1$ |
| Grupo de tamaño $i$ | $1+2i$ | entrada $i$ de $(s,p,t,b)$ |
| Terna libre | $6$ | $q$ |
| Pareja libre | $4$ | $L+dy-3q$ |

En PCTT2 ponemos $q=0$.
Para la última fila contamos las parejas de dobles exteriores.
Restamos las parejas ya cubiertas por grupos.
Agregamos las $gy$ parejas entre el interior y el exterior.
Restamos tres parejas por terna libre.
En particular $L\ge0$, pues los grupos usan parejas exteriores distintas.

Basta reproducir las masas.
En efecto, por [Diferencias](DIFERENCIAS.md), §2, hasta grado $n-3$ vale
$$
 (1-z)^3 h(z)\equiv 1-\sum_F z^{n-w_F}\pmod {z^{n-2}}.              \tag{1}
$$
Los términos de puntos tienen grado al menos $n-2$.

Elegimos algunas entradas individuales entre los grupos.
Por cada grupo elegido de tamaño $i$ colocamos un ancho $2i$.
Pedimos que sumen $2y$.
Agregamos un ancho final $2g+2$.
Cada franja tiene por altura la suma de los anchos posteriores.
Numeramos columnas y filas desde uno.
La edad de una celda es la distancia mínima a una marca dominante.
Solo permitimos pasos hacia arriba o hacia la derecha.

Asignamos a cada marca $(x,v)$ el monomio de exponentes
$$
                     (x-1,v-1,n-1-x-v).
$$
Son no negativos por las alturas, y suman $n-3$.
Pedimos edades finitas.
Sea $C(z)$ el histograma de edades.
Sumamos las siguientes contribuciones para construir el histograma requerido.

| Recta sin ancho asignado | Coeficientes en grados crecientes |
|---|---|
| Grupo de uno | $1,1$ |
| Grupo de dos | $2,3,2,1$ |
| Grupo de tres | $3,5,4,3,2,1$ |
| Grupo de cuatro | $4,7,6,5,4,3,2,1$ |
| Pareja libre | $1,2,1$ |
| Terna libre | $2,4,3,2,1$ |

Justifiquemos el criterio sin suponer que los anchos representen un punto real.
Sea $E(z)$ la suma de $z^{x+v-2}$ sobre el tablero.
Sea $H(z)$ la serie de los divisores distintos.
Cada columna sobre una celda de edad $j$ tiene $n-x-v-j$ monomios.
Por tanto
$$
 (1-z)H(z)=E(z)-z^{n-2}C(1/z).
$$
Sumar las franjas da, incluyendo el ancho final,
$$
 (1-z)^2 E(z)\equiv 1-\sum_{\text{anchos }a} z^{n-1-a}
                        \pmod {z^{n-2}}.
$$
Cada fila de la tabla tiene polinomio
$(\ell-1-\sum_i z^{a_i}+z^{w})/(1-z)^2$.
Aquí $\ell$ cuenta puntos, $a_i$ son sus pesos y $w$ es su masa.
Así se verifica directamente la tabla.
En el numerador de $H$ cada fila aporta $-z^{n-w}$ hasta grado $n-3$.
Esto usa $a_i\le2$.
Se obtiene (1), luego $H=h$ por el grado.
Compárese [Contacto](CONTACTO_Y_TRES_CAIDAS.md), §2.

## 3. Concatenación para $g=2$

Descomponemos aditivamente $(s,p,t,b)$ en bloques de tamaños exteriores $y_i$.
Cada bloque cumple $s_i+2p_i+3t_i+4b_i=3y_i$.
Calculamos $L_i$ con su propio tamaño.
Entonces
$$
                   L=\sum_i L_i+\sum_{i<j} y_i y_j.                 \tag{2}
$$
Cada tablero local termina con ancho seis.
Concatenamos sus anchos anteriores y usamos el seis una sola vez.
Trasladamos cada tablero local a la derecha en $2\sum_{j<i}y_j$.
Lo subimos en $2\sum_{j>i}y_j$.
Debajo quedan rectángulos $2y_i$ por $2y_j$ para $j>i$.
Los dividimos en cuadrados de lado dos.
Marcamos cada esquina superior derecha.
Así agregamos las parejas cruzadas de (2).

Las edades de los cuadrados marcados se conservan.
Al salir hay que alcanzar su fila superior o su columna derecha.
Desde allí la marca propia cuesta a lo sumo un paso.
Salir también cuesta al menos uno.

Ordenamos los bloques por tamaño no decreciente.
Pedimos primer ancho al menos $\min(6,2y_i)$.
Las franjas posteriores superan la base trasladada en a lo sumo $(6-2y_i)_+$ filas.
En efecto, la primera franja siguiente alcanza esa cota como máximo.
Las posteriores tienen alturas menores o iguales.
Para esas filas pedimos edad local a lo sumo uno en la última columna.
Así tampoco se acortan las distancias locales al salir hacia la derecha.
No hay otra salida hacia marcas externas.

## 4. PCTT1

Escribimos $t=T$, $b=3f$, pues $3y=3t+4b$.
Así $y=T+4f$.
Cada partición tiene $a$ ternas y $e$ cuaternas con $3a+4e=y$.
Por tanto $a\equiv -T\bmod 4$ y $e\equiv T+f\bmod 3$.
Los totales respectivos son $T$ y $3f$.

Usamos solamente los siguientes pares $(T,f)$.
$$
 (0,2),(0,3),(3,0),(3,1),(4,2),(4,3),(8,1),(8,2).
$$

* Para $T=0$ tenemos $f\ge2$, pues $f=1$ daría $L=-4$.
  Todo entero desde dos es suma de doses y treses.
* Para $T>0$ divisible por tres tomamos $T/3$ bloques $(3,0)$.
  Si $f=1$, cambiamos uno por $(3,1)$.
  Para $f\ge2$ agregamos bloques del caso anterior.
* Para $T\equiv1\bmod3$ tenemos $T\ge4$ y $f\ge2$.
  En efecto $T=1$ exigiría tres ternas en cada partición como mínimo.
  Con $f=0,1$ cada partición requeriría respectivamente una o dos cuaternas como mínimo.
  Restamos $(4,2)$, salvo para $f=3$, cuando restamos $(4,3)$.
* Para $T\equiv2\bmod3$ tenemos $T\ge8$ y $f\ge1$.
  Para $T=2,5$ cada partición exigiría al menos dos o tres ternas respectivamente.
  Para $f=0$ exigiría dos cuaternas como mínimo.
  Restamos $(8,1)$, salvo para $f=2$, cuando restamos $(8,2)$.

Las restas dejan $T$ divisible por tres y $f$ distinto de uno.
Admitimos el resto nulo.

En cada bloque el [certificado](particiones_de_cuatro/ternas.txt) permite
$r=0,\ldots,\lfloor L_i/3\rfloor$ ternas libres.
Cada fila empieza por $T,f,a,e,r$.
Usamos primero $a$ anchos seis y después $e$ anchos ocho.
Siguen las marcas en pares de coordenadas.
Se verifican 112 tableros.

### Ternas entre bloques

Consideremos un rectángulo de $u$ por $v$ cuadrados.
Conservamos las marcas de la fila superior y de la columna derecha.
Podemos borrar cualquier subconjunto de marcas con la siguiente propiedad.
Cada cuadrado borrado conserva una marca vecina al norte o al este.

Las cuatro edades de un cuadrado borrado aumentan exactamente dos.
Las marcas del rectángulo tienen coordenadas pares locales.
Desde la esquina borrada hacen falta dos pasos hasta otra marca dominante.
La vecina conservada los alcanza.
Desde cualquier celda del cuadrado valen las mismas dos unidades adicionales.
Salir del rectángulo cuesta al menos tres pasos adicionales en una coordenada.
El margen de un cuadrado completo garantiza esa distancia.
El cambio de histograma es
$$
                (z^2-1)(1+z)^2=-1-2z+2z^3+z^4.
$$
Equivale a reemplazar tres parejas por una terna libre.

* Si $u=3$, borramos las primeras $v-1$ marcas de la primera columna desde abajo.
  También borramos la marca de la segunda columna en la fila $v-1$.
  Ambas marcas de esa fila conservan vecina superior.
  Las demás conservan vecina derecha.
  Tenemos $v=uv/3$ borrados.
  Para $v=3$ transponemos la regla si hace falta.
* En los otros casos $u,v\ge7$.
  Borramos las marcas con suma de índices par, fuera de los bordes reservados.
  La capacidad es al menos $(u-1)(v-1)/2\ge(uv+4)/3$.
  La desigualdad sigue de $(u-3)(v-3)\ge16$.

Los bloques de tamaño tres tienen $L_i=0$.
Si hay $j$ bloques mayores, el redondeo interno pierde a lo sumo $2j/3$.
Para $j\ge2$ lo cubre el margen $4/3$ de cada pareja de bloques mayores.
Para $j\le1$ todos los productos cruzados son múltiplos de tres.
Por (2) alcanzamos $\lfloor L/3\rfloor$.
Cada cantidad intermedia es posible, pues podemos conservar cualquier subconjunto de borrados.
La cuenta de parejas solo tiene que ser no negativa globalmente.

## 5. PCTT2

Usamos [98 tableros](particiones_de_cuatro/formas.txt).
Cada fila empieza por $y,s,p,t,b,c,d',a,e$.
Elegimos $c,d',a,e$ grupos de los cuatro tamaños respectivos.
Los anchos van de mayor a menor.
Siguen las marcas en pares de coordenadas.
El control comprueba los requisitos del §3 y los histogramas del §2.

Para $1\le y\le38$ generamos las particiones de $y$ en tamaños hasta cuatro.
Sumamos tres vectores de multiplicidades de esas particiones.
Entre las 121 062 sumas distintas, 121 060 tienen $L\ge0$.
El control obtiene cada una restando un bloque y usando un resto ya cubierto.
Se parte del vector cero.
La codificación usa base 128, sin acarreos porque $3y\le114$.
En la resta se busca una igualdad con una suma sin acarreo.

Para $y\ge39$ cada partición incluye partes iguales que suman doce.
En caso contrario sumaría como máximo $11+10+9+8=38$.
El tamaño elegido puede variar entre particiones.
Separamos esas partes en las tres particiones.
Quedan dos problemas de tamaños $12$ e $y-12$.
Ambos tienen $L\ge0$.
En efecto los grupos usan formalmente a lo sumo $9y/2$ parejas.
Esto da $L\ge y(y-6)/2$ para cualquier tamaño $y$.
Concluimos por inducción.

## 6. Aumento de $g$

Para $d=g-2>0$ trasladamos todo el tablero $2d$ filas hacia arriba.
Abajo agregamos $y$ por $d$ cuadrados de lado dos con sus marcas.
El ancho final aumenta en $2d$ como corresponde.
Las edades previas se conservan.
Esto prueba PCTT2 y cubre PCTT1 con $3q\le L$.

Falta PCTT1 con $3q>L$.
Construimos primero el tablero con $\lfloor L/3\rfloor$ ternas.
Usamos $r_i=\lfloor L_i/3\rfloor$ en cada bloque.
Esto es posible por (2) y la capacidad de los rectángulos cruzados.

Supongamos $d=1$.
En cada bloque consideramos índices $j$ entre uno e $y_i-1$.
Pedimos que no sean marcas las tres celdas
$$
                    (2j-1,1),\quad(2j,1),\quad(2j-1,2)
$$
del tablero previo, con abscisas locales y alturas globales.
Fuera del último bloque esto vale siempre por los cuadrados de abajo.
En el último bloque el control verifica $\lceil y_i/3\rceil$ índices no consecutivos.
Solo necesita comprobar los ocho tableros con $r_i$ máximo.
En los demás bloques bastan los índices impares.

Borramos las marcas correspondientes en la fila nueva de cuadrados.
La vecina derecha conservada aumenta la edad en dos.
Ninguna marca superior mejora esa distancia.
En efecto, para competir estrictamente debe dominar alguna celda del cuadrado.
Su abscisa local vale al menos $2j-1$.
Su suma de coordenadas, antes del traslado, debe ser menor que $2j+2$.
Estas son exactamente las tres celdas excluidas.
Podemos añadir al menos $\lceil y/3\rceil$ ternas, suficientes para este caso.

Para $d\ge2$ escribimos $d$ como suma de doses y treses.
Dividimos el rectángulo inferior horizontalmente según esa suma.
En cada franja de dos filas de cuadrados admitimos $y-1$ borrados.
Borramos todas las marcas inferiores salvo la última.
En cada franja de tres filas admitimos $y$ borrados por el §4.
Como $y\ge3$, tenemos $y-1\ge 2y/3$.
Podemos añadir al menos $\lceil dy/3\rceil$ ternas.
Junto con $\lfloor L/3\rfloor$ alcanzamos $\lfloor(L+dy)/3\rfloor$.
Esto termina la prueba.

## 7. Controles y límites

Ejecutar desde esta carpeta, con Python 3.12 y aserciones activas.

~~~sh
python3 -B particiones_de_cuatro/control.py | diff - particiones_de_cuatro/control.log
~~~

El [control](particiones_de_cuatro/control.py) verifica las marcas por distancias directas.
El [registro](particiones_de_cuatro/control.log) incluye la cobertura por tamaño.
La búsqueda usó recocido simulado.
Una variable local ocultaba la cantidad de grupos unitarios elegidos al guardar los datos.
La primera verificación falló por ese motivo.
Se corrigió la salida y se regeneraron los certificados.
La prueba utiliza únicamente los certificados y las cuentas indicadas.

Véase la [revisión independiente](REVISION_PARTICIONES_DE_CUATRO.md).
Quedan fuera grupos mayores y otras multiplicidades de los puntos.
