# Rayos y decisiones de intervalo para polígonos truncados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Los tres descensos de cada sitio

Usamos el modelo de [Polígonos truncados](POLIGONOS_TRUNCADOS.md), en adelante PT.
Fije $n\ge3$ y un conjunto $S$ de sitios enteros interiores de $T_n$.
Por tanto cada sitio tiene tres coordenadas positivas de suma $n$.
Preguntamos si alguna partición admisible de PT tiene exactamente esos vértices interiores.
Todavía no exigimos un perfil matroidal.
La condición de los tres descensos surgió también en el trabajo del autor de PT.

En cada sitio $v$ y para cada coordenada $i$ hay dos opciones de descenso.
Cada una disminuye $x_i$ y aumenta otra coordenada a igual velocidad.
La tercera coordenada permanece fija.
El segmento llega al primer sitio encontrado, o al borde en su defecto.
Llamaremos rayos a esos segmentos.
Se permiten dos elecciones del mismo segmento en sentidos opuestos.
Se prohíbe el cruce de dos segmentos en sus interiores relativos por direcciones distintas.

**Teorema candidato a mano.**
Existe una partición admisible exactamente cuando pueden elegirse rayos sin cruces.
Se exige una elección para cada par $(v,i)$.
Esto da una instancia booleana con cláusulas de dos literales, o 2-SAT.
Hay una variable por par y una cláusula por cada cruce prohibido.
El §2 da un criterio más específico con decisiones de longitud mínima.

**Necesidad.**
Forme el grafo de lados de las piezas, dividiendo en todos los vértices intermedios.
En un sitio hay seis direcciones posibles, espaciadas en ángulos de $60$ grados.
Las que disminuyen una coordenada fija $i$ son dos consecutivas.
Si faltaran ambas quedaría un sector de al menos $180$ grados.
Por convexidad solo podría medir exactamente $180$.
La pieza ocuparía el semiplano decreciente en $i$ cerca del sitio.
Su lado superior contendría al sitio en su interior relativo, contra PT.
Así hay al menos una dirección de descenso por cada coordenada.
Cada lado elegido sigue hasta el sitio siguiente o el borde y no hay cruces.

**Suficiencia.**
Dibuje los segmentos elegidos y el borde del triángulo.
Incluya como vértices sus esquinas y los extremos de todos los segmentos.
Dos interiores colineales coincidentes corresponden al mismo segmento por la regla del primer sitio.
Tampoco puede haber un extremo en el interior de un segmento elegido.

Al descender siempre en una coordenada se llega a su lado del triángulo.
Por tanto el grafo es conexo.
Sigue conexo al borrar cualquier vértice $w$.
En efecto, cada sitio restante $v$ tiene alguna coordenada $v_i<w_i$.
Su ruta decreciente en $i$ evita a $w$.
Y el borde, aun tras el borrado, permanece conexo.
Así las caras interiores del grafo plano tienen ciclos simples como fronteras.
Se usa aquí la propiedad elemental de los grafos planos biconexos.

En un sitio todo hueco angular mayor que $180$ grados omitiría tres direcciones consecutivas.
Dos de ellas tendrían en común la coordenada que disminuye, lo cual está prohibido.
En efecto, al recorrer las seis direcciones alternan coordenadas comunes crecientes y decrecientes.
Un hueco de $180$ grados solo es posible en un semiplano creciente.
Corresponde a la subdivisión de un lado inferior.
En el borde ningún ángulo interior supera $180$ grados.
Por tanto cada cara interior es convexa y de lados paralelos a los del triángulo.

Con sus mínimos $b_i$ y máximos $p_i$ la cara cerrada es su intersección de franjas.
Ponga $M=n-\sum b_i$ y $d_i=b_i+M-p_i$.
La cara tiene área positiva y $0\le d_i<M$.
Como se alcanza $b_k$ se cumple $n\le p_i+p_j+b_k$ para índices distintos.
Esto da $d_i+d_j\le M$.
Los límites son enteros y la regla de contacto resulta de los ángulos llanos.
Todo sitio tiene al menos tres direcciones, luego es vértice propio de alguna cara.
No aparecen otros vértices interiores. $\square$

## 2. Un criterio por los rayos más cortos

Fije índices distintos $i,j,k$, tomando $j,k$ en un orden fijo para cada $i$.
El nivel final de un descenso en $i$ es la coordenada $i$ del extremo.
Es cero si se alcanza el borde.
Ponga
$$
 \theta_i(v)=\max\big(\{0\}\cup
    \{w_i:w\in S,\ w_j>v_j,\ w_k>v_k\}\big).
$$
Sea $a_i(v)$ el mayor de los dos niveles finales de descenso en $i$.
Corresponde a la menor longitud de esos rayos.

**Primer requisito.**
Se necesita $a_i(v)\ge\theta_i(v)$ para todo $v,i$.
En efecto, para un segmento elegido con extremos $v,z$, ponga $m=\min(v,z)$ coordenada a coordenada.
No puede existir un sitio $w$ con $w_h>m_h$ para las tres coordenadas.
Si el segmento mantiene constante $x_k$, siga desde $w$ una ruta que disminuye $x_k$.
Al llegar al nivel $v_k=z_k$, las otras coordenadas aún superan sus mínimos.
El encuentro sería interior al segmento.
No podría ocurrir en un sitio, pues el segmento se detiene en el primero.
Es imposible por ausencia de cruces.
En particular toda elección de descenso en $i$ requiere nivel final al menos $\theta_i(v)$.

**Las decisiones pendientes.**
Llame saturado a un par $(v,i)$ con $a_i(v)=\theta_i(v)$.
En él son obligatorios los rayos más cortos, con dos opciones si hay empate.
En todos los demás pares también bastará elegir cualquier rayo más corto.

Agrupe los saturados por $i$ y por $t=a_i(v)$.
Para cada uno tome el intervalo
$$
         [l_v,r_v]=[v_j,\ v_j+v_i-t].
$$
Llamamos izquierda al descenso corto que deja fijo $x_j$.
Llamamos derecha al que aumenta $x_j$.
Los nombres señalan el punto de llegada sobre la recta $x_i=t$.
Si hay un único descenso corto, queda fijada esa decisión.
Para cada par de intervalos del mismo grupo imponga la regla
$$
      l_v<l_w<r_v<r_w
      \quad\Longrightarrow\quad
      (v\text{ a derecha}\ \Longrightarrow\ w\text{ a derecha}).       \tag{1}
$$

**Teorema candidato a mano.**
Además del primer requisito basta y es necesario que estas reglas sean compatibles.
Propague las elecciones obligatorias a derecha usando (1).
Si se llega a una izquierda obligatoria hay contradicción.
En otro caso pueden elegirse a izquierda todas las restantes del grupo.
Este procedimiento usa $O(|S|^2)$ operaciones, contando comparaciones y aritmética entera a coste unitario.
Los niveles, los umbrales y las reglas se obtienen comparando pares.
La propagación visita cada regla a lo sumo una vez.

**Prueba.**
Considere dos rayos cortos que se cruzan.
Como vale el primer requisito, los triángulos abiertos sobre sus mínimos están libres de sitios.
Esto se sigue de la propia definición de $\theta$.
Use coordenadas $x_j,x_k$ en el dibujo.
Un segmento es horizontal y el otro vertical.
Denote por $A,B$ los extremos de mayor $x_j,x_k$ respectivamente.
Son los extremos de menor $x_i$ en sus propios segmentos.

Debe cumplirse $A_i=B_i$.
Si $A_i<B_i$, el punto $B$ tiene las tres coordenadas positivas.
En efecto, $B_i>0$ y el cruce es interior al triángulo.
Luego $B$ es sitio.
Supera los tres mínimos del segmento horizontal, absurdo.
La otra desigualdad se excluye igual.

Escriba $t=A_i=B_i$.
El primer rayo no puede partir de $A$.
Si partiera de allí, $t>0$ y $B$ también sería sitio.
El descenso en $j$ desde $A$ hacia $B$ mantendría $x_i$ fijo.
Llegaría a $B$ o antes en una distancia estrictamente menor que el segmento horizontal.
Análogamente el segundo rayo no parte de $B$.
Así ambos descensos son en $i$, desde sus extremos de mayor $x_i$.

Los dos pares son saturados.
Si $t=0$ resulta del primer requisito.
Si $t>0$, el sitio $B$ supera al origen horizontal en $x_j,x_k$.
Así el umbral de ese origen alcanza $t$.
El sitio $A$ da la otra saturación.

Por tanto los cruces entre decisiones cortas solo pueden ocurrir dentro de un mismo grupo.
Uno elige derecha y otro izquierda.
La intersección está en los dos interiores exactamente con el intercalado estricto de (1).
Esto prueba la suficiencia de las reglas.
También son necesarias porque las elecciones en saturados ya eran forzosamente cortas.
La propagación descrita respeta todas las implicaciones si no encuentra contradicción. $\square$

## 3. Conexidad y filtros

Los dos argumentos de este apartado proceden de la revisión independiente.

**Conexidad por segmentos.**
En cualquier partición admisible, los sitios están conectados entre sí sin usar el borde.
Incluso basta conservar una elección por sitio y por descenso, sin cruces.

En efecto, toda componente de sitios unidos por esos segmentos llega a los tres lados.
Desde cualquier sitio basta seguir el descenso en la coordenada correspondiente hasta el borde.
Se llega al interior relativo del lado.
En una componente seleccione un extremo en cada lado.
Conserve solo un segmento incidente en cada extremo elegido, además de los segmentos entre sitios.
Tome un árbol mínimo por inclusión que los una.
Existe por la conexidad de la componente, y los tres extremos son hojas.
El árbol es un trípode, con posibles subdivisiones en sus ramas.
Corta el triángulo abierto en tres sectores por separación de arcos simples.
El cierre de cada sector toca solo dos lados del triángulo.
Otra componente conexa por el interior quedaría en uno de esos sectores.
No alcanzaría los tres lados, incluso admitiendo coincidencias de extremos en el borde.
Esto es imposible.

**Conexidad en filtros.**
Para cada terna entera $u$ considere los sitios $v\ge u$ coordenada a coordenada.
Únalos en ese filtro cuando coincidan en alguna coordenada.
Son equivalentes las condiciones siguientes.

1. Para todo $v,i$ vale $a_i(v)\ge\theta_i(v)$.
2. Cada filtro no vacío es conexo.
3. Cada filtro no vacío sigue conexo usando cualquier elección de rayos cortos.
   Solo cuentan segmentos cuyos dos extremos pertenecen al filtro.
   Se admiten aquí elecciones con cruces.

La tercera implica la segunda.
Para deducir la primera use el filtro con mínimos $a_i(v)+1,v_j,v_k$ en los ejes correspondientes.
El sitio $v$ queda aislado en ese filtro.
Con igual coordenada $i$ y las otras dos no menores solo puede estar $v$.
Una coincidencia en $j$ o $k$ con otro sitio contradiría el mayor nivel final.
Por tanto $\theta_i(v)\le a_i(v)$.

Falta pasar de la primera a la tercera.
Conecte dos sitios distintos $v,w$ por encima de su mínimo coordenado.
Proceda por inducción sobre la semidistancia $D=\|v-w\|_1/2$.
A distancia fija atienda primero las parejas sin coordenadas iguales.

En esas parejas suponga $v_i>w_i,\ v_j<w_j,\ v_k<w_k$, permutando puntos e índices.
El descenso elegido en $i$ desde $v$ termina en nivel al menos $\theta_i(v)\ge w_i$.
Por eso llega a otro sitio por encima del mínimo.
Si aumenta $j$ una cantidad $c$, la semidistancia baja en $\min(c,w_j-v_j)>0$.
Lo mismo vale si aumenta $k$.
Basta la inducción.

Si $v_k=w_k$ y $v_i>w_i$, entonces $D=v_i-w_i=w_j-v_j$.
El descenso corto en $i$ desde $v$ mide hasta $D$ por la presencia de $w$.
Si aumenta $j$, basta la menor distancia o se llega al propio $w$.
Si aumenta $k$ menos de $D$, queda una pareja sin coincidencias a la misma distancia.
Ese caso ya se resolvió en este paso inductivo.
En el caso restante se llega a $(w_i,v_j,v_k+D)$ en el orden $i,j,k$.
El descenso en $j$ desde $w$ resuelve el caso o alcanza ese mismo tercer sitio.
Esto completa la prueba.

En particular dos sitios distintos se obtienen exactamente cuando comparten una coordenada.
La necesidad resulta de la conexidad.
Para la suficiencia todos los umbrales son cero por la coordenada compartida.
Cada par saturado admite ambas opciones.
Elija todas a izquierda.

## 4. Dos obstrucciones

**Filtros que no bastan.**
El ejemplo proviene de la revisión independiente.
Para $n=6$ tome
$$
             S=\{(1,3,2),(2,1,3),(2,3,1),(3,1,2)\}.
$$
Todos los filtros no vacíos son conexos.
En efecto, en $i=x,z$ los umbrales $\theta_i$ son cero.
En $i=y$ valen uno para los sitios de segunda coordenada tres.
Para los demás valen cero.
Ambos umbrales positivos se alcanzan.
Pero en $i=y,\ t=1$, usando $j=z$, aparecen dos intervalos incompatibles.
El de $(2,3,1)$ es $[1,3]$ y debe ir a derecha.
El de $(1,3,2)$ es $[2,4]$ y debe ir a izquierda.
Violan (1).

**La serie que falta en seis.**
Damos una prueba a mano de la imposibilidad de $(1,3,6,3)$ en PT, §6.
Los tres monomios cúbicos superiores deben cubrir los cuadrados de las tres variables.
Cada uno cubre por tanto un cuadrado distinto.
Para cubrir además los tres productos mixtos deben ser $x^2y,y^2z,z^2x$ salvo permutación.
Los sitios son $(3,2,1),(1,3,2),(2,1,3)$.
Ninguna pareja tiene una coordenada común, contra §3.
Como se prueba en PT, §6, esta serie no corresponde al matroide buscado.

## 5. Un triángulo invertido necesario para sitios fijados

Para una pieza de PT ponga $\delta=M-d_1-d_2-d_3$.
Su lado inferior en cada dirección mide $\delta$ más que el superior correspondiente.
El caso negativo puede ser necesario incluso en una realización con serie matroidal.

Fije enteros $0<b<a$ y use $n=2a+b$.
Tome como sitios los tres permutados de $(b,a,a)$.
Son realizables.
En cada sitio disminuya las dos coordenadas grandes por sendos lados del triángulo de sitios.
Disminuya la coordenada pequeña hasta el borde aumentando una de las grandes.
Por ejemplo, aumente siempre la siguiente en orden cíclico.
Los tres segmentos exteriores crecen por encima de $a$ en coordenadas distintas.
No hay cruces.

Afirmamos que en toda realización es obligatoria la pieza
$$
                        C=\{x\in T_n:x_i\le a\text{ para todo }i\}.
$$
Si un lado entrara en su interior, tendría nivel estrictamente entre $b$ y $a$.
En ese nivel no hay sitios.
Por eso dicho lado cruzaría el triángulo completo de borde a borde.
Separaría los sitios, contra la conexidad interior de §3.
Luego una sola pieza $D$ contiene todo $C$.

Cada sitio de $D$ debe estar sobre algún mínimo, por PT, §3.
Los tres mínimos son a lo sumo $b$ pues $D$ contiene a $C$.
Por tanto cada sitio fija un mínimo igual a $b$.
Si en $D$ alguna coordenada supera $a$, tome un vértice donde alcance su máximo.
Sus tres coordenadas son positivas, pero no está en la lista de sitios.
Así todos los máximos son $a$ y $D=C$.

Esta pieza tiene $M=2(a-b)$ y $d_i=a-b$ en los tres índices.
Luego $\delta=b-a<0$.
Cuando $a=2b$ la serie coincide con la del dual de $U_{3,4}$ expandido.
Los pesos correspondientes son $b,b,b,2b$.
En efecto, el ideal generado por los tres sitios tiene serie
$$
                [2b]_t^3-t^{3b}[b]_t^3,\qquad [s]_t=1+t+\cdots+t^{s-1}.
$$
Del cubo de lado $2b$ se retira su cubo superior de lado $b$.
Multiplicando por $(1-t)^3$ resulta
$$
           1-3t^{2b}-t^{3b}+6t^{4b}-3t^{5b}.
$$
Es el numerador de esa expansión por la fórmula de [Abanicos](ABANICOS_FERRERS.md), §5.
Esto fija los sitios y no excluye otra realización de la misma serie.

## 6. Las pilas puras dan particiones

Suponga que un ideal puro de grado $n-3$ consta de pisos puros.
En la altura $z-1$ cada piso no vacío tiene maximales de grado plano $n-z-2$.
Tome por sitios los exponentes maximales tridimensionales más $(1,1,1)$.
Para disminuir $x$ o $y$ siga un segmento en el nivel $z$.
Deténgase en el primer sitio o el borde.
Para disminuir $z$ elija siempre un segmento unitario.
En $z=1$ basta llegar al borde.
En $z>1$ existe un sitio en el piso anterior que conserva $x$ o $y$.
En efecto, el monomio proyectado pertenece al piso anterior por divisibilidad.
Allí se extiende en un solo grado hasta un maximal.
Estos rayos no se cruzan.
Los segmentos horizontales coincidentes se toman una sola vez.
Un segmento unitario no puede cruzar interiormente otro segmento axial de la red.
Por §1 el conjunto de sitios proviene de una partición de PT.
En particular la construcción incluye las pilas ordinarias con ventanas de uno.


## 7. Control finito

Véanse el [programa](control_rayos_de_poligonos.py) y el [registro](rayos_de_poligonos.log).
Los argumentos anteriores son a mano.

**Dato.**
Para $3\le n\le7$ se ensayaron todos los conjuntos de sitios, incluido el vacío.
El método de intervalos coincidió siempre con la prueba booleana del §1.
Esta última calcula la clausura transitiva de las implicaciones de todos los cruces.
Se rechaza cuando una variable y su negación se implican mutuamente.
En tal caso ninguna de las dos asignaciones es posible.
En otro caso se contraen las componentes fuertemente conexas.
En un orden topológico elija el literal posterior de cada pareja opuesta.
Se respetan todas las implicaciones porque cada una viene acompañada de su contrapositiva.
Además se comprobaron los segmentos elegidos por el método de intervalos.
Para los filtros se ensayó la conexión de cada pareja sobre su mínimo coordenado.

| $n$ | Subconjuntos | Fallan umbrales | Fallan solo intervalos | Admisibles | Series admisibles | Series omitidas |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 0 | 0 | 2 | 2 | 0 |
| 4 | 8 | 0 | 0 | 8 | 4 | 0 |
| 5 | 64 | 3 | 0 | 61 | 10 | 0 |
| 6 | 1024 | 138 | 6 | 880 | 26 | 1 |
| 7 | 32768 | 8178 | 534 | 24056 | 73 | 6 |

Las series omitidas se comparan con todos los conjuntos de sitios.
Las series se calcularon por divisibilidad de monomios.
También se probaron todas las parejas de sitios para $8\le n\le12$.
Se verificaron los ejemplos del §4 y la admisibilidad del §5 hasta $a=20$.

**Resultado candidato asistido por cómputo.**
Para $3\le n\le7$ toda serie pedida por PT para matroides se obtuvo con sitios admisibles.
Se consideran matroides sin lazos de rango tres con pesos positivos enteros de suma $n$.
La serie pedida es la del dual de la expansión.

El cálculo elige el número de puntos entre tres y $n$.
Usa todos los pesos positivos en orden no decreciente, suficiente por reetiquetado.
Enumera todas las colecciones de rectas propias de al menos tres puntos sin repetir parejas.
Para ello se agregan rectas en orden creciente de tamaño, desempatando lexicográficamente.
Se permite terminar en cualquier paso.
Cada pareja libre constituye una recta adicional.
Esto cubre toda simplificación de rango tres por unicidad de la recta de dos puntos.
Recíprocamente se obtienen matroides tomando como bases las ternas fuera de rectas.
En efecto, para intercambiar un elemento quedan dos puntos.
La otra base tiene algún punto fuera de su recta y permite el intercambio.

El programa calcula la serie por la fórmula de PT, §4.
La compara con las series obtenidas por el criterio de intervalos.
Los casos con etiquetas y pesos ordenados fueron respectivamente $1,6,38,396,8822$.
Dieron $1,3,9,22,55$ series distintas, todas admitidas.
