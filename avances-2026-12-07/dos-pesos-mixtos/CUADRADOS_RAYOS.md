# Cuadrados por rayos en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

**Teorema de los cuadrados por rayos. Prueba candidata asistida por cómputo.**
Sea $N$ de rango tres sin lazos.
Los puntos son sus clases paralelas.
Cada peso cuenta los elementos de la clase.
La masa de una recta suma los pesos de sus puntos.

Supongamos que existe un punto $p$ con la siguiente propiedad.
Toda recta que evita $p$ tiene masa a lo sumo cuatro.
Entonces el vector $h$ de independientes de $N^*$ es una O-sucesión pura.
El peso de $p$ es arbitrario.
La construcción sirve simultáneamente para todos sus valores positivos.

**Consecuencia para dos caídas.**
Sea $r$ el rango de $N^*$.
Si algún peso es al menos cuatro, basta $h_{r-2}\ge h_{r-3}$.
En efecto, tomemos ese punto como $p$.
Apliquemos [Diferencias](DIFERENCIAS.md), fórmula (2), con $z=4$.
El recorte deja positiva la pérdida de cualquier recta de masa mayor que cuatro.
Cada recta tiene al menos dos puntos.
La hipótesis excluye esas pérdidas fuera de $p$.

Aquí se usan solo la construcción de [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) y el cálculo finito del §6.
La consecuencia usa además la fórmula citada.
No necesitamos U ni cotas previas sobre la cantidad de puntos.

## 2. El tablero y las distancias

Llamemos rayos a las rectas por $p$ después de quitar $p$.
Ordenemos sus masas $g_1,\ldots,g_l$ y pongamos $G=\sum g_i$.
El tablero $E$ tiene columnas repartidas en franjas de esos anchos, desde la izquierda.
Las filas tienen esas alturas en orden inverso, desde abajo.
Incluimos el bloque de columna $i$ y fila $j$ si $i<j$.
Los índices $i,j$ se refieren al orden original de los rayos.
Esta es la escalera de Marcas, intercambiando los ejes si hace falta.

Elegimos celdas marcadas.
La edad de una celda es la distancia mínima hasta una marca.
Solo permitimos pasos hacia la derecha y hacia arriba.
Todas las edades deben ser finitas.
Esto obliga a marcar cada esquina maximal.

Por Marcas, ecuación (2), basta sumar los siguientes histogramas de edades.
Cada fila corresponde a una recta que evita $p$.

| Pesos | Edad 0 | Edad 1 | Edad 2 |
|---|---:|---:|---:|
| 11 | 1 | 0 | 0 |
| 12 | 1 | 1 | 0 |
| 13 | 1 | 1 | 1 |
| 22 | 1 | 2 | 1 |
| 111 | 2 | 1 | 0 |
| 112 | 2 | 2 | 1 |
| 1111 | 3 | 2 | 1 |

En efecto, se invierte la serie de rango dos de cada recta.
Para pesos $a_1,\ldots,a_j$ de suma $w$, esa serie es
$$
 \frac{1-\sum_i t^{w-a_i}+(j-1)t^w}{(1-t)^2}.
$$
La escalera de cortes sucesivos en Marcas prueba esta fórmula.
Si quitar la clase de $p$ deja rango dos, hay suma directa.
Multiplicamos la escalera correspondiente por la cadena de longitud igual al peso de $p$.
La pureza y la serie se conservan por producto.
En adelante suponemos que la eliminación conserva rango tres.

## 3. Cuadrados, dominós y celdas sueltas

Por cada punto distinto de $p$ pasa alguna recta que evita $p$.
Luego su peso es uno, dos o tres.
Por ahora excluyamos los de peso tres.

Escribamos $u_i,d_i$ para los números de unitarios y dobles del rayo $i$.
Así $g_i=u_i+2d_i$.
Sean $U,V,D$ los números de pares entre rayos distintos, de tipos $11,12,22$ respectivamente.
La recta de cada par evita $p$.
Ninguna recta que evita $p$ puede repetir un rayo.
En particular $|E|=U+2V+4D$.

Denotemos por $R,Q,T$ las cantidades de rectas de tipos $112,1111,111$ que evitan $p$.
Contando los pares usados por ellas obtenemos
$$
 2R\le V,\qquad R+6Q+3T\le U.                                           \tag{1}
$$
La tabla del §2 se obtiene con las siguientes piezas.

| Pieza | Cantidad | Edades |
|---|---:|---|
| Cuadrado de dos por dos | $D+R+Q$ | 2 abajo a la izquierda, 0 arriba a la derecha, dos 1 |
| Dominó horizontal o vertical | $V-2R+T$ | 1 seguido de 0 en sentido creciente |
| Celda suelta | $U-4Q-2T$ | 0 |

En efecto, hay $U-R-6Q-3T$ rectas de tipo $11$ y $V-2R$ de tipo $12$.
Sumando obtenemos los mismos histogramas.
Las edades de cada pieza son exactas aunque agreguemos las piezas vecinas.
La única celda de edad dos tiene sus dos sucesoras dentro del cuadrado.

## 4. Emparejar las columnas del tablero

**Lema de la pérdida por paridad.**
Sea $k$ la cantidad de masas impares, contadas con multiplicidad.
Denotemos sus valores por $b_1\le\cdots\le b_k$.
Pongamos $h=\lfloor k/2\rfloor$.
Se puede cubrir con cuadrados todo el tablero salvo $L$ celdas, donde
$$
 L=\begin{cases}
 \sum b_i-h,& k\text{ par},\\
 G-\sum b_i+2\sum_{i=1}^{h} b_i+h,& k\text{ impar}.
 \end{cases}                                                          \tag{2}
$$
El resto admite dominós y exactamente $h$ celdas sueltas.

Agrupemos las columnas consecutivas de dos en dos desde la izquierda.
Si sobra una columna, emparejémosla con una vacía.
Cada pareja de alturas $a\ge b$ admite $\lfloor b/2\rfloor$ cuadrados desde abajo.
Si $b$ es impar, queda un dominó horizontal en la parte común.
La diferencia $a-b$ se cubre con dominós verticales, salvo una celda cuando es impar.

Sea $s_i=\sum_{j\le i}g_j$, con $s_0=0$.
La franja $i$ tiene altura $G-s_i$.
Cada salto de altura dentro de una pareja ocurre al terminar cierta franja $i$.
En ese caso $s_i$ es impar.
Entonces el salto vale $g_{i+1}$.
El número de saltos impares es exactamente $h$.
En efecto, ocurren al entrar en las masas impares segunda, cuarta y siguientes pares.

Para contar cuadrados numeremos las coordenadas desde uno.
Cada celda con ambas coordenadas pares termina un cuadrado.
Sean $x_i,y_i$ las cantidades de columnas y filas pares del rayo $i$.
El número de cuadrados es $\sum_{i<j}x_i y_j$.
Escribamos $2x_i=g_i+\epsilon_i$.
En las masas pares $\epsilon_i=0$.
En las impares sus valores alternan desde $-1$.

Si $G$ es par, pongamos juntas las masas impares, antes de las pares.
Agrupemos las impares de dos en dos.
Cada pareja forma una franja de masa par.
Entre franjas completas hay rectángulos de lados pares, cubiertos totalmente.
En la pareja de masas impares $b,c$ queda el rectángulo interno de lados $b,c$.
Pierde $bc-(b-1)(c-1)=b+c-1$ celdas.
Esto prueba (2) para $k$ par.
Podemos también poner todas las masas pares primero.

Si $G$ es impar, $y_i=x_i$ por inversión.
Entonces
$$
 L=\sum_{i<j}\big(g_i g_j-(g_i+\epsilon_i)(g_j+\epsilon_j)\big)
 =G+\sum_i g_i\epsilon_i+h.
$$
Asignemos las $h$ masas impares menores a las posiciones de signo positivo.
Obtenemos la segunda fórmula de (2).

**Primer rayo prescrito.**
Si debemos empezar con una masa impar y $k$ es impar, reservemos esa masa.
Podemos usar las $h$ menores impares restantes en las posiciones positivas.
Una cota para $L$ reemplaza la suma parcial de (2) por $\sum_{i=2}^{h+1}b_i$.
Si la primera masa es par, sigue valiendo (2).
Para $k$ par podemos empezar con cualquier masa, ordenando primero su grupo de paridad.

En todos los casos, con $k$ impar, vale $L\le G+h-1$.
Basta emparejar cada masa de signo positivo con otra mayor o igual de signo negativo.
Sobra una masa negativa. $\square$

Podemos partir cuadrados en dominós y dominós en celdas sueltas.
Alcanzan las celdas sueltas solicitadas para absorber las $h$ obligatorias.
Por (1), $U-4Q-2T\ge U/3\ge\binom k2/3$.
Esto alcanza $h$ si $k\ge3$.
Para $k=2$ alcanza por integridad, pues $U\ge1$.
La paridad del número de sueltas está fijada por el área.
Así basta que haya cuadrados suficientes, es decir,
$$
 L\le C:=U+2V-4(R+Q).                                                  \tag{3}
$$

## 5. Acotar los parámetros

Sean $t=\sum u_i$, $m=\max u_i$ y $z=t-m$.
Elijamos un rayo principal con $m$ unitarios.
Entre los empatados elijamos uno con la mayor cantidad de dobles.
Llamemos $d$ a esa cantidad e $y$ al número de dobles restantes.
Así $G=m+z+2d+2y$.

Si $z=0$, tenemos $R=Q=T=0$.
Cortemos cada rayo en sus puntos.
Cada par entre rayos distintos da exactamente un cuadrado o un dominó.
Esto vale en cualquier orden de los rayos.
Si todos son unitarios y hay un único rayo, el tablero está vacío.

Si $z=1$, hay dos rayos con unitarios.
Contienen $m$ y un unitario respectivamente.
Sean $b$ los dobles del segundo y $c$ los de rayos sin unitarios.
Tenemos $Q=T=0$, $R\le c$, $U=m$ y $V=d+mb+(m+1)c$.
Luego
$$
 C\ge m+2d+2mb+2(m-1)c.
$$
Con $m$ impar, (2) da $L=m+2d+2b$.
Con $m$ par da $L=m+2d+2c$.
En ambos casos vale (3).

Por (1),
$$
 3C\ge U+V+5(V-2R),\qquad 2(U+V)=\sum_i g_i(t-u_i)\ge zG.              \tag{4}
$$
Si $z\ge9$, tenemos $L\le 3G/2\le C$, porque $k\le G$.
Si $z=8$, entonces $k\le z+1=9$ y $G\ge9$.
Por ello $L\le G+3\le4G/3\le C$.
Estas cotas valen también con el primer rayo prescrito.

Quedan $2\le z\le7$.
Ahora $k\le8$, luego $L\le G+2$.
Una recta contada por $R$ que usa un unitario principal también usa un doble exterior.
Consume un par formado por ese doble y uno de los $z$ unitarios exteriores.
Las demás contadas por $R$ consumen pares entre los $z$.
Cada recta contada por $Q$ consume al menos tres pares entre los $z$.
Así $R+Q\le\binom z2+zy$.
Usando $U\ge mz$ y $V\ge zd+my$,
$$
 C-(G+2)\ge (z-1)(m+2d-2z)+2y(m-2z-1)-z-2.
$$
Para $m\ge20$ esto es no negativo.
En efecto $m-2z\ge6$ y $6(z-1)\ge z+2$.

Quedan $1\le m\le19$.
Pongamos $a=\max(m,z)$.
Cada doble exterior tiene al menos $a$ unitarios en otros rayos.
Cada doble principal tiene $z$.
Entonces $V\ge zd+ay$.
Las rectas contadas por $R$ que usan dobles principales no superan $\binom z2$.
Las que usan dobles exteriores no superan $U\le mz+\binom z2$.
Contando por separado los pares mixtos sin utilizar, obtenemos
$$
 V-2R\ge (zd-z(z-1))_+ + (ay-2mz-z(z-1))_+.
$$
Por (4) basta que sea no negativo el siguiente margen.
$$
 B=mz+zd+ay+5\big((zd-z(z-1))_+ +(ay-2mz-z(z-1))_+\big)-3(G+2).          \tag{5}
$$
Con $m,z$ fijos, $B$ crece con $d$ desde $d=20$.
La pendiente allí es $6z-6$.
También crece con $y$ desde $y=40$, con pendiente $6a-6$.
En efecto $2mz+z(z-1)\le a(3z-1)$.

## 6. Control finito

El [programa](control_cuadrados_rayos.py) recorre
$$
 2\le z\le7,\quad 1\le m\le19,\quad 0\le d\le20,\quad 0\le y\le40.
$$
La función (5) es no negativa en los bordes $d=20$ o $y=40$.
Por monotonía, también fuera de la caja.
Solo consideramos las cuaternas con $B<0$.

El primer rayo es $(m,d)$.
Enumeramos todos los demás pares $(u_i,d_i)$ con $u_i>0$ en orden lexicográfico decreciente, permitiendo empates.
El primer par es la cota inicial y cada par elegido acota al siguiente.
Las sumas restantes empiezan en $z,y$.
Al agotar los unitarios, agrupamos los dobles sobrantes en una sola entrada.
Se omite si vale cero.

Esta agrupación no afecta $U,V,G$ ni (2).
Puede cambiar $D$, pero $D$ se cancela en (3).
Cada doble del rayo $i$ usa como máximo $\lfloor(t-u_i)/2\rfloor$ rectas de tipo $112$.
Sus pares de unitarios evitan el rayo $i$.
Todos los dobles sin unitarios en su rayo comparten la cota de $U$ pares.
Así, también para la lista agrupada, podemos usar
$$
 R\le R_0=\min\left(U,\sum_i\min\left(d_i\left\lfloor\frac{t-u_i}2\right\rfloor,
                                U-u_i(t-u_i)\right)\right).
$$
Para $0\le R\le R_0$ vale $Q\le\lfloor(U-R)/6\rfloor$.
La cota resultante para $R+Q$ no decrece con $R$.
El programa prueba primero el máximo.
En caso de falla revisa todos los pares permitidos.

Para listas de solo unitarios también controlamos el primer rayo prescrito.
Usamos la cota superior del §4 para $L$.
Cada recta de tipo $1111$ usa al menos tres pares exteriores al rayo principal.
Así usamos $Q\le\min(\lfloor U/6\rfloor,\lfloor(U-mz)/3\rfloor)$.
Esta verificación no presenta fallas.
El primer rayo prescrito solo se necesita para listas de unitarios.

Los bordes, las listas y las excepciones constan en el [registro](cuadrados_rayos.log).
Las únicas fallas de (3) son las siguientes.

- Tres rayos $(1,1)$, con $R=3$ y $Q=0$.
- Cinco rayos $(1,1)$, con $R=10$ y $Q=0$.

En ambos casos $T=0$ por (1).
Para $j$ rayos de esa forma, sean $b=\binom j2$ y $R=b$.
Se piden $3b,4b,2b$ celdas de edades cero, uno y dos respectivamente.
Estos son certificados explícitos.
Se leen desde abajo, una fila por línea.

~~~text
101012
102101
212100
102
121
010
~~~

~~~text
101212121210
210101010121
210112121010
121001011
010022100
121211100
010100
122210
011210
100
210
210
~~~

El control comprueba el tablero, minimiza las distancias a los ceros y cuenta cada edad.
La [revisión](REVISION_CUADRADOS_RAYOS.md) también construye los ideales de ambas excepciones con tres pesos centrales distintos.
Así quedan cubiertos todos los casos sin triples fuera de $p$.

## 7. Puntos de peso tres

Supongamos que existe algún punto de peso tres fuera de $p$.
Todos los puntos de peso dos o tres fuera de $p$ pertenecen a un mismo rayo $A$.
En efecto, dos rayos distintos determinarían una recta de masa al menos cinco.
Pongamos $A$ primero.
Sus columnas recorren toda la altura de los demás rayos, formados por unitarios.

Dividamos esas columnas, de izquierda a derecha, en triples, dobles y unitarios.
En cada franja de ancho tres, repitamos la fila $210$ en toda la altura.
Una celda de edad dos tiene inmediatamente a la derecha un uno.
Arriba tiene otro dos o no hay celda.
Por tanto sus distancias son correctas.
Cada fila de cada franja corresponde a una recta de tipo $13$.

En cada franja de ancho dos reservemos dos filas consecutivas por recta de tipo $112$ de ese doble.
Hay suficientes filas porque esas rectas usan pares disjuntos de unitarios exteriores.
En cada reserva ponemos un cuadrado.
Las filas restantes reciben un dominó horizontal cada una.
Esto contabiliza los $R$ cuadrados y los $V-2R$ dominós de los dobles.

Queda la escalera de solo unitarios, desplazada a la derecha.
Si $A$ conserva unitarios, ocupa el primer lugar.
En caso contrario, se omite.
En esa escalera usamos $Q$ cuadrados, $T$ dominós y $U-4Q-2T$ celdas sueltas.
Basta $6Q+3T\le U$, junto con la cota sobre $Q$ del §6.
Las verificaciones para solo unitarios de los §§4 a 6 dan estas piezas.
Allí se toman $R=V=D=0$ al aplicar el criterio.
Los pares de unitarios de las rectas $112$ aportan aquí una celda suelta cada uno.
Con el cuadrado ya colocado, dan exactamente la fila $112$ de la tabla.
Este argumento solo requiere los conteos, independientemente de la ubicación de las piezas.

Todas las edades son finitas y se obtuvo el histograma pedido.
Marcas da el ideal puro para cualquier peso positivo de $p$. $\square$

## 8. Reproducción y límite

[Revisión independiente](REVISION_CUADRADOS_RAYOS.md).
Con Python 3.10 o posterior, ejecutá el control con las aserciones activas.

~~~sh
python3 -B control_cuadrados_rayos.py
~~~

La prueba no exige una cota sobre la cantidad de rayos ni sobre sus masas.
Con una recta de masa cinco que evita el centro elegido, la tabla ya exige edad tres.
No probamos que siempre se pueda conseguir esa distribución.
