# Pulsos para diseños uniformes con dos colores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

En el marco de [Reparto global de incrementos](REPARTO_GLOBAL_DE_INCREMENTOS.md), sean los $m\ge2$ centros de un matroide simple $N$ de rango tres de peso común $a$ y los $n$ exteriores de peso común $w$.
Ambos pesos son enteros positivos arbitrarios.
Ninguna recta por un exterior contiene dos centros.
En la restricción $Q$ a los exteriores supongamos rango tres y **todas** las rectas de tamaño $q+1$, con $q\ge2$.
El color de una recta es uno si en $N$ contiene un centro y cero si no.
Sean $b_0,b_1$ las cantidades por color y $b=b_0+b_1$.

Por cada punto de $Q$ pasan $R=(n-1)/q$ rectas.
Además $R\ge q+1$ al mirar desde un punto exterior a una recta los $q+1$ puntos de esa recta.
Por incidencias $b=nR/(q+1)$.
Dividimos
$$
              R=L(q+1)+s,\qquad 0\le s\le q,\qquad L\ge1 .
$$

**Teorema candidato a mano.**
El vector $h$ del dual de la expansión ponderada es una O-sucesión pura si
$$
                       m\ge\min(b_1,2R-L-1).                                  \tag{1}
$$
La hipótesis $m\ge\min(b_1,n-1)$ de Reparto basta porque $n-1=qR$.
En todo plano proyectivo, dos rectas se cortan, así que las de color uno deben corresponder a centros distintos.
En particular (1) es automática para estos planos, con cualquier orden y cualquier reparto de colores.
La prueba solo necesita los parámetros numéricos.

Usaremos el §2 de Reparto en el orden inverso de filas.
Para $t=0,\ldots,n-1$ pedimos suma $t$ de entradas enteras no negativas.
Cada prefijo de columnas debe aumentar en cero o uno en cada paso de fila.
Las columnas se asignan a colores, y el color $e$ debe dar globalmente $b_e$ copias de cada valor $1,\ldots,q$.
Necesitamos a lo sumo $m$ columnas de color uno, pues se admiten columnas nulas.

## 2. Pulsos

Ponga $H=n-1=Rq$ y $A=Lq(q+1)$.
Defina en los enteros
$$
 g(v)=
 \begin{cases}
 v&1\le v\le q,\\
 2q+1-v&q+1\le v\le2q,\\
 0&\text{en otro caso}.
 \end{cases}
$$
Tome los pulsos
$$
              g(t-iq-j(q+1)),\qquad i\ge0,\quad 0\le j<Lq,
              \quad iq+j(q+1)<H.
$$
En el paso de $t-1$ a $t$ hay un aumento para cada
$$
      0\le j\le \min(Lq-1,\lfloor(t-1)/(q+1)\rfloor)
$$
y corresponde a $i=\lfloor(t-1-j(q+1))/q\rfloor$.
La disminución de $(i,j)$ coincide con el aumento que correspondería a $(i,j+1)$, contando este último incluso si $j+1=Lq$.

Ordene por la diferencia $d=j-i$ creciente.
Para los cambios en un mismo paso esto ordena primero por $j$ creciente y luego por $i$ decreciente.
En efecto, el $i$ de la disminución en $j$ es el del aumento en $j+1$, estrictamente menor que el del aumento en $j$.
Por lo tanto los cambios no nulos alternan $+1,-1,+1,\ldots$ y no hay empates de $d$ entre ellos.
La suma de los pulsos aumenta en uno hasta $t=A$, y permanece en $A$ desde entonces.
En efecto, a partir del paso $A+1$ hay una disminución final que correspondería a un aumento para $j=Lq$.

Se puede usar una sola columna por cada $d$ y color, incluso si los colores de los pulsos se eligen más tarde.
Dos pulsos con el mismo $d$ tienen corrimientos distantes al menos $2q+1$.
Nunca son positivos a la vez y los pasos en que cambian son disjuntos.

**Contribución.**
Cada pulso completo da dos copias de cada valor $1,\ldots,q$.
Sea $1\le k<2q$ la longitud efectivamente usada de un pulso incompleto.
Hay exactamente $L$ de esa longitud.
En efecto,
$$
          H-iq-j(q+1)=k
$$
obliga $j\equiv-k\pmod q$, con $L$ candidatos.
Para todo $j<Lq$ se tiene $H-j(q+1)\ge sq+q+1$.
Si $s\ge1$ esto garantiza $i\ge0$.
Si $s=0$ y $k>q+1$, el último candidato posible es a lo sumo $Lq-2$, que también garantiza $i\ge0$.

Dos pulsos incompletos de longitudes $k,2q-k$ con $k<q$ dan juntos dos copias de cada valor, por la simetría de la lista de $2q$ valores.
Cada pulso de longitud $q$ da una copia.
Por tanto los pulsos aportan una cantidad uniforme $b'$ de cada valor, y permiten separar **cualquier** cantidad uniforme entre cero y $b'$ para un color.
En efecto, se tienen grupos de dos copias y $L\ge1$ grupos de una.

## 3. Las últimas $sq$ unidades

Si $s=0$ la tabla de pulsos ya tiene todas las sumas pedidas.
Si $s>0$ falta una tabla de suma $t-A$ en las filas posteriores a $A$, nula hasta entonces.
La masa de esta tabla dividida por $1+\cdots+q$ vale
$$
         b''=\frac{s(sq+1)}{q+1}=s^2-u,\qquad u=\frac{s(s-1)}{q+1}.
$$
Es entera pues $b=b'+b''$ por las masas.
También se ve que $(q+1)\mid R(R-1)$, de donde $(q+1)\mid s(s-1)$.
Así $0\le u\le s-1$.

Trabaje por bloques $k=0,\ldots,s-1$ de filas $t=A+kq+v$, $1\le v\le q$.
En cada bloque, el último cambio de los pulsos es la disminución de $(k,Lq-1)$ en la posición $d=Lq-1-k$.
Todas las posiciones mayores de los pulsos son nulas en el bloque y al comenzar el mismo.
En efecto, para $d\ge Lq-k$ se tiene $i\le k-1$ y el último instante positivo es a lo sumo
$$
                (k-1)q+(Lq-1)(q+1)+2q=A+kq-1 .
$$

Usamos para la tabla restante las $2k+1$ posiciones consecutivas desde $d=Lq-k$ hasta $Lq+k$.
En la primera y luego cada dos posiciones ponemos $v$.
En las intermedias ponemos $q-v$.
Al comienzo del bloque las primeras están en cero y las intermedias en $q$, pues son justamente las que subieron en el bloque anterior.
Los signos alternan empezando y terminando en $+1$.
La suma es $(k+1)v+k(q-v)=kq+v$.

Sin ajustes se obtienen $\sum_{k=0}^{s-1}(2k+1)=s^2$ copias de cada valor menor que $q$ y positivo.
En el último bloque agrupamos cada subida salvo la última con la bajada inmediatamente posterior.
Hay $s-1$ parejas.
En $\lfloor u/2\rfloor$ de ellas se deja la pareja constante $(0,q)$ todo el bloque.
Si $u$ es impar, entonces $q$ es impar porque $s(s-1)$ es par.
En otra pareja sustituimos $(v,q-v)$ por
$$
                 (z,q-z),\qquad z=\max(0,v-(q+1)/2).
$$
Estos cambios suprimen signos de dos en dos, manteniendo el orden alternado y la suma.
Cada pareja constante resta dos copias de cada valor positivo menor que $q$.
La última pareja modificada, cuando corresponde, resta una porque $z$ recorre de uno a $(q-1)/2$ en su parte positiva.
Se obtienen $b''$ copias de cada valor menor que $q$ y positivo.
Por la suma de masas también hay $b''$ copias de $q$.

## 4. Colores y número de columnas

Damos todo el tramo adicional al color más frecuente.
Esto es posible porque $b''\le b/2$.
En efecto $b''\le s^2$, mientras
$$
                   b=\frac{R(Rq+1)}{q+1}\ge\frac23 R^2,\qquad R\ge 2s .
$$
El tramo de pulsos absorbe toda la demanda del color menos frecuente y completa el otro color por el §2.

Ordenamos las posiciones por $d$ y usamos una columna por color presente en esa posición.
El tramo adicional usa posiciones ya vacías después del último cambio de los pulsos de cada paso.
Por eso esta identificación conserva las entradas positivas y las diferencias de los prefijos.
Todas las posiciones satisfacen
$$
              1-R\le d\le Lq+s-1 .
$$
Hay por tanto a lo sumo $R+Lq+s-1=2R-L-1$ columnas de cada color.
Cada columna no nula empieza en cero y cambia en a lo sumo una unidad por paso, de modo que contiene algún uno.
Las de color uno son también a lo sumo $b_1$.
Esto da (1) y el criterio de Reparto concluye la prueba. $\square$

## 5. Control

El [programa](control_pulsos_del_plano.py) genera el [registro](pulsos_del_plano.log).
Construye las tablas, comprueba las diferencias de cada prefijo, la cantidad de columnas, las sumas de fila y los histogramas de cada color.
No necesita construir el diseño y ensaya parámetros numéricos aunque no se conozca una realización geométrica.

En $2\le q\le10$, $q+1\le R<3(q+1)$ y $(q+1)\mid R(R-1)$ se usaron todos los repartos si $n\le90$ y una selección en los demás casos.
Hubo 2.055 pruebas, entre ellas 274 con $u$ impar y 316 con $u$ par positivo.
También se tomaron seis perfiles adicionales y cuatro repartos de cada uno.
Nada de esto interviene en la prueba.
