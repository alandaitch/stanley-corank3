# Elección del relleno en el árbol de la recta tropical

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance del algoritmo

Use la notación de [El árbol de la recta tropical](TRIPODE_DE_SECTORES.md).
Sea $G$ un ideal de orden previo, puro de grado $d=D-3$.
Ponga $L=d+1$.
Fije los sectores monótonos del ortante.
Dadas las masas de rayos $r_1,\ldots,r_p$ de suma $D$, con $p\ge2$, llame $R$ a la serie de rango dos correspondiente.

**Teorema candidato a mano.**
Para la inserción busque un ideal de orden $J$ puro de grado $L$ con
$$
          J\setminus Y=\psi(G),\qquad H_{J\cap Y}=R.                    \tag{1}
$$
Se puede decidir su existencia y recuperar un ejemplo en tiempo polinómico en $D$ cuando $K=\max r_i$ está acotado.
Se puede exigir también que
$$
          \{t+(w-1)e_{s(t)}: t\in\max J\}                             \tag{2}
$$
dé el perfil $t^w H_G+[w]R$ para todo peso $w\ge1$.
Aquí $t$ en el perfil es la variable de serie y $[w]=1+\cdots+t^{w-1}$.
En esta construcción basta verificar el peso dos además del primero.

El relleno $J\cap Y$ puede ser impuro.
No se fijan centros ni se presupone que existan los de [Sectores múltiples](SECTORES_MULTIPLES.md).
Los sectores se reciben ya elegidos.
La condición (1) coincide con las dos condiciones de imágenes del teorema 2.3 de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md) y el perfil de la recta.
No se incluyen todos los pasos definidos solo por una firma de las caras.

## 2. Las marcas superiores determinan el relleno

Sea $V=J\cap Y_L$.
Se piden $p-1$ marcas por el último coeficiente de $R$.
Para $v\in Y$ de grado a lo sumo $L$, recuerde el subárbol $I(v)=\{u\in Y_L:u\ge v\}$.

**Lema.**
De existir $J$, necesariamente
$$
             J=\psi(G)\cup G\cup\{v\in Y:I(v)\cap V\ne\varnothing\},   \tag{3}
$$
donde el último conjunto se limita a grados hasta $L$.
En efecto, $G\subseteq J$ porque cada $m\in G$ divide a $\psi(m)$.
Un $v\in Y$ que divide a $\psi(m)$ necesariamente divide a $m$.
De lo contrario $v_{s(m)}=m_{s(m)}+1$ y las demás coordenadas de $v$ no superan las de $m$.
Así $v-e_{s(m)}$ tendría la etiqueta $s(m)$ y $v$ tendría preimagen.
Por pureza, todos los puntos de $J$ dividen a un elemento de $V$ o de $\psi(\max G)$.
Esto demuestra (3).

**Marcas prohibidas.**
Prohíba cualquier $u\in Y_L$ que domine a algún $\psi(m)$ con $m\notin G$.
Basta recorrer hasta grado $d$ para $m$.
La prohibición es necesaria por (1).
Al respetarla, (3) es un ideal de orden y tiene la primera igualdad de (1).

En efecto, los divisores de una marca que tengan preimagen son de $\psi(G)$ por la prohibición.
Los de $G$ que tengan preimagen también, por cierre de $G$.
Para $\psi(m)$ con $m\in G$, al bajar por $s(m)$ se obtiene $m$ y al bajar por otro eje se obtiene la imagen de un divisor de $m$.
Así se cubren todos los predecesores inmediatos.

## 3. Qué posiciones necesitan un sucesor

Sea $F$ el conjunto de ausentes previos de grado a lo sumo $d$.
El ideal (3) es puro de grado $L$ exactamente cuando todo $v\in J\cap F$ tiene algún sucesor en $J$.
En efecto, para $m\in G$ sirve $\psi(m)$.
Para exigir además (2), se debe pedir en cada $v\in J\cap F$ un sucesor de su misma etiqueta.
La demostración del §4 de Sectores múltiples solo usa aquí que $\psi(v)\notin J$, por (1).
En detalle, al seguir sucesores de la misma etiqueta se llega a un maximal que cubre a $\psi(v)$ tras su desplazamiento.
Para $m\in G$ ya se tiene $\psi(m)\in J$.
Recíprocamente, si $\psi(t)\ge\psi(v)$ para un maximal $t$, se tiene $t\ge v$.
Si fallara una coordenada, sería $j=s(t)$ y $t_j=v_j-1$.
La monotonía daría etiqueta $j$ a $v-e_j$ y luego a $v$, lo que es imposible.
Como $\psi(v)\notin J$, resulta $t_{s(v)}=v_{s(v)}$ y la dominación exige $s(t)=s(v)$.
Se puede bajar desde $t$ hasta un sucesor de $v$ conservando ese color.
Se obtuvo la condición de inflado de Pilas tropicales.
Si esta falla, ya hay déficit en algún grado para peso dos, por el §4 de Sectores múltiples.

En adelante llame admisible a un sucesor cualquiera para la primera pregunta y solo a uno con la misma etiqueta para la segunda.
Para todo $v\in F$ el sucesor $\psi(v)$ queda excluido.
Hay a lo sumo dos candidatos.

### Posiciones en la imagen

Para $v\in F\setminus Y$ solamente hay que examinar los de $\psi(G)$.
Si algún sucesor admisible está en $\psi(G)$, no se necesita prueba.
Los restantes sucesores que puedan servir deben estar en $Y$.
No pueden pertenecer a $G$ por divisibilidad.
Por tanto se exige que las marcas toquen la unión de los $I(u)$ sobre esos sucesores admisibles $u\in Y$.
Una unión vacía hace imposible la construcción.

Si hay dos sucesores y $|v|+2\le L$, sus subárboles se cortan.
En efecto, $Y$ es cerrado por máximos coordenada a coordenada.
Si $a\vee b$ tuviera preimagen por el eje $i$, uno de $a,b$ tendría esa misma coordenada $i$ y adquiriría preimagen al bajar las demás.
Aplique esto a los dos sucesores y use que todo punto de $Y$ llega al grado $L$.
La unión es, pues, un subárbol.

Solo queda el caso de dos sucesores ya en $Y_L$.
Difieren por una transferencia unitaria.
Si pertenecen al mismo brazo o uno es el centro, son vecinos del árbol, porque la coordenada que baja en el brazo mide su distancia al centro.
Si pertenecen a brazos diferentes, ambos son primeros vértices después del centro.
En efecto, la coordenada que disminuye en uno no disminuye en el otro.
Fije de antemano la presencia o ausencia de marcas en el centro y en los primeros vértices de cada brazo.
Son a lo sumo 16 elecciones.
Esto permite decidir esos pares excepcionales.
Los demás pedidos de esta sección exigen tocar un subárbol conexo.

### Posiciones en $Y$

Para $v\in F\cap Y$ sea $I=I(v)$.
La posición pertenece a $J$ exactamente si $I$ contiene una marca.
Los dos sucesores distintos de $\psi(v)$ están en $Y$.
La unión de sus subárboles es $I$.
En efecto, si $u\ge v$ en $Y_L$ creciera solo por el eje $s(v)$, pertenecería a la imagen.
Así todo $u\in I$ domina al menos uno de los dos sucesores.

Con ambos sucesores admisibles la condición es automática.
Sin ninguno, prohíba las marcas de $I$.
Con un único sucesor admisible $u$, se exige
$$
              I\cap V\ne\varnothing\quad\Longrightarrow\quad
              I(u)\cap V\ne\varnothing.                               \tag{4}
$$
Aquí $I(u)$ es un subárbol conexo de $I$ con un vértice menos, por el tamaño de los subárboles.
Llame $z$ al vértice restante.

## 4. Reglas sobre una componente sin marcas

Considere el árbol después de quitar los vértices de $V$.
Sea $S$ una componente restante.

- Ningún subárbol exigido de la sección anterior puede estar contenido en $S$.
- Para cada (4), si $I(u)\subseteq S$, exija $z\in S$.

En efecto, todo subárbol conexo sin marcas queda dentro de una sola componente.
En (4), $z$ es vecino de $I(u)$ por conectividad.
Así, cuando $I(u)$ no tiene marcas, $z$ queda fuera de su componente exactamente cuando es una marca.
Las dos reglas son necesarias y suficientes junto con las prohibiciones de marcas y las decisiones de los primeros vértices.

A esta componente asigne, en cada grado $l\le L$, el costo
$$
           c_l(S)=\#\{v\in Y_l\setminus G:I(v)\subseteq S\}.
$$
Por (3), cada ausente de $Y_l$ se cuenta una vez en la suma de estos costos.
Este cálculo incorpora las posiciones heredadas de $G$, incluso cuando el relleno es impuro.
Por tanto la igualdad de perfil requerida en (1) equivale a
$$
                 \sum_S c_l(S)=\sum_i(l+1-D+r_i)_+
                 \qquad(0\le l\le L).                                 \tag{5}
$$

## 5. Decisión por los tres brazos

Todos los costos son no negativos.
Rechace cualquier componente que sume algo en grados menores que $D-K$.
Solo quedan $K-1$ contadores para (5), cada uno acotado por $L+1$.

Si el centro no lleva marca, recorra las tres longitudes de los tramos iniciales sin marcas.
Junto con el centro forman su componente, con a lo sumo $(L+1)^3$ elecciones.
El siguiente punto de cada brazo que continúe debe llevar marca.
Si el centro lleva marca, no hay componente central.
En ambos casos respete las elecciones iniciales del §3.
Se pueden verificar los costos y las reglas de cada componente por inspección de conjuntos de tamaño polinómico en $D$.

A partir de la última marca fijada en cada brazo, elija la siguiente marca o el fin del brazo.
Entre dos marcas seguidas, o entre la última y el fin, los puntos intermedios sin marcas forman una componente de intervalo si hay alguno.
Compruebe sus reglas y añada sus costos, siempre respetando las marcas permitidas y las ya fijadas.
Descarte cualquier exceso sobre el lado derecho de (5).
Procese los brazos sucesivamente.
Para un brazo con todos sus puntos ya decididos pase al siguiente.

Basta guardar el número de brazo, la posición de la última marca y los contadores, para cada elección inicial.
Ninguna regla de una componente terminada involucra otra componente.
Guarde un predecesor por estado y acepte exactamente los totales de (5).
El último grado impone $|V|=p-1$, incluso si $K=1$ y todos los costos deben ser cero.
Se recuperan las marcas y después el ideal por (3).
El número de operaciones es $D^{K+O(1)}$.
Esto prueba el teorema sin una cota uniforme polinómica para masas máximas no acotadas. $\square$

## 6. Programa y control

El [programa](control_relleno_del_tripode.py) implementa la decisión por componentes.
La clase `Tree(L, word, G)` recibe $L$, la palabra de ejes en orden creciente de preferencia y el conjunto de todas las ternas de $G$.
Cada eje $0,1,2$ aparece $L+1$ veces.
El método `solve(strong, target)` devuelve un diccionario de perfiles de ausencias con una selección de marcas por perfil.
Use `True` para exigir el inflado y `False` para el primer paso.
El objetivo es la tupla de los lados derechos de (5), desde cero hasta $L$.
Sin objetivo, el método enumera todos los perfiles posibles.
La cota polinómica para $K$ acotado se refiere al modo con objetivo.

[Registro del control](relleno_del_tripode.log).
Para cada $1\le L\le9$ se tomaron 45 elecciones de palabra y conjunto superior previo.
En cada una se cotejaron las dos listas de perfiles con la enumeración directa de todos los conjuntos no vacíos de marcas.
También se verificaron los divisores de los máximos devueltos, la condición de inflado cuando se exigía y la decisión con un perfil fijado en cada lista no vacía.
Son datos sobre ideales, sin exigir que los perfiles de entrada procedan de geometrías.
