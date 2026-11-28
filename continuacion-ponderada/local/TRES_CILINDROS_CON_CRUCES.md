# Dos núcleos apuntados y un rectángulo para rectas cruzadas

El punto $p$ tiene peso positivo $a$. Los demás puntos tienen peso uno.
Partimos los rayos de $p$ en dos conjuntos disjuntos.
Sus puntos exteriores forman $A,B$, respectivamente, con tamaños $r,s$ positivos.
Así cada rayo pertenece íntegramente a uno de ambos lados.

Supongamos que cada núcleo $A+p,B+p$ tiene una escalera marcada.
Usamos las escaleras de las contracciones por $p$ con algún orden de rayos.
Sus marcas realizan los histogramas requeridos por el [criterio de marcas](../raiz/MARCAS.md).
La escalera de un lado con un solo rayo es vacía.

Escribimos $E_A$ en coordenadas $(y,z)$ y $E_B$ en $(x,z)$.
Si la suma parcial de rayos es $c$, su rectángulo tiene lados $(r-c,c)$ en $E_A$.
En $E_B$ los lados son $(s-c,c)$.
Sea $R=[0,s)\times[0,r)$ en las coordenadas $(x,y)$.

**Lema de pegado.** Prolonguemos $E_A,E_B,R$ infinitamente en sus direcciones normales.
Su unión, llamada $C$, cumple $(1-t)H_C=H_P$.
Aquí $P$ es el dual de la contracción completa por $p$.

**Demostración.** La intersección de los cilindros de $E_A,E_B$ está dentro del cilindro de $R$.
En efecto, allí $x<s$ e $y<r$.
Dentro del cilindro de $E_A$, retirar el cilindro de $R$ exige $x\ge s$.
Análogamente, para $E_B$ se exige $y\ge r$.
Por disjunción obtenemos
$$(1-t)H_C=t^sH_{E_A}+t^rH_{E_B}+[r]_t[s]_t.$$
Aquí $[j]_t=1+\cdots+t^{j-1}$.
Para grupos de tamaños $g_i$ con suma $r$, el numerador de $H_{E_A}$ es
$$1-\sum_i t^{r-g_i}+(\#i-1)t^r$$
sobre $(1-t)^2$, por sumar los rectángulos en orden de sus cortes.
La misma fórmula vale para $E_B$ y para la lista completa.
Al sustituir ambas y expandir $(1-t^r)(1-t^s)$, obtenemos el numerador de $H_P$. □

Escribimos $T_j(t)=\sum_{h\ge0}(j-1-h)^+t^h$, también para $j=0,1$.
Una exterior $L$ repartida entre $u,v$ puntos requiere en el rectángulo exactamente $[u][v]$.
En efecto, $T_{u+v}-T_u-T_v=[u][v]$.
Esta identidad se verifica multiplicando ambos lados por $(1-t)^2$.
Los histogramas nativos ya aportan $T_u$ y $T_v$.
En particular, una exterior cruzada ordinaria requiere una unidad.

**Teorema.** Supongamos que todas las cruzadas largas tienen el mismo perfil $(m,n)$.
Una tal recta contiene $m$ puntos de $A$ y $n$ puntos de $B$.
Las demás cruzadas son ordinarias. Si hay $c$ cruzadas largas, pidamos
$$c\le\lfloor r/m\rfloor\lfloor s/n\rfloor.$$
Entonces el dual admite un ideal puro para $a\ge\max(1,m-1,n-1)$.
Por los casos generales hasta peso cinco, admite todo peso si $m,n\le7$.
Para $m,n$ arbitrarios, también sirve cualquier $a$ bajo estas condiciones adicionales.
Todos los rayos de $A$ excepto el último tienen tamaños divisibles por $m$.
Análogamente, salvo el último, los rayos de $B$ tienen tamaños divisibles por $n$.
Tomamos esos órdenes en los certificados nativos.

**Construcción.** Dentro de $R$, coloquemos un enrejado de teselas de ancho $n$ y alto $m$.
Alineemos la cuadrícula con el borde superior derecho.
Elegimos $c$ teselas cerradas bajo movimientos de una tesela al norte o al este.
Por ejemplo, enumeramos desde el rincón superior derecho por suma creciente de índices.
En cada tesela elegida marcamos sólo su rincón superior derecho.
Marcamos todas las casillas ajenas a las elegidas.

Una casilla elegida encuentra su propia marca a distancia $d_x+d_y$, donde
$$d_x=(s-1-x)\bmod n,\qquad d_y=(r-1-y)\bmod m.$$
Toda marca dominante pertenece al enrejado, por cierre de las teselas elegidas.
Por tanto no da una distancia menor. En las demás casillas ponemos $d_x=d_y=0$.
Cada elegida aporta $[m][n]$. Las casillas sobrantes aportan las unidades ordinarias.
La cuenta de parejas cruzadas da exactamente $rs-cmn$ de estas últimas.
Por el lema, las secciones cumplen ambos histogramas requeridos.

En cada marca usamos una caja cuya longitud normal completa la masa $a+r+s$.
Los otros dos lados son las coordenadas de la marca más uno.
Estos tres lados suman la misma masa, garantizando pureza.
Las marcas de $E_A$ tienen grado hasta $r-2$.
Por tanto todos sus lados longitudinales alcanzan $a+s$, cubriendo sus solapes con $R$.
Análogamente se cubren los solapes desde $E_B$.

En la columna vertical de $(x,y)$, la primera coordenada $z$ eliminada vale
$$a+r+s-2-x-y-d_x-d_y.$$
Este valor es al menos $a+r-1-y-d_y$.
Un punto del cilindro de $E_A$ satisface $z\le r-2-y$.
Así $a\ge m-1$ mantiene toda esa intersección. Simétricamente basta $a\ge n-1$ para $E_B$.
Las tres colas pueden entonces restarse individualmente, con los histogramas ya establecidos.
El [conteo por colas](../raiz/ANCLA.md) da el polinomio dual correcto.

Con la divisibilidad adicional, cada fila positiva de $E_A$ tiene ancho congruente con $r$ módulo $m$.
Por ello $(y,z)\in E_A$ implica $(y+d_y,z)\in E_A$.
Luego $z\le r-2-y-d_y$, suficiente para cualquier $a\ge1$.
El argumento simétrico funciona para $E_B$.
Esto completa la demostración. □

El [control](tres_cilindros_cruces.py) reconstruye ambas escaleras y las rectas cruzadas.
En cien incidencias verificó 622 cruzadas largas y 1.554.539 monomios. [Registro](tres_cilindros_cruces.log)

La [implementación independiente](../geometry/rev_tres_cilindros.py) revisa 45 geometrías con 72 cruces largos.
El [registro](../geometry/rev_tres_cilindros.log) incluye los límites de espesor.
