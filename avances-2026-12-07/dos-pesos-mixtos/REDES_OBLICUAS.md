# Redes oblicuas y defecto cuadrático de una partición convexa

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio sin regla de contacto

Sea $T_n$ el triángulo real de coordenadas no negativas de suma $n$, con $n\ge3$ entero.
Tome una partición finita en polígonos convexos de área positiva con vértices enteros.
Incluya como vértices todos los extremos de lados.
Divida los lados en aristas en todos los vértices que contienen.
Admitimos ángulos llanos y vértices enteros adicionales en los lados.
El borde será siempre el de $T_n$.

Para una cara $F$, una arista $e$ o un vértice defina su etiqueta $b$ por los mínimos de sus vértices en las tres coordenadas.
Su masa es $n-|b|$, donde $|b|$ suma las coordenadas.
Escribimos $m_F$ y $d_e$ para las masas de caras y aristas.
En todas las sumas de aristas se omiten las contenidas en el borde.
Se admiten tanto aristas oblicuas como aristas que unan dos puntos del borde.

Sea $S$ el conjunto de los vértices interiores, llamados sitios.
Sea $\Gamma$ el ideal de orden de todos los divisores de los monomios $X^{v-(1,1,1)}$ con $v\in S$.
Admitimos $S$ y $\Gamma$ vacíos.

**Teorema candidato a mano.**
Siempre se tiene
$$
             \sum_F m_F-\sum_e d_e=n,\qquad
             \sum_F m_F^2-\sum_e d_e^2\ge n^2.                         \tag{1}
$$
Son equivalentes las tres condiciones siguientes.

1. Hay igualdad en la segunda fórmula de (1).
2. Para cada sitio $v$ y cada coordenada $i$ hay una arista desde $v$ que baja $i$ y no baja ninguna otra coordenada.
3. La serie de $\Gamma$ satisface
$$
 (1-t)^3 H_\Gamma(t)=1-\sum_F t^{n-m_F}+\sum_e t^{n-d_e}-|S|t^n.       \tag{2}
$$

La condición 2 da, además, la identidad multigraduada del §4.
Cualquier conjunto de sitios admite una partición que verifica 2.
Bastan a lo sumo $3|S|$ aristas fuera del borde, sin incluir vértices interiores nuevos.

**Aplicación.**
Para un matroide simple de rango tres con pesos enteros positivos $a_p$ de suma $n$, sean $f_p$ el número de rectas por $p$ y $w_L$ la masa de la recta $L$.
La conjetura de Stanley para el dual de la expansión equivale a la existencia de una partición convexa cualquiera como arriba con
$$
          \sum_F t^{m_F}-\sum_e t^{d_e}
                =\sum_L t^{w_L}-\sum_p(f_p-1)t^{a_p}.                   \tag{3}
$$
En particular se permiten cancelaciones completas entre las listas de caras y aristas.
Cada pareja de puntos pertenece a una única recta, así que (3) implica la igualdad cuadrática.
En $t=1$, Euler da $1-|S|$ a la izquierda.
Por tanto (2) da la serie matroidal por [Abanicos, §5](ABANICOS_FERRERS.md).
La recíproca resulta de la construcción del §5 de esta nota aplicada a los maximales de un certificado.
Se puede trabajar con tres variables por Abanicos, §1.
La existencia de particiones con (3) para pesos e incidencias arbitrarios queda abierta.

A diferencia de una construcción que fija la partición a partir de los sitios, aquí se puede empezar por una lista de caras y sus contactos.
La identidad (3) impone por sí sola la condición geométrica 2.
El argumento usa los descensos de [Ciclos](CICLOS_CANONICOS.md) y la característica de Euler relativa de Abanicos.
La prueba no necesita los dos criterios de ciclos.

## 2. Conteo del defecto

Para $u$ entero no negativo tome el subcomplejo $K(u)$ de las celdas cuyos vértices dominan a $u$ coordenada a coordenada.
Sea $\chi(u)$ su característica de Euler menos la del subcomplejo sobre el borde.
Vale
$$
 \chi(u)=\sum_{v\in S}\mathbf1_{v\ge u}
             -\sum_e\mathbf1_{b(e)\ge u}
             +\sum_F\mathbf1_{b(F)\ge u}.                              \tag{4}
$$
Se tiene $\chi(0)=1$.

El grafo de $K(u)$ no encierra huecos en el subcomplejo.
En efecto cualquier ciclo simple está en la región convexa de puntos que dominan a $u$ y su interior también.
Todas las caras encerradas pertenecen a $K(u)$.
Así la característica absoluta es el número de componentes, incluso para el complejo vacío.

Si solo se pide $x_i\ge s>0$, el subcomplejo es conexo cuando no es vacío.
Desde todo vértice interior se llega al borde por un camino en que no baja $x_i$.
En efecto los ángulos entre aristas consecutivas son a lo sumo llanos por convexidad.
Si todas las aristas tuvieran incremento no positivo y el hueco angular hacia el crecimiento fuese llano, las dos aristas que lo delimitan tendrían incremento cero.
En este último caso se puede recorrer la cadena de aristas en la recta de nivel hasta alcanzar el borde o un extremo de la cadena.
En un extremo interior tiene que haber crecimiento, pues el mismo caso llano exigiría dos aristas opuestas de nivel constante.
Repita hasta alcanzar el borde, lo que sucede por finitud.
La parte admitida del borde es un camino, posiblemente un solo vértice.
Por tanto $\chi(s e_i)=0$, donde $e_i$ es el vector unitario.

Si se piden $x_i\ge s>0$ y $x_j\ge t>0$ para $i\ne j$, el borde admitido consiste en vértices consecutivos del lado de la coordenada restante y las aristas entre ellos.
Puede estar vacío.
Por ello $\chi(s e_i+t e_j)$ cuenta las componentes que no tocan el borde.

Sumando (4) en los filtros de un eje con pesos uno y luego con pesos $2s-1$ obtenemos, para cada $i$ y $k=1,2$,
$$
       \sum_{v\in S}v_i^k-\sum_e b(e)_i^k+\sum_F b(F)_i^k=0 .
$$
La suma de las identidades lineales y $\chi(0)=1$ dan la primera igualdad de (1).
Al desarrollar los cuadrados, los términos cruzados se cuentan por los filtros de dos ejes.
En detalle,
$$
 \begin{aligned}
  2\sum_{i<j}\sum_{s,t\ge1}\chi(s e_i+t e_j)
    &= |S|n^2-\sum_e(n-d_e)^2+\sum_F(n-m_F)^2\\
    &= \sum_F m_F^2-\sum_e d_e^2-n^2.                                  \tag{5}
 \end{aligned}
$$
Esto prueba la desigualdad.

Si falta el descenso del sitio $v$ por la coordenada restante, en el filtro con $s=v_i,t=v_j$ el sitio está aislado.
Su componente no toca el borde.
Recíprocamente, si se tienen todos los descensos, en cada filtro de dos ejes se puede bajar por el tercero hasta el borde.
Así la igualdad equivale a 2.

## 3. Tres cotas positivas

Suponga 2.
Desde cada sitio $v$ fije tres caminos por descensos sucesivos, uno en cada coordenada, hasta alcanzar el borde.
Los otros dos valores no bajan, de modo que el extremo está en el interior relativo del lado correspondiente.
Dos caminos de un mismo sitio solo se encuentran en el origen, por la variación de sus coordenadas.

Sean $v,w$ dos sitios distintos.
Intercámbielos y nombre las coordenadas de modo que
$$
                w_j>v_j,\qquad w_i\le v_i,\qquad w_k\le v_k .
$$
Esto es posible por la igualdad de las sumas.
Los caminos desde $v$ por $i,k$ forman un arco simple entre los lados $i,k$.
En todo el arco se tiene $x_j\ge v_j$.
La componente que contiene a la esquina $n e_j$ incluye toda la región interior con $x_i<v_i,x_k<v_k$.
En efecto esta región es convexa, se aproxima a esa esquina y no toca el arco, ya que en cada rama una de las dos coordenadas es al menos su valor en $v$.
Por clausura, $w$ pertenece a esa componente o al arco.
El lado $x_j=0$ pertenece a la otra componente.
El camino desde $w$ por $j$ debe encontrar el arco.
La primera intersección es un vértice de la partición, admitiendo $w$ mismo.

Hasta el encuentro, el camino de $w$ conserva $x_i\ge w_i,x_k\ge w_k$ y $x_j\ge v_j$.
El tramo desde $v$ al mismo encuentro también conserva esas tres cotas, pues cada coordenada es monótona en la rama usada.
Así hay un camino en el filtro del mínimo de $v,w$.
Todo filtro no vacío de tres cotas positivas es conexo y no toca el borde.

## 4. Serie

De los §§2 y 3 se obtiene
$$
       \chi(u)=\mathbf1_{u=0}
          +\mathbf1_{\{u>0,\ X^{u-(1,1,1)}\in\Gamma\}},
$$
donde $u>0$ pide tres coordenadas positivas.
Aplique a ambos lados la diferencia
$$
       Df(b)=\sum_{J\subseteq\{1,2,3\}}(-1)^{|J|}
                          f\left(b+\sum_{i\in J}e_i\right).
$$
En (4) cada indicadora de caja deja una sola unidad en su etiqueta.
Multiplique por $X^b$ y sume sobre $b\ge0$.
El término de $\Gamma$ aporta $\prod_i(X_i-1)H_\Gamma(X)$.
Así
$$
 \prod_i(1-X_i)H_\Gamma(X)=
      1-\sum_F X^{b(F)}+\sum_e X^{b(e)}-\sum_{v\in S}X^v .
$$
La especialización da (2).
Recíprocamente, si se cumple (2), se anulan en uno el numerador y sus dos primeras derivadas.
La sustitución $t\mapsto1/t$ y multiplicación por $t^n$ dan la igualdad en (1), usando el operador $(t\,d/dt)^2$.

## 5. Una red de a lo sumo tres aristas por sitio

La idea de elegir el vecino más próximo en tres sectores alternos es la del [grafo medio theta de seis sectores y la triangulación de Delaunay triangular](https://cs.uwaterloo.ca/~alubiw/CS763/CS763-Lecture18.pdf).
Damos el argumento para las igualdades de coordenadas y las salidas al borde.

Fije cualquier orden total de los sitios, el mismo para todas las elecciones.
Desde $v$ y para cada eje $i$, entre los otros sitios $p$ con $p_j\ge v_j,p_k\ge v_k$ tome uno de mayor $p_i$.
Desempate por el orden fijado.
Si no existe ninguno, tome como $p$ el punto de borde que pasa todo $v_i$ a la coordenada siguiente en orden cíclico.
Una $v$ con $p$ por un segmento.
Cuente una sola vez los segmentos idénticos.

No hay un sitio en el interior relativo de tal segmento.
Sería un candidato mejor para el origen.
Dos segmentos que compartan un extremo y también un punto interior relativo coinciden.
En efecto son colineales y el otro extremo del más corto quedaría en el interior del más largo.
Si ese extremo fuese de borde tampoco podría ser intermedio, pues cada segmento sale de un punto interior.
Suponga pues que los cuatro extremos son distintos y que un punto $x$ estuviera en los interiores relativos de los segmentos de $v$ a $p$ y de $w$ a $q$.

- Si los dos descienden por $i$, cualquier extremo final que sea sitio es candidato para ambos.
  En efecto, en las otras coordenadas domina a $x$, que domina a los orígenes en esas dos coordenadas.
  Si hay un extremo final interior, los dos extremos finales coinciden por la regla común de desempate.
  Los segmentos con ese extremo que se superponen deben ser idénticos, pues no hay sitios intermedios.
  Si ambos extremos finales están en el borde, son salidas paralelas y la misma conclusión vale por la ausencia de sitios intermedios.
- Si los descensos son por $i,j$ respectivamente, intercámbielos de modo que $v_k\ge w_k$ en la coordenada restante.
  Entonces $v_i>x_i\ge w_i$ y $v_j\le x_j<w_j$.
  Así $v$ era candidato para $w$ y $q_j\ge v_j>0$.
  Luego $q$ es sitio.
  Como $q_k\ge x_k\ge v_k$, ese sitio sería candidato para $v$ con $q_i\ge x_i>p_i$.
  Esto es imposible.

Agregue el contorno de $T_n$ dividido en los extremos de salidas y las tres esquinas.
Si no hay sitios sirve el triángulo único.
En otro caso, desde cada sitio los tres caminos por descensos llegan al borde y son disjuntos salvo en el sitio.
Así el grafo con el contorno permanece conexo tras suprimir cualquier vértice.
En efecto desde cada sitio restante al menos uno de sus caminos queda intacto y la parte restante del contorno sigue conexa.
Por tanto cada región interior está delimitada por un ciclo simple.

Los tres sectores de descenso son sectores cerrados de sesenta grados, cuyos ejes están separados por ciento veinte grados.
Con un segmento en cada sector ningún hueco angular consecutivo supera ciento ochenta grados.
Los ángulos de las regiones en el contorno tampoco superan ese valor.
Todas las regiones son convexas y se verifica 2.
Esto termina la construcción y la prueba del teorema. $\square$

## 6. Datos ilustrativos

El [control](control_redes_oblicuas.py) se ejecuta con Python 3.10 o posterior.
El [registro](redes_oblicuas.log) contiene dos grupos de datos.

- Para cada masa de tres a seis se recorrieron todos los conjuntos de sitios, incluso el vacío.
  Se usó un orden de desempate por conjunto en el §5.
  Se recorrieron las caras por el orden angular de las aristas en cada vértice.
  Las 1098 redes dieron defecto cero.
- Para cada masa de tres a doce se generaron 200 particiones por cortes sucesivos con extremos enteros en el contorno de la pieza cortada.
  Se admiten repeticiones.
  Se conservan como vértices las esquinas de todas las piezas finales.
  Se informa la masa, el número de ensayos, cuántos dieron defecto cero y el mayor defecto de (5).

En ambos grupos se cuentan las componentes por recorrido de los subgrafos.
Se controlan (1), (5), la equivalencia con la regla de descensos y la identidad multigraduada cuando corresponde, comparando con el recuento por divisores.
Los datos no intervienen en la prueba.
