# Un solo test exacto para el molde uniforme y todas las masas ordenadas

Supongamos que cada recta no ordinaria de una simplificación de rango tres es triple.
Fijemos los colores de las clases y un orden total de sus $k$ colores.
Un color recibe una masa común. Admitiremos masas crecientes, con posibles empates.
Tenemos $n$ clases y $T$ rectas triples.

El molde uniforme conserva un subconjunto de los ápices uniformes de una palabra ordenada.
La palabra indica un orden lineal de las clases, independiente del orden de colores.
La [fórmula de columnas](PRIVADAS.md) determina su polinomio.

**Teorema.** Son equivalentes las siguientes afirmaciones.

1. Para toda elección positiva de pesos ordenados existe un testigo del molde uniforme.
2. Existe un testigo para la única elección $w_i=B^{4^i}$, $0\le i<k$, con entero $B>n^3$.
3. Existe un mismo orden de clases y subconjunto de ápices válido para todos los pesos ordenados.

## Decodificación del volumen

La primera afirmación implica la segunda.
Para la implicación decisiva, fijemos un testigo de la segunda.
Los sitios se indexan por extremos $i<j$ de la palabra, con $j-i\ge2$.
Su altura original es la suma de las masas estrictamente entre ambos extremos.
Para el sitio borrado, sea $H_{ij}$ esa altura menos el mayor subintervalo retenido.
El intervalo vacío tiene altura cero y se admite como opción.
Sea $H_{ij}=0$ en un sitio retenido o con $j-i<2$.
En un sitio borrado, $H_{ij}$ es una suma no vacía de masas de clases.
En efecto, elegimos un subintervalo que alcanza el máximo y quitamos los extremos sobrantes.

El volumen perdido en el sitio es $w(i)w(j)H_{ij}$.
El volumen buscado es $\sum_{\{x,y,z\}\text{ triple}}w(x)w(y)w(z)$, por [relajación](../geometry/RELAJACION.md).
Al expandir el primer volumen, sus coeficientes son enteros no negativos.
Su suma no supera $n\binom{n-1}{2}<B$, contando las clases interiores por celda.
La suma de coeficientes del segundo volumen es $T<B$.
Los exponentes $4^a+4^b+4^c$ distinguen exactamente los multisets de tres colores.
En efecto, los dígitos en base cuatro son sus multiplicidades, entre cero y tres.
La igualdad de los volúmenes en base $B$ iguala todos sus coeficientes coloreados.

En el grado superior, el molde pierde un monomio por cada ápice borrado.
La relajación pide exactamente uno por cada triple.
Las celdas borradas son entonces $T$ y juntas suman $T$ términos positivos.
Por consiguiente cada altura $H_{ij}$ es la masa de una única clase.
Los tres colores de esos productos se corresponden, contando repeticiones, con los triples requeridos.

## La condición local permanece en todo el cono

Para un sitio borrado, los subintervalos propios excluyen la primera o la última clase interior.
Por tanto,
$$H_{ij}=\min\big(w(i+1)+H_{i+1,j},\ w(j-1)+H_{i,j-1}\big).$$
La fórmula incluye un único punto interior mediante los vecinos vacíos.
Sea $d$ el color de $H_{ij}$ en el test separado.
El término que alcanza la igualdad sólo puede contener la masa $w_d$ y cero.
En efecto, dos masas menores suman menos que $w_d$, y toda masa adicional es positiva.
Para el otro término, al menos uno de sus sumandos tiene color mayor o igual a $d$.
Estas dos propiedades dependen únicamente del orden de los colores y de los sitios retenidos.

Induzcamos por la distancia entre extremos en cualquier asignación de masas ordenadas.
El primer término distinguido sigue igualando $w_d$.
El otro sigue siendo como mínimo $w_d$.
La recurrencia produce exactamente las mismas etiquetas de color en toda la palabra.
Ahora coinciden los productos graduados $[w(i)]_t[H_{ij}]_t[w(j)]_t$, incluidos sus traslados de grado.
Así el testigo realiza el polinomio para todo el cono.
La tercera afirmación implica inmediatamente la primera. ∎

**Obstrucción.** Demos un color propio a cada punto.
Si $T>n-1$, ninguna palabra admite el molde uniforme con las masas separadas anteriores.
En efecto, cada triple queda identificada por sus tres colores.
La igualdad local exige que el punto interior esté inmediatamente junto a uno de sus extremos.
Por ello cada triple debe contener una pareja consecutiva de la palabra.
Hay $n-1$ parejas consecutivas. Cada una pertenece a una única recta.
La desigualdad anunciada impide tal palabra.
Esto incluye Fano y todos los sistemas triples de Steiner de orden al menos siete.
La obstrucción sólo concierne al molde uniforme.

## Certificados positivos tricolores densos

En tres colores de igual tamaño $m$, supongamos que existen $m^2$ triples arcoíris.
Supongamos también que existen exactamente $e$ triples dentro de cada color, y ninguna otra.
La tabla da testigos completos para todos los pesos comunes ordenados.

| $m$ | $e$ | Número de puntos | Número de triples |
| --- | --- | --- | --- |
| 3 | 1 | 9 | 12 |
| 5 | 2 | 15 | 31 |
| 7 | 7 | 21 | 70 |
| 9 | 12 | 27 | 117 |

La misma afirmación vale al permutar las tres masas, por simetría de las demandas.
steiner_tres.cert lista palabras y celdas borradas.
La prueba del certificado es finita y usa las dos condiciones locales anteriores.
Para cada sitio borrado con extremos del mismo color, su etiqueta es ese color.
Con extremos distintos, su etiqueta es el tercer color.
En las celdas retenidas la etiqueta es cero, fuera de los tres colores.
validar_steiner_tres.py recorre todos los sitios por longitud creciente y comprueba las dos condiciones.
Luego cuenta las cuatro demandas y verifica el polinomio mediante incidencias y pesos de control.
Esto demuestra el resultado del cuadro para cualquier incidencia con esas cantidades.

Como ejemplos genuinos, para $m=3,9$ se usan capas del espacio afín sobre $\mathbb F_3$.
Para $m=9$, se trunca a rango tres la geometría afín tridimensional.
Las tres capas tienen doce rectas propias cada una. Las otras ochenta y una son arcoíris.
Para $m=7$ se combinan tres planos de Fano con el cuadrado latino de orden siete.
Para $m=5$ se usan dos triples de cada color y un cuadrado latino de orden cinco.
El resultado es un espacio lineal al completar por pares. Las parejas nunca se repiten.
La conjetura para todos los pesos exteriores individuales sigue abierta.
