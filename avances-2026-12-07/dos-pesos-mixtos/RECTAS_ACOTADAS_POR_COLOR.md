# Dos pesos con tamaños de recta acotados y cualquier cantidad de centros

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ simple de rango tres con $m\ge2$ centros de un peso común $a$
y $n$ exteriores de un peso común $w$. Los dos pesos son enteros positivos
arbitrarios. Ninguna recta por un exterior contiene dos centros.

**Teorema candidato a mano.** Si las rectas de la restricción a los
exteriores miden a lo sumo $K$, con $K\ge2$ y
$$
                            n\ge16384 K^7,
$$
el vector $h$ del dual de la expansión es una O-sucesión pura.
No se exige ninguna otra cota sobre $m$, ni condición de abundancia
para ningún tamaño. Los centros pueden tener rango tres.

Como en [Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md), una recta exterior
de tamaño $h+1$ tiene altura $h$, incluso para parejas. La llamamos marcada si
contiene un centro en $N$. Damos a las marcadas el color uno y a las demás
el cero. Escribimos $L_{e,h}$ para el número de rectas del color $e$ y altura $h$.
Solo usaremos las dos relaciones
$$
   \sum_{e,h} L_{e,h}\binom{h+1}2=\binom n2,\qquad
   \sum_h (h+1)L_{1,h}\le nm.                                      \tag{1}
$$
En efecto cada par pertenece a una sola recta y las rectas de un mismo centro
usan conjuntos disjuntos de exteriores.

Por el §2 de Reparto global basta construir una tabla con filas
$r=0,\ldots,n-1$ de suma $r$. Cada prefijo de columnas debe dar un estado,
es decir, empezar en cero y tener incrementos cero o uno.
En las columnas de cada color en conjunto pedimos como entradas positivas
una copia de $1,\ldots,h$ por recta de su altura $h$. El color uno tendrá
a lo sumo $m$ columnas, que se completan con columnas nulas.
Para aplicar la referencia se invierte el orden de las filas.

## 2. Capacidades y masas

Podemos apartar una columna inicial marcada $A$ y otra final sin marcar $C$,
ambas estados. Una columna ausente vale cero. Las tomaremos de altura menor
que $K$, con $C$ positiva en menos de $n/4$ filas. Queda unir los estados
$A_r$ y $r-C_r$, con hueco
$$
  d_r=r-A_r-C_r,\quad D=\max_r d_r,\quad
  S=\sum_r d_r\ge n(n-1-4K)/2.
$$
El hueco es no negativo. Antes de empezar $C$ basta $A_r\le r$ y luego
$r>2K$. Cambia a lo sumo en uno, así que toma todos los valores de cero
a $D\ge n-1-2K$.

Para todo entero $0\le t\le n-1$ se cumple
$$
          \frac{\sum_r\min(d_r,t)}{S}
                   \ge \frac{t(2n-1-t)}{n(n-1)} .                    \tag{2}
$$
Es inmediato si $t>D$. En otro caso reserve una copia de cada valor de cero
a $D$ y reemplace las restantes directamente por $D$. Así no disminuye la
razón $\sum_r(d_r-t)^+/S$, actualizando también el denominador.
En efecto la razón es a lo sumo $(D-t)/D$.
Reemplazar $x<D$ añade $D-x$ abajo y añade arriba $D-t$ si $x\le t$,
o $D-x$ en otro caso. Por tanto la razón de (2) queda acotada por abajo por
$t(2n-1-t)/(D(2n-1-D))$, que basta.

Agruparemos las entradas restantes en grupos de columnas de un mismo color.
Dentro de cada grupo se permiten varios tipos $i$, cada uno con $l_i$
copias de la lista $1,\ldots,h_i$. Pueden ser listas recompuestas.
Sean $g(i)$ su grupo, $H_g$ la altura máxima del grupo y
$$
 \alpha_i=\frac{l_i h_i(h_i+1)}{2S},\qquad
 M_g=\left\lceil(n-1)\sum_{g(i)=g}\frac{\alpha_i}{h_i}\right\rceil,\qquad
 \tau=\frac{n(n-1)}{2S}\le1+\frac{5K}{n}.
$$
Los $\alpha_i$ suman uno. Así $M_g$ redondea hacia arriba
$\tau\sum_{g(i)=g}(h_i+1)l_i/n$.

**Cortes de masa.** Todo ancho $m_g\ge M_g$ por grupo cumple la condición
(1) de [Suavizado por colores](SUAVIZADO_POR_COLORES.md).
En efecto tome topes $0\le j_g\le H_g$ enteros y ponga
$$
 \xi_i=\min(1,j_{g(i)}/h_i),\qquad
 \xi=\sum_i\alpha_i\xi_i,\qquad
 G_h(x)=2x-x^2-\frac{x(1-x)}{h+1}.
$$
La demanda con topes, dividida por $S$, vale $\sum_i\alpha_i G_{h_i}(\xi_i)$
al sumar cada lista recortada. Por monotonía en $h$ y concavidad es a lo sumo
$G_{n-1}(\xi)$. El tope total $t=\sum_g m_g j_g$ alcanza $(n-1)\xi$.
Si $t\ge n-1$ hay capacidad total. En otro caso (2) da al menos
$G_{n-1}(\xi)$, pues su lado derecho crece y es $G_{n-1}(t/(n-1))$.

Esto también permite completar los histogramas con ceros. El corte con
tope uno en un solo grupo muestra que sus entradas positivas caben en
$n m_g$ posiciones.

**Frecuencias.** El §3 de Suavizado pide al menos $W_g$ apariciones de cada
valor $1,\ldots,H_g-1$ en el grupo. Aquí $W_g$ suma las $m_g+\sum_f H_f-2$
mayores frecuencias de valores positivos distintos del hueco.
Usaremos a lo sumo $K-1$ grupos de cada color. Como hay una copia de cada
valor entre cero y $D$, quedan a lo sumo $2K$ repeticiones extra y basta
$$
                    W_g\le\min(n-1,m_g+3K^2).                         \tag{3}
$$

## 3. Color cero y regla para un grupo por altura

Ponga $P_0=1024 K^4$. Para el color cero pase a $C$ todas las entradas de
las alturas con $L_{0,h}\le P_0$. Ordene las entradas de menor a mayor con
ceros delante. Hay menos de $P_0 K^2/2<n/4$ entradas positivas y aparecen
todos los niveles hasta el máximo. Para cada otra altura tome un grupo
propio de ancho $M_g$. Cumple la condición de frecuencia porque
$$
                     M_g\le 1+2K L_{0,h}/n,
                     \qquad M_g+3K^2\le L_{0,h}.
$$
La misma regla servirá para cualquier altura aislada del color uno cuya
multiplicidad supere $P_0$.

## 4. Pocos centros

Suponga $m\le n/(16K^2)$. En el color uno escriba $c_v=\sum_{h\ge v}L_{1,h}$
para $1\le v<K$, con $P=\sum_v c_v$. Tenemos $P+c_1\le nm$.
Si $P=0$ basta el color cero. En otro caso ponga $L=m+8K^2$ y
$H=\max(\{0\}\cup\{v:c_v>L\})$.

Retire para $A$ todas las entradas de niveles superiores a $H$ y una
de cada nivel hasta $H$. Son a lo sumo $KL<n/8$.
Mientras queden posiciones entre las $n-1$ disponibles y alguna frecuencia
restante exceda $L$, retire una entrada de la mayor frecuencia restante,
eligiendo en empate el último nivel. Las frecuencias restantes $c'_v$ siguen
siendo no crecientes. La columna apartada se ordena con ceros iniciales y es
un estado porque incluye todos los niveles hasta su máximo.

Si $H=0$ ya terminamos el color uno. En otro caso quedan frecuencias al
menos $L$ hasta $H$. Se asignan a un solo grupo de ancho $m-1$ y altura $H$
con $c'_h-c'_{h+1}$ listas de altura $h$, poniendo $c'_{H+1}=0$.
Vale (3) con la abundancia necesaria.
Para $P'=\sum_v c'_v$ se tiene
$$
                  P'+c'_1\le (m-1)(n-1-4K).                          \tag{4}
$$
En efecto, si no se llenó la columna, el lado izquierdo no supera $KL$.
Si se llenó, después del retiro inicial se quitaron al menos
$n-1-KL$ fichas. Hasta ese momento los retiros adicionales se repartieron
entre los niveles hasta $H$. Puede ocurrir que la mayor frecuencia original
no concentre todas las disminuciones. Sin embargo ningún nivel pierde en
esos retiros más que el primero, salvo una unidad por el desempate.
En efecto, justo antes de retirar en un nivel, su frecuencia restante
iguala la del primero y su frecuencia original no era mayor.
Como $KL<n/8$, hubo más de $n/2$ retiros adicionales entre a lo sumo $K$
niveles. El primero pierde al menos el promedio menos uno entre esos
retiros. Sumando la copia inicial se obtiene $c_1-c'_1\ge n/(2K)$.
Luego $P'+c'_1\le (m-1)n+1-n/(2K)$, que da (4) en el rango de $m$ indicado.

Como $P'+c'_1$ es la suma de los tamaños de las listas recompuestas
más uno por lista, (4) prueba $M_g\le m-1$ mediante la cota inferior de $S$.
Esto completa el caso.

## 5. Muchos centros

Suponga ahora $m>n/(16K^2)$. Sea $H$ la mayor altura marcada con
$L_{1,H}\ge n$, o cero si no existe.
Si $H>0$, reúna todas las alturas marcadas hasta $H$ en un grupo $B$.
Cumple la abundancia con cualquier ancho por $L_{1,H}\ge n$.
Para cada altura marcada superior a $H$ aplique la regla del §3.
Cuando la multiplicidad es a lo sumo $P_0$, las entradas van a $A$ en vez
de $C$, nuevamente ordenadas con ceros iniciales. Sea $\rho=1$ si $A$
tiene entradas positivas y cero en otro caso.
En particular
$$
                        D\le n-1-\rho H,                             \tag{5}
$$
porque $r-A_r$ es no decreciente y si $\rho=1$ se tiene $A_{n-1}>H$.

Con anchos $M_g$ calcule el exceso
$$
              E=\rho+\sum_{g\ {\rm marcado}} M_g-m .
$$
Si $E\le0$ ya está. Suponga $E>0$.
Cada grupo marcado fuera de $B$ tiene ancho a lo sumo $2K+1$.
Como $m>n/(16K^2)$, existe $B$ y $M_B-E>m/2$.
Reduzca únicamente su ancho a $m_B=M_B-E$.
La fracción de masa $\alpha_B=\sum_{g(i)=B}\alpha_i$ satisface
$$
                     \alpha_B\ge\frac{M_B-1}{n-1}>
                         \frac1{32 K^2}.                             \tag{6}
$$
Además $\sum_{g\ {\rm marcado}} M_g\le n-1+K$, por la suma de las
fracciones de masa. Como $E$ es entero positivo y $\rho\le1$, se tiene
$m\le\sum_{g\ {\rm marcado}} M_g<n+K$. Por (1), al redondear los anchos,
$$
                E\le K+(\tau-1)m\le 8K.                              \tag{7}
$$

**Corte con todos los topes completos.**
Para un grupo $g$ ponga $p_g=\sum_{g(i)=g}(h_i+1)l_i/n$.
Los anchos conservados satisfacen $M_g\ge p_g$.
En el color uno se tiene $\sum p_g\le m$ y ahora $\sum m_g=m-\rho$.
Como todas las alturas de los otros grupos marcados superan $H$,
$$
  \sum_g m_g H_g\ \ge\ \sum_g p_g H_g-\rho H
                     \ \ge\ 2S/n-\rho H .
$$
En esta rama ambas columnas apartadas reúnen menos de $P_0 K^2$
entradas positivas de valor menor que $K$. Por ello
$2S/n> n-2$, pues $2P_0 K^3<n$. La integralidad da
$\sum_g m_g H_g\ge n-1-\rho H\ge D$. El corte tiene capacidad total.

**Demás cortes.**
Si $j_B=0$ no cambia nada. Para $j_B>0$ escriba
$$
  t=\sum_g m_g j_g,\qquad
  U=1-\sum_i\alpha_i G_{h_i}(\xi_i),\qquad
  \eta=1-\xi .
$$
Podemos suponer $t<n-1$.
La fracción de masa que no cubre el lado derecho del corte está acotada por
$$
   \frac{\sum_r(d_r-t)^+}{S}\le
      \frac{(n-t)(n-1-t)}{n(n-1)}
      \le \left(\eta+\frac{1+E j_B}{n}\right)^2 .                     \tag{8}
$$
Se usó (2), la cota $(n-t)^2/n^2$ y $t\ge(n-1)\xi-Ej_B$.
Basta que el último miembro sea a lo sumo $U$.

Sea $z_i=1-\xi_i$. Tenemos
$$
 U=\sum_i\alpha_i\left(z_i^2+\frac{z_i(1-z_i)}{h_i+1}\right),
 \qquad
 U-\eta^2=\sum_i\alpha_i\left((z_i-\eta)^2+
                                      \frac{z_i(1-z_i)}{h_i+1}\right).
$$

- Si $U<1/(4K^2)$, use que todo $z_i$ positivo es al menos $1/K$.
  Resulta $\eta\le KU\le\sqrt U/2$.
  Como falta algún nivel, $SU\ge P_0$. En efecto, en cada grupo
  conservado aparecen al menos $P_0$ copias de la altura máxima.
  Así $\sqrt U\ge\sqrt{2P_0}/n\ge 2(1+8K^2)/n$. Esto prueba (8)
  con cota $U$ por (7).
- Si $U\ge1/(4K^2)$, afirmamos $U-\eta^2>1/(256K^4)$.
  Es claro si $\eta^2<1/(8K^2)$. En otro caso, para cada tipo de $B$
  con $z_i=0$ contribuye el cuadrado $\eta^2$ en el paréntesis.
  Para los demás $j_B>0$ da $1/K\le z_i\le1-1/K$, por lo que el segundo
  término de ese paréntesis es al menos $1/(2K^2)$. Basta (6).
  Pero al sumar $(1+Ej_B)/n$ antes de elevar al cuadrado el aumento
  es a lo sumo $27K^2/n<1/(256K^4)$. Esto vuelve a probar lo necesario.

Así todos los cortes siguen cumpliéndose con los anchos definitivos.
Al aplicar Suavizado se obtienen los estados intermedios en ambos casos.
Las columnas apartadas realizan el primer paso y el último, y los colores
tienen exactamente los histogramas pedidos. La aplicación del §1 termina
la prueba. $\square$


## 6. Control aritmético

[Programa](control_rectas_acotadas_por_color.py) y [registro](rectas_acotadas_por_color.log),
con Python 3.12 y aserciones activas. Para $2\le K\le9$ se consideraron
592 perfiles numéricos en el umbral del teorema, contando repeticiones.
Se usan (1) y las listas de tamaños, sin suponer realizabilidad de cada perfil.
El programa agrupa en un paso los retiros de niveles empatados. Representa
cada hueco por tramos de pendiente uno entre los saltos de las columnas
apartadas. Por sumas de progresiones comprueba directamente los dos lados
de los 614.978 cortes, además de la abundancia y el número de columnas.
Hubo 332 perfiles del §4. En 306 se llenaron las $n-1$ posiciones de $A$.
En 150 perfiles del §5 se redujo el ancho de $B$, hasta en tres columnas.
Los controles no intervienen en el argumento.

[Revisión independiente](REVISION_RECTAS_ACOTADAS_POR_COLOR.md).
