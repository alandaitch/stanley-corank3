# Diferencias positivas y una sola caída en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Objetivo

Sea $N$ una matroide sin lazos de rango tres.
Sus $s$ puntos son las clases paralelas de tamaños $a_p\ge1$.
Escribimos $d_p$ para el número de rectas por el punto $p$.
La recta $L$ tiene masa $w_L=\sum_{p\in L}a_p$.
Sea $M=N^*$, con $n=\sum_p a_p$ elementos y rango $r=n-3$.
Trabajamos con $r\ge1$.
El rango cero solo pide el monomio uno.

Escribamos $h=(h_0,\ldots,h_r)$ para el vector del complejo de independencia de $M$.
Tomemos $h_{-1}=0$, $\Delta_d=h_d-h_{d-1}$ y $u_+=\max(0,u)$.

El [criterio de la mitad](https://itsdavis.com/solved-conjectures/results/stanley-pure-o-sequence/half/) usa una O-sucesión de primeras diferencias y agrega una variable.
Estudiamos directamente las diferencias para el corrango tres.
La nota no necesita el teorema de ese trabajo.

**Resultados candidatos a mano.**

- La parte positiva de las diferencias es la función de Hilbert de un ideal de orden en dos variables.
  Damos una fórmula que solo usa la masa total y las masas de las rectas.
- Si no hay caída antes del último grado, basta una desigualdad de conteo para realizar $h$ por un ideal de orden puro.
  Una versión más precisa cuenta pares disjuntos en columnas.
- Si algún peso es al menos tres, alcanza que no haya caída antes del último grado.
- Para los pesos uno y dos obtenemos dos condiciones suficientes sin acotar la longitud de las rectas mixtas.

Las pruebas no usan el puente ni la Hipótesis U.

## 2. Fórmula

El [numerador de la serie](../../NOTAS_INVESTIGACION.md), §1, tiene hasta grado $r$ la forma
$$
 (1-y)^3\sum_{d=0}^r h_dy^d
 \equiv 1-\sum_L y^{n-w_L}+\sum_p(d_p-1)y^{n-a_p}\pmod{y^{r+1}}.
$$
En efecto, los complementos de los independientes de $M$ son los conjuntos generadores de $N$.
Al multiplicar por $(1-y)^3$, cada generador $S$ aporta $y^{n-|S|}(1-y)^{|S|}$.
Todos los subconjuntos juntos darían uno.
Se restan los contenidos en cada recta.
Un conjunto no vacío sobre un solo punto se restó $d_p$ veces y se repone $d_p-1$ veces.
El vacío afecta solo al grado $n$.

Para $z=n-d-1$, entre dos y $n-1$, resulta
$$
 \Delta_d=n-z-\sum_L(w_L-z)_+ +\sum_p(d_p-1)(a_p-z)_+.                 \tag{1}
$$
Esto usa el coeficiente en grado $d$ tras dividir el numerador por $(1-y)^2$.

**Principio de las diferencias positivas.** Pongamos
$$
 F(z)=n-z-\sum_L(w_L-z)_+.
$$
Entonces $(\Delta_d)_+=F(z)_+$.

Si todo $a_p<z$, basta (1).
En otro caso pongamos $b_j=\min(a_j,z)$ para cada punto $j$.
En (1) se puede reemplazar cada peso por $b_j$ manteniendo $z$ fijo y ajustando $n$ y las masas en el lado derecho.
En efecto, al recortar $u=a_j-z>0$, el total baja $u$.
Las pérdidas en las $d_j$ rectas incidentes bajan $d_ju$ en total.
La última suma baja $(d_j-1)u$.
La variación neta es cero.

Elijamos $p$ con $b_p=z$.
Las rectas por $p$ particionan los demás puntos al quitar $p$.
Sus pérdidas suman exactamente $\sum_j b_j-z$.
Así
$$
 \Delta_d=-\sum_{L\not\ni p}\left(\sum_{j\in L} b_j-z\right)_+\le0.       \tag{2}
$$
La fórmula (1) da $F(z)\le\Delta_d$, como se requería. $\square$

**Orden de los signos.**
Como $F$ es cóncava y $F(n-1)=1$, las diferencias positivas forman un segmento inicial.
Además, tras una diferencia negativa no aparece otra nula.
Para verlo, sea $A=\max_p a_p$.
Mientras $z\ge A$ usamos $\Delta_d=F(z)$.
Al decrecer $z$ desde $n-1$, una vez negativa esa función sigue siendo negativa.
En $z\le A$ fijemos un punto de peso $A$ y usemos (2).
Una recta no incidente contribuye estrictamente si y solo si $w_L>z$.
En efecto, contiene al menos dos puntos y el recorte no elimina esa desigualdad.
Al bajar $z$ se conserva una contribución estricta.
Ambas descripciones coinciden en $z=A$ si ese valor está en el intervalo.

## 3. Tablero en dos variables

Pongamos $g_d=(\Delta_d)_+$ y $q=\max\{d:g_d>0\}$.
Sea $e=n-\max_L w_L\ge1$.
Hasta el grado $e-1$ tenemos $g_d=d+1$, dentro del rango considerado.
Desde el grado $e$ cada incremento de $n-z$ en uno queda compensado al menos por una recta de masa máxima.
Así $g_d$ ya no aumenta y nunca supera $e$.

Definamos el tablero
$$
 B=\{(i,j)\in\mathbb N^2: i+j\le q,\quad i<g_{i+j}\}.
$$
Identificamos la celda $(i,j)$ con $X^iY^j$.
En la parte de crecimiento tomamos todos los monomios de cada grado.
En los demás grados, bajar una coordenada conserva la condición porque el grado anterior tenía al menos tantas celdas.
Esto incluye el primer paso tras el crecimiento.
Así $B$ es un ideal de orden, con $h_q$ celdas y a lo sumo $e$ columnas.

Para $d\le q$ tomemos por cada celda de grado a lo sumo $d$ el monomio
$$
 X^iY^jZ^{d-i-j}.
$$
Hay $\sum_{k=0}^d g_k=h_d$ monomios.
Si hay una meseta tras $q$, seguimos con todas las celdas hasta terminarla.
Cada nivel hasta ese momento es la sombra del siguiente, es decir, el conjunto de sus divisores de un grado menos.
Una inclusión usa el cierre de $B$.
Para la otra basta multiplicar por $Z$.

**Caso sin caídas.** Cuando $\Delta_r\ge0$ esta construcción ya da el ideal puro.
La condición se reconoce así.

- Si todos los pesos son uno, equivale a $\sum_L(|L|-2)\le s-2$, por (1).
- Si algún peso es al menos dos, elijamos ese punto $p$.
  Por (2) con $z=2$, se pide que cada recta que evita $p$ tenga masa a lo sumo dos.
  Esto equivale a que $p$ sea el único punto de peso mayor que uno y que toda recta de al menos tres puntos pase por él.
  En efecto, por cada otro punto hay alguna recta que evita $p$, por rango tres.

**Extensión por sombras.** Para un conjunto $S$ de celdas tomemos
$$
 T(S)=\big(S\cup(S-(1,0))\cup(S-(0,1))\big)\cap\mathbb N^2.
$$
Basta hallar $S\subseteq B$ con
$$
 |T^k(S)|=h_{r-k}\quad(0\le k\le r-q),\qquad T^{r-q}(S)=B.
$$
En efecto, coloquemos las celdas de $S$ en grado $r$ usando $Z$.
Al bajar de grado $d>q$ cada monomio tiene $Z$ como factor.
Sus divisores inmediatos corresponden exactamente a las celdas indicadas por $T$.
Al llegar al grado $q$ ya tenemos el tablero completo.
Los grados anteriores se recuperan como vimos.
El ideal generado hacia abajo es puro por construcción.

## 4. Criterio de la última caída

Supongamos $\Delta_{r-1}\ge0$ y $\Delta_r<0$.
Por el orden de los signos, todos los niveles hasta $r-1$ salen del tablero.
Sean $l_i$ las cantidades de celdas de sus columnas.

**Criterio a mano.** El vector $h$ es una O-sucesión pura si
$$
 h_{r-1}-h_r\le\sum_i\lfloor l_i/2\rfloor.                            \tag{3}
$$
En particular, basta
$$
 2h_r-h_{r-1}\ge e.                                                     \tag{4}
$$

En cada columna agrupemos celdas consecutivas en pares disjuntos, empezando por abajo.
Elijamos $h_{r-1}-h_r$ de los pares.
Para formar $S$ en el último grado quitemos la celda inferior de cada par elegido.
La superior permanece y cubre la inferior al aplicar $T$.
No se crea ninguna celda exterior porque $B$ es un ideal de orden.
Así $T(S)=B$.
Además $T(B)=B$, lo cual cubre cualquier meseta anterior.
Esto demuestra (3).
La suma de las partes enteras es al menos $(h_{r-1}-e)/2$, lo que demuestra (4).

**Identidad para la prueba numérica.** Si $f$ es la cantidad de rectas,
$$
 2h_r-h_{r-1}= f-1-\sum_{p:a_p\ge2}(d_p-1).                           \tag{5}
$$
Sumemos $h_r$ y $\Delta_r$ usando el numerador y (1).
Para cada masa $u\ge1$ el factor es
$$
 \binom{u-1}{2}+(u-2)_+=\binom u2-[u\ge2].
$$
Las partes cuadráticas se cancelan porque
$$
 \sum_L\binom{w_L}{2}=\binom n2+\sum_p(d_p-1)\binom{a_p}{2}.
$$
Dos elementos de puntos distintos comparten una recta.
Dos de la misma clase pertenecen a las $d_p$ rectas correspondientes.
Esto prueba (5).

**Límite del tablero.** Con tres puntos de peso dos, $h=(1,3,3,1)$.
El tablero tiene las celdas $(0,0),(1,0),(0,1)$.
Ninguna celda por sí sola recupera las tres por $T$.
El ideal de divisores de $XYZ$ sí realiza $h$.
Por tanto la condición del tablero fijo no es necesaria.

**Mejora por dominós.** La revisión independiente propuso usar las dos direcciones del tablero.
Basta pedir
$$
 2h_r-h_{r-1}\ \ge\ \left|\sum_{d=0}^q(-1)^d g_d\right|.               \tag{6}
$$
Coloreemos las celdas por la paridad del grado.
Cada dominó cubre una celda de cada color.
Es posible saturar el color menos frecuente con dominós disjuntos.

En efecto, las longitudes de las filas de abajo arriba son no crecientes.
Si dos filas tienen igual longitud positiva, quitemos sus puntas en las dos últimas de esa longitud.
Si una longitud supera en dos o más a la siguiente, quitemos sus dos celdas finales.
Contamos una fila vacía al terminar.
Ambas operaciones dejan un ideal de orden.
Repetimos hasta quedar con el tablero vacío o con longitudes consecutivas descendentes hasta uno.
Ese tablero final consta de diagonales completas de tamaños $1,2,\ldots,k$.
Emparejemos la diagonal de tamaño $k-1$ con la de tamaño $k$, y así sucesivamente de dos en dos hacia abajo.
Cada celda de la diagonal menor se empareja con la de su derecha en la mayor.
Las celdas sobrantes son todas del mismo color, incluso si queda la diagonal de tamaño uno.
Como antes quitamos igual cantidad de ambos colores, queda saturado el minoritario del tablero original.

De cada dominó elegido se puede quitar la celda de menor grado.
La otra la recupera al aplicar $T$.
El número de dominós disponibles es la mitad de la diferencia entre $h_{r-1}$ y el desequilibrio absoluto.
Esto da (6) y permite al menos todos los descartes de (3).

### 4.1. Criterio de dominós por paridad

La [revisión de las diferencias](REVISION_DIFERENCIAS.md) motivó esta simplificación.
Tiene [otra revisión independiente](REVISION_PARIDAD.md).
Sean $o$ la cantidad de puntos de peso impar y $o_L$ su cantidad en $L$.
Escribamos $H(y)=\sum_{d=0}^r h_d y^d$ y $A=(-1)^r H(-1)$.
Sin hipótesis sobre las caídas vale
$$
 A=\frac{\sum_L\lfloor o_L/2\rfloor-\lfloor o/2\rfloor}{2}\ge0.
$$

En efecto, en el numerador del §2 solo falta el término del vacío, en grado $n$.
Su coeficiente es $-1+f-\sum_p(d_p-1)$, pues al evaluar el numerador en uno se obtiene cero.
Evaluemos la identidad completa en $-1$ y usemos $r=n-3$.
Sale
$$
 4A=[n\text{ impar}]-\sum_L[w_L\text{ impar}]+\sum_{p:a_p\text{ impar}}(d_p-1).
$$
El total $n$ tiene la paridad de $o$ y cada $w_L$ la de $o_L$.
La última suma es $\sum_L o_L-o$.
Esto da la fórmula.
Formemos $\lfloor o/2\rfloor$ pares disjuntos de puntos impares.
Cada par tiene una recta única y cada recta recibe a lo sumo $\lfloor o_L/2\rfloor$ pares.
Así $A\ge0$.

Supongamos de nuevo $\Delta_{r-1}\ge0$ y $\Delta_r<0$.
Sea $J=2h_r-h_{r-1}$.
Entonces
$$
 (-1)^r\sum_{d=0}^r(-1)^d g_d=2A-J.
$$
En efecto, la suma con $\Delta_d$ en vez de $g_d$, incluido el signo exterior, vale $2A-h_r$.
Al pasar a $g_d$ solo se resta $\Delta_r$.
La condición (6) equivale por tanto a $J\ge |2A-J|$.
Como $A\ge0$, esto equivale a $J\ge A$.

En presencia de una sola caída final, (5) y esta fórmula deciden (6) mediante las incidencias, los puntos de peso unitario y las paridades.
La verificación de la hipótesis de una caída final sí usa los pesos.

### 4.2. Una clase de peso al menos tres

**Corolario a mano.** Si $a_p\ge3$ para algún punto $p$ y $h_{r-1}\ge h_{r-2}$, entonces $h$ es una O-sucesión pura.
La segunda condición equivale aquí a que toda recta que evita $p$ tenga masa a lo sumo tres.

En efecto, por (2) con $z=3$ tenemos $\Delta_{r-1}\le0$.
La igualdad equivale a esa cota sobre las rectas.
Por cada punto distinto de $p$ hay una recta que evita $p$, así que todo otro peso es uno o dos.
Si no hay caída final, basta el §3.
Supongamos $\Delta_r<0$.

Una recta que evita $p$ tiene dos o tres puntos unitarios o bien un doble y un unitario.
Llamemos puras a las del primer tipo.
En (5), descontar las $d_p$ rectas por $p$ deja las que evitan $p$.
Cada punto doble $j\ne p$ está en $d_j-1$ de ellas.
Ninguna contiene dos dobles.
Entonces $J$ es exactamente el número de rectas puras.

En la suma $\sum_L\lfloor o_L/2\rfloor$ cada pura aporta uno.
Las demás que evitan $p$ aportan cero.
Sean $u_i$ las cantidades de puntos unitarios de las rectas por $p$.
Cada unitario está en una sola de ellas.

Si $a_p$ es par, esas rectas aportan en total $\sum_i\lfloor u_i/2\rfloor\le\lfloor o/2\rfloor$.
Luego $2A\le J$.
Si $a_p$ es impar, sea $v$ el número de valores impares entre los $u_i$.
Como $o=1+\sum_i u_i$, el exceso es
$$
 \sum_i\left\lceil u_i/2\right\rceil-\lfloor o/2\rfloor
 =\lfloor v/2\rfloor.
$$
Elijamos un representante unitario de cada uno de los $v$ grupos impares y formemos $\lfloor v/2\rfloor$ pares disjuntos.
Cada par determina una recta que evita $p$ por pertenecer a dos grupos distintos.
Es pura, pues contiene dos unitarios y su masa es a lo sumo tres.
Dos pares no pueden determinar la misma recta porque entonces contendría cuatro unitarios.
Por tanto $\lfloor v/2\rfloor\le J$.
Se sigue $2A\le2J$.
En ambos casos se cumple el criterio del §4.1. $\square$

## 5. Una familia con pesos uno y dos

Supongamos que los pesos son uno y dos.
Sean $b$ la cantidad de puntos dobles, $n=s+b$ y $K=\max_L w_L$.

**Corolario a mano.** Basta que se cumplan
$$
 \sum_L (w_L-3)_+\le n-3,\qquad (n-9)(n-K)\ge4b(s-2).                \tag{7}
$$

En efecto, por (1) con $z=3$, la primera desigualdad equivale a $\Delta_{r-1}\ge0$.
Escribamos $R=\sum_{p:a_p=2}(d_p-1)\le b(s-2)$.
Por la cuenta de pares del §4,
$$
 \binom n2+R=\sum_L\binom{w_L}{2}\le3f+\frac{K+2}{2}(n-3).
$$
Usamos $\binom u2-3=(u-3)(u+2)/2$ para $u\ge3$.
Con (5) resulta
$$
 2h_r-h_{r-1}=f-1-R\ge\frac{(n-3)(n-K)-4R}{6}\ge n-K.
$$
La última desigualdad es consecuencia de la segunda parte de (7).
Podemos usar (4) o el caso sin caídas. $\square$

**Ejemplo con rectas mixtas de longitud no acotada.**
Para $b\ge3$ tomemos $b$ rectas disjuntas, cada una con un punto doble y $b$ unitarios.
Agreguemos puntos unitarios hasta tener masa $n=3b^2+12$.
Las demás rectas son todos los pares no contenidos en las primeras.
Es una geometría de rango tres, pues cada par pertenece a exactamente una recta y hay puntos no colineales.
Tenemos $K=b+2$ y
$$
 \sum_L(w_L-3)_+=b(b-1)+\binom b2\le n-3.
$$
Las rectas entre dos dobles aportan el segundo término.
Además $n-K=s-2$ y $n-9\ge4b$.
Por tanto vale (7).

El corolario también permite otras distribuciones de incidencias.
No clasificamos los perfiles con más de una caída.

## 6. Control

[Programa](control_diferencias.py), [registro](diferencias.log) y [revisión independiente](REVISION_DIFERENCIAS.md).
Se usa Python 3.10 o posterior, con las aserciones activas.

~~~sh
python3 -B control_diferencias.py
~~~

El programa construye todas las geometrías etiquetadas de tres a cinco puntos.
Elige cada familia de rectas propias de al menos tres puntos sin repetir pares.
Completa los pares restantes como rectas.
Prueba los pesos de uno a tres, salvo el único caso de rango cero.

Calcula el vector de independientes del dual por soporte y tamaño del complemento.
Después lo convierte a $h$ y verifica las diferencias, el tablero, la identidad (5) y el emparejamiento.
Comprueba además la fórmula de paridad y el corolario del §4.2.
En los casos cubiertos construye el último grado y calcula hacia abajo todos los divisores inmediatos.
Cuenta los monomios de cada grado y comprueba la serie.

| Puntos | Casos | Sin caídas | Una caída cubierta por (6) | Una caída que (6) no cubre | Varias caídas |
|---|---:|---:|---:|---:|---:|
| 3 | 26 | 6 | 9 | 1 | 10 |
| 4 | 405 | 37 | 102 | 16 | 250 |
| 5 | 7 533 | 171 | 1 170 | 145 | 6 047 |

En 214 casos cubiertos por (6) no alcanzaba (3).
Los casos sin cobertura indican solo un límite del criterio.
Para el ejemplo del §5 se comprobaron ambas desigualdades con $3\le b\le1000$.
Las pruebas a mano no dependen de estos controles.

## 7. Los 166 perfiles que rechaza el tablero

**Dato finito.** La [revisión de las diferencias](REVISION_DIFERENCIAS.md) reunió 883 vectores distintos con $r-q\ge2$ y $|B|\le12$ en su primera serie.
Para 166 de ellos ningún subconjunto de $B$ cumple el criterio del §3.
En los 166 casos encontramos una realización al permitir cualquier monomio del grado final.

El [archivo de datos](perfiles_166.json) da el vector $h$ y las ternas de exponentes de los maximales.
Cada terna $(i,j,k)$ representa $X^iY^jZ^k$.
El conjunto completo se obtiene tomando todos los divisores, sin repetirlos.
Por ejemplo, el primer vector se realiza con $XYZ$.
Hay entre uno y seis maximales por vector.

El [control](control_perfiles.py) toma los perfiles del archivo.
Para cada uno descarta todas las elecciones posibles sobre $B$.
Luego prueba maximales de grado $r$ en orden lexicográfico de exponentes.
Busca una solución cuyo primer maximal tenga exponentes no decrecientes.
Cuenta los divisores de cada grado por unión de conjuntos.
Si una cantidad ya excede el objetivo, descarta la rama.
También descarta cuando ni la suma de los aportes máximos de los monomios por elegir alcanza el objetivo.
Un maximal de grado $r$ tiene a lo sumo $\binom{r-j+2}{2}$ divisores en grado $j$, por la cantidad de posibles cocientes.
Para aceptar una solución se exige la cuenta exacta grado por grado.

El programa comprueba otra vez la solución guardada mediante productos cartesianos de intervalos enteros.
Se ejecuta con Python 3.10 o posterior y las aserciones activas.

~~~sh
python3 -B control_perfiles.py
~~~

[Registro](perfiles.log) y [revisión independiente de los certificados](REVISION_PERFILES.md).

Estos casos pequeños ya estaban dentro del alcance de resultados del proyecto.
Sirven para evaluar otros métodos de construcción.
No extrapolamos la existencia de estas realizaciones a perfiles fuera del archivo.
