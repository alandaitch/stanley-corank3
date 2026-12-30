# Compresión por paridad en el tablero de un punto

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Usemos [Contacto y rectángulos](CONTACTO_Y_TRES_CAIDAS.md), CT, §2.
Fijemos enteros $k$ y $a\ge2$.
En cada matroide sin lazos de rango tres escojamos un punto $p$ de la simplificación.
Los pesos cuentan multiplicidades de las clases paralelas.
Trabajamos con los demás puntos.
Los rayos son las rectas por $p$ sin ese punto.
Las transversales son las rectas que evitan $p$, incluidas las de dos puntos.

Tomemos una sucesión con las siguientes propiedades.

- Cada transversal tiene masa a lo sumo $k+2$.
- Hay $O(1)$ puntos de trabajo de peso menor que $a$.
- La cantidad de puntos de trabajo de peso $a$ tiende a infinito.
- Fuera de cada rayo quedan al menos $e$ puntos de trabajo, con $e\to\infty$.

Tomemos $e$ igual al mínimo indicado.
Sea $n$ el número original de puntos de trabajo.
Sea $K$ la masa mínima exterior.
Cada peso de trabajo es a lo sumo $k+1$, tomando otro punto de otro rayo.
En particular $e\le K\le(k+1)e$.
El objetivo original de CT es el histograma
$$
 q=\sum_{\ell} T_\ell,\qquad
 T_\ell=\sum_{i=1}^{r-1}[u_i]\left[\sum_{j>i}u_j\right],
 \qquad [u]=1+t+\cdots+t^{u-1}.
$$
Aquí $\ell$ recorre las transversales de pesos $u_1,\ldots,u_r$.
Podemos ordenar los pesos de cada una como queramos.
Para una restricción a un punto usemos $T=0$.

En el tablero de CT cada rayo ocupa una franja de su masa.
La altura de cada franja es la masa total posterior.
Medimos las edades por pasos arriba o a la derecha hasta una marca alcanzable.
Realizar un histograma exige edades finitas y las cuentas indicadas en todos los índices.

**Proposición candidata CPP1 a mano.**
Tras pasar a una subsucesión se obtienen los siguientes datos.

1. Una restricción que conserva $p$ y todos los puntos de peso menor que $a$.
   Sea $G$ la masa actual de trabajo y $E$ la masa mínima exterior actual.
   Denotemos por $F_a$ las incidencias de puntos de peso $a$ en las transversales actuales.
   Entonces
   $$
                    E/\sqrt G\to\infty,\qquad F_a/G\to\infty .
   $$
2. El histograma $V$ pedido por CT en esa restricción.
   Se admite usar el tablero correspondiente o ajustar la masa de su mayor rayo.
   En el segundo caso, ese rayo va último y su masa tiende a infinito.
   Restamos $a(2a-1)$ de su masa solo para el tablero.
   Tanto $G,E$ como $V$ se calculan antes del ajuste.
3. Un objetivo $z$ entero no negativo para ese tablero, de suma igual al área.
   Para $d_j(v)=(j+1)v_0-v_j$ se tiene
   $$
   \begin{aligned}
     d_j(z)&=d_j(V) &&(0\le j<a),\\
     \|z-V\|_\infty&=O(G),\\
     z_j-V_j&=o(1+V_j) &&(j\ge0).
   \end{aligned}
   $$

Para realizar $q$ basta realizar $z$.
Cuando se ajusta la masa, pedimos además que los triángulos iniciales estén dentro del tablero.
Toda predecesora a distancia menor que $a$ de una marca debe estar dentro.
Esta condición solo se usará para asegurar las primeras $a-1$ filas sin marcas.
El orden de los demás rayos puede elegirse al realizar $z$.
La reducción no realiza por sí misma el histograma restante.

### Cuando $K$ es de orden $n$

Pasemos a una subsucesión con $K\asymp n$ o $K=o(n)$.
En el primer caso no hay reducción.
Tomemos $V=z=q$ y $E=K$.
Se tiene $G\asymp n$.
Cada punto pertenece al menos a $K/(k+2)$ transversales.
En efecto, por ellas cubre toda la masa exterior a su rayo.
La cantidad de puntos de peso $a$ tiende a infinito.
Resultan las dos divergencias y todas las demás propiedades.

## 2. Elección de centros cuando $K=o(n)$

Pongamos último un rayo $A$ de masa máxima.
Llamemos centros a sus puntos y $Q$ a los puntos de los demás rayos.
La masa de $Q$ es $K$.
Hay $n-O(K)$ centros.
En la base del tablero hay un rectángulo de ancho $K$.
Su altura es la masa de $A$.
Por encima queda el tablero de los rayos de $Q$.

Sigamos [Centros con dobles](CENTROS_CON_DOBLES.md), §2.
Cada transversal que pasa por un centro $x$ solo tiene ese centro.
Sea $u$ su peso y $b_\ell$ la masa de $\ell\cap Q$.
De cada una de esas transversales tomemos
$$
                   T_\ell=[u][b_\ell]+T_{\ell\cap Q}.
$$
El perfil del centro es
$$
                   P_x=[u]\sum_{\ell\ni x}[b_\ell].
$$
En esta suma solo intervienen transversales.
Las partes $b_\ell$ son positivas y suman $K$ porque las intersecciones particionan $Q$.
Tenemos $u+b_\ell\le k+2$.
Llamemos términos exteriores a las contribuciones de CT restringidas a $Q$.
Se incluyen las transversales sin centro.
Así $q$ es la suma de los perfiles y los términos exteriores.

Para $0\le j\le k+1$ hagamos que $q_j/K$ tenga límite finito o infinito.
Los índices con límite infinito forman un prefijo $0\le j<f$.
En efecto hay finitos tipos de rectángulos y cada uno tiene soporte inicial.
Además $q_{k+1}=0$, de modo que $f\le k+1$.
Se tiene $f\ge2a-1$.
Hay $n-O(K)-O(1)$ centros de peso al menos $a$.
En cada uno, salvo masa $O(1)$ de $Q$, las partes miden al menos $a$.
Esto se debe a que las menores solo contienen puntos de peso menor que $a$.
Quedan al menos $(K-O(1))/(k+2)$ partes grandes por tal centro.
Cada rectángulo correspondiente aporta al menos uno hasta el índice $2a-2$ inclusive.

Sea $n_a$ la cantidad original de puntos de trabajo de peso $a$.
Tomemos enteros $L\to\infty$ tan lentamente que, para $M=LK$,
$$
       L=o(K),\qquad M=o(n),\qquad L=o(n_a),\qquad
       q_j/M\to\infty\quad(0\le j<f).
$$
Basta elegir $L$ menor en orden que una lista finita de cantidades divergentes.
Retengamos todos los puntos de $Q$ y los centros indicados a continuación.

- Todos los de peso menor que $a$.
- Todos los que aporten en el índice $f$ mediante su perfil.
  Son $O(K)$ por la elección de $f$.
- Para cada $j<f$ tomemos $M$ rectángulos de $q$ que aporten en $j$.
  Existen porque los coeficientes de cada rectángulo están acotados.
  Retengamos los centros correspondientes si el rectángulo pertenece a su perfil.
- Retengamos al menos $M$ centros de peso $a$, o todos ellos si hay menos.
  Para este paso basta agregar a lo sumo $M$.
  Completemos hasta tener al menos $M$ centros en total.

Así hay entre $M$ y $O(M)$ centros retenidos.
La restricción conserva el rango tres porque conserva $p$ y puntos de dos rayos.
Una transversal permanece si su intersección contiene al menos dos puntos.
Las transversales actuales se obtienen así sin repetición, por las rectas determinadas por parejas.
En particular, la suma $V$ pedida por CT cumple
$$
  V=q-\sum_{x\ \mathrm{suprimido}}P_x,\qquad
  V_j\ge M\ (j<f),\qquad V_j=q_j\ (j\ge f).
$$
En la última igualdad usamos que un perfil sin aporte en $f$ tampoco aporta después.

El rayo $A$ restringido tiene masa entre $M$ y $O(M)$.
Es el mayor porque $K=o(M)$.
Tenemos $G\asymp M$, $E=K$ y $E/\sqrt G\to\infty$ porque $L=o(K)$.
Quedan por lo menos $\min(n_a,M)$ puntos de trabajo de peso $a$.
Cualquiera de ellos pertenece al menos a $K/(k+2)$ transversales actuales.
Por tanto
$$
                \frac{F_a}{M}\ge
                \frac{\min(n_a,M)}{(k+2)L}\longrightarrow\infty.
$$
Esto prueba la segunda divergencia.

## 3. Compresión sin redondeo

Consideremos los centros suprimidos de un mismo peso $u$.
Se tiene $a\le u\le k+1$.
Codifiquemos cada lista de partes mediante un vector entero no negativo
$$
             c=(c_1,\ldots,c_{k+1}),\qquad
             \sum_b b c_b=K,\qquad P_x=[u]\sum_b c_b[b].
$$
Aquí $c_b$ cuenta las partes de masa $b$.
Tenemos $c_b=0$ si $u+b-2\ge f$.
Además $\sum_{b<a}c_b$ está acotada por la cantidad de puntos menores de $Q$.
En efecto cada parte menor consume uno de esos puntos.

Si dos vectores distintos tienen las mismas paridades coordenada por coordenada, tomemos su promedio.
Reemplacemos ambos por dos copias del promedio.
La integridad y todas las restricciones anteriores se conservan.
También se conservan la suma de vectores y la suma de perfiles de ese peso.
La suma de los cuadrados de todas las coordenadas disminuye estrictamente.
Por tanto el procedimiento termina.
Al final quedan a lo sumo $2^{k+1}$ vectores distintos para cada peso.
No se exige que las nuevas listas provengan de la geometría.

Para cada peso y cada vector final agrupemos las copias idénticas en una sola banda.
Hay $O_k(1)$ bandas.
Cada copia es un rectángulo de ancho $K$ y altura $u$.
Dividámoslo en columnas con los anchos de la lista.
Empecemos por una parte de ancho al menos $a$.
Existe porque $K\to\infty$ y la cantidad de partes menores está acotada.
Fijemos el mismo orden en todas las copias de una banda.
Marquemos las esquinas superiores derechas de las columnas.

Apilemos las copias idénticas una sobre otra.
En cada banda aislada se realiza exactamente la suma de esos perfiles.
Los cortes coinciden, así que desde cada celda se alcanza primero su propia esquina.
Las edades son menores que $f$.
Además todos los triángulos iniciales quedan dentro de sus respectivas copias.
En efecto, la altura y el primer ancho son al menos $a$.
No necesitamos que los triángulos sean disjuntos.

## 4. Separación y nuevo objetivo

Apilemos todas las bandas desde abajo en cualquier orden.
Su altura total es la masa de los centros suprimidos.
Añadamos un separador de ancho $K$ y altura fija
$$
                             H_0=a(2a-1).
$$
Se toma esta altura de la masa de los centros retenidos.
Se dispone de ella porque $M\to\infty$.

Escribamos $K$ como suma de anchos $a$ y $a+1$.
Si $K=ca+r$ con $0\le r<a$, basta usar $r$ anchos $a+1$ cuando $c\ge r$.
En cada ancho $a$ apilemos cuadrados regulares de lado $a$.
Se marca su esquina superior derecha.
En cada ancho $a+1$ apilemos bloques de [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), §2, con $r=1$.
Estos tienen altura $2a-1$ y marcas en $(a-1,a-1)$ y $(a,2a-2)$.
Las dos alturas dividen $H_0$.
El separador tiene edad máxima a lo sumo $2a-2<f$.
Sus triángulos iniciales son internos y disjuntos.
Por tanto su déficit es cero en todos los índices $j<a$.

Consideremos una celda de la fila superior del separador.
Se alcanza la esquina de su bloque en a lo sumo $a$ pasos.
En el tablero superior exigimos que las primeras $a-1$ filas no contengan marcas.
Alcanzar desde esa fila cualquier marca de arriba cuesta al menos $a$ pasos.
Por ello salir hacia arriba nunca mejora un camino.
Las bandas y el separador pueden medirse antes de insertar el tablero superior.
Las celdas de arriba tampoco pueden usar las marcas de abajo.

Sea $\beta$ el histograma calculado conjuntamente en las bandas y el separador.
Tomemos $z=q-\beta$.
Por la altura total, $z$ suma el área del tablero retenido con el ajuste indicado.
Al unir bandas entre sí o con el separador, las edades solo pueden bajar.
Solo se alteran celdas a distancia menor que $f$ de una unión.
Hay $O_k(1)$ uniones de ancho $K$ y el separador tiene área $O(K)$.
En consecuencia
$$
         \|z-V\|_\infty=O(K),\qquad z_j=V_j\quad(j\ge f).
$$
Para $j<f$ tenemos $V_j\ge M$ y $K=o(M)$.
Así $z$ es no negativo desde cierto término.
También se cumplen las dos estimaciones pedidas sobre $z-V$.

Finalmente las cuentas de índices $j<a$ se suman sin error al unir las piezas.
Ningún camino de longitud menor que $a$ alcanza una marca de otra pieza.
Esto vale aunque haya solapamientos entre triángulos dentro de una misma banda.
El separador no aporta déficit y las bandas conservan exactamente la suma de perfiles suprimidos.
Resulta $d_j(z)=d_j(V)$ en esos índices.
Esto termina la prueba. $\square$

## 5. Control auxiliar

[Programa](control_compresion_por_paridad.py) y [registro](compresion_por_paridad.log).
Para cada $2\le a\le10$ usamos 220 centros y 34 puntos exteriores.
La masa exterior es $33a+1$.
Hay una transversal exterior de cuatro puntos.
Algunos centros agrupan parejas disjuntas sin repetir ninguna entre centros.
Se retiran cien centros y se ejecuta la construcción con $f=3a$.

Hubo 1205 promedios y se midieron 1 549 776 celdas.
Se calcularon los objetivos por la expresión simétrica de CT.
Se conservaron el área prevista, los déficits iniciales y las cuentas desde $f$.
El objetivo restante fue no negativo.
Saturar con marcas la primera fila superior permitida dejó todas las edades intactas.
Este control finito acompaña los apartados 3 y 4.
Las estimaciones asintóticas se justifican a mano.
