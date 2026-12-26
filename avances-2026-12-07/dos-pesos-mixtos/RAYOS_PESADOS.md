# Un plano con varios rayos pesados y peso libre en el cruce

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

En un plano proyectivo de orden $q\ge3$ fije un punto $o$.
Llame rayo a una recta por $o$ sin el punto $o$.
Tome $b$ rayos de peso uno en cada punto, $2\le b\le q$.
Enumere los $a=q+1-b$ rayos restantes como $R_1,\ldots,R_a$.
Sus puntos tienen pesos enteros positivos.
El cruce $o$ tiene peso entero arbitrario $c\ge0$.
El valor cero significa suprimirlo.

En cada $R_i$ marque un punto $p_i$ de peso máximo $M_i$.
Escriba $N_i$ para el mayor peso entre los otros puntos del mismo rayo.
Ponga
$$
                   D_i=b+\sum_{j>i}M_j.
$$
Un rayo es constante si todos sus puntos tienen el mismo peso.
Dos rayos constantes pueden tener pesos distintos.

**Teorema candidato a mano.**
Hay un certificado de Stanley para el dual de la expansión si se cumplen las dos condiciones siguientes.

1. Si $i\le a-2$ y algún rayo posterior a $R_i$ no es constante, cada punto de $R_i$ distinto de $p_i$ tiene peso al menos $D_i$.
2. Para cada $2\le i\le a$ se cumple al menos una de estas tres alternativas.
   - $M_i\ge D_i+N_i$.
   - $M_i\ge(q-1)D_i$.
   - Todos los rayos posteriores a $R_i$ son constantes y cada peso de $R_i$ es múltiplo de $D_i$.

Por ejemplo, para cualquier número de rayos admitido, de atrás hacia delante, se puede elegir $M_i=3D_i$ y dar a todos los demás puntos de $R_i$ pesos arbitrarios en $[D_i,2D_i]$.
Otra opción es tomar todos los rayos constantes con pesos $M_i=D_i=b\,2^{a-i}$.
En ambos casos $c$ sigue libre.
Para $q=7,b=4$ la segunda familia da cuatro rayos de pesos $32,16,8,4$, además de los cuatro rayos unitarios.

Se extiende a un número arbitrario de rayos la construcción de [Cadena de dos rectas](CADENA_DE_DOS_RECTAS.md), sin pretender incluir todos sus casos de pesos nulos.
La base del §2 permite el cambio de eje del cruce para todo $b$, incluso cuando $b$ no divide a $q-1$.
La condición 1 no cubre en general los pesos de [Pelado en tres ejes](PELADO_TRES_EJES.md), pues los demás puntos de un rayo pueden ser más livianos que la suma de los máximos posteriores.

## 2. Dos escaleras distintas para la base

Sea $m=bq$.
Como en [Base de rayos](BASE_DE_RAYOS.md), $P(q,b)$ es la escalera de $q$ partes iguales a $b$.
En coordenadas positivas, obtenidas sumando uno a cada exponente, su condición es
$$
                 u+((-u)\bmod b)+v\le m.
$$
Es simétrica en $u,v$.

**Proposición candidata a mano.**
En la restricción a los $b$ rayos unitarios, sin $o$, se puede construir un certificado puro con las proyecciones
$$
             xz\subseteq P(b,q),\qquad xy\subseteq P(q,b).              \tag{1}
$$
Si $q\bmod b\le1$, la misma construcción da también $yz\subseteq P(q,b)$.

Use las columnas del tablero $E_m=\{(x,z):x,z\ge1,\ x+z\le m\}$.
Cada intervalo de una columna recibe la etiqueta $x+z$ de su extremo superior $(x,z)$.
Cada extremo con etiqueta menor que $m$ aporta un sitio de anchos $(x,m-x-z,z)$, que representa el monomio de exponentes $(x-1,m-x-z-1,z-1)$.
Por [Base de rayos](BASE_DE_RAYOS.md), §2, y el cálculo directo de la [revisión de la base de dos rectas](REVISION_BASE_DE_DOS_RECTAS.md), §2, basta lo siguiente.

- Las etiquetas deben ser débilmente crecientes hacia arriba y a la derecha.
- Las longitudes de los intervalos deben dar $b$ copias de cada $1,\ldots,q-1$ y además $q^2$ copias de cada $1,\ldots,b-1$.

En efecto, las rectas de la restricción tienen longitudes $q$ en los $b$ rayos y $b$ en las $q^2$ transversales.

En cada columna $x$ ponga $k=\lfloor(m-x)/q\rfloor$.
Los bloques de $q$ columnas tienen $k=b-1,b-2,\ldots,0$ de izquierda a derecha, contando al final la columna vacía $x=m$.
Conserve sin dividir el intervalo superior de longitud $m-x-kq$ cuando sea positiva.
Estas partes superiores dan las $b$ copias de cada $1,\ldots,q-1$.

Debajo, ponga cortes en todos los múltiplos de $b$ hasta $kq$ y en $kq$.
Sea $g=\gcd(q,b)$.
Los restos positivos $kq\bmod b$ dan $qg$ copias de cada múltiplo de $g$ entre uno y $b-1$, pues cada residuo múltiplo de $g$ se repite en $g$ bloques.
Faltan
$$
             \Delta_j=q^2-qg\,\mathbf{1}_{g\mid j},
                       \qquad 1\le j<b.                                \tag{2}
$$
Estos números son simétricos en $j,b-j$.

Cada intervalo completo de longitud $b$ se va a dividir en $j,b-j$, con $1\le j<b$, en ese orden desde abajo.
Para cada par $j<b-j$ necesitamos $\Delta_j$ divisiones que usen ese par, en cualquiera de sus orientaciones.
Cuando $2j=b$ necesitamos $\Delta_j/2$ divisiones, un entero porque $g$ es impar si $q$ es impar.
La cantidad total es exactamente la de intervalos completos.
En efecto, ya se descontaron las partes superiores y los restos, y la suma de longitudes pedidas es
$$
                b\binom q2+q^2\binom b2=\binom m2=|E_m|.
$$

## 3. Orden de las divisiones

Los intervalos completos entre los niveles $tb$ y $(t+1)b$ forman una banda.
Hay
$$
          n=\left\lfloor\frac{(b-1)q}{b}\right\rfloor
             =q-\lceil q/b\rceil
$$
bandas $t=0,\ldots,n-1$.
La banda $t$ ocupa las columnas $1,\ldots,L_t$, con
$$
                L_t=q\bigl(b-\lceil (t+1)b/q\rceil\bigr).
$$
En particular $L_t\ge q$.

Cada banda empezará en $j=b-1$.
Al pasar de una columna a la siguiente se permite conservar $j$, disminuirlo en uno o reiniciar en $b-1$.

**Primera banda.**
Para $t=0$ use $j=\max\{(-x)\bmod b,1\}$.

**Finales prescritos.**
Para cada $k=1,\ldots,b-2$ escriba $kq=tb+r$, $0\le r<b$.
Si $r>0$, termine la banda $t$ con la bajada
$$
                          b-1,b-2,\ldots,r+1.                         \tag{3}
$$
La bajada es vacía si $r=b-1$.
Como $q\ge b$, los índices $t$ son distintos y positivos.
Además $L_t=q(b-k-1)$, la última columna del bloque anterior al de $k$.
Sin prescripción se toma un final vacío.

**Bajadas iniciales.**
En cada banda distinta de la primera ponga antes del final prescrito una bajada completa $b-1,\ldots,1$ si cabe.
Los lugares sobrantes podrán repartirse como repeticiones consecutivas de cualquier valor de esta bajada inicial.
Si no cabe la bajada inicial, llene con $b-1$ todos los lugares anteriores al final prescrito.
Esta excepción exige $L_t<2(b-1)$, de modo que $L_t=q$.
También exige un final no vacío, luego $k=b-2$.
Hay a lo sumo una excepción.

**Cantidad de divisiones ya fijadas.**
Para $b=2$ todos los cortes valen uno y basta la igualdad de áreas del §2.
Suponga $b\ge3$.
Si $q=b$ no hay finales prescritos ni excepciones.
Cada par consume a lo sumo $3n$ lugares en la primera banda, pues en un período de $b$ columnas solo se repite el uno y la banda consta de $n$ períodos.
Cada bajada inicial consume a lo sumo dos.
En total son a lo sumo $5q-7\le q^2=\Delta_j$.
Aquí y en lo que sigue, para el índice central $j=b/2$ si existe, cuente dos veces cada lugar y compare con $\Delta_j$.

Suponga $q>b$, luego $n\le q-2$.
La primera banda tiene $n$ períodos completos y un resto de longitud menor que $b$.
En este resto cada valor aparece a lo sumo una vez, pues la segunda copia de uno termina el período.

- Para el par $1,b-1$ se ocupan como máximo $3n+2$ lugares en la primera banda, $2(n-1)$ por las bajadas iniciales y $b-2$ por los finales, que nunca contienen el uno.
  La excepción añade a lo sumo $q-3$ al total de esas cotas, pues ocupa a lo sumo $q-1$ lugares anteriores al final y ahorra los dos de la bajada inicial.
  El total es a lo sumo $7q-16\le q^2-q\le\Delta_1$.
- En los demás pares la cota es $2n+2+2(n-1)+2(b-2)\le6q-14$.
  La excepción no añade lugares de estos pares.
  Si $g<b$, entonces $g\le q/3$, pues $g<b<q$ y $b,q$ son múltiplos de $g$.
  Si $g=b$, ningún $j$ es múltiplo de $g$.
  En ambos casos $6q-14\le 2q^2/3\le\Delta_j$.

Así las cantidades pendientes son no negativas.
Por la igualdad de áreas suman exactamente la cantidad de lugares sobrantes.
Puede asignarlas en cualquier orden a las bandas que admiten repeticiones, agrupando las copias junto al valor repetido.
Esto conserva la regla de paso horizontal de las divisiones.

## 4. Contactos y proyecciones

Basta que cada extremo positivo $z$ de una columna $x>1$ tenga en la anterior un extremo $z$ o $z+1$.
Entonces el intervalo de la celda vecina por la izquierda termina a lo sumo una unidad por encima del extremo derecho.
La diferencia horizontal de uno compensa esa distancia.

El extremo superior de toda la columna tiene a la izquierda el extremo una unidad más alto.
Los múltiplos de $b$ bajo $kq$ siguen siendo extremos a la izquierda.
Los cortes dentro de las bandas cumplen la condición por la regla de paso horizontal, usando $(t+1)b$ en cada reinicio.
Solo queda $kq$ si no es múltiplo de $b$ y empieza el bloque de $k$.
Si $x>1$ y $kq>0$, el bloque anterior termina con un extremo $kq+1$ por (3), usando el borde de la banda si $r=b-1$.
Esto prueba la monotonía.

En un sitio $(x,y,z)$ se tiene $z\le kq$, pues la parte superior de la columna termina en la etiqueta $m$.
Así $xz\subseteq P(b,q)$.
Todo sitio tiene $k\ge1$ y la primera banda lo obliga a satisfacer $z\ge(-x)\bmod b$.
Esto da $xy\subseteq P(q,b)$.

Para la última proyección, cuando se pide, hace falta $x\ge(-z)\bmod b$.
Solo importan las columnas $1\le x<b$.
En ellas $k=b-1$ y el extremo $kq$ tiene distancia $q\bmod b\le1$ al siguiente múltiplo de $b$.
Los cortes de banda tienen $j\ge b-x$ porque empiezan en $b-1$ y descienden a lo sumo de uno en uno.
Los múltiplos de $b$ ya satisfacen la condición.
Queda probada la proposición.

## 5. Cadena de rayos y cruce

Use la regla de [Cadena de dos rectas](CADENA_DE_DOS_RECTAS.md), §§2 y 4.
Una lista de masas de suma $W$ da rectángulos de anchos $(W-s,s)$ para cada suma $s$ de un prefijo propio no vacío, llamada corte.
Al borrar un punto use como lista las masas de las clases de la contracción en ese punto, descartando partes nulas.
Para dos borrados consecutivos basta que cada corte $s$ de la segunda lista tenga uno de la primera en $[s,s+w]$, donde $w$ es el peso del segundo punto.
Puede buscarse también entre los candidatos el total de la primera lista, porque supera $s+w$ para todo corte propio de la segunda.

Borre los rayos $R_1,\ldots,R_a$ en ese orden y cada uno entero antes del siguiente.
En cada rayo empiece por $p_i$ y continúe en cualquier orden.
Cada punto de $R_i$ da $q$ clases transversales de masas a lo sumo $D_i$, con suma
$$
                    T_i=m+\sum_{j>i}w(R_j),
$$
donde $w(R_j)$ es la suma de pesos de $R_j$.
Cada transversal contiene un punto de cada rayo posterior y de cada rayo unitario.
Después de esas clases agregue como última parte la suma del peso $c$ y los pesos que aún queden en el mismo rayo después de borrar el punto.

En la primera lista de cada rayo ordene las clases transversales por masa decreciente, admitiendo empates.
En la última lista de $R_i$ si $i<a$ ponga primero la transversal que contiene $p_{i+1}$.
Las dos listas son distintas porque $q\ge3$.
Dentro del penúltimo rayo $R_{a-1}$, si existe, use en todas las listas el orden por masa decreciente.
Esto es compatible con la exigencia de la última lista, pues las masas son $b$ más el peso de un punto de $R_a$, y $p_a$ tiene peso máximo.
Los órdenes no prescritos pueden elegirse arbitrariamente.

**Dentro de un rayo.**
Si todos los rayos posteriores son constantes, todas las listas tienen las mismas $q$ primeras partes.
Lo mismo ocurre en el penúltimo rayo por el orden elegido.
En ambos casos solo decrece o desaparece la última parte y todo corte nuevo ya estaba presente.
En los demás casos, cualquier corte de la segunda lista es a lo sumo $T_i$.
En la primera lista los cortes hasta $T_i$ tienen saltos a lo sumo $D_i$, y $T_i$ es corte propio porque queda el segundo punto.
Basta la condición 1.

**Entre rayos.**
En el paso al rayo $R_i$, $i\ge2$, la última lista anterior empieza por $M_i+d$, con $d$ la masa de la clase transversal correspondiente en $p_i$ una vez borrado el punto anterior.
Todo corte nuevo $s$ cumple $d\le s\le T_i$, pues la nueva primera clase transversal es máxima.
Si $s\le M_i+d$, sirve el primer corte anterior.
Para los cortes mayores use la condición 2.

- En la primera alternativa, las demás clases transversales de la lista anterior tienen masas a lo sumo $D_i+N_i\le M_i$.
  La suma transversal anterior es $T_i+w(R_i)$.
  El primer corte que alcance $s$ sirve.
- En la segunda alternativa $T_i-d\le(q-1)D_i\le M_i$, así que no hay cortes mayores.
- En la tercera alternativa cada clase transversal nueva mide $D_i$ y las anteriores miden $D_i$ más el peso correspondiente de $R_i$.
  Todos los cortes transversales son múltiplos de $D_i$.
  Antes de alcanzar $s$ se está a lo sumo en $s-D_i$ y el incremento es a lo sumo $D_i+M_i$.

**Cierre.**
El último centro borrado tiene $q$ clases de masa $b$ y la parte final $c$ si es positiva.
Intercambie $x,y$ en (1).
Así $yz\subseteq P(b,q)$ y $xy\subseteq P(q,b)$.
Si $c>0$, reponga $o$ por el eje $x$ con la escalera $P(b,q)$ en $yz$.
Esto traslada el certificado $c$ unidades en $x$ y agrega la losa de espesor $c$ sobre esa escalera.
Si $c=0$, use la base sin trasladarla.

La proyección $xy$ resultante cabe en la escalera del último centro.
En efecto, en la losa nueva vale $x\le c$ e $y\le m$, y sirve el corte $m$.
En la parte trasladada sirven los cortes $jb$ con $1\le j<q$, que ahora ofrecen anchos $(m+c-jb,jb)$.
La regla del §2 de la referencia permite reponer todos los demás puntos en orden inverso por el eje $z$.
La inclusión da cierre por divisores y el lema de borrado da pureza y la serie buscada.
Esto prueba el teorema.

## 6. Control

El [programa](control_rayos_pesados.py) produjo el [registro](rayos_pesados.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_rayos_pesados.py
~~~

Se verificaron 434 pares enteros $3\le q\le30$, $2\le b\le q$ para los repartos, los contactos y las proyecciones.
Se comprobó además el numerador de la base en los 45 casos con $q\le10$ o $(q,b)=(19,6)$.
Las cuentas no requieren suponer que existan planos de todos esos órdenes.

En los planos de órdenes primos $3,5,7$ se verificaron los certificados para cada $b$, con $c=0,1,q+1$ y cuatro familias de pesos, en total 144 casos.
Las familias comprueban las tres alternativas de la condición 2 y el caso del penúltimo rayo con pesos uno fuera de su marca.
El programa compara el numerador obtenido mediante cortes del cierre por divisores con el calculado directamente a partir de las masas de puntos y rectas.
Estos controles no intervienen en la demostración.
