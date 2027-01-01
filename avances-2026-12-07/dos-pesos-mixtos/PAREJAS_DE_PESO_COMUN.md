# Parejas por tipos de peso y duplicaciones de Steiner

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Centro y puntos exteriores

Partamos de una simplificación de rango tres con pesos enteros positivos.
Dividamos los puntos en dos partes no vacías $T,Q$.
Los puntos de $T$ son los centros.
Las rectas largas que tocan ambas partes son ternas con un solo centro.
Para cada centro, los pares de $Q$ en sus ternas forman un emparejamiento.
Los emparejamientos de centros distintos no comparten aristas.

Una palabra $U$ es una lista de pesos con sus sumas parciales como cortes.
Sea $|U|$ su masa.
Para $0\le x<|U|$ sea $E_U(x)$ el primer corte estrictamente mayor que $x$.
La escalera en dos coordenadas enteras no negativas es
$$
               \mathcal E(U)=\{(x,y):x<|U|,\ y<|U|-E_U(x)\}.
$$
Un certificado es un ideal de orden puro con la serie requerida por Stanley.
Para rango menor que tres se usa el vacío.
Decimos que el certificado admite $U$ si su proyección en $x,y$ cabe en $\mathcal E(U)$.
Podemos permutar los ejes al principio.

Supongamos que $T$ admite la lista de sus pesos en algún orden.
Fijemos ese certificado, el orden de centros y su palabra $U=(a_1,\ldots,a_r)$.
El mismo certificado se inserta en la construcción.
No pedimos que admita todos los órdenes.

**Teorema candidato PPCX1.** Supongamos que todo $Q$ tiene peso común $w$.
La geometría interna de $Q$ es arbitraria.
Sea $h_i$ el número de ternas mixtas del centro $i$.
Para obtener Stanley basta que
$$
                h_i>h_{i+1}\ \Longrightarrow\ a_{i+1}\ge w.             \tag{1}
$$
Se pueden redistribuir las cantidades entre centros del mismo peso.
En esa redistribución se conserva su suma por peso.
Cada cantidad nueva es entera entre cero y $\lfloor |Q|/2\rfloor$.
Aquí $|Q|$ cuenta puntos.

En particular basta que los $h_i$ sean no decrecientes.
La conclusión incluye un certificado que admite $U$ seguida de los pesos de $Q$.
No se exige una cota sobre la cantidad de centros ni sobre el tamaño exterior.

**Teorema candidato PPCX2.** Permitamos pesos arbitrarios en $Q$.
Un tipo $d=(u,v)$ es una pareja de pesos con $u\ge v$.
Sea $h_{i,d}$ la cantidad de pares de tipo $d$ en el centro $i$.
Se admite redistribución entre centros de igual peso, conservando la suma por tipo.
Los números elegidos $h_{i,d}$ son enteros no negativos.
Exijamos
$$
 \begin{aligned}
 M_d&=\max_i h_{i,d},\\
 \sum_{d=(u,v)} M_d\big({\bf1}_{u=s}+{\bf1}_{v=s}\big)
     &\le \#\{p\in Q:w_p=s\}\qquad\text{para cada peso }s,                \tag{2}\\
 h_{i,d}>h_{i+1,d}&\ \Longrightarrow\ a_{i+1}\ge v.                    \tag{3}
 \end{aligned}
$$
Por (2) se pueden reservar disjuntamente $M_d$ parejas de cada tipo en una palabra $W$ de $Q$.
Cada pareja reservada ocupa dos posiciones contiguas, en orden $u,v$.

La conclusión de PPCX1 vale si $Q$ no tiene rectas largas.
Más generalmente, basta poder escoger $W$ como sigue.
Las rectas largas internas de $Q$ quedan dentro de intervalos disjuntos de esa palabra.
Cada intervalo es monocromo o colineal.
La conclusión conserva el orden $UW$.
Las parejas reservadas son solo para el cálculo de la serie.
No tienen por qué ser aristas de los emparejamientos reales.

## 2. Antecedentes y prueba

Usamos [Dos caras](DOS_CARAS_ARBOL.md), §§2–4, con intersección vacía.
La libertad para cambiar los pares proviene de [Reducción de pesos](REDUCCION_PESOS.md), §§2 y 5–6.
En esa nota los centros del paso pesan todos lo mismo y superan los pesos exteriores.
Aquí usamos las cuentas por peso del centro y transmitimos un orden.
En [Dos colores en ternas](DOS_COLORES_EN_TERNAS.md) se admiten además tres exteriores en una recta mixta.
Nuestro caso exige dos exteriores, admite centros de muchos pesos y permite rectas internas arbitrarias en PPCX1.

Escribamos $A=|U|$ y $D=|W|$.
Numeremos las parejas reservadas de cada tipo.
En $V_i$ juntemos las primeras $h_{i,d}$ de cada tipo.
Las demás letras de $W$ se conservan individualmente.
Para PPCX1 usemos el tipo único $(w,w)$.
La condición (2) es automática en ese caso.

Todo corte de $V_{i+1}$ encuentra un corte de $V_i$ a distancia entre cero y $a_{i+1}$ hacia adelante.
En efecto, si falta ese corte en $V_i$, se abrió una pareja al avanzar.
El extremo derecho de la pareja dista $v$ del corte.
La condición (3) basta.
Así se cumple la ventana de Dos caras.
El orden de las dos letras de una pareja importa para esa ventana.

### Proyección exterior

Para PPCX1 usemos [D′](../../continuacion-2026-11-27/informe.md), teoremas A y C.
Dilatemos por $w$ un certificado unitario de $Q$.
En coordenadas $(z,x,y)$ cada caja maximal tiene lados $iw,jw,lw$.
Los enteros $i,j,l$ son positivos y suman $|Q|$.
La proyección en $z,y$ cabe en cualquier escalera de parejas y sueltas.
En efecto, entre $iw$ y $(i+j)w$, extremos incluidos, queda al menos un corte.
No pueden perderse dos cortes consecutivos.
La proyección en $x,y$ cabe asimismo en la escalera individual.
Para rango menor que tres no hay cajas que comprobar.

Para PPCX2, escribamos $s_i$ para los cortes de $W$.
En el uniforme usemos las cajas de lados
$$
                  (s_i,s_j-s_i,D-s_j),\qquad 0<s_i<s_j<D,
$$
en coordenadas $(z,x,y)$.
Para intervalos internos usemos el certificado contenido en esas cajas de Reducción de pesos, §6.
El intervalo cerrado $[s_i,s_j]$ contiene al menos dos cortes consecutivos de $W$.
Por las fusiones disjuntas, al menos uno sobrevive en $V_r$.
Esto da la inclusión en $\mathcal E(V_r)$ para $z,y$.
En $x,y$ basta el corte $s_j$ de $W$.
Así, en ambos teoremas disponemos de las dos proyecciones exteriores requeridas.

### Unión y perfil

En $0\le x<A$ y $0\le z<D$ tomemos las columnas de altura
$$
                   A-E_U(x)+D-E_{V_i}(z),\qquad
                   \sum_{j<i}a_j\le x<\sum_{j\le i}a_j.
$$
Agreguemos el certificado de $T$ trasladado $D$ en $z$.
Agreguemos también el certificado de $Q$ trasladado $A$ en $x$.
Las tres regiones son disjuntas.
El cierre y la pureza siguen de Dos caras.
En efecto, la ventana controla el descenso de las alturas.
Los dos bordes reciben los certificados mediante las proyecciones indicadas.
Cada maximal de la zona central termina su franja y su parte de $V_i$.
Alcanza la altura correspondiente, por lo que su grado es $A+D-3$.

Sin fusiones, la serie corresponde a las parejas mixtas ordinarias.
Cada pareja fusionada de tipo $(u,v)$ en la franja $i$ resta
$$
             t^{A+D-a_i-u-v}[a_i]_t[u]_t[v]_t,\qquad
             [b]_t=1+t+\cdots+t^{b-1}.
$$
Se ve directamente en las columnas.
Se pierden $u$ posiciones consecutivas en $z$ por $v$ alturas, con espesor $a_i$ en $x$.
La suma de las tres coordenadas iniciales es $A+D-a_i-u-v$.
Es la corrección de la terna real por la cuenta de soportes de Reducción de pesos.
Así bastan las frecuencias totales por tipo y peso del centro.
El argumento admite emparejamientos virtuales que repiten parejas entre franjas.

La proyección en $x,y$ de la unión cabe en $\mathcal E(UW)$.
Para $x<A$ la altura no supera $A+D-E_U(x)$.
Para $x\ge A$ sirve la proyección exterior en $x,y$.
Esto prueba PPCX1 y PPCX2. $\square$

### Ejemplo con grupos de dos puntos

Tomemos $r\ge2$ centros con una lista disponible.
En $Q$ sin rectas largas formemos bloques disjuntos de cuatro puntos.
En cada bloque usemos dos puntos de peso $u$ y dos de peso $v$.
Los pesos son libres y pueden cambiar de un bloque al siguiente.
Los dos últimos centros reciben los dos emparejamientos entre los pares de cada bloque.
Cada emparejamiento tiene dos aristas.
Así se usan las cuatro parejas cruzadas, cada una una sola vez.
Los demás centros no reciben parejas de ese bloque.
Podemos también usar un solo emparejamiento, asignado al último centro.
Las cantidades por tipo son no decrecientes.
Las reservas usan las parejas del último centro.
Esto aplica PPCX2 con emparejamientos parciales y pesos libres por grupo.

## 3. Duplicar sistemas de ternas

**Corolario candidato PPCX3.** Partamos de $r\ge3$ centros en número impar.
Supongamos que disponemos de un certificado con una lista de sus pesos.
Añadamos $r+1$ puntos sin rectas largas internas.
Todos tienen peso común $w$, salvo uno que puede tener peso arbitrario $v$.
Distribuyamos sus parejas en $r$ emparejamientos perfectos, uno por centro.
Cada pareja y su centro dan una terna.
Entonces vale Stanley, y se puede repetir la operación sin restricciones entre los pesos de capas sucesivas.

En efecto, cada centro tiene una pareja de pesos $w,v$ y $(r-1)/2$ parejas de pesos $w,w$.
Si $w=v$, se cuenta un solo tipo.
Las reservas cubren exactamente las letras del exterior.
Las cantidades son constantes y nunca se necesita (3).
PPCX2 produce la lista para el siguiente paso.
Los emparejamientos existen sobre $\{\infty\}\cup\mathbb Z/r$.
Para el centro $i$ tomemos $\{\infty,i\}$ y $\{i-j,i+j\}$ con $1\le j\le(r-1)/2$.
Cada pareja finita tiene un punto medio único porque $r$ es impar.

Si el núcleo tiene solo ternas como rectas largas, esa condición se conserva.
Las únicas parejas ordinarias de la unión son las antiguas del núcleo.
Partiendo de tres puntos colineales con sus tres pesos arbitrarios, el certificado inicial es vacío.
Cada duplicación produce un sistema de Steiner de ternas.
Después de $d\ge1$ pasos hay $4\cdot2^d-1$ puntos y hasta $3+2d$ pesos independientes.

Partamos en cambio de los $r\ge5$ puntos de [Mosaicos](MOSAICOS_DE_ROMBOS.md), MHRX2, con $r$ impar.
Sus pesos iniciales son arbitrarios.
Una lista de borde del mosaico da la proyección requerida.
En efecto, desde cada vértice interior se sigue una arista que baja la tercera coordenada.
Tal arista existe porque las piezas incidentes llenan un entorno.
Las aristas recorren las direcciones de la red, sin bajar las otras coordenadas.
Al llegar al borde se obtiene un corte que sostiene la proyección del sitio.
Véase [Tres órdenes](TRES_ORDENES_Y_PSEUDOBOSQUES.md), §2.

Tras una duplicación quedan $r-\gcd(r,3)$ parejas ordinarias entre $N=2r+1$ puntos.
Son menos que $N-\gcd(N,3)$, el mínimo de MHRX2 para mosaicos unitarios.
Hay hasta $r+2$ pesos independientes.
No se deduce una obstrucción para ideales puros fuera de ese modelo.

## 4. Construcción y controles

El [programa](parejas_de_peso_comun.py) usa Python 3.12 y aserciones activas.
Requiere [Mosaicos](mosaicos_de_rombos.py) y [Tres rayos](asignar_tres_rayos.py).
Reproducí el [registro](parejas_de_peso_comun.log) con

~~~sh
python3 -B parejas_de_peso_comun.py | diff - parejas_de_peso_comun.log
~~~

El programa construye los sitios y verifica los numeradores completos.
También comprueba las ventanas, las frecuencias y las proyecciones.

| Familia | Ensayos | Maximales finales |
|---|---:|---:|
| Duplicaciones de tres puntos colineales | 3 | 344 |
| Duplicaciones desde MHRX2 | 21 | 29 130 |
| Recta interior de $Q$ con un punto exterior | 13 | 1 781 |
| Varios tipos | 30 | 19 305 |
| Redistribución con centros de peso uno | 30 | 28 579 |

Los tamaños de núcleo de las duplicaciones son los impares de tres a diecisiete.
Cada tamaño recibe una, dos o tres duplicaciones sucesivas.
Las rectas interiores se prueban con cuatro a dieciséis puntos en $Q$.
Los otros ensayos usan entre dos y siete centros.
Estos ensayos son auxiliares y no intervienen en las pruebas.

La opción `--entrada` construye PPCX3 a partir de tres puntos colineales o de MHRX2.
El campo `pesos` recibe los pesos iniciales en orden de residuos.
El campo `capas` lleva pares $[w,v]$, uno por duplicación.
En el resultado `orden_inicial` indica la reordenación de los residuos.
Las rectas usan los índices de los puntos reordenados desde cero.
Los maximales son exponentes efectivos.
El control del numerador usa tiempo cuadrático en la masa total.

~~~sh
echo '{"pesos":[2,1,4,3,6],"capas":[[2,7],[1,9]]}' | python3 -B parejas_de_peso_comun.py --entrada
~~~
