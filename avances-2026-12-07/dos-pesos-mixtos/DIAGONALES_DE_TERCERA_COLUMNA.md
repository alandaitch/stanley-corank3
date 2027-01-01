# Diagonales de tercera columna para ciclos de etiquetas

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En la simplificación de un matroide $N$ de rango tres sin lazos
fijemos una recta de centros. Los pesos son las multiplicidades.
Sean $e\ge1$ los exteriores, todos de peso $b$.

**Teorema candidato DTC1, a mano.**
Si $1\le c<b$ con
$$
                       b\bmod c=2c/3,
$$
para que el vector $h$ de independientes de $N^*$ sea una O-sucesión
pura basta que haya suficientes centros de peso $c$.
La cantidad suficiente depende solo de $e,b,c$. No se limitan
los pesos de los demás centros ni las caídas.

En particular se completa el peso tres en centros abundantes con
cualquier peso exterior común. Para $b\le3$ sirve [QDU1](QUITAR_DESCENSOS_DE_UNA_UNIDAD.md),
para $3\mid b$ sirve [SCE1](SINCRONIZAR_COLUMNAS_EXTERIORES.md)
y para $b\bmod3=1$ con $b>3$ sirve
[Intercambiar fases](INTERCAMBIAR_FASES_DE_COLUMNAS.md), IFC.
El caso $(b,c)=(5,3)$ también está en
[Escalera de tercera columna](ESCALERA_DE_TERCERA_COLUMNA.md), ETC.
Aquí se tratan en particular $(8,3),(11,3),(14,3),\ldots$.

## 2. Una operación más general

En el tablero de IFC cada columna tiene ancho $b$. La columna $i$
que termina en la fila $Y_i$ tiene etiqueta $ib+Y_i$ módulo $c$,
con índices desde uno. Las edades son las mínimas distancias hasta
una marca avanzando arriba o a la derecha.
Un rectángulo ordinario mide $b$ de ancho y $c$ de alto, con la
esquina superior derecha marcada. Su histograma es
$R=[b][c]$ para $[t]=1+z+\cdots+z^{t-1}$.

Escribamos
$$
                  b=kc+r,\qquad k\ge1,\quad c/2<r<c,\quad a=c-r .
$$
Dejamos las mismas separaciones de al menos $3b$ filas que en
IFC, §3. Las demás columnas usan rectángulos ordinarios en todo
el tramo de la operación.

**Lema candidato DTC2.** Si tres columnas consecutivas tienen
etiquetas $\alpha,\beta,\beta$ con $\alpha-\beta\equiv a\bmod c$,
podemos sustituirlas por $\beta,\beta,\alpha$ usando la contribución
de $k+6$ rectángulos ordinarios, además de los de separación y ajuste.
No se impone condición a las etiquetas vecinas.

Usamos abscisas locales desde uno hasta $3b$. Las filas de cada
columna van desde la fila siguiente a la base hasta la cima.

| Columna | Base | Cima |
|---|---:|---:|
| 1 | $b+a-c$ | $b+c$ |
| 2 | $0$ | $b+c+a$ |
| 3 | $-r$ | $c+2a$ |

Estas bases son posibles, con traslación común suficientemente alta
y ajuste por rectángulos ordinarios. En efecto, las diferencias de
las etiquetas de la primera y tercera columnas respecto de la
segunda son $a$ y cero módulo $c$. Los aumentos de altura son
$2c-a$, $b+c+a$ y $2c+a$. Esto da precisamente las nuevas etiquetas.

Marquemos las tres esquinas superiores derechas. En la segunda
columna agregamos las marcas
$$
 P=(b+a,b),\qquad
 Q_i=(b+ic,b+a-(i-1)c)\quad (1\le i\le k).
$$
En la tercera agregamos
$$
                   U=(3b,a),\qquad V=(3b-r,c+a).
$$
Todas las $Q_i$ están en una diagonal. La última tiene ordenada
$2c$. A continuación se indican, en orden creciente, las sumas de
coordenadas de las marcas. Las esquinas llevan el número de columna.

| Marca | $P$ | 1 | $Q_i$ | $U$ | $V$ | 2 | 3 |
|---|---|---|---|---|---|---|---|
| Suma | $2b+a$ | $2b+c$ | $2b+c+a$ | $3b+a$ | $3b+2a$ | $3b+c+a$ | $3b+c+2a$ |

### Contactos

Para cada celda de la pieza sirve la primera marca alcanzable
de la tabla. Esto es inmediato entre las marcas propias. Las
ordinarias anteriores en las tres columnas quedan por debajo
porque las bases decrecen. Las posteriores en esas columnas
tienen la misma abscisa que alguna esquina propia y ordenada
mayor. Las de operaciones posteriores distan al menos $3b$
filas de la pieza. Dentro de la pieza la edad es menor que
$3b$, pues cada columna tiene altura a lo sumo $2b$ y ancho $b$.

En el borde derecho de la tercera columna basta subir a lo
sumo $c+a-1$ pasos por las marcas $U$ y la tercera esquina.
Como $c+a<b$, ir a la primera marca ordinaria a la derecha
requiere más pasos. Vale también para toda celda de la pieza
que cruce ese borde, pues al llegar al borde en su fila o en
una superior puede optar por un destino propio. Para filas por
encima de la tercera cima usamos directamente que la cuarta
columna ordinaria tiene sus marcas en abscisa $4b$, y una
ordenada por encima de $c+2a$ basta para que la suma supere
la de cualquier marca propia.

En la dirección contraria, las celdas de rectángulos ordinarios
necesitan en su borde derecho a lo sumo $c-1$ pasos verticales.
En la primera y tercera columnas de la pieza todas las marcas
distan horizontalmente al menos $c$ pasos desde el borde de
la columna anterior. En la segunda solo $P$ está más cerca.
Las celdas ordinarias de la primera columna están o bien por
encima de $P$ o bien en una capa que termina antes de su fila.
Al subir dentro de la misma columna las sumas de las nuevas
marcas son mayores que la de la esquina ordinaria de la base.
Esto incluye $P$, cuya suma supera $2b$. Las operaciones anteriores
ya están separadas por las filas ordinarias.

## 3. Cuenta de la pieza

La primera columna usa su esquina en las $c$ filas superiores
y $P$ en las otras $c-a$. En la segunda, $P$ sirve un rectángulo
de ancho $a$ y altura $b$ abajo a la izquierda. Estos aportes dan
$$
                   [b][c]+z^a[b][c-a]+[a][b]=2R .
$$

### Las primeras $kc$ abscisas de la segunda columna

Dividimos esta parte en $k$ intervalos de ancho $c$.
En el intervalo $i$ usamos $Q_i$ hasta su ordenada, salvo en
el rectángulo ya asignado a $P$. Por encima de esa ordenada
no es alcanzable ninguna de las marcas $Q_j$, y tampoco $U,V$,
pues $c+a<2c$. Usamos la segunda esquina.
Sin descontar todavía el rectángulo de $P$, el intervalo aporta
$$
 [c]\big([b+c+a-ic]+z^{b-ic}[ic]\big)
                 = R+z^{b-ic}[c][c+a].
$$
En la suma corregimos el rectángulo de $P$ con las edades que
daría $Q_1$, de suma de coordenadas mayor en $c$ que la de $P$.
Queda
$$
                   kR+z^r[kc][c+a]-z^c[a][b].                     \tag{1}
$$

### Las últimas $r$ abscisas de la segunda columna

Aquí sirven $U$ hasta la fila $a$, $V$ desde la siguiente hasta
la fila $c+a$ y luego la segunda esquina. Es decir
$$
                    z^b[r][a]+z^{kc}[r][c]+[r][b].                 \tag{2}
$$

### Tercera columna

La parte hasta $U$ aporta $R$. En las otras $c+a$ filas
sirve la tercera esquina, salvo en un rectángulo de ancho $kc$
y alto $c$ que usa $V$, de suma de coordenadas menor en $c$.
Da en total
$$
                    R+[b][c+a]+(1-z^c)[kc][c].                     \tag{3}
$$
Para sumar (1)–(3) usamos $[c+a]=[c]+z^c[a]$ en (3)
y $[c+a]=[a]+z^a[c]$ en (1). Se cancelan los términos
con $z^c[a][b]$ y los de $z^c[kc][c]$. Restan $(k+2)R$ y
$$
   [kc][c]+z^{kc}[r][c]
             +z^r[kc][a]+z^b[r][a]+[r][b]=2R .
$$
Con el aporte inicial obtenemos $(k+6)R$, como requería DTC2.
$\square$

## 4. Aplicación

En DTC1 se tiene $c=3a,r=2a$ y $a=\gcd(b,c)$.
Como en IFC, §4, todas las etiquetas difieren en múltiplos de $a$,
incluso tras aplicar listas completas. Por inducción desde la
derecha podemos permutar dos etiquetas vecinas cualesquiera.
En efecto, para etiquetas distintas $\alpha,\beta$ pongamos
$s=(\alpha-\beta)\bmod c$. Si son las últimas dos, basta IFC, §3.
Si $s=2a$ el valor $v$ de ese apartado es cero, siempre permitido.
Si $s=a$ se tiene $v=2a$. Para una tercera etiqueta $\gamma$,
el valor $h$ de IFC es el representante en $\{1,\ldots,c\}$
de $\gamma-\beta-b$. La única obstrucción al intercambio
directo es $h=a$, equivalente a $\gamma=\beta$.
Aplicamos DTC2 y permutamos luego las dos últimas de las tres
por la hipótesis inductiva. Para etiquetas iguales siempre se
pueden permutar los exteriores asociados.

Esto da cualquier permutación en una cantidad de pasos acotada
en función de $e$. En DTC2 se puede elegir la base de la tercera
columna como referencia. Desde ella la pieza sube menos de $4b$
filas. Se mantiene por tanto la cota cualitativa de reserva de
IFC, §4. Aplicamos ese apartado sin más modificaciones, con los
exteriores de cada lista en orden de incrementos no decrecientes.
Se tienen la congruencia final y el número exacto de productos
reservados por la cuenta de áreas. Así se obtiene DTC1.
$\square$

## 5. Control auxiliar

El [programa](control_diagonales_de_tercera_columna.py) adapta el
control de ETC a este intercambio. En 70 tableros con hasta siete
exteriores se procesaron 243 listas. Se usó el intercambio directo
en 1 071 ocasiones y la pieza de diagonales en 201. Se calcularon
por sucesoras las edades de 9 737 124 celdas, sin diferencias con
el objetivo sumado por rectas.

Se reproduce el [registro](diagonales_de_tercera_columna.log)
con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_diagonales_de_tercera_columna.py | diff - diagonales_de_tercera_columna.log
~~~
