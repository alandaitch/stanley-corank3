# Dos caídas finales con al menos cuarenta puntos unitarios

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Teorema candidato a mano

Sea $N$ de rango tres sin lazos. Sus puntos son las clases paralelas, cada una de peso uno o dos. Sean $u$ la cantidad de puntos de peso uno, $n$ la suma de los pesos, $r=n-3$ y $h$ el vector del complejo de independencia de $N^*$. Supongamos que

- $u\ge40$ y cada recta deja por lo menos cuatro puntos fuera,
- $h_{r-3}\le h_{r-2}$ y $h_{r-2}\ge h_{r-1}$.

Entonces $h$ es una O-sucesión pura.

La conclusión se obtiene en el propio tablero de diferencias, eligiendo su forma. Las dos desigualdades pueden ser igualdades. La segunda implica $h_{r-1}\ge h_r$ bajo estos pesos. Las hipótesis sobre los exteriores y la segunda desigualdad aíslan los casos de interés. El proyecto ya trata las rectas con hasta cinco exteriores y el crecimiento hasta el penúltimo grado en sus resultados anteriores. La prueba siguiente es independiente de esos resultados.

Se usan tres ideas previas del proyecto. Ver las diferencias y el operador de sombra en `DIFERENCIAS.md`, la cobertura con tres colores en `CAIDA_FINAL.md` y los cuadrados en `CUADRADOS_RAYOS.md`. El último trabajo necesita un punto común a todas las rectas de masa mayor que cuatro. Aquí permitimos que no lo haya.

## 2. Parámetros y tablero

Pongamos $W=n-4$. Escribamos $w_L$ para la masa de una recta y $f_p$ para la cantidad de rectas por un punto. Se incluyen las rectas de dos puntos. Escribimos $x_+=\max(x,0)$ y
$$
 c_L=(w_L-4)_+,\quad
 F=\sum_{p\text{ unitario}}(f_p-1),\quad
 D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r.
$$

Al dividir el numerador matroidal por $(1-t)^2$, con $h_{-1}=0$, obtenemos
$$
 h_i-h_{i-1}=i+1-\sum_L (i+1-n+w_L)_+\qquad (0\le i\le r).
$$
Los términos de los puntos empiezan después del grado $r$. Así
$$
 \sum_L c_L\le W,\quad D=\sum_L(w_L-3)_+-(n-3),\quad
 g:=J-2D=W-\sum_Lc_L+\#\{L:w_L=3\}\ge0.                  \tag{1}
$$
Al invertir la serie, el término constante en $(1-t)^3\sum_{i=0}^r h_{r-i}t^i$ vale $h_r$ y el lineal es $-F$. Esto se ve invirtiendo el numerador, ya que toda recta pesa al menos dos. En particular
$$
 F=3h_r-h_{r-1},\qquad h_{r-2}-4D=(F+3g)/2.               \tag{2}
$$

Partimos del triángulo de celdas $(x,y)\in\mathbb N^2$ con $x+y\le W-1$. Para cada $c_L>0$ tomamos un intervalo entero $[b,b+c_L)$ dentro de $[0,W)$, disjunto de los demás. Quitamos del triángulo las celdas que cumplen simultáneamente
$$
 x\ge b,\qquad y\ge W-b-c_L.
$$
Sus abscisas pertenecen al intervalo, luego no hay doble sustracción. El resto $B$ es un ideal de orden. En grado $i\le W-1$ el triángulo quitado aporta $(i+1-W+c_L)_+$ celdas. Por tanto $B$ tiene $h_i-h_{i-1}$ celdas de grado $i$ y $|B|=h_{r-2}$.

Fijamos una recta $A$ con el máximo número de unitarios y escribimos $k=n-w_A$. Si $c_A>0$, situamos su intervalo en el extremo derecho. El tablero tiene entonces ancho a lo sumo $k$. Si $c_A=0$, también se cumple porque $W\le k$. En ambos casos la altura es a lo sumo $W$.

Para un subconjunto $S$ de $B$ escribimos
$$
 T(S)=\big(S\cup(S-(1,0))\cup(S-(0,1))\big)\cap\mathbb N^2.
$$
Basta conseguir
$$
 |S|=h_r,\qquad |T(S)|=h_{r-1},\qquad T^2(S)=B.             \tag{3}
$$
En efecto, por cada celda de $S$ tomamos el maximal $X^xY^yZ^{r-x-y}$. Sus dos primeras sombras dan los conjuntos indicados porque el exponente de $Z$ era al menos dos. Más abajo, en grado $i$, obtenemos exactamente las celdas de $B$ de grado a lo sumo $i$, completadas con $Z$. La inclusión en un sentido usa el cierre de $B$ y la otra, las divisiones sucesivas por $Z$.

## 3. Cuadrados y tres colores

Si $F\ge2(W+k)$, se consigue (3) con cualquier ubicación admisible de los intervalos que respete el extremo de $A$.

Consideremos los cuadrados completos de dos por dos de $B$ con esquina inferior izquierda de coordenadas pares. Son disjuntos. Dejan a lo sumo $k+W$ celdas sin cubrir. En efecto, agrupemos las filas de dos en dos desde abajo. Si las longitudes de un par son $a\ge b$, quedan $a-b+2(b\bmod 2)$ celdas. Se puede completar con una fila vacía. La suma de las diferencias es a lo sumo $k$ por monotonía y el segundo sumando total no supera $W$.

Por (2) entran al menos $D$ cuadrados. Tomemos $D$ de ellos formando un ideal de orden en la cuadrícula de cuadrados, por ejemplo en orden creciente de la suma de los índices. Marquemos en cada uno solo su esquina superior derecha. La sombra cubre tres celdas y la segunda cubre las cuatro. Su esquina inferior izquierda no puede entrar en la primera sombra por marcas ajenas, pues sus dos sucesoras inmediatas pertenecen al propio cuadrado.

Sea $C$ lo que queda de $B$ al quitar estos $D$ cuadrados. Toda sucesora de una celda de $C$ que esté en $B$ está en $C$. Cada fila y columna de $C$ es un intervalo o es vacía. Coloreemos $C$ por $x+2y$ módulo tres. Para cada color marquemos sus celdas y, simultáneamente, las que no alcanzó su primera sombra. Para una celda, las tres posibles servidoras tienen colores diferentes. En la suma sobre los tres colores, cada sucesora ausente obliga a una adición. Como mucho falta una sucesora horizontal por fila y una vertical por columna. Alguna selección de marcas cubre $C$ con su primera sombra y tiene tamaño a lo sumo
$$
 (|C|+W+k)/3\le (|C|+F)/3=h_r-D.
$$
La igualdad usa $|C|=h_{r-1}-3D$ y (2). Además $|C|-(h_r-D)=g\ge0$. Agregamos marcas en $C$ hasta tener exactamente $h_r-D$. Junto con las de los cuadrados se verifica (3).

## 4. Una recta con muchos unitarios

Supongamos ahora $F<2(W+k)$. En todo caso se tiene $F<4W$ si $w_A\ge4$. Si $w_A<4$ usamos directamente el §3 con ancho $W$ en vez de $k$ cuando $F\ge4W$. Por tanto queda estudiar $F<4W$.

Sean $a$ los unitarios de $A$, $b$ sus dobles, $v=u-a$ los unitarios exteriores y $s$ todos los puntos exteriores. Así $k=2s-v$ y $W=a+2b+k-4$. Para un unitario $p$, las rectas por él reparten el resto de los puntos. Por ello
$$
 3(f_p-1)=W-\sum_{L\ni p}(w_L-4)\ge W-\sum_{L\ni p}c_L .
$$
Sumando y usando la elección de $A$ se tiene $3F\ge(u-a)W$. En particular $v<12$ y $a\ge29$, de modo que $w_A>4$. A partir de ahora usamos $F<2(W+k)$, pues el ancho es a lo sumo $k$.

Al sumar solo sobre los unitarios de $A$, las demás rectas positivas descuentan a lo sumo una vez su $c_L$. Como $c_A=W-k$, la suma de esos descuentos no pasa de $k$. Resulta
$$
 (a-1)k\le3F<6(W+k),\qquad k<6W/(a-7)\le3W/11.             \tag{4}
$$
Cada unitario exterior está en al menos $a+b$ rectas, una por cada punto de $A$. Por tanto
$$
 v(W-k)/2\le v(a+b-1)\le F<2(W+k).
$$
Luego $v<7$, es decir $v\le6$ y $a\ge34$.

Usaremos también
$$
 F\ge a s-\binom{s}{2}+v(a+b-1).                              \tag{5}
$$
En efecto, cada unitario de $A$ ve $s$ puntos repartidos en $f_p-1$ grupos. Un grupo de tamaño $l$ ahorra $l-1\le\binom l2$. Cada par exterior puede pagar a lo sumo una vez porque su recta encuentra $A$ en a lo sumo un punto.

## 5. Existencia de un doble que se puede retirar

Afirmamos que
$$
 b>k+\max\{1,\tbinom v2\}.                                        \tag{6}
$$
Si falla, $b\le k+15$ y $W\le a+3k+26$. De (4) obtenemos
$$
 k<\frac{6(a+26)}{a-25}\le40.
$$
Por tanto $4\le s=(k+v)/2\le22$. Por (5), la cota $F<2(W+k)$ y el valor de $W$,
$$
 a(s-2)<4b+4k-8+\binom s2-v(a+b-1)
          \le16s-4+\binom s2.
$$
Para la última desigualdad usamos $k\le2s$, $b\le k+\max(1,\binom v2)$ y $4\max(1,\binom v2)-v(a+b-1)\le4$ dado que $v\le6$ y $a\ge34$. Pero $34(s-2)\ge16s-4+\binom s2$ en $4\le s\le22$, por concavidad de la diferencia y evaluación en los extremos. Esto prueba (6).

Una recta distinta de $A$ por un doble de $A$ que contenga al menos dos puntos exteriores tiene masa mayor que cuatro o contiene dos unitarios exteriores. El primer tipo aparece a lo sumo $k$ veces por (1). El segundo a lo sumo $\binom v2$ veces. Cada una afecta a un único punto de $A$. Por (6) existe un doble $q\in A$ cuyas demás rectas tienen exactamente dos puntos.

## 6. Inducción y restitución de una franja

Probamos (3) por inducción fuerte en el número de dobles, para cada elección previa de una recta $A$ con el máximo de unitarios y exigiendo que el intervalo de $A$ quede a la derecha cuando $c_A>0$. El §3 es un caso directo. La otra rama siempre proporciona el doble $q$ del §5, así que también queda resuelto el caso base.

Retiremos $q$ y denotemos los datos reducidos con prima. Se conservan $a,u,v,s,k$ y $A'=A-\{q\}$ sigue siendo una recta con el máximo de unitarios. El rango es tres. Cada recta sigue dejando al menos cuatro puntos fuera, pues una recta distinta de $A'$ deja fuera al menos $a-1$ unitarios de $A'$. Solo desaparecen las rectas de dos puntos por $q$ fuera de $A$. Se reducen en dos tanto $W$ como $c_A$. Por tanto se conserva $\sum c_L\le W$.

Escribamos $z=s-v$ para el número de dobles exteriores. De (1) tenemos $D'=D-z$ y $g'=g-v$. Comprobemos $D'\ge0$. Si $z=0$ es inmediato. Si hay un doble exterior, sus rectas con los $b-1$ dobles restantes de $A'$ son distintas, tienen masa al menos cuatro y no son $A'$. Por ello
$$
 D'=\sum_{L\ne A'}(w'_L-3)_+-k\ge b-1-k\ge0.
$$
Así se cumplen las hipótesis de inducción.

Conservemos los intervalos reducidos y extendamos el de $A'$ dos posiciones hacia la derecha. El tablero nuevo se obtiene trasladando $B'$ dos filas hacia arriba y agregando debajo un rectángulo de ancho $k$ y altura dos. En efecto, la abscisa inicial del intervalo de $A$ sigue siendo $k$ y todos los cortes se trasladan dos filas para $x<k$.

Conservemos las marcas trasladadas. Dividamos la franja nueva en $z$ cuadrados de dos por dos y $v$ columnas de una por dos. Marquemos en cada pieza solo su esquina superior derecha. La franja completa entra en la segunda sombra. Exactamente $z$ celdas de la franja quedan fuera de la primera, las esquinas inferiores izquierdas de los cuadrados. Ninguna marca trasladada las alcanza en un paso. Las filas superiores conservan ambas sombras trasladadas.

Como $|B|-|B'|=2k=4z+2v$, $D-D'=z$ y $J-J'=2z+v$, la diferencia requerida en el número de marcas es $z+v$, exactamente las agregadas. Esto verifica (3) y cierra la inducción. $\square$

## 7. Alcance y comprobaciones

La prueba no impone que los dobles sean pocos ni que las rectas largas tengan intersección común. La restricción $\sum_L(w_L-4)_+\le n-4$ sigue siendo esencial en el argumento. Tampoco se cubre con este enunciado el caso de menos de cuarenta unitarios y muchos dobles. Para pesos tres el término $g$ puede ser negativo, en cuyo caso la última ampliación de marcas del §3 no está justificada.

El programa [control_dos_caidas_unitarios.py](control_dos_caidas_unitarios.py) calcula el número de subconjuntos generadores por cardinalidad, lo transforma al vector $h$ y compara todos los coeficientes con los conjuntos de divisores inmediatos en tres variables. Usa Python 3.10 o posterior, sin dependencias externas y con aserciones activas.

~~~sh
python3 -B control_dos_caidas_unitarios.py
~~~

En el [registro](dos_caidas_unitarios.log) se usó Python 3.12.16. Hubo 25 ejemplos, de los que doce tenían rectas de masa mayor que cuatro sin punto común, uno agotaba exactamente el presupuesto y doce tenían una recta dominante. Se ejecutaron 45 retiradas, con profundidad máxima once. Se comprobaron 2428 coeficientes y 30327 maximales. El resultado del texto es una prueba matemática candidata, independiente del control finito.
