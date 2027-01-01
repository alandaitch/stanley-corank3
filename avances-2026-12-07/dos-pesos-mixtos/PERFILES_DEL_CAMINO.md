# Perfiles del camino y elección de los cortes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Datos y criterio

Use [Inserción tropical con un camino](INSERCION_CAMINO_TROPICAL.md), §§1–3.
Fije un ideal de orden $G$ puro no vacío de grado $D-3$, con $D\ge3$.
Llame $g(P)$ a la cantidad de alturas $z$ tales que $(P,z)\in G$.
Fije un camino de pasos unitarios positivos sobre dos ejes desde el origen hasta el grado $D-1$.
Escriba $P_l$ para su punto de grado $l$.
A partir de ahí continúelo de cualquier modo.
Se pide insertar un punto con masas de rayos $d_1,\ldots,d_m$ enteras positivas, con suma $D$ y $m\ge2$.
Se exige una sola elección de camino y de ideal plano $A$ para todo peso positivo del punto nuevo.

Ponga
$$
       T_l=D-1-l,\qquad g_l=g(P_l),\qquad \rho_l=T_l-g_l
       \qquad (0\le l\le D-1).
$$
Hasta $l=D-2$ vale $\rho_l\ge1$ por el grado de $G$.
En $l=D-1$ vale $\rho_l=0$.

**Teorema candidato a mano.**
Para el procedimiento de la referencia basta y hace falta elegir un conjunto no vacío de cortes $Z\subseteq\{0,\ldots,D-2\}$.
Las pruebas son las siguientes.

- Cada corte satisface los requisitos locales del §3.
- Los cortes tocan todos los intervalos pedidos en el §3.
- Sea $s(l)$ el primer corte mayor o igual que $l$, usando $D-1$ como extremo auxiliar.
  Los defectos deben cumplir esta igualdad de multiconjuntos.
$$
    \left\{\!\left\{\min(\rho_l,s(l)-l):0\le l\le D-1\right\}\!\right\}
        =\biguplus_{r=1}^m\{0,1,\ldots,d_r-1\}.                          \tag{1}
$$

El criterio permite cualquier $A$, incluso impuro.
Para $G$ y el camino dados, todo $A$ válido queda determinado por sus cortes.
Además, si se omite (1), hay un único mayor conjunto válido siempre que exista alguno.
En el §4 permitimos elegir también el camino.
Obtenemos una decisión de tiempo polinómico en $D$ si la masa máxima de los rayos está acotada.

## 2. Los cortes determinan el ideal plano

En coordenadas $(l,z)$ escriba $h_l$ para la altura de $A$ en $l$.
Su grado máximo debe ser $D-2$.
Los cortes son los $l$ con $h_l=T_l$ y $l<D-1$.
Son precisamente las abscisas de sus maximales de grado $D-2$.
En efecto, $h_l\le T_l$ y $T_l$ baja una unidad a cada paso.

Por las condiciones 1 y 3 de la referencia, $A$ contiene $G\cap Y$ y todos sus propios maximales inferiores pertenecen a $G$.
Así es la unión de $G\cap Y$ con los divisores en $Y$ de los maximales superiores elegidos.
Recíprocamente esa unión cumple ambas condiciones.
Como $g_l$ no crece, la altura queda determinada por
$$
         h_l=\max(g_l,T_{s(l)}),\qquad
         a_l:=T_l-h_l=\min(\rho_l,s(l)-l).                              \tag{2}
$$
Fuera de los $D$ índices usados todas las alturas son cero.

Multiplique la serie de $A$ por $1-t$ y sume por columnas, incluso las vacías.
Resulta
$$
              (1-t)H_A=\sum_{l=0}^{D-1} t^l-\sum_{l=0}^{D-1} t^{D-1-a_l}.
$$
Por tanto la serie determina y es determinada por el multiconjunto de defectos.
En la escalera pura de los rayos, cada bloque de $d_r$ columnas tiene defectos $d_r-1,\ldots,0$.
En efecto, al tomar las partes en el eje horizontal la altura constante del bloque es $D$ menos la suma hasta su final.
El último bloque tiene altura cero y también se cuenta.
Esto prueba (1).
El extremo auxiliar aporta un cero, así que se piden $m-1$ cortes.

## 3. Reglas sobre los cortes

Para cada $0\le l<D-1$ ponga $P=P_l$.
Llame $i$ a la dirección del paso que sale de $P$ y $j$ a la otra dirección plana.
Cada condición con un predecesor se aplica solo cuando ese predecesor existe.

**Cortes permitidos.**
Si $l\in Z$ y ambas coordenadas son positivas, se exige
$$
                          g(P-e_x-e_y)\ge T_l.                           \tag{3}
$$
Si $l\in Z$ y $P_j>0$, se exige al menos una de las tres posibilidades
$$
\begin{array}{ll}
   g(P-e_j)\ge T_l, &\\
   P-P_{l-1}=e_j &\text{y } l-1\in Z,\\
   P-P_{l-1}=e_i &\text{y } g(P-e_x-e_y)\ge T_l+1 .
\end{array}                                                             \tag{4}
$$

La condición 2 de la referencia es automática en los maximales inferiores porque pertenecen a $G$.
En los superiores da (3).
Para la condición 5 use $v=(P,T_l-1)$.
El punto $v-e_j$ está en $G$ exactamente en la primera alternativa de (4).
En la otra prueba de la condición 5, el punto que debe estar en $J_1$ es $(P-e_j,T_l)$.
Si el camino llegó por $j$, ese punto pertenece a $Y$ y debe estar en $A$.
Esto pide $h_{l-1}\ge T_l+1=T_{l-1}$.
Si llegó por $i$, el punto no está en $Y$.
Su preimagen por $\psi$ es $(P-e_i-e_j,T_l)$.
En efecto el paso de $P_{l-1}$ a $P$ es por $i$ y $P-e_j$ está del lado $i$ del camino en el grado $l-1$.
También se ve por la definición del sector en grado $l-2$.
Estas dos posibilidades dan las otras líneas de (4).

**Intervalos que deben recibir un corte.**
Si $P_j>0$ y
$$
       g_l>\max\{g_{l+1},\ g(P-e_j+e_i),\ g(P-e_j)-1\},                \tag{5}
$$
exija $Z\cap[l+1,l+\rho_l]\ne\varnothing$.
Aquí $g_l>0$ y el extremo derecho es $D-1-g_l\le D-2$.

En la condición 4 de la referencia basta probar la mayor altura presente de $G$ en $P$.
Cada una de sus tres alternativas se conserva bajando $z$.
Cuando $g_l>0$ y $P_j>0$ la prueba queda
$$
            g_l\le\max\{h_{l+1},\ g(P-e_j+e_i),\ g(P-e_j)-1\}.
$$
Por (2) solo hay algo que exigir en el caso (5).
Entonces se necesita $T_{s(l+1)}\ge g_l$, que equivale al intervalo indicado.
Se recuperaron las cinco condiciones necesarias y suficientes de la referencia.

**Mayor conjunto sin exigir (1).**
En orden creciente de $l$, agregue cada índice que pase (3) y (4).
La única dependencia de una elección anterior pide que el índice anterior esté presente.
Por inducción la lista contiene todo conjunto que pase esas dos pruebas.
Si queda vacía o deja algún intervalo sin cubrir, no hay elección no vacía posible.
En caso contrario es el mayor conjunto buscado.
También se puede unir cualquier familia no vacía de soluciones al omitir (1).
No se asegura que esa unión conserve la serie.

## 4. Elegir simultáneamente el camino

Ponga $k=\max_r d_r$ y $c_a=\#\{r:d_r>a\}$ para $0\le a<k$.
Queremos usar cada defecto $a$ exactamente $c_a$ veces.
Se puede recorrer el camino hacia atrás desde cualquier punto de grado $D-1$.
En el inicio ya se consumió el cero auxiliar.

Un estado conserva la posición actual $P_l$, el defecto $a_l$ y las cantidades restantes.
Además guarda el paso saliente si existe.
Al moverse a $P_{l-1}$ pruebe ambas elecciones, siempre dentro del cuadrante.
Elija corte o ausencia de corte en $l-1$.
El defecto nuevo es cero para un corte.
En otro caso vale
$$
                       a_{l-1}=\min(\rho_{l-1},1+a_l).
$$
Esto sigue de $h_{l-1}=\max(g_{l-1},h_l)$ cuando no hay corte.
Descarte defectos fuera del rango o sin copias restantes.

Ya se conocen los pasos de entrada y salida en $l$ cuando $0<l<D-1$.
Compruebe (3) y (4) para el corte en $l$ si existe.
Para la posición $l-1$ pruebe la condición de intervalo en su forma con $h_l=T_l-a_l$.
No hay que recordar los cortes posteriores.
En el origen (3) y (4) son vacías.
Acepte al llegar al origen con todas las cantidades agotadas.
Como $c_0=m\ge2$ se habrá usado al menos un corte además del extremo auxiliar.
La correspondencia de los estados con (1)–(5) prueba que el procedimiento es exacto.

Hay a lo sumo
$$
              O\left(D^2 k\prod_{a=0}^{k-1}(c_a+1)\right)
$$
estados y a lo sumo cuatro transiciones por estado.
Se puede calcular $g$ en $O(D^2)$ operaciones tomando máximos de las alturas de las cajas hacia el origen.
Con $k$ fijo se obtiene la cota polinómica indicada, incluso contando el manejo de los enteros.
Se mide en $D$, no en la longitud binaria de los pesos.
Con $k$ libre, la cota puede ser exponencial.

## 5. Un rayo largo y una franja completa

Sea $r\ge3$ la masa de un rayo y sean las demás masas uno o dos.
Suponga que hay un monomio ausente de $G$ en grado $D-r$, de exponentes $(a,b,c)$.
Exija que todos los monomios de grado $D-3$ con exponente de $x$ menor que $a$ pertenezcan a $G$.
La condición es vacía para $a=0$.
Suponga también que algunas masas de los otros rayos suman $a+b$.

**Corolario candidato a mano.**
Se puede hacer la inserción por el camino para todo peso positivo del punto nuevo.
Se permite permutar los ejes antes de probar las hipótesis.

Construya el camino
$$
                      P_l=(\min(l,a),l-\min(l,a)).
$$
En el eje horizontal de $A$ ponga primero los rayos de suma $a+b$ elegidos, después el largo y al final los restantes.
Use su escalera pura.
Para una parte de masa $t$ con suma anterior $e$, la primera posición prohibida es $(e,D-e-t)$ en coordenadas $(l,z)$.
En efecto, el bloque de columnas empieza en $e$ con altura $D-e-t$.
Para $t\le2$ esa posición da grado mayor que $D-3$.
Para el rayo largo da exactamente $(P_{a+b},c)$, el ausente elegido.
Como $G\cap Y$ es un ideal en el camino, queda contenido en $A$.

Las condiciones 2, 4 y 5 de la referencia no imponen pruebas antes de llegar a la abscisa $a$.
En ese tramo la segunda coordenada vale cero y el paso saliente sigue el primer eje.
Desde $a$ en adelante el paso saliente es por $y$ y el otro eje es $x$.
Si $a=0$, las mismas tres condiciones son vacías en todo el camino.
Si $a>0$, todo punto con primera coordenada $a-1$ y grado a lo sumo $D-3$ pertenece a $G$.
Basta completar su grado usando $z$.
Para la condición 2, cuando ambas coordenadas son positivas, el doble predecesor tiene esa primera coordenada y grado $D-4$.
En la condición 4 sirve $v-e_x+e_z$ para cada $v\in G\cap Y$ de ese tramo.
En la quinta sirve $v-e_x$ para cada maximal superior.
La condición 3 es vacía por pureza de $A$.
Queda probado el corolario.

**En particular, si $r=3$ y los demás rayos son unitarios, sirve cualquier certificado previo.**
En la geometría previa existe algún ausente en grado $D-3$.
Para verlo, si hay $s$ puntos distintos y $\mathcal L$ es el conjunto de sus rectas, la cantidad de máximos es
$$
             1-s+\sum_{L\in\mathcal L}(|L|-1)\le \binom{s-1}{2}.
$$
La fórmula se obtiene del numerador de [Abanicos](ABANICOS_FERRERS.md), §5.
La desigualdad usa $|L|-1\le\binom{|L|}2$ y el reparto de las parejas entre rectas.
Si algún peso supera uno, $s<D$.
Si todos valen uno, los tres puntos del rayo largo están en una recta previa y la desigualdad es estricta.
En ambos casos hay menos de $\binom{D-1}{2}$ máximos.
Elija un ausente con primera coordenada mínima.
La franja está completa por la elección y todas las sumas de cero a $D-3$ están disponibles.

La misma conclusión vale si los demás rayos tienen masas uno o dos y hay al menos uno de masa uno.
En efecto, las sumas de los otros rayos todavía cubren todo el intervalo.
Empiece por los unos y agregue los doses sucesivamente.
Cada suma posible y su traslado por dos cubren entre ambos todo el nuevo intervalo.

En la notación de [Extensión por estados](../../avances-2026-11-29/extension/RESULTADO.md), esto cubre $E(1)$ para una terna y pesos unitarios.
También cubre $E(0)$ para un único punto de peso tres y el resto unitario.
La elección inicial de $G$ es libre en estos casos.

Para la definición de paso tropical de esa referencia, las caras nuevas del primer paso pertenecen a $Y$.
Por tanto cumplen la regla de la recta.
Si una la infringiera, al restarle el paso prohibido se llegaría al sector de ese paso por monotonía.
Así la cara nueva pertenecería a la imagen de $\psi$, imposible.

**Otra aplicación.**
En una geometría previa simple de pesos unitarios con una sola recta de al menos tres puntos, se puede prolongar esa recta para cualquier certificado.
La masa $r$ de la recta es arbitraria.
En los grados $j\le D-3$ el numerador da exactamente $\binom{j-D+r+2}{2}$ ausentes, tomando cero para índice superior menor que dos.
Las demás rectas tienen masa dos y no contribuyen en esos grados.
Así hay un único ausente de grado $D-r$.
Todos sus múltiplos están ausentes y ya agotan la cuenta hasta el grado $D-3$.
Su primera coordenada es mínima también entre las ausencias de grado $D-3$.
El corolario se aplica porque los demás rayos son unitarios.
Esta aplicación se señaló en la revisión.

## 6. Control

El [programa](control_perfiles_del_camino.py) produjo este [registro](perfiles_del_camino.log).
La función `buscar(G,d)` recibe la lista de máximos y la lista de masas de rayos.
Entrega el camino y los cortes, o devuelve `None` si no hay solución para los dos ejes planos fijados.

Para $D=3,4,5$ enumeramos cada subconjunto no vacío de monomios de grado $D-3$ y cada partición de $D$ en al menos dos masas.
Como comparación recorrimos todos los caminos y todos los conjuntos no vacíos de cortes.
Formamos $A$ uniendo $G\cap Y$ con los divisores de los cortes en el camino.
Construimos los dos primeros pasos de la referencia y comparamos cada conjunto con los divisores de sus elementos de grado máximo previsto.
También verificamos directamente cada solución devuelta por el algoritmo.

| Masa | Consultas | Existencia |
|---|---:|---:|
| 3 | 2 | 2 |
| 4 | 28 | 27 |
| 5 | 378 | 331 |

Coincidieron todas las decisiones.
No se exigió que los datos de cada consulta procedieran de una geometría.
Se recuperaron además inserciones para los dos ejemplos de la referencia, de masas seis y siete.
Para masa nueve se probaron los máximos de grado seis salvo las tres potencias puras y masas de rayos $3,3,3$.
La búsqueda no dio solución.
Estos datos no se usan en la prueba.
