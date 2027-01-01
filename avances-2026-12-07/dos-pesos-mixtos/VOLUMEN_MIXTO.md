# Un solo conteo para todos los cruces de una familia de perfiles

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Criterio

Se usan los perfiles de [CPCOX1](CILINDROS_POR_COLOR.md), §1.
Hay $n$ puntos de una clase $T$ de peso común $a$ y $m$ puntos libres de $Q$
de pesos individuales $w_p$.
Cada perfil $P$ da cantidades $c_i(P)$ de la clase común y un color $P(p)$
por punto libre. Hay $r$ colores.

En la fila $i$ use un alfabeto con $n$ símbolos auxiliares numerados y los puntos libres.
Distinga las copias de cada fila. Forme
$$
 L_i(P)=\{1,\ldots,c_i(P)\}\ \sqcup\ \{p\in Q:P(p)=i\}.
$$
Los símbolos auxiliares son iniciales en cada fila.
No se necesita asignarles identidades de $T$.

**Teorema candidato VOLMX1.**
La prueba A de CPCOX1, para todos los pesos positivos, equivale a
$$
 \left|\bigcup_P\prod_{i=1}^r L_i(P)\right|=
 \left|\bigcup_P\prod_{i=1}^r\{1,\ldots,|L_i(P)|\}\right|.           \tag{1}
$$
Por tanto para una familia explícita, en todo rango fijo se puede decidir
su validez en tiempo polinómico en $n,m$ y el tamaño de la lista,
suponiendo acceso al rango de la matroide.
Se usa (1) y se conserva la prueba B de CPCOX1.
El resultado no acota el costo de encontrar la familia.

## 2. Demostración

Dé peso $a$ a cada símbolo auxiliar y $w_p$ a cada copia de $p$.
Sea $U$ el volumen ponderado de la izquierda, sumando por cada tupla distinta
el producto de los pesos de sus entradas.
Sea $V$ el cardinal de la unión de cajas con las anchuras ponderadas de los perfiles.
Con todos los pesos uno son los dos términos de (1).
El polinomio $U$ es multiafín en los $w_p$ porque una tupla
no puede usar el mismo punto libre dos veces.

Para una letra $p$ de peso variable $f$, fije los otros pesos.
Agrupe por eje $i=P(p)$ y llame $E_i$ a la unión de cajas proyectadas
del grupo al suprimir $i$.
Al pasar de peso cero a peso $f$, el cardinal del grupo aumenta en $f|E_i|$.
El exceso de multiplicidad al sumar los cardinales de los grupos es acotado
porque dos cilindros de ejes distintos se cortan en una caja acotada
o en un subconjunto suyo.
Este exceso no decrece y, para cada exponente, registra
el número de grupos incidentes menos uno si ese número es positivo.

Por tanto $V$ es afín en $f$ desde cero exactamente cuando
el exceso permanece constante.
Esto equivale al cruce de la prueba A para $p$ con los demás pesos fijados.
En efecto todo punto de dos cilindros debe estar ya en ambos grupos en peso cero
para que no haya aumento de exceso.
El razonamiento también da la pendiente al infinito
$$
                    \lim_{f\to\infty} V/f=\sum_i |E_i| .            \tag{2}
$$

Si vale (1), [VYLSX1](VOLUMEN_Y_LISTAS.md) da $U=V$
incluso antes de identificar los pesos de copias de distintas filas.
Así $V$ es afín en cada peso libre y vale la prueba A.

Recíprocamente suponga A. Fije $a=1$.
Las conclusiones sobre afinidad se extienden a pesos libres restantes nulos
por continuidad. En detalle, permita primero pesos reales no negativos.
El volumen de la unión se expresa por mínimos e inclusión y exclusión.
El cruce para pesos racionales positivos, incluido $a$, vale al despejar
denominadores y dilatar todas las cajas.
Equivalentemente, se conservan los volúmenes de exceso desde $f=0$
y las igualdades de afinidad pasan al límite.
Por tanto $V$ es un polinomio multiafín en los pesos libres,
por interpolación sucesiva en cero y uno.

Calcule su coeficiente de $\prod_{p\in S} w_p$.
Anule los demás pesos libres y tome sucesivamente para cada $p\in S$
la pendiente al infinito de la expresión restante.
En cada sumando de (2) se conserva una unión de cajas en las filas que quedan.
Si el siguiente punto libre tenía su color en una fila ya eliminada,
su caja es constante en ese peso y no contribuye a la pendiente.
En efecto quitar todas esas cajas modifica el volumen en una cantidad acotada
respecto de ese peso.
Por lo demás se aplica (2) en la dimensión restante.
En dimensión cero un producto sin filas cuenta uno si hay algún perfil
y la siguiente pendiente es cero.

Así se suma sobre las inyecciones de $S$ en los colores.
Para cada inyección se toman los perfiles que la realizan
y se cuenta la unión de las cajas de lados $c_i(P)$ en las filas no usadas.
Este es precisamente el coeficiente de $U$.
Fijar las posiciones de las letras libres en la tupla deja en las otras filas
los segmentos iniciales de símbolos auxiliares.
También para $S$ vacío coinciden los dos términos.
Esto prueba (1).

## 3. Costo

Para (1) bastan dos recorridos de a lo sumo $(n+m)^r$ tuplas cada uno,
probando pertenencia por la lista explícita.
La segunda prueba solo requiere los independientes $I\subseteq Q$
y las trazas en $Q$ de sus clausuras por CPCOX1.
Son $O((m+1)^r)$ conjuntos.
En el lado de las cajas se usan $(n+1)^r$ regiones con una cola por eje.
Para el lado matroidal se enumeran todos los cerrados de la matroide por
clausura de independientes de tamaño a lo sumo $r$.

Para un conjunto probado $S$ y un cerrado $F$,
el peso total de los $A\subseteq T$ con $A\cup S\subseteq F$,
con los factores de la prueba B, es cero si $S\not\subseteq F$
y es $z^{|T\setminus F|}$ en otro caso.
Restando en orden creciente los polinomios ya obtenidos
para cerrados estrictamente menores se recupera el peso de los $A$
con clausura exactamente $F$.
El del cerrado total es el deseado.
Son polinomios de grado a lo sumo $n$ con coeficientes de longitud polinómica,
pues cada uno es suma de a lo sumo $2^n$ productos de $n$ factores $z$ o $1-z$.
Esto termina la prueba. $\square$

## 4. Controles

El [programa](volumen_mixto.py) toma todas las familias no vacías de perfiles
hasta el tamaño indicado en el [registro](volumen_mixto.log) para cinco
elecciones de parámetros con rangos de dos a cinco.
En las 2 690 familias compara (1) con los cruces de la prueba A
dando a los pesos restantes valores entre uno y tres.
Las 282 positivas pasaron los ensayos y para cada negativa apareció un fallo.
La suficiencia de esos pesos pequeños fuera del control no se afirma.

~~~sh
python3 -B volumen_mixto.py | diff - volumen_mixto.log
~~~
