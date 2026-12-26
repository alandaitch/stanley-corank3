# Pegado circular de tres bloques en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Candidato a mano. No hay prueba general. Ningún humano revisó este texto.

## 1. Tres bloques y tres apoyos

Sea $N$ una matroide simple de rango tres con pesos enteros positivos.
Buscamos un certificado para el dual de su expansión por los pesos.
Un certificado es un ideal de orden puro con la serie $h$ requerida.
Para una restricción de rango inferior a tres usamos el ideal vacío.

Partí los puntos en tres bloques no vacíos $A,B,C$ de masas $a,b,c$.
Poné $n=a+b+c$.
Usá respectivamente los ejes $x,y,z$.
Todos los requisitos se aplican también rotando bloques y ejes simultáneamente.

Exigí estas dos condiciones sobre rectas.

- Ninguna recta toca los tres bloques.
- Toda recta que toca $A,B$ tiene un solo punto en $A$.

Por ejemplo, una recta con dos puntos en $B$ puede prolongarse por uno en $A$.
Una recta enteramente en $B$ puede tener cualquier cantidad de puntos.

Para cada par ordenado cíclico $A,B$ usaremos un ideal local $J_{AB}$.
Considerá los soportes de rango tres contenidos en $A\cup B$ que tocan $A$.
Llamá $H_{AB}$ a su contribución.
En esta contribución usá masa total $a+b$.
Escribí $w_p$ para el peso de $p$ y $w(U)$ para la suma sobre $U$.
Poné
$$
 (1-t)^3 H_{AB}(t)
 =\sum_{\substack{U\subseteq A\cup B,\ U\cap A\ne\varnothing\\
                       \operatorname{rg}(U)=3}}
       t^{a+b-w(U)}\prod_{p\in U}(1-t^{w_p}).
$$
Esto usa la fórmula por soportes de [Árboles ternarios](SECCION_ARBOL.md) y [Partición máxima](PARTICION_MAXIMA.md).
Para comprobarla directamente, sumá sobre los complementos de los independientes del dual.
Esos complementos son los conjuntos generadores.
Si elegís copias de un punto, sumá sobre todas sus elecciones no vacías.
Se obtiene el factor $1-t^{w_p}$ por el binomio.
Si omitís todas sus copias, se obtiene $t^{w_p}$.

**Regla de pegado.**
Tomá ideales locales de series $H_{AB}$, puros de grado $a+b-3$ si son no vacíos.
Exigí $x<a$ en $J_{AB}$.
Definí
$$
 P_A=\{(x,v):(x,b+v,0)\in J_{AB}\},\qquad
 R_A=\{(x,v):(x,v,c-1)\in J_{CA}\}.
$$
Si $P_A\subseteq R_A$ y se cumplen las otras dos inclusiones cíclicas, hay certificado.
La construcción es la unión del bloque central $[0,a)\times[0,b)\times[0,c)$ y las tres piezas
$$
 J_{AB}+(0,0,c),\quad J_{BC}+(a,0,0),\quad J_{CA}+(0,b,0).            \tag{1}
$$
Los intervalos indican siempre puntos enteros.

Las piezas son disjuntas.
Por ejemplo, la primera tiene $x<a$ y $z\ge c$.
La segunda tiene $x\ge a$ y la tercera tiene $z<c$.
Para bajar desde la primera pieza solo queda verificar el paso de $z=c$ a $z=c-1$.
Cuando $y<b$ sirve el bloque central.
Cuando $y=b+v$, sirve la tercera pieza exactamente si $(x,v)\in R_A$.
Esto prueba el cierre por divisores y la necesidad de las inclusiones para esta colocación.

Cada pieza tiene sus máximos en grado $n-3$.
El bloque central cuenta todos los soportes que tocan los tres colores.
Todos son generadores.
Tocar un bloque de masa $a$ da el factor $1-t^a$.
Así la contribución es $[a][b][c]$, con $[a]=1+t+\dots+t^{a-1}$.
Un generador contenido en un solo bloque $A$ queda en $H_{AB}$.
Los generadores que tocan exactamente dos bloques quedan en el único par correspondiente.
El traslado cuenta el peso íntegro del bloque ausente.
Esto prueba que (1) con el bloque central da la serie requerida.

## 2. Construcción recursiva de las piezas

Para una palabra de pesos positivos $M=(m_1,\ldots,m_k)$ de suma $b$, usá sus prefijos
$0=d_0<d_1<\cdots<d_k=b$.
La escalera $E(M)$ tiene rectángulos de anchuras $(d_i,b-d_i)$ para $1\le i<k$.
Todos parten del origen.
Si $k=1$, la escalera es vacía.
Llamá $e_M(y)$ al primer prefijo estrictamente mayor que $y$ para $0\le y<b$.
La altura de la columna $y$ es $b-e_M(y)$.
Esta escalera cuenta los soportes que tocan dos o más partes.
En efecto, fijar la primera parte tocada da la serie
$$
 \sum_{i=1}^k t^{d_{i-1}}[m_i][b-d_i].
$$
Aquí se divide la fórmula por soportes por $(1-t)^2$ en lugar de $(1-t)^3$.

Ordená $A$ como $A_1,\ldots,A_k$, con pesos $a_i$ y prefijos $s_i$ desde $s_0=0$.
Escribí $E(A)$ para la escalera de estos pesos individuales.
Para cada $A_i$ agrupá los puntos de $B$ por las rectas que forman con $A_i$.
Ordená las masas de esos grupos en una palabra $M_i$.
En los otros bloques hacé lo mismo.
Denotá por $M_{C\to A}$ la palabra sobre $A$ del último punto de $C$.

**Criterio.** Pedí para cada par de puntos consecutivos de $A$ las ventanas
$$
 e_{M_i}(y)-e_{M_{i+1}}(y)\le a_{i+1}\qquad(0\le y<b).                 \tag{2}
$$
Tomá un certificado $G_A$ de la restricción a $A$ con
$$
 \pi_{xz}G_A\subseteq E(A),\qquad
 \pi_{xy}G_A\subseteq E(M_{C\to A}).                                  \tag{3}
$$
Los subíndices de cada proyección indican el orden de los ejes.
Imponé (2) y (3) también en los bloques rotados.
Entonces existe un certificado.

La construcción admite tres ideales internos distintos.
Cada bloque tiene una cadena propia de ventanas.
No se pide una ventana entre palabras de cadenas distintas.

**Prueba.** Construí $J_{AB}$ con estas tres partes disjuntas.

1. Si $0\le y<b$, incluí $(x,y,z)$ para $(x,z)\in E(A)$.
2. Para cada $i$ usá la franja $s_{i-1}\le x<s_i$.
   Incluí los puntos con $(y,z-(a-s_i))\in E(M_i)$.
3. Incluí $G_A+(0,b,0)$.

La primera parte cuenta soportes con dos puntos distintos de $A$ y alguno de $B$.
Son generadores por la condición sobre las rectas.
La segunda parte cuenta los que tienen solo $A_i$ en $A$ y generan.
Deben tocar dos grupos distintos de $M_i$.
El desplazamiento suma $s_{i-1}+a-s_i=a-a_i$, exactamente el peso omitido en $A$.
La tercera parte cuenta los generadores contenidos en $A$.
Por tanto la serie es $H_{AB}$.
Los máximos de cada parte no vacía tienen grado $a+b-3$.

Para $0\le y<b$ y $s_{i-1}\le x<s_i$ la altura total es
$$
                         a-s_i+b-e_{M_i}(y).
$$
En efecto, la primera parte tiene altura $a-s_i$.
La segunda comienza en esa altura y agrega $b-e_{M_i}(y)$.
La altura decrece débilmente con $y$.
La condición (2) equivale a que decrezca débilmente con $x$.
Para $y=b-1$ queda precisamente $E(A)$.
Por la primera inclusión de (3), esta sección sostiene la tercera parte.
Queda probado que $J_{AB}$ es un ideal.

Todas sus celdas satisfacen $x<a$.
En la sección $x=a-1$ queda exactamente $E(M_k)$ sobre $y,z$.
La primera parte no llega a esa sección.
Tampoco la tercera porque los máximos de $G_A$ tienen grado $a-3$ cuando existe.
Además, $P_A=\pi_{xy}G_A$ por la tercera parte y el cierre por divisores.
Aplicando la descripción de la sección al par $C,A$, obtenemos $R_A=E(M_{C\to A})$.
Así la segunda inclusión de (3) permite el pegado del §1. $\square$

Si los ideales internos tienen particiones con una caja por maximal, el resultado también.
En efecto, las escaleras se parten en una columna rectangular por parte con altura positiva.
Cada columna llega a un maximal.
Los productos y traslados usados conservan esta propiedad y todos los grados finales coinciden.

## 3. Bloques uniformes con centros y parejas

Supongamos que no hay ternas colineales dentro de cada bloque.
Partí cada bloque $A$ en dos conjuntos no vacíos $O_A,T_A$.
Llamá centros de $A$ a los puntos de $T_A$.
Fijá un último centro $p_A$.
Las únicas rectas largas son ternas de la forma siguiente y sus rotaciones.
Un centro de $A$ acompaña a una pareja de puntos de $B$.
Las parejas de cada centro son disjuntas entre sí.
Ninguna pareja de $B$ se usa para dos centros de $A$.

Pedí en cada bloque estas condiciones sobre los órdenes.

- Ordená primero $O_A$ y luego $T_A$, colocando $p_A$ al final.
- Las parejas del centro $p_C$ en $A$ deben ocupar posiciones consecutivas.
  Por tanto puede haber una pareja cruzada entre $O_A$ y $T_A$.
- Los centros de $A$ distintos de $p_A$ solo usan parejas de $O_B$.

Para cada centro $u\ne p_A$ llamá $m_u$ a la mayor masa de grupo en $O_B$.
Los grupos son sus parejas y los puntos restantes de $O_B$ por separado.
Sea $g_B$ el máximo común divisor de los pesos en $O_B$.
Para el centro $v$ que sigue a $u$, pedí
$$
                              w_v\ge m_u-g_B.                          \tag{4}
$$
No hay condición antes del primer centro.
Bajo estas hipótesis existe un certificado con una caja por maximal.

**Elección de palabras.**
Para $p_A$ ordená las parejas y los puntos restantes siguiendo el orden elegido de $B$.
Para cada centro anterior usá primero sus grupos de $O_B$ en cualquier orden.
Luego usá los pesos individuales de $T_B$ en el orden de $B$.
Los puntos de $O_A$ tienen grupos individuales.
Usá para todos ellos el mismo refinamiento de la palabra del primer centro.
Así (2) hacia el primer centro se cumple porque el refinamiento solo agrega cortes.

En cualquier tránsito de centro a centro, primero separá provisionalmente la pareja cruzada de llegada.
Conservá las posiciones de sus dos integrantes.
Sobre $O_B$, todos los cortes de ambas palabras son múltiplos de $g_B$.
El extremo de salida menos el de llegada vale a lo sumo $m_u-g_B$.
En efecto, el prefijo de salida anterior al salto es menor o igual que $y$.
El prefijo de llegada supera $y$, luego supera a ese anterior al menos en $g_B$.
Sobre $T_B$, la llegada solo puede quitar cortes de salida.
Restituir la pareja cruzada también puede solo quitar cortes.
Esto prueba (2) usando (4).

**Certificados internos.**
Para $A$ con los prefijos elegidos, usá los sitios de coordenadas en orden $(x,z,y)$
$$
             (s_i,s_j-s_i,a-s_j)\qquad(1\le i<j<k).
$$
Para verificar la serie tomá los dos puntos extremos de cada soporte generador.
Si son $A_i,A_l$, hay que tocar algún punto intermedio.
La caja correspondiente ocupa
$$
 [s_{i-1},s_i)_x\times[0,s_{l-1}-s_i)_z\times[a-s_l,a-s_{l-1})_y .
$$
Tomá $i+1<l$.
Su traslado omite los pesos anteriores y posteriores a los extremos.
Su producto cuenta los dos puntos extremos y al menos un punto intermedio.
La unión es un ideal porque disminuir $x$ o $y$ amplía el intervalo intermedio.
Los sitios de esas cajas son exactamente los indicados, con $j=l-1$.
Para menos de tres puntos el certificado interno es vacío.

En $(x,z)$ sirve el corte $s_i$ de $E(A)$ porque $s_j-s_i\le a-s_i$.
En $(x,y)$ basta un corte de $M_{C\to A}$ en $[s_i,s_j]$.
Agrupar parejas consecutivas elimina solo cortes aislados.
Queda algún corte propio en ese intervalo, incluso si $j=i+1$.
Por tanto se cumple (3).
Esto completa la construcción.

## 4. Una familia sin núcleo uniforme común

Tomá cualquier entero par $m\ge6$.
En cada bloque usá $m$ centros y $m$ puntos ordinarios.
Los centros son $p_A$ y los $m-1$ elementos de $\mathbb Z/(m-1)$, etiquetados por bloque.
Los ordinarios de $O_B$ son $\infty$ y los elementos del mismo grupo, con etiquetas propias.

Para el centro $i$ de $T_A$ usá los pares de $O_B$
$$
 \{\infty,i\},\qquad
 \{i-j,i+j\}\quad(1\le j\le(m-2)/2).
$$
Son emparejamientos sin aristas compartidas.
En efecto, dos etiquetas finitas distintas tienen un único punto medio módulo $m-1$.
El centro $p_A$ usa las siguientes parejas.

- La última letra $\infty$ de $O_B$ con la primera letra $0$ de $T_B$.
- Las parejas $(1,2),(3,4),\ldots,(m-3,m-2)$ de $T_B$.

Aplicá la misma regla cíclicamente.
No hay parejas de puntos repetidas entre las ternas.
La geometría queda determinada completando los pares libres con rectas ordinarias.
Ordená los ordinarios finitos en orden numérico y luego $\infty$.
A continuación van los centros numéricos en orden y el centro final.
Así se cumplen los requisitos de orden del §3.
Admití cualesquiera pesos que satisfagan (4).
Por ejemplo, podés elegir libremente todos los pesos ordinarios y luego los centros suficientemente grandes.

**Separación.**
Buscá un conjunto no vacío $Q$ sin ternas colineales.
Imponé además la condición siguiente.
Cada terna colineal que toca $Q$ debe tener un solo punto fuera de $Q$.
Probaremos que nuestra familia excluye cualquier $Q$ así.
El pegado de
[Dos listas independientes](../../continuacion-ponderada/raiz/DOS_LISTAS_EN_UNA_RECTA.md) utiliza tal núcleo en su enunciado principal.
También descarta tal núcleo común aunque se permita cualquier geometría interna en el complemento.
No excluye métodos que admitan un núcleo con ternas colineales.

En efecto, el indicador de $Q$ sumaría cero módulo dos en cada terna.
Las ternas enteramente fuera aportan cero.
Las mixtas aportarían dos y las enteramente dentro están excluidas.

Considerá los valores del indicador en $O_B$ como $q_\infty,q_i$.
Las ternas con centro $i$ y parejas $\{\infty,i\},\{i-1,i+1\}$ dan
$$
                          q_\infty+q_i=q_{i-1}+q_{i+1}.
$$
Por tanto los $s_i=q_i+q_\infty$ cumplen $s_{i-1}+s_i+s_{i+1}=0$ módulo dos.
Restando ecuaciones consecutivas se ve que tienen período tres.
Usá también la pareja $\{i-3,i+3\}$ del mismo centro.
Sus elementos son distintos porque $m-1$ es impar, al menos cinco y no divide seis.
Corresponde a $j=3$ si $m\ge8$ y a $j=2$ para $m=6$.
El período da $q_\infty+q_i=q_{i-3}+q_{i+3}=0$.
Así $q_i=q_\infty$ para todos los ordinarios del bloque.
En consecuencia cada centro numérico de $A$ tiene indicador cero.
Repetí el argumento en las tres rotaciones.

La pareja $1,2$ de centros de $B$ fuerza indicador cero para $p_A$.
La pareja cruzada obliga entonces a $q_\infty=0$ en $B$.
Al rotar se obtiene $Q=\varnothing$, contradicción. $\square$

## 5. Control finito

El [programa](control_pegado_circular.py) produjo este [registro](pegado_circular.log).
Usá Python 3.12 con aserciones activas y la biblioteca estándar.

~~~sh
python3 -B control_pegado_circular.py
~~~

Usamos primero tres bloques con un ordinario y un centro en cada uno.
Cada centro puede formar una terna con los dos puntos del bloque siguiente.
Recorrimos las ocho elecciones de ternas con todos los pesos uno y dos.
Resultaron 512 casos.

Después usamos los seis tamaños pares de $m=6$ a $m=16$ en el §4.
En el bloque $j$ numerado desde cero, usamos índices internos $i=0,\ldots,m-1$ en cada lista.
Los ordinarios pesan $1+((i+j)\bmod 3)$.
Los centros pesan $6+((i+2j)\bmod 4)$.
La condición (4) se cumple porque cada pareja ordinaria pesa a lo sumo seis.
La matriz de incidencia de las ternas tuvo rango binario completo en los seis casos.

Para cada ejemplo apilamos las cajas por altura inferior.
En cada columna comprobamos ausencia de huecos y solapes.
Verificamos monotonía en ambos ejes horizontales.
También comparamos el numerador con las masas de rectas y puntos.
Los controles no intervienen en las pruebas.
