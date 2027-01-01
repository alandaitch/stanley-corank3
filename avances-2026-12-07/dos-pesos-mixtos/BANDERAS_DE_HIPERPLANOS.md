# Inserción por hiperplanos en una geometría binaria truncada

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Una mitad con pesos individuales libres

En $V=\mathbb F_2^r$, $r\ge3$, tomemos los puntos no nulos.
Las rectas son todas las ternas
$$
                    \{x,y,x+y\}\qquad (x\ne y).
$$
Es la geometría binaria truncada a rango tres.
Buscamos un ideal de orden puro para los independientes del dual de su expansión.
Los pesos $w_x$ son enteros no negativos.
Un cero indica la supresión del punto.
Pedimos que los puntos retenidos tengan rango tres.

Fijemos una bandera $0=V_0<V_1<\cdots<V_r=V$ con $\dim V_j=j$.
Llamemos estratos a los conjuntos $S_j=V_j\setminus V_{j-1}$.

**Teorema candidato BHEX1.**
Supongamos que cada estrato anterior al último tiene peso constante en sus puntos.
No hay condiciones entre pesos de estratos distintos.
En los $2^{r-1}$ puntos del último estrato se admiten pesos individuales arbitrarios.
Entonces el vector $h$ solicitado es una O-sucesión pura.

La prueba inserta una clase lateral completa de un hiperplano por vez.
El §3 admite también estratos interiores con pesos variables.
El §7 explica un límite de los árboles de ternas para esta familia.

## 2. Filas y cortes

Insertemos los puntos uno a uno.
La fila del punto $t$ tiene como letras todos los puntos insertados antes.
Agrupe en una pareja $x,x+t$ cuando estén ambos.
Las demás letras quedan individuales.
La masa de un bloque suma los pesos de sus letras.

Usemos el criterio de pilas reales de
[Dominancia de un lado](DOMINANCIA_DE_UN_LADO.md), §2.
Para pasar de una fila de centro $t$ a la siguiente,
cada corte anterior $c$ necesita un corte nuevo $c'$ con
$$
                          0\le c'-c\le w_t .                        \tag{1}
$$
Los cortes son las masas de los prefijos de bloques.
Se admiten prefijo vacío y total.
Para pesos positivos las ventanas dan el anidamiento de las escaleras.
En efecto, sean $D,D+w_t$ las masas respectivas de las letras.
La caja en dos variables de anchuras $c,D-c$ cabe en la de anchuras
$c',D+w_t-c'$.

Recordemos la construcción.
Agregue una losa de espesor $w_t$ con la escalera de la fila.
Traslade el ideal anterior ese espesor en el eje de inserción.
El anidamiento garantiza cierre por divisores.
Cada esquina de escalera al final de la losa alcanza el grado pedido.
Por borrado y contracción la serie es la solicitada.
En detalle, los soportes generadores sin $t$ aportan la serie anterior multiplicada por $z^{w_t}$.
Los que usan $t$ aportan la serie de la escalera multiplicada por $1+\cdots+z^{w_t-1}$.
La escalera realiza el dual de la contracción porque sus clases son los bloques de la fila.
Esto vale también con ideal vacío antes de alcanzar rango tres.

Con pesos cero, construya primero todas las filas y todas las ventanas.
Luego retire las filas de centros suprimidos.
Borre sus letras de las filas restantes y descarte los bloques vacíos.
Quedan exactamente las parejas exigidas en la restricción.
Cada corte conserva su valor, aunque varios cortes puedan coincidir.
Entre dos filas conservadas consecutivas, todos los pasos intermedios tras el primero exigen igualdad en (1).
Se obtiene (1) para las filas de pesos positivos.

## 3. Dos criterios finitos

Para cada clase lateral no nula $A$ de algún $V_j$, elija el punto $\lambda(A)$ de mayor peso.
Desempate con un orden fijo de todos los puntos.
Así la mitad que contiene ese punto lo conserva como elegido.

Para $1\le j<r$, considere cada clase lateral $A$ de $V_j$ distinta de $V_j$.
Escriba $J=V_{j-1}$ y divida $A=A_0\sqcup A_1$ en sus dos clases de $J$.
Numérelas de modo que $\lambda(A)\in A_1$.
Ponga
$$
 \ell=\lambda(S_j),\quad \lambda=\lambda(A_0),\quad
 b(h)=w_{\ell+h},\quad a(h)=w_{\lambda+h}\qquad(h\in J).
$$
La letra $b$ mide los pesos en $S_j$ y $a$ los de la primera mitad.

Se usarán las siguientes condiciones para cada $j,A$.

1. El multiconjunto de **pares ordenados** de pesos
   $$
                     \{(b(h),a(h+u)):h\in J\}                       \tag{2}
   $$
   es independiente de $u\in J$.
2. Divida los $h\in J$ no nulos según su estrato y su peso.
   Agregue el cero como clase individual.
   En cada clase resultante al menos una de $a,b$ es constante.
   La función constante puede variar entre clases.

**Teorema candidato BHEX2.**
Bajo esas condiciones, existe una pila real con ventanas (1).
En particular vale BHEX1.
En efecto, con $b$ constante ambas condiciones son automáticas.
También lo son con $a$ constante.

### Una variante más amplia

Para cada clase lateral no nula $C$ de $V_d$ definamos una lista $R(C)$ de todos sus pesos.
Para $d=0$ tome el único peso.
Para $d>0$ divida $C=C_0\sqcup C_1$ como antes, con $\lambda(C)\in C_1$.
Intercale $R(C_0)$ y $R(C_1)$, empezando con la primera y alternando.
El último término de $R(C)$ es $w_{\lambda(C)}$.

Consideremos ahora una opción diferente para la condición 2.

* 2′. Al emparejar término a término las listas $R(S_j)$ y $R(A_0)$,
  se obtiene el multiconjunto (2) con $u=0$.

**Teorema candidato BHEX3.**
Para obtener una pila real basta imponer la condición 1 y en cada llamada una de 2 y 2′.
El §6 da ejemplos que cumplen 2′ y fallan en 2.

Basta comprobar las condiciones en las llamadas efectivamente usadas en la construcción siguiente.
No se presupone que la numeración de las mitades respete el orden de sus pesos.

## 4. Listas de pesos

Insertaremos los estratos enteros por índice creciente.
Para cada $j$ usaremos una lista $L_j$ para los puntos de $V_j\setminus\{0\}$.
Cada posición fija únicamente el estrato y el peso.
La identidad del punto que ocupa una posición puede cambiar entre filas.
Ponga $L_0$ vacía.

Usaremos el siguiente requisito de formación para $L_j$, cuando $j\ge1$.
Numere los puntos no nulos de $J$ como $k_1,\ldots,k_p$ de acuerdo con $L_{j-1}$.
El requisito es que la lista $L_j$ tenga, en ese orden, las parejas de posiciones
$$
               (\ell+k_i,\ k_i)\quad (1\le i\le p)
$$
seguidas de una sola posición $\ell$.
Cada punto indica aquí su estrato y peso.
Las dos posiciones de una pareja siguen siendo distintas.
El requisito admite una numeración distinta en cada construcción de $L_j$.
Además pedimos que los pesos de las posiciones de $S_j$, incluida la del final, formen $R(S_j)$.

### Afirmación recursiva

Suponga dadas las listas hasta $L_j$ cumpliendo esos requisitos.
Para cada clase $A$ no nula de $V_j$ insertemos sus puntos sobre $V_j\setminus\{0\}$.
En cada fila se usan exactamente los puntos de esa base y los ya insertados de $A$.
Se puede conseguir lo siguiente.

* Se termina en $\lambda(A)$.
* Hay un bloque por posición de $L_j$ en su mismo orden.
  Su punto de la base tiene el estrato y peso indicados.
  Recibe como pareja el punto anterior de $A$ correspondiente, si existe.
* Entre filas consecutivas, los cortes tras la misma cantidad de bloques cumplen (1).
* En la última fila cada bloque recibe pareja.
  Los pesos de las parejas de la base, seguidos del peso del centro, forman $R(A)$.

Al insertar $t\in A$, cada punto anterior $s$ de $A$ se empareja con $s+t$ de la base.
Los demás puntos de la base van solos.
Esto explica la forma de las filas.
Si $j=0$ solo se inserta un punto con fila vacía.

### Primer tramo

Para $j\ge1$ use la afirmación anterior de nivel $j-1$ en $A_0$.
En cada fila intercale antes del bloque $i$ un punto de peso $b(k_i)$ de $S_j$.
Agregue el punto final de peso $b(0)$.
Use para esos puntos las etiquetas $\ell+k_i$ y $\ell$.
No tienen pareja en este tramo porque las sumas de puntos de $A_0$ caen en $J$.
Los cortes siguen cumpliendo (1) porque se intercalaron términos fijos.
En efecto, la diferencia después de cada término intercalado
coincide con la diferencia antes de ese término.

### Transición

En la última fila de $A_0$, de centro $\lambda$, escriba $h_i$ para el punto
de la base inferior en el bloque $i$.
Tiene el mismo estrato y peso que $k_i$.
Su pareja es $\lambda+h_i$.
En consecuencia los pesos de las dos posiciones correspondientes son
$$
                       b(k_i),\quad w_{h_i}+a(h_i).
$$
La posición final tiene peso $b(0)$.

Para todo el tramo $A_1$ pedimos en las posiciones intercaladas las masas fijas
$$
              b(k_i)+a(h_i),\qquad b(0)+a(0) \text{ al final}.      \tag{3}
$$
El primer sumando será el peso del punto de $S_j$.
El segundo será el de su pareja en $A_0$.

Comprobemos que cada fila nueva permite esas elecciones.
Si usamos la condición 2, la correspondencia $k_i\mapsto h_i$ es una permutación dentro de cada clase del punto 2 del §3.
Incluya $0\mapsto0$.
Como una de las funciones es constante en cada clase, se conserva el multiconjunto de pares.
Así los pares pedidos en (3) dan exactamente (2) con $u=0$.

Si usamos 2′, la lista $b(k_1),\ldots,b(k_p),b(0)$ es $R(S_j)$ por la formación de $L_j$.
La lista $a(h_1),\ldots,a(h_p),a(0)$ es $R(A_0)$ por la última propiedad de la llamada recursiva.
Por 2′ obtenemos otra vez (2) con $u=0$.

Para un centro $t$ de $A_1$ las parejas reales de $S_j$ son
$$
                     (\ell+h,\ t+\ell+h),\qquad h\in J .
$$
Sus pares de pesos dan (2) con $u=t+\ell+\lambda\in J$.
La condición 1 del §3 da una biyección con los pares pedidos.
Elija cualquiera en cada fila.
Esto mantiene los pesos de las posiciones de $S_j$ y respeta las parejas reales.

En las posiciones inferiores use la afirmación recursiva para $A_1$.
Su primera fila tiene solo los pesos individuales de $L_{j-1}$.
En la posición $i$ basta el mismo estrato y peso de $h_i$, aunque cambie la etiqueta.
La transición en cada pareja de posiciones es
$$
 \big(b(k_i),w_{h_i}+a(h_i)\big)
                \longrightarrow
 \big(b(k_i)+a(h_i),w_{h_i}\big).
$$
El primer corte avanza $a(h_i)$.
El segundo no cambia.
La posición final añade $a(0)=w_\lambda$.
Como $\lambda$ tiene peso máximo en $A_0$, todos los avances están entre cero y $w_\lambda$.

### Segundo tramo

Las posiciones intercaladas tienen las masas fijas (3).
Por la misma cuenta del primer tramo, se mantienen las ventanas de la llamada inferior.
El último centro es $\lambda(A_1)=\lambda(A)$.
En la última fila los pesos de las parejas de los puntos de $S_j$ forman $R(A_0)$.
Los de las parejas de la base inferior, seguidos del peso del centro, forman $R(A_1)$.
Su intercalación da $R(A)$, como se requería.
Queda probada la afirmación recursiva.

## 5. Enlace de estratos

Para insertar $S_j$ use la afirmación con base $V_{j-1}\setminus\{0\}$ y lista $L_{j-1}$.
Su última fila tiene centro $\ell=\lambda(S_j)$.
Las etiquetas de la base allí dan una numeración $k_i$ de acuerdo con $L_{j-1}$.
Cada bloque es una pareja $k_i,\ell+k_i$.
Abra cada bloque poniendo primero $\ell+k_i$.
Agregue $\ell$ al final.
Se obtiene precisamente una lista $L_j$ del §4.
En efecto, su sublista de pesos en $S_j$ es $R(S_j)$ por la última propiedad recursiva.

La primera fila de la inserción de $S_{j+1}$ tiene esa lista de pesos individuales.
Todos los cortes de la fila anterior se conservan.
Por tanto vale (1) también entre estratos.
Al principio se usa $L_0$ y al terminar $S_r$ ya no hace falta otra lista.
Esto prueba BHEX3, BHEX2 y BHEX1.

## 6. Casos particulares

### Dos funciones variables

Suponga $r\ge4$.
Numere los bits desde cero y use la bandera de los primeros bits.
En $S_1,\ldots,S_{r-2}$ elija un peso por estrato.
En $S_{r-1}$ use dos pesos distintos según el bit $r-3$.

Divida $S_r$ según el bit $r-2$.
En la mitad $A_0$ de bit cero elija cualquier función de los bits inferiores a $r-3$.
En la otra mitad elija pesos individuales con un máximo estrictamente mayor que el de $A_0$.

Solo queda por comprobar $j=r-1$, $A=S_r$.
Los dos valores de $b$ dependen exclusivamente del bit superior de $J$.
Este bit es constante en cada estrato de $J$.
La función $a$ depende solo de los bits inferiores.
Incluso tras cualquier traslación, cada asignación de esos bits se combina con ambos bits superiores.
Se cumplen las dos condiciones.
Se admiten ambas funciones no constantes.

### Cualesquiera conjuntos disjuntos de bits

En el mismo ejemplo, generalicemos las elecciones en $S_{r-1}$ y en $A_0$.
Tomemos dos conjuntos disjuntos de bits entre cero y $r-3$.
Los pesos de $S_{r-1}$ pueden depender arbitrariamente de los bits del primer conjunto.
Los de $A_0$ pueden depender arbitrariamente de los del segundo.
Para cada máximo empatado prefiramos el mayor índice binario.

La condición 1 se verifica por independencia de las dos asignaciones de bits.
En efecto, cada par de asignaciones aparece con igual multiplicidad para cualquier traslación.
Veamos que se verifica también 2′.

En cualquier clase $C$ de $V_d$, numere desde cero las posiciones de $R(C)$.
Escriba el número de posición en $d$ bits.
La elección de mitad en el primer nivel usa el bit inferior de posición.
En el segundo nivel usa el siguiente, y así sucesivamente.
Si los pesos solo dependen de ciertos bits de punto, la lista solo depende de los correspondientes bits de posición, en orden invertido.
Para probarlo, observemos que si el bit superior de punto no influye, ambas mitades tienen listas idénticas.
Esto se debe a la regla de desempate, que da los mismos máximos relativos en copias iguales.
Si ese bit influye, cada una de las dos listas usa solo los bits restantes correspondientes, por inducción.
La intercalación prueba la afirmación en ambos casos.

Por tanto las dos listas de 2′ dependen de conjuntos disjuntos de bits de posición.
Cada una tiene las mismas multiplicidades de pesos que su clase original.
Los dos multiconjuntos de pares, en las listas y en (2), son iguales por independencia.

El mismo razonamiento sirve en cualquier llamada donde las dependencias de $S_j$ y $A_0$ usen conjuntos disjuntos de bits de $J$.
En particular basta que cada estrato $S_j$ dependa de un conjunto de bits inferiores a $j-1$, con esos conjuntos disjuntos dos a dos.
En efecto, la clase $A_0$ cae entera en un estrato posterior a $S_j$.
La restricción a $A_0$ solo puede reducir el conjunto de bits determinantes.

En el ejemplo de los dos estratos superiores con $r=5$, podemos hacer que los pesos de $S_4$ y de $A_0\subset S_5$ sean funciones no constantes del bit cero y del bit uno, respectivamente.
Ambas varían en $S_3$ como funciones de $h\in J=V_3$.
El peso de $h$ es constante en ese estrato, así que falla la condición 2.

### Dimensión cuatro y dos pesos

En $r=4$, dos valores de peso bastan para poder elegir una bandera de BHEX1.
En efecto, al menos ocho puntos tienen el mismo peso.
Sus 28 o más pares solo admiten quince sumas distintas.
Dos pares distintos de suma igual son disjuntos.
Sus cuatro puntos forman un plano afín que no contiene al cero.
Tome su dirección como $V_2$ y su envoltura lineal como $V_3$.
Resulta constante el peso en $S_3$.
Entre los tres puntos no nulos de $V_2$ hay dos del mismo peso.
El tercero genera un $V_1$ que hace constante el peso en $S_2$.
Así se obtiene una pila para las incidencias dadas.
Este ejemplo ilustra el criterio, sin reivindicar un caso nuevo para el vector $h$.

## 7. Restricciones a una raíz de tres colores

**Proposición candidata OBFX.**
Ponga $M=2^r$.
Para las ternas del §1 considere restricciones a subconjuntos de puntos.
La mayor restricción con coloración no constante de suma cero en $\mathbb F_3$ tiene $3M/4$ puntos.
Al exigir la anticadena de PPLX2 para las ternas tricolores, el máximo es $M/2+1$.
Esa segunda cota se alcanza con un árbol de hojas individuales de [Particiones planas](PARTICIONES_PLANAS.md), PPLX2.
La obstrucción solo concierne al modelo de árboles con las ternas prescritas.

### Primera cota

Fijemos $a,b$ de distinto color y $c=a+b$.
Sea $H=\{0,a,b,c\}$.
Ninguna clase lateral de $H$ puede estar completa en la restricción.
En la clase de cero falta cero.
En otra clase completa, con representante $u$, se tendría
$$
            f(u+a+b)=-f(a)+f(b)+f(u)=-f(b)+f(a)+f(u).
$$
Como dos es invertible en $\mathbb F_3$, es imposible.
Para alcanzar la cota retiremos todo un subespacio de codimensión dos.
Asignemos un color distinto a cada clase lateral restante.
Toda terna usa las tres clases, como se ve en el cociente.

### Con la anticadena

Si hay ternas tricolores, tomemos $a,b,c$ en una de ellas.
Supongamos presentes tres puntos de otra clase lateral de $H$.
Escribámoslos $u+a,u+b,u+c$.
Sus colores deben ser respectivamente los de $a,b,c$.
En efecto, cada suma de dos de ellos iguala la correspondiente suma de colores originales.
Los tres valores quedan determinados porque dos es invertible en $\mathbb F_3$.

Las cuatro ternas sobre esos seis puntos son tricolores.
Las dos por $c$ y las dos por $u+c$ inducen dos emparejamientos distintos.
Ambos deben ser decrecientes en los mismos órdenes de dos puntos.
Esto es imposible.

Si no hay ternas tricolores, elijamos otra vez $a,b$ de distinto color.
Tres puntos $u+a,u+b,u+c$ en una clase ajena producirían dos ternas monocolores.
Una usa $a,u+b,u+c$ y la otra $b,u+a,u+c$.
Forzarían colores iguales para $a,b$.
Así, en cualquier caso las clases ajenas tienen a lo sumo dos puntos.
En $H$ hay a lo sumo tres.
Se obtiene $|S|\le 3+2(M/4-1)=M/2+1$ para el conjunto retenido $S$.

### Igualdad

Elijamos un hiperplano lineal $H_0$ y $a\in H_0$ no nulo.
Tomemos $S=(V\setminus H_0)\cup\{a\}$.
Las únicas ternas usan $a$ y una pareja $\{x,x+a\}$.
Pongamos $a$ solo en un hijo.
Ordenemos las parejas y repartamos sus extremos entre los otros dos hijos.
Usemos el orden de las parejas en un hijo y su inverso en el otro.
Se obtiene la anticadena requerida.
Los hijos con más de un punto son uniformes.
PPLX permite las listas enfrentadas indicadas usando hojas individuales.
Esto prueba OBFX.

## 8. Control auxiliar

El [programa](banderas_de_hiperplanos_v2.py) reconstruye las filas y las parejas reales.
Para cada ejemplo compara el numerador de incidencias con las series de los ideales.
Véase el [registro](banderas_de_hiperplanos_v2.log).
El control incluye 74 ejemplos de pesos positivos en dimensiones tres a siete.
Agrega 36 con supresiones en dimensiones cinco a siete donde se verifica 2′ y falla 2.
Cuenta en total 106 978 ventanas interiores y 109 459 sitios.
También examina las restricciones de Fano para OBFX.
Los ensayos no intervienen en las pruebas.
Para repetirlos en Python 3.10 o posterior con las aserciones activas, ejecute

~~~sh
python3 -B banderas_de_hiperplanos_v2.py | diff - banderas_de_hiperplanos_v2.log
~~~
