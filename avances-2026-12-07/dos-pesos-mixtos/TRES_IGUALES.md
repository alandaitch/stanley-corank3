# Tres columnas de ancho consecutivo al peso de los centros

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$, $p=c+1$, $B=2c-1$ y $R=[p][c]$, con
$[t]=1+z+\cdots+z^{t-1}$ y $[0]=0$.
Usamos [Ampliar las edades en una tira](AMPLIAR_EDADES_EN_TIRAS.md), AETE, §1.
En una pila de capas de altura $c$ con tres columnas de ancho $p$
marcamos la esquina superior derecha de cada rectángulo ordinario.
Cada uno aporta $R$ al histograma de edades.
La edad es la menor distancia a una marca por pasos arriba o a la derecha.

**Teorema candidato TIG1.** Los cambios de histograma realizables
con separación $c$, edad máxima a lo sumo $B$ y tantas capas
ordinarias intactas como se quiera en ambos extremos comprenden todo
el retículo
$$
 \mathcal L=\{Q\in\mathbb Z[z]:\deg Q\le B,\quad Q(1)=0,\quad
                 Q_j=(j+1)Q_0\quad(0\le j<c)\}.
$$
En particular se cumple la hipótesis del cono de AETE1 para $p,p,p$.

Así, en la simplificación ponderada de un matroide sin lazos de rango
tres, fijemos una recta de centros con al menos seis exteriores.
Si tres exteriores pesan $c+1$ y hay suficientes centros de peso $c$,
el vector $h$ de independencia del dual es una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y de la masa exterior.
Los demás pesos son arbitrarios.

## 2. Contabilidad y fases

La base de cada columna es la última fila ya construida.
La cima es la última del tramo nuevo. Su fase es su altura módulo $c$.
Podemos traducir verticalmente todas las coordenadas de una operación.
Antes, después y entre operaciones se usan rectángulos ordinarios,
dejando márgenes comunes de más de $10(c+3p)$ filas como en
[Fases por unidad](FASES_POR_UNIDAD.md), FPUX, §3.
Si las bases tienen las fases deseadas, se alcanzan las alturas
exactas indicadas tras una traslación suficientemente alta múltiplo de $c$.

Para una operación que sube las columnas un total de $h$ filas
sumadas entre las tres, restamos del histograma la referencia $(h/c)R$.
Llamamos error al resultado. Los rectángulos ordinarios tienen error cero.
En una pila completada a la misma altura múltiplo de $c$ en las tres
columnas, los errores sumados dan el cambio de histograma.

Los ajustes de FPUX, §§3 y 4, llevan las fases a cualquier terna de
la misma suma módulo $c$ sin error. En efecto, en las dos últimas
columnas los intercambios de etiquetas y de alturas permiten transferir
$p\equiv1$ entre ambas. Para cambiar la primera se ajusta la segunda
a la primera menos uno y se aplica el intercambio de alturas de monto
uno en las dos primeras. El contacto con la tercera funciona para
cualquier fase porque la diagonal tiene suma local $p$.
Las fórmulas de FPUX dan error cero al ser iguales los anchos.

Para $0\le j<c$ sea
$$
                  D_j=z^c([c]+z^j),\qquad V_j=D_j-R/c .
$$
Construimos operaciones $A_j$ con error $-V_j$ y suma de fases
disminuida en uno, y $B_j$ con error $V_j$ y suma aumentada en uno.

## 3. Una fila menos

En las dos últimas columnas usemos abscisas locales $1,\ldots,2p$.
Fijemos $r=j+1$, de modo que $1\le r\le c$.
Para $A_j$ las bases son $(r,0)$ y las cimas $(c,c+r-1)$.
Las únicas marcas nuevas están en
$$
                   (p+r,c),\qquad(2p,c+r-1).
$$
En la columna izquierda de la pareja no se marca la cima.
La esquina ordinaria siguiente queda en $(p,2c)$.
Si $r=c$ esta columna no crece.

Consideremos primero la variante con cima y marca derechas una fila
más arriba, a altura $c+r$. Es el intercambio de alturas de FPUX
para $r<c$. La parte izquierda usa la marca intermedia y aporta
$z^r[p][c-r]$. En la derecha el rectángulo inicial de ancho $r$
y altura $c$ usa la misma marca. El resto usa la esquina derecha.
El total de la pareja vale
$$
 z^r[p][c-r]+[r][c]+[p-r][c+r]+z^{p-r}[r]^2=2R.
$$
La identidad vale también para $r=c$, pues se reduce a
$[c]^2+[2c]+z[c]^2=2R$.

Al bajar la esquina una fila se mantienen las asignaciones.
La suma de coordenadas de la esquina aún excede en $c$ la de la
marca intermedia. Las dos esquinas de base tienen suma a lo sumo
la de la intermedia, y las celdas de la izquierda sobre su cima
solo pueden cruzar hacia una esquina a distancia horizontal
al menos $p$ desde su borde. La primera columna de la terna queda
ordinaria con fase libre. Así no hay otras modificaciones.
La pérdida en la derecha es
$$
             z^{c+r-1}[p-r]+z^c[r]=D_j.
$$
En efecto, los dos términos corresponden respectivamente a las
abscisas mayores que $p+r$ y a las restantes de la columna derecha.
La altura total añadida es $2c-1$ y el histograma es $2R-D_j$.
Luego el error es $-V_j$.

## 4. Una fila más

Usamos una pareja seguida de una tercera columna solo cuando hace
falta. Para $j=0$ tomamos la pareja terminal, dejando una columna
ordinaria a su izquierda. Para $j\ge1$ tomamos la pareja inicial.
Las abscisas se cuentan siempre desde uno al inicio de la pareja.
En la primera columna de la pareja, con base cero y cima $2c+1$,
ponemos las marcas
$$
                          (c,p),\qquad(p,2c+1).
$$
El rectángulo inicial de ancho $c$ y alto $p$ y el rectángulo
superior de ancho $p$ y alto $c$ aportan $2R$.
Quedan las celdas $(p,y)$ con $1\le y\le p$.
Sin contacto a la derecha tendrían edades $2c+1-y$.
La única que supera $B$ es $(p,1)$.
Haremos que esa celda tenga edad $c+j$ dejando las demás intactas.

**Para $j=0$** la segunda columna tiene base $1-c$ y cima $1+c$.
Sus marcas son $(2p-1,1)$ y $(2p,1+c)$.
Su histograma es $[c]^2+[2c]+z[c]^2=2R$.
No hay columna a su derecha. La columna ordinaria a la izquierda
de la pareja tiene fase libre. Sus celdas quedan protegidas porque
el cruce a una marca de la pareja cuesta al menos $c$ pasos
horizontales desde su borde.

**Para $j=1$** la segunda columna es ordinaria con marca $(2p,1)$.
La tercera es ordinaria de fase libre.

**Para $2\le j<c$** ponemos $r=j-1$ y usamos en las últimas dos
columnas el intercambio de alturas de monto $r$ de FPUX.
Sus bases son $(1-c+r,1-c)$ y sus cimas $(1,1+r)$.
Las marcas son $(2p+r,1)$ y $(3p,1+r)$.
La siguiente esquina ordinaria de la segunda columna es $(2p,1+c)$.
Como en la variante previa a la pérdida del §3, la pareja final aporta $2R$.

En los tres casos, desde $(p,1)$ la marca prevista de ordenada
uno cuesta $c+j$. Las demás marcas a la derecha
alcanzables desde esa celda tienen suma de coordenadas al menos
$3c+3$.
Así no mejoran el camino propio desde $(p,y)$ para $2\le y\le p$,
pues la esquina superior de la primera columna tiene suma $3c+2$.
Tampoco mejoran el rectángulo inicial, cuya marca tiene suma $2c+1$.
Los rectángulos ordinarios inferiores y superiores de la primera
columna quedan protegidos por la distancia horizontal al menos $c$
desde su borde hasta las marcas externas.

La primera columna de la pareja aporta entonces $2R+D_j$.
Su altura es $2c+1$ y las otras dos columnas tienen error cero.
El error total de $B_j$ vale $V_j$.

## 5. El retículo

Las cuentas muestran edad máxima a lo sumo $B$ y, para cada tramo,
coeficientes $(i+1)$ veces la cantidad de marcas en grado $i<c$.
En efecto, $D_j$ empieza en grado $c$.
Hasta grado $c-1$ solo intervienen los múltiplos de $R$.
El término constante cuenta exactamente las marcas.
Al sumar tramos con los márgenes indicados se conserva esa igualdad.
Esto da separación $c$ por el criterio de los triángulos iniciales
de AETE, §1.

Tanto en $A_i$ como en $B_0$ queda libre la fase de la primera
de las tres columnas. Podemos por tanto aplicar cualquiera de estas operaciones
desde cualquier suma de fases, usando los ajustes del §2.
Al tomar $c$ copias de $B_0$ o de $A_0$ y volver a las tres fases
cero obtenemos ambos signos de
$$
                        cD_0-R .
$$

Para $i,j$ cualesquiera fijamos las bases de $B_j$, eligiendo las
fases libres si corresponde. Sea $k$ la suma de sus fases representada
entre $0$ y $c-1$. Partiendo de la terna cero hacemos, con los ajustes
necesarios,
$$
             k\text{ copias de }B_0,\quad B_j,\quad A_i,\quad
             k\text{ copias de }A_0 .
$$
La suma al llegar a $B_j$ es exactamente la requerida, incluso si
$3\mid c$. Al terminar vale cero. Ajustamos a la terna cero y
completamos las alturas. El cambio obtenido es
$$
                      D_j-D_i=z^{c+j}-z^{c+i}.
$$

Como $cD_0-R$ tiene coeficiente constante $-1$, con sus dos signos
podemos alcanzar cualquier coeficiente constante entero.
Por los empates iniciales el resto de un cambio prescrito en
$\mathcal L$ se concentra en los grados $c,\ldots,2c-1$ y tiene
suma cero. Las diferencias de monomios anteriores bastan para
ese resto. Los cambios se concatenan dejando márgenes ordinarios.
Con esto queda demostrado TIG1. $\square$

## 6. Control auxiliar

El [programa](control_tres_iguales.py) verifica las operaciones y los ajustes
para $2\le c\le15$. El [registro](tres_iguales.log) se reproduce con Python 3.12
y aserciones activas.

~~~sh
python3 -B control_tres_iguales.py | diff - tres_iguales.log
~~~
