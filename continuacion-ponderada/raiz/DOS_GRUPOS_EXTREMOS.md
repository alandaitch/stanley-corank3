# Dos grupos grandes por contracción, con pesos independientes

**Teorema.** Sea $S$ un espacio lineal de rango tres con rectas de hasta tres puntos.
Supongamos que cada punto pertenece a lo sumo a dos triples.
Asignemos a todos sus puntos pesos enteros positivos arbitrarios.
El vector $h$ del dual ponderado es una O-sucesión pura.

No hay cota sobre la cantidad de puntos ni sobre el número de ciclos.
Por ejemplo, partamos de cualquier grafo cúbico simple.
Cada arista será un punto. Las tres aristas de cada vértice forman una recta.
Completamos con todas las parejas todavía descubiertas.
Dos vértices comparten hasta una arista. Así se obtiene una geometría genuina de rango tres.
Cada punto pertenece a exactamente dos triples. El teorema permite cualquier ponderación de sus aristas.

## Un criterio más general

Podemos incluir un núcleo de puntos unitarios cuyas rectas tengan cualquier longitud.
Cada recta que toca un punto de peso mayor debe tener hasta tres clases.
Agreguemos esos puntos por peso creciente, con un desempate fijo.
Al insertar $q$, las rectas por $q$ agrupan a los puntos ya presentes.
Llamamos $u$ al peso insertado inmediatamente antes. Inicialmente tomamos $u=1$.

**Criterio.** En cada paso pueden existir hasta dos grupos con masa superior a $u+1$.
Bajo esa condición, el dual ponderado admite un ideal puro.

En particular, para cada punto pesado pueden llegar a cerrarse hasta dos triples enteramente pesadas.
Se cierra una triple cuando incorporamos su último punto.
Cualquier otra triple cerrada entonces incluye un punto unitario y su grupo pesa hasta $u+1$.
Las triples que aún no se cerraron aportan individuales o grupos vacíos.
Este criterio demuestra el teorema inicial. También permite multiplicar todos los pesos por igual.

**Hasta seis pesos excepcionales.** Con hasta seis clases pesadas, la condición siempre vale.
En cada inserción hay como máximo cinco pesadas anteriores.
Tres grupos excesivos requerirían seis puntos pesados distintos.
Más generalmente, la última clase puede elegirse libremente.
Ordenamos sólo las demás por peso creciente.
En cada transición, el último peso ya utilizado sigue siendo el máximo entre los utilizados.
La prueba siguiente usa únicamente esa comparación.

## Qué ocurre al reagrupar parejas

La fila anterior contenía a todos los puntos anteriores excepto el último, de peso $u$.
La fila nueva los agrupa de otra manera e incorpora ese último punto.
Cada grupo tiene uno o dos puntos. Los pesos individuales son a lo sumo $u$.
Escribamos $A_1\ge A_2\ge\cdots$ y $B_1\ge B_2\ge\cdots$ para sus masas.
Podemos completar ambas listas con ceros.

**Lema.** Para todo $j\ge1$ vale $B_j\le A_j+u$.

**Prueba.** Si $B_j>A_j+u$, existen al menos $j$ grupos nuevos que superan ese umbral.
Cada uno contiene dos puntos, y ambos pesan estrictamente más que $A_j$.
Contamos así $2j$ puntos distintos.
En la fila anterior, cada punto de peso superior a $A_j$ exigía un grupo mayor que $A_j$.
Hay a lo sumo $j-1$ grupos así y cada uno contiene hasta dos puntos.
El último punto insertado eleva la capacidad a $2j-1$. Resulta una contradicción. $\square$

## Cómo construir el ideal

En cada fila ordenamos el grupo mayor primero y el segundo mayor al final.
Entre ellos colocamos los restantes en cualquier orden.
Los cortes interiores de una fila que suma $T$ producen rectángulos de anchuras $(c,T-c)$.
Su unión es la escalera de la contracción.
La [identidad por eliminación y contracción](MARCAS.md) permite apilar tantas copias como indica el peso nuevo.
La pila vieja se traslada en el tercer eje. Las cajas inferiores tienen el grado maximal requerido.
Basta que la nueva escalera contenga toda la proyección anterior.
Después del paso, esa proyección coincide con la nueva escalera.

Primero comprobamos la transición entre dos filas.
La fila anterior tiene masa total $T$. Para cada corte antiguo $c$ necesitamos un corte nuevo en $[c,c+u]$.
Ese corte dará mayor o igual anchura en ambas coordenadas.
Como $A_1\le c\le T-A_2$, el lema da
$$
B_1\le c+u,\qquad T+u-B_2\ge c.
$$
El menor y el mayor corte nuevos son precisamente $B_1$ y $T+u-B_2$.
Si alguno cae dentro de la ventana, terminamos.
En caso contrario, hay cortes antes y después de toda la ventana.
Cada salto entre ellos corresponde a un grupo interior y mide hasta $u+1$.
La ventana contiene $u+1$ enteros consecutivos. Siempre incluye un corte.

Si el núcleo unitario tiene rango tres, comenzamos con cualquier certificado del dual simple.
Para el primer centro pesado, su contracción divide ese núcleo en individuales o parejas.
Una caja previa $(X,Y,Z)$ requiere un corte en $[X,T-Z]$, donde $T=X+Y+Z$.
Esa ventana contiene al menos dos enteros por $Y\ge1$.
Sus extremos están entre uno y $T-1$. Ningún salto mayor que dos puede ocurrir en esta fila.
Luego queda cubierta, también con los grupos mayores en los extremos.

Si el núcleo tiene rango menor, llegamos al primer prefijo de rango tres.
El último punto de ese prefijo aumenta el rango de dos a tres.
La ponderación de las clases previas puede ser cualquiera.
Todo soporte generador incluye esa última clase y genera el rango dos precedente.
Por la fórmula de soportes, basta el producto de su intervalo con la escalera previa.
En esa escalera cada clase previa forma un grupo individual.
Su proyección también queda lista para el siguiente paso. Esto incluye un núcleo inicial vacío.
Cuando todos los puntos son unitarios sirve directamente el teorema del dual simple.
Queda completada la construcción en todas las ramas. $\square$

## Controles e intento de quitar la hipótesis

El [constructor](dos_grupos_extremos.py) comprobó los histogramas después de cada inserción.
Incluyó 120 configuraciones cúbicas y 160 sistemas mixtos con incidencias genuinas.
Reconstruyó 3.055 inserciones y contó 83.224.600 monomios sumados sobre los prefijos. [Registro](dos_grupos_extremos.log)

Una [segunda implementación](../hall/rev_dos_grupos_grandes.py) construyó 170 sistemas con 1.734 filas.
En 545 filas hubo dos grupos excesivos. Comparó 12.707.162 monomios. [Registro](../hall/rev_dos_grupos_grandes.log)

El lema numérico vale para cualquier $j$. La prueba de contención usa sólo los dos extremos.
Una ventana puede quedar dentro del hueco de un tercer grupo grande.
Un sistema genuino tiene pesos $(13,5,15,11,12,15,16)$, rotulados desde cero.
Sus triples son $025,345,246,156,036$. Todas las demás parejas son ordinarias.
La fila centrada en 5 tiene orden $(28,5,23)$ y primer corte 28.
Al insertar 6, los grupos miden $20,24,27$. El margen anterior es 15.
Los primeros cortes posibles son hasta 27. Los segundos empiezan en 44.
Ningún orden alcanza la ventana $[28,43]$.
[Búsqueda y verificación de incidencias](tres_grupos_fila_fija.py) · [Registro](tres_grupos_fila_fija.log)
Esto descarta prolongar siempre una fila fijada sin ajustar su orden.
La conjetura general permite reordenar las filas anteriores y construir otros ideales.
