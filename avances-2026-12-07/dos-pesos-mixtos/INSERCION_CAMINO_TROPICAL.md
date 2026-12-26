# Inserción tropical con un camino y peso libre

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El complemento de la imagen

Trabajamos en $\mathbb N^3$ con exponentes $x,y,z$ desde cero.
Escriba $e_x,e_y,e_z$ para los tres vectores unitarios.
Un camino parte de $P_0=(0,0)$ y sigue pasos $e_x$ o $e_y$ en el plano.
Sea $P_l=(a_l,b_l)$ su vértice de grado $l$.
Escriba
$$
 Y=\{(a_l,b_l,z): l,z\ge0\}.
$$
Con el orden inducido, $Y$ es una copia de $\mathbb N^2$ en coordenadas $(l,z)$.
El grado se conserva.

Usamos dos sectores de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §2.
Defina para $m=(x,y,z)$ y $l=x+y$
$$
 s(m)=
 \begin{cases}
 x\text{ como eje} & x\ge a_{l+1},\\
 y\text{ como eje} & x<a_{l+1},
 \end{cases}
 \qquad
 \psi(m)=m+e_{s(m)}.
$$
En la segunda rama la desigualdad equivale a $y\ge b_{l+1}$.
Son sectores monótonos.
El sector se conserva subiendo por su eje o bajando por el otro.
Cambiar $z$ tampoco lo altera.
Basta usar que ambos incrementos de $a_l,b_l$ son cero o uno.
En cada diagonal y altura fija, $\psi$ deja libre la posición del camino siguiente.
Por tanto es inyectiva y su complemento es exactamente $Y$.

Sea $G$ un ideal de orden finito, no vacío y puro de grado $d$.
Elija un ideal de orden finito $A$ en $Y$ de grado máximo $d+1$.
No exigimos que $A$ sea puro.
Defina
$$
           J_0=G,\qquad J_{h+1}=\psi(J_h)\cup A.
$$
Es unión disjunta.
Para $h\ge1$ se obtiene
$$
             H_{J_h}(t)=t^h H_G(t)+[h]H_A(t),\qquad
             [h]=1+t+\cdots+t^{h-1}.                                  \tag{1}
$$
Resta asegurar el cierre por divisores y la pureza.

## 2. Cuatro pruebas locales

Para $v=(P_l,z)$ llame $i$ al eje del paso siguiente del camino.
Llame $j$ al otro eje del plano.
En particular $s(v)=j$.
Considere estas condiciones.

1. Se tiene $G\cap Y\subseteq A$.
2. Para todo maximal $v$ de $A$ con $v_xv_y>0$, se tiene $v-e_x-e_y\in G$.
3. Todo maximal de $A$ de grado inferior a $d+1$ pertenece a $G$.
4. Para cada $v\in G\cap Y$ con $v_j>0$ debe valer al menos una alternativa.
$$
      v+e_i\in A,\qquad v-e_j+e_i\in G,\qquad v-e_j+e_z\in G.            \tag{2}
$$

**Teorema candidato a mano.**
Estas condiciones equivalen a que $J_1$ sea un ideal de orden puro de grado $d+1$.
Para asegurar ideales puros de grado $d+h$ para todo $h$, agregue esta condición.

5. Para cada maximal $v$ de $A$ de grado $d+1$ con $v_j>0$, pida
$$
                  v-e_j\in G\quad\text{o}\quad v-e_j+e_z\in J_1.      \tag{3}
$$

La quinta condición es necesaria y suficiente junto con las cuatro primeras.
De hecho basta que funcionen los dos primeros pasos.
Bajo las cinco condiciones los maximales de $J_h$ para $h\ge1$ son
$$
 \{m+h e_{s(m)}:m\in\max G\}
 \ \cup\
 \{v+(h-1)e_{s(v)}:v\in A,\ |v|=d+1\}.                                \tag{4}
$$
Aquí $\max G$ denota el conjunto de maximales y $|v|$ el grado.
No se necesita enumerar los $h$ pasos.

### Cierre por divisores

Para un elemento de $Y$ con ambas coordenadas planas positivas, examine sus dos predecesores planos.
Uno pertenece al camino, según el último paso.
El otro es $\psi(v-e_x-e_y)$ por la definición de los sectores.
Con una coordenada plana nula, todo predecesor plano está en el camino.
Así la condición 2 permite bajar desde $A$ sin abandonar $J_1$.
Basta probarla en sus maximales por cierre de $G$.
También es necesaria por inyectividad.

Considere ahora $\psi(m)$ para $m\in G$ con sector $i$.
Su predecesor en $i$ es $m$.
Si $m\in Y$, sirve la condición 1.
Fuera de $Y$, la preimagen de $m$ lo divide y pertenece a $G$.
Los restantes predecesores de $\psi(m)$ son imágenes de predecesores de $m$.
Esto se sigue de la monotonía en los otros ejes.
Recíprocamente, si $J_1$ es un ideal, cada $m\in G$ pertenece a $J_1$.
Como $J_1\cap Y=A$, se obtiene la condición 1.
En particular $G\subseteq J_1$ bajo las condiciones 1 y 2.

### Pureza

Si $v\in Y$ divide a $\psi(m)$, entonces divide a $m$.
En efecto, si no, su coordenada en $i=s(m)$ sería $m_i+1$.
Desde $m$ se llega a $v-e_i$ bajando solo las demás coordenadas.
Por tanto $v=\psi(v-e_i)$, imposible.

Todo punto de $A$ que no sea maximal allí tiene una extensión inmediata en $A$.
Un maximal inferior al grado pedido debe quedar bajo alguna imagen.
Por la observación precedente esto exige su pertenencia a $G$.
Esa pertenencia basta, pues su propia imagen lo extiende.
Así se obtiene la condición 3.

Sea $m\in G$ de grado menor que $d$ y sector $i$.
Por pureza tiene alguna extensión inmediata en $G$.
Si una de ellas conserva el sector, su imagen extiende a $\psi(m)$.
Solo puede cambiar el sector al subir por el otro eje plano $j$.
Suponga que cambia al pasar a $v=m+e_j$.
Entonces $v$ pertenece a $Y$ y el paso siguiente del camino usa $i$.
En efecto, la coordenada $m_i$ alcanza la del camino de grado plano $m_x+m_y+1$.
Esa misma coordenada ya no alcanza la siguiente.
Debe haber igualdad en la primera comparación y un incremento unitario después.
Recíprocamente cada $v$ probado en la condición 4 viene de ese cambio para $m=v-e_j$.

Las tres extensiones de $\psi(m)$ son
$$
                v+e_i,\quad \psi(m+e_i),\quad \psi(m+e_z).
$$
La primera está en $Y$.
Las otras dos son imágenes.
Por tanto la condición 4 expresa exactamente la existencia de alguna extensión en este caso.
Esto prueba las afirmaciones del primer paso.

### Repeticiones

Como $G\subseteq J_1$, se tiene $J_h\subseteq J_{h+1}$ por inducción.
Para pasar de $J_1$ a $J_2$ se repite el argumento de cierre y pureza.
Ahora todo $A$ pertenece a $J_1$.
Las condiciones de cierre y la prueba de maximales inferiores son automáticas.

Resta aplicar (2) con $G$ sustituido por $J_1$, para cada $v\in A$ pertinente.
Si $v$ no es maximal en $A$, sirve la primera alternativa o la tercera.
En efecto, cuando $v+e_z\in A$ se usa el cierre de $J_1$.
Si $v$ es maximal inferior, su pertenencia a $G$ implica $v-e_j\in G$.
Como $s(v-e_j)=i$, la segunda alternativa de (2) queda satisfecha.
Para un maximal superior, la primera alternativa no vale.
La segunda equivale a $v-e_j\in G$ por la misma identidad y la inyectividad.
Queda exactamente (3).

En pasos posteriores $J_h\cap Y=A$ y las alternativas útiles se conservan por inclusión.
Los grados máximos suben de uno en uno.
En grado máximo solo aparecen las imágenes del grado máximo anterior después del primer paso.
Como cada imagen conserva su sector, resulta (4).

## 3. Aplicación a la inserción

Considere un punto nuevo $f$ para una geometría ponderada de rango tres con masa $D$.
Suponga dado un certificado $G$ previo, de grado $d=D-3$.
Agrupe los puntos anteriores por rectas que determinan con $f$.
Ordene las masas de esos rayos como $d_1,\ldots,d_m$ y ponga $s_i=\sum_{k\le i}d_k$.
Tome $s_0=0$.
En $(l,z)$ forme la escalera de esquinas
$$
                (D-s_i-1,s_i-1),\qquad 1\le i<m.
$$
Úsela como $A$ dentro de $Y$.
Alternativamente use cualquier ideal plano con la misma serie.
Tiene grado máximo $D-2$.
Por (1) y la [identidad de inserción](INSERCION_DOS_EJES.md), §1, las cinco condiciones bastan.
El resultado certifica la expansión por cualquier peso positivo de $f$.

**Relación con el criterio anterior.**
El teorema de [Inserción por dos ejes](INSERCION_DOS_EJES.md), §2, queda incluido para este $G$.
Llame $r_i,q_i$ a sus dos partes no crecientes de suma $D-s_i$.
Intercambie los nombres de las coordenadas segunda y tercera de esa referencia.
Existe un camino con
$$
                         P_{D-s_i}=(r_i,q_i)
$$
porque los puntos son comparables en el orden producto.
Use la escalera anterior.

En la banda $s_{i-1}\le z<s_i$, la primera posición ausente es $l=D-s_i$.
La condición 1 sigue de la primera prueba de aquella referencia.
Para $z\ge D$ no hay puntos de $G$.
La condición 3 es automática.
Sea $v=(P_l,z)$ para la última posición presente $l=D-s_i-1$ de una banda no vacía.
Escriba $\alpha$ para el paso siguiente y $\beta$ para el otro eje plano.
Si $v_\beta>0$, la segunda prueba anterior exige
$$
                    (P_l-e_\beta,s_i-1)=(r_i-1,q_i-1,s_i-1)\in G.
$$
Esto implica las condiciones 2 y 5 al tomar $z=s_i-1$.
La condición 2 solo importa si ambas coordenadas planas son positivas.
Para la condición 4 solo resta tratar $v\in G$ en esa última posición.
Se tiene $z<s_i-1$ por el grado de $G$.
Por tanto $v-e_\beta+e_z$ divide al punto recién indicado.
Así vale (2).

## 4. Separación con un certificado fijo

Use siete puntos $0,\ldots,6$ de peso uno.
Las únicas ternas colineales son $012,345,036$.
Agregue $f$ a las dos primeras rectas, de modo que los rayos midan $3,1,3$.
Las rectas indicadas se cortan a lo sumo en un punto en cada etapa.
Complete las parejas restantes con rectas ordinarias.

Tome todos los monomios de grado cuatro salvo los tres exponentes
$$
                         (2,2,0),\quad (0,0,4),\quad (1,1,2).
$$
Generan un ideal puro $G$ con todas las capas inferiores completas.
Perder un monomio de grado tres exigiría perder sus tres extensiones inmediatas.
Dos de ellas no podrían diferir en cuatro unidades sobre el eje $z$.
La serie es $1+3t+6t^2+10t^3+12t^4$, la requerida por las tres ternas.

El criterio anterior exige dos ausencias en grado cuatro, al comienzo de las bandas largas.
Sus alturas deben diferir al menos en tres.
Sobre $x$ o $y$ las alturas de los huecos son $0,1,2$.
Solo queda el eje $z$, con alturas $0,2,4$.
Se exige el orden $3,1,3$ y la primera ausencia es $(2,2,0)$.
La segunda prueba del criterio anterior pediría $(1,1,2)\in G$.
Por tanto falla para todo orden y elección de ejes con este $G$.

Use ahora el camino con pasos alternados $y,x,y,x,\ldots$.
Las esquinas de $A$ en tres coordenadas son
$$
                      (1,2,2),\qquad (1,1,3).
$$
Las primeras posiciones ausentes por banda son $(2,2,0),(1,2,3),(0,0,4)$.
Todas están fuera de $G$, verificando la condición 1.
La condición 2 usa puntos de grado tres y la tercera es automática.
En (2) solo hay que revisar las últimas posiciones presentes de cada banda.
En la primera banda tienen grado tres, cuatro o cinco.
El grado cinco queda fuera de $G$.
En grado tres sirve la segunda alternativa.
En grado cuatro, para $v=(1,2,1)$, sirve $v-e_y+e_x=(2,1,1)\in G$.
En la segunda banda la última posición ya es de grado cinco.

En (3), para $v=(1,2,2)$, se tiene $v-e_y+e_z=(1,1,3)\in A$.
Aquí ayuda el corte vecino, aunque $v-e_y$ sea un hueco.
Para $v=(1,1,3)$ sirve $v-e_x=(0,1,3)\in G$.
Por tanto la inserción vale para todo peso $w$ de $f$.
Suba cada maximal anterior en $w$ por $x$ si $x\ge y$.
En otro caso use el eje $y$.
Añada los dos maximales $(1,w+1,2)$ y $(w,1,3)$.
Esto distingue los criterios para el mismo certificado inicial.
No excluye otros certificados de la geometría de partida.

### Un perfil impuro puede ser necesario para el mismo ideal inicial

Considere el ejemplo de seis puntos de [Inserción por dos ejes](INSERCION_DOS_EJES.md), §4.
Hay dos ternas disjuntas y ninguna otra terna colineal.
Todos los pesos son uno.
Quite los exponentes $(1,1,1),(2,1,0)$ del grado tres y genere el ideal $G$.
Las capas inferiores están completas porque solo faltan dos monomios.
Corresponde agregar $f$ sobre ambas ternas, con dos rayos de masa tres.

La serie exigida en $Y$ es $[3]^2$.
Si $A$ fuera puro, tendría un solo maximal de grado cuatro.
El maximal tendría coordenadas $(2,2)$ en $(l,z)$.
Las longitudes de la caja suman seis y su producto es nueve.
Así $A$ no contendría el cubo de la variable perpendicular al camino.
Pero $G$ contiene los tres cubos puros.
La condición 1 falla para todo camino y toda permutación de ejes con $A$ puro.

Use ahora pasos $x,y,x,x,\ldots$, continuando siempre por $x$.
Dé a $A$ alturas $4,4,1$ en $l=0,1,2$, respectivamente.
Su serie es $[3]^2$ y las alturas de $G\cap Y$ son $4,3,1$.
Las demás alturas de ambos son nulas.
Los maximales de $A$ en tres coordenadas son $(1,0,3)$ y $(1,1,0)$.
El segundo pertenece a $G$.
La condición 2 solo pide el origen.
En la condición 4 resta revisar $(1,1,0)$ y $(1,0,z)$ con $z=1,2$.
La segunda alternativa de (2) usa respectivamente $(2,0,0)$ y $(0,1,z)$, todos en $G$.
Para el maximal superior, (3) usa $(0,0,3)\in G$.
Esto da inserciones para todo peso positivo $w$.
El nuevo maximal que no viene de desplazar un maximal anterior es $(w,0,3)$.

## 5. Control

El [programa](control_insercion_camino_tropical.py) produce el [registro](insercion_camino_tropical.log).
Usé Python 3.12 con aserciones.
Los controles no intervienen en la prueba.

Enumeré todos los ideales puros no vacíos $G$ de grado $d$ hasta dos.
Para cada uno probé todos los ideales planos de grado máximo $d+1$, incluso impuros.
Recorrí las primeras $d+2$ elecciones de paso, que determinan las condiciones.
Completé el camino con pasos alternados desde $x$ para los controles directos.
Contrasté las condiciones con el cierre y la pureza en los dos primeros pasos.
Cuando funcionaron ambos, verifiqué también el tercero y la fórmula (4) en ese paso.

| Grado | Pruebas | Primer paso válido | Repetibles |
|---|---:|---:|---:|
| 0 | 12 | 12 | 12 |
| 1 | 504 | 380 | 330 |
| 2 | 28224 | 13008 | 10540 |

Para ambos ejemplos del §4 comprobé la serie por divisibilidad con $1\le w\le12$.
El primero dio catorce maximales por caso y el segundo nueve.

**Datos de búsqueda.**
Recorrí todas las geometrías etiquetadas de rango tres de tres a siete puntos.
Hasta seis puntos probé todos los pesos uno y dos.
En siete puntos probé los pesos unitarios y $(2,1,2,1,2,1,2)$.
Busqué una permutación que empezara con una base.
Partí de la caja de esos tres pesos.
Cada inserción usa todo el peso del punto mediante las cinco condiciones y (4).
Se permite permutar los ejes.
Probé primero caminos rectos y después los demás.
Para $A$ usé escaleras de los rayos.
Acepté la primera opción local válida y reinicié con otra permutación si era necesario.
Comprobé en cada inserción la igualdad (1) por divisibilidad desde los máximos obtenidos.

| Puntos | Geometrías | Casos con pesos | Éxitos | Con algún camino no recto |
|---|---:|---:|---:|---:|
| 3 | 1 | 8 | 8 | 0 |
| 4 | 5 | 80 | 80 | 0 |
| 5 | 31 | 992 | 992 | 2 |
| 6 | 352 | 22528 | 22528 | 192 |
| 7 | 8389 | 16778 | 16778 | 123 |

La última columna describe el primer testigo encontrado.
No establece que los caminos no rectos sean necesarios para esas instancias.
El control no afirma existencia fuera de los casos recorridos.
