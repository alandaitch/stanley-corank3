# Rigidificación de las cancelaciones en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Candidato a mano. No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usá [Isometría de las masas](ISOMETRIA_MASAS.md), §§3–5.
Tomá una simplificación de rango tres con pesos positivos de suma $n$.
Sea $h$ el número requerido de sitios rotulados.
Permití coordenadas reales positivas, de suma $n$ en cada sitio.
Exigí el numerador matroidal completo, incluidas las $h$ copias de $t^n$.
Para exponentes reales, interpretá las identidades como funciones de $t>0$.

Elegí una cámara de órdenes estrictos cuya clausura contenga los sitios.
Usá las formas lineales de esa cámara, incluso en los empates.
Escribí $X$ para $n$ y las dos primeras coordenadas de cada sitio.
Llamá $m=m(X)$ a las $2h+1$ masas positivas y $d=d(X)$ a las $3h$ duraciones.
Aquí «positivas» describe el signo en el numerador.
La isometría $U$ envía $m$ a $(d,n)$.
Las masas $m$ determinan $X$ linealmente.

Elegí un emparejamiento de entradas $m_i$ con duraciones $d_j$ de igual valor.
Asigná a las entradas restantes la lista $w$.
Asigná a las salidas restantes la lista $y_0$, terminada en $n$.
Usá los datos matroidales de Isometría, §5.
Se admiten las cancelaciones previas entre rectas y puntos de ese apartado.

Llamá rígido al emparejamiento si $\ker(1-C)=0$ en Isometría, §4.
Equivale a que fijar las entradas restantes determine todos los sitios por ecuaciones lineales.
Esta definición ignora las desigualdades.

**Teorema.** Se puede llegar a un emparejamiento rígido por el siguiente procedimiento.

1. Desplazá los sitios continuamente manteniendo su numerador y el emparejamiento.
   Permití cambiar de cámara conservando todas las formas lineales $m,d$.
2. En el punto final, intercambiá parejas entre etiquetas de igual valor.
   Cada intercambio baja exactamente una dimensión del núcleo.
   La isometría reducida $V$ queda idéntica durante todo el procedimiento.

En particular, se conserva $VJ=K$ si valía inicialmente.
Con cancelaciones previas, usá aquí las matrices reducidas.
En ese caso, la igualdad puntual para los pesos dados no implica la identidad matricial.
El resultado no garantiza integridad de los sitios finales.
Tampoco exige integridad durante el desplazamiento.
El §6 explica qué sucede al fijar los órdenes originales.

## 2. Qué cruces pueden cambiar las formas

Trabajá en el espacio ambiente de $X$, antes de imponer el emparejamiento.
Considerá dos cámaras separadas por un único empate entre dos sitios.
En el lado inicial, permutá los ejes y nombrá los sitios para escribir
$$
 p=(a,b,c),\quad q=(A,B,C),\qquad a<A,\quad b>B,\quad c<C.
$$
Las dos últimas comparaciones son opuestas porque en la pared $b+c=B+C$.
En el primer orden, $a,A$ son consecutivas.

**Primer caso.** Existe un sitio $r$ con $r_1>A,r_2>B,r_3>c$.
Al cruzar la pared, las formas de $d$ se conservan.
En efecto, si $p,q$ compiten por un máximo del primer eje, $r$ supera ambos.
En el segundo eje, $q$ deja de competir por el máximo para $p$.
Ya lo superaba $r$.
En el tercer eje, $p$ empieza a competir por el máximo para $q$.
También allí lo supera $r$.
No cambian las demás comparaciones relevantes.

Para el numerador usá inclusión y exclusión con
$$
 G_X(t)=1-\sum_{\varnothing\ne I\subseteq P}(-1)^{|I|-1}
       \prod_{l=1}^3(1-t^{\min_{s\in I}s_l}).
$$
Aquí $P$ es la familia rotulada de sitios.
Solo puede cambiar el mínimo de una intersección que contenga a $p,q$.
Agregar o quitar $r$ no cambia sus mínimos en ninguna de las dos cámaras.
Esas intersecciones se cancelan por parejas.
Así la expansión con exponentes lineales es idéntica en ambas cámaras.

También se conservan las formas de $m$, como multiconjunto.
En efecto, para cada cámara vale
$$
 G_X(t)=\sum_i t^{n-m_i}-\sum_j t^{n-d_j}+h t^n.                      \tag{1}
$$
En un abierto esta igualdad identifica coeficientes por formas lineales.
Basta evitar los hiperplanos de coincidencia entre formas distintas.
Las potencias con exponentes distintos son linealmente independientes.
Como ya se conservaron $d$ y la expansión, se recuperan las mismas formas de $m$.

**Segundo caso.** No existe tal $r$.
Poné
$$
 R=\max\big(\{0\}\cup\{s_3:s_1>A,\ s_2>B\}\big).
$$
Se tiene $R<c$ por ausencia de empates en la cámara.
Además $d_3(q)=C-R$.
El vector $(a,B,R)$ corresponde a un ausente mínimo.
En efecto, ningún sitio lo supera estrictamente en los tres ejes.
Si lo hiciera, su primera coordenada superaría $A$, por consecutividad y porque $q_2=B$.
Esto contradice la definición de $R$.
Para los vecinos sirven respectivamente $p,q$ y, cuando $R>0$, un sitio que alcanza $R$.
Se usan los criterios por órdenes de Isometría, §3.
Por tanto una de las masas $m_i$ satisface
$$
 m_i-d_3(q)=n-a-B-R-(C-R)=A-a.                                       \tag{2}
$$
En este caso el cruce exige igualar una entrada y una duración previamente distintas.

## 3. Un cono que permite cambiar los órdenes

Elegí un punto genérico de la cámara inicial.
Para cada diferencia $m_i-d_j$ no idénticamente nula fijá su signo en ese punto.
Usá las formas de la cámara inicial para imponer estos signos en todo el espacio.
Exigí además positividad de las tres coordenadas de cada sitio.
Resulta un cono abierto convexo $\Omega$.
La configuración inicial pertenece a $\overline\Omega$ si elegimos bien el punto genérico.
Basta tomarlo suficientemente próximo a la configuración, preservando todos sus signos estrictos.

Las formas iniciales sirven en todo $\overline\Omega$.
En efecto, dentro de $\Omega$ se puede llegar a cualquier punto sin empates por orden.
Usá un camino poligonal que atraviese de a una las paredes de órdenes.
Esto es posible porque las intersecciones de paredes distintas tienen codimensión al menos dos.
Los empates se consideran en el espacio ambiente, sin ecuaciones de emparejamiento.
En el primer cruce, (2) excluye el segundo caso.
El primer caso conserva todas las formas, permitiendo reordenar la lista $m$.
Repetí el argumento en cada cruce.
Así las formas permanecen y vale (1).
Por continuidad vale (1) en la clausura.
Cada punto de la clausura pertenece a la clausura de alguna cámara recorrida.
En efecto, basta aproximarlo desde el interior sin empates y extraer una cámara constante.

## 4. Intercambio de parejas

Fijá las listas de entradas y salidas restantes.
Sea $H$ el espacio de las variaciones $u$ que conservan los datos y las parejas.
En particular $n(u)=0$.
Por Isometría, §§3–4, $H$ es linealmente isomorfo a $\ker(1-C)$.
En efecto, $m(u)$ determina $u$ y sus componentes no emparejadas valen cero.
Toda variación de las masas canceladas en ese núcleo conserva las salidas restantes.

Supongamos $m_i=d_j$ en la configuración elegida.
Supongamos además que $\ell=m_i-d_j$ no se anula idénticamente en $H$.
Entonces $m_i,d_j$ no son pareja ni pueden estar ambos asignados a datos fijos.

Añadí una posición izquierda por cada duración fija.
Añadí una posición derecha por cada entrada fija.
Las posiciones originales son las entradas a izquierda y las duraciones a derecha.
La salida $n$ se trata aparte.
El emparejamiento completado es una biyección $\pi$ de izquierda a derecha.
Cada posición añadida está emparejada con la etiqueta original que fija.

Poné $i'=\pi^{-1}(j)$ y $j'=\pi(i)$.
Intercambiá los destinos de $i,i'$.
Las parejas nuevas son $(i,j)$ y $(i',j')$.
Nunca emparejás dos posiciones añadidas porque alguna de $i,j$ tenía pareja original.
La configuración elegida satisface las nuevas ecuaciones.

Sea $H'$ el espacio de variaciones para las nuevas parejas.
Afirmamos que
$$
 H'=H\cap\ker\ell.                                                     \tag{3}
$$
La inclusión de derecha a izquierda es inmediata.
Para la inversa, tomá $u\in H$ con $\ell(u)\ne0$ y cualquier $v\in H'$.
Denotá por $L(u),D(u)$ las listas de variaciones izquierda y derecha.
Usá ceros en las posiciones añadidas y lo mismo para $v$.
Polarizá la isometría usando $n(u)=n(v)=0$.
Resulta
$$
 0=\langle L(u),L(v)\rangle-\langle D(u),D(v)\rangle
   =(L_i(u)-L_{i'}(u))(L_i(v)-L_{i'}(v)).
$$
En efecto, fuera de las dos parejas se cancelan los sumandos.
El primer factor vale $\ell(u)$ por las parejas anteriores.
Así $L_i(v)=L_{i'}(v)$ y $v$ respeta también las parejas anteriores.
Esto prueba (3).

La isometría reducida se conserva para todas las entradas restantes $w$.
En efecto, para cualquier $w$ el sistema anterior tiene solución por Isometría, §4.
Agregá un múltiplo de $u$ para imponer $\ell=0$.
No cambian las salidas restantes ni las parejas anteriores.
Quedan satisfechas también las parejas nuevas con los mismos datos.
Por unicidad de las salidas restantes se conserva $V$.
Este argumento lineal no necesita positividad ni órdenes.

## 5. Elección de un extremo

Intersecá $\overline\Omega$ con las ecuaciones de parejas y datos fijos.
El politopo resultante contiene la configuración inicial.
Es compacto porque cada sitio tiene coordenadas no negativas de suma fija $n$.
En todo el politopo vale el numerador prescrito por (1).

Ningún sitio puede tener una coordenada nula.
Tampoco pueden coincidir dos sitios.
En efecto, en la fórmula de inclusión y exclusión se omiten las cajas vacías.
Las cajas repetidas se cuentan una sola vez.
Cada caja distinta restante aporta uno al coeficiente de $t^n$.
Toda intersección de dos o más cajas distintas tiene suma de lados menor que $n$.
El coeficiente prescrito es $h$, lo que exige conservar todos los sitios.

Tomá un vértice del politopo y llegá por el segmento desde la configuración inicial.
Si $H\ne0$, alguna igualdad activa $m_i=d_j$ tiene diferencia no nula sobre $H$.
De lo contrario, cualquier dirección no nula de $H$ permitiría desplazarse en ambos sentidos.
En efecto, las coordenadas son positivas y todas las demás desigualdades inactivas son estrictas.
Esto contradice la elección del vértice.

Aplicá el intercambio del §4.
El vértice sigue satisfaciendo los datos y el nuevo núcleo es un subespacio del anterior.
Mientras queden direcciones no nulas, el mismo argumento proporciona otra igualdad activa.
Cada intercambio reduce exactamente una dimensión.
Se llega así a un emparejamiento rígido.
Por el §3 sirve alguna cámara cuya clausura contiene el vértice. $\square$

La prueba también da una restricción de búsqueda.
Para certificados reales basta recorrer emparejamientos con $1-C$ invertible.
Si los pesos son racionales, los sitios finales son racionales por eliminación lineal.
Queda abierta la cuestión de obtener coeficientes enteros en los pesos.

## 6. Obstáculo a la integridad de los vértices

La rigidez tampoco asegura integridad partiendo de sitios enteros.
Hay ejemplos donde todos los vértices del politopo del §5 son fraccionarios.
Lo mismo ocurre manteniendo los órdenes originales en lugar de los signos del §3.

Usá los siete sitios de [Coordenada libre](COORDENADA_LIBRE.md), §§2–3.
Tomá las rectas largas $045,135,234$.
Elegí $a_l=513-2^{l+1}$ para $0\le l\le5$ y $c=1712$.
Entonces $n=2952$ tiene representación única.
En efecto, $5\cdot511<2952<7\cdot449$ fuerza seis sumandos.
Las seis potencias correspondientes suman $126$, con seis unos binarios.
No pudieron agruparse dos potencias iguales.

Conservá la notación cíclica $j=i+1,k=i+2$ módulo tres.
Poné $v_i=a_i$, $w_i=a_{3+i}$, $u_i=v_j$, $z_i=u_i+w_i$, $A_i=z_i+v_k$.
El sitio central es $(z_0,z_1,z_2)$.
Los demás, en el orden de coordenadas $(i,j,k)$, son
$$
 Q_i=(A_i,x_{ij},x_{ik})=(A_i,c-z_i,n-c-v_k),\qquad
 P_i=(u_i,y_{ij},y_{ik})=(v_j,n-c-v_j+w_j,c-w_j).
$$
El intervalo de Coordenada libre es $1511\le c\le1932$.
En su interior se cumple
$$
 u_l<x_{il}<z_l<y_{il}<A_l\qquad(i\ne l).
$$
Las duraciones de los sitios en las cámaras correspondientes son

| Sitio | Eje $i$ | Eje $j$ | Eje $k$ |
|---|---|---|---|
| Central | $z_i-u_i$ | $z_j-u_j$ | $z_k-u_k$ |
| $Q_i$ | $A_i-z_i$ | $x_{ij}$ | $x_{ik}$ |
| $P_i$ | $u_i$ | $y_{ij}-x_{kj}$ | $y_{ik}-x_{jk}$ |

En efecto, para el centro en el eje $i$ sirve $P_i$.
Para $Q_i$ en el eje $i$ sirve el centro.
Nadie supera $A_i$, así que las otras dos duraciones de $Q_i$ son sus coordenadas.
Para $P_i$ en el eje $j$ sirve $Q_k$.
Entre quienes superan $u_i,y_{ik}$ en los ejes respectivos, solamente $P_j$ podría también servir.
Tiene coordenada $u_j<x_{kj}$ en ese eje.
El argumento del eje $k$ es simétrico.

Emparejá las seis duraciones variables $x_{il}$ con las masas correspondientes de Coordenada libre, §3.
Las demás entradas corresponden a rectas y las demás duraciones a puntos.
Estas formas y parejas sirven en todo el intervalo.
El cálculo de aquella nota es una identidad de formas bajo las desigualdades indicadas.
También vale al variar los pesos en un abierto alrededor del ejemplo.
Así $VJ=K$.

La libertad de las ecuaciones es exactamente una dimensión.
Para verlo fijá solamente las salidas no emparejadas, incluido $n$.
La tabla fija $u_i,z_i,A_i$ y las diferencias $y_{ij}-x_{kj},y_{ik}-x_{jk}$.
La suma de las coordenadas de cada $Q_i$ fija $x_{ij}+x_{ik}$.
La suma para cada $P_i$ fija $x_{kj}+x_{jk}$.
Estas seis parejas forman un ciclo de longitud seis sobre las incógnitas $x_{il}$.
Sus variaciones alternan de signo, luego queda a lo sumo una dimensión.
Variar $c$ en el ejemplo da efectivamente esa dimensión.

**Órdenes fijos.**
Los empates entre las dos $x$ del mismo eje ocurren en $2c=n+w_i$.
Los empates entre las dos $y$ ocurren en $2c=n+w_i+w_j-v_j$.
Recorré los tres índices.
Los dos valores vecinos de $2\cdot1712$ son $3421,3433$.
Por tanto la clausura de los órdenes originales da
$$
 3421/2\le c\le3433/2.
$$

**Signos fijos del §3.**
Cerca de $1712$, las únicas coincidencias variables posibles son entre dos masas $x_{il}$.
En efecto, para $1700\le c\le1720$ todas están entre $680$ y $770$.
Los pesos no superan $511$ y las masas de recta superan $890$.
Las coincidencias entre masas de pendientes opuestas ocurren en $2c=n+z_i-v_l$.
Acá $i,l$ son independientes.
Los valores de $2c$ forman la lista
$$
 3401,\ 3403,\ 3407,\ 3427,\ 3429,\ 3433,\ 3447,\ 3449,\ 3453.
$$
El politopo del §5 es entonces
$$
 3407/2\le c\le3427/2.
$$
En ambos politopos los dos extremos tienen coordenadas semienteras no enteras.
El §5 rigidifica ambos extremos del politopo de signos.
Esas fórmulas rígidas no pueden tener todos los coeficientes enteros.

**Cambiando signos y órdenes.**
Este ejemplo admite otro desplazamiento hasta $c=1511$ por el intervalo completo.
Allí $x_{01}=u_1$.
Intercambiá la pareja de la entrada $x_{01}$ con la asignación de la duración $u_1$.
El intercambio rigidifica por el §4 porque $x_{01}$ varía y $u_1$ queda fijo.
Además impone $c=z_0+u_1$.
Esta última fórmula sí da coeficientes enteros para todos los sitios.
El ejemplo no descarta la existencia general de algún desplazamiento con ese resultado.

## 7. Control finito

El [programa](control_rigidificacion.py) produjo este [registro](rigidificacion.log).
Usá Python 3.12 con SymPy 1.14 y aserciones activas.

~~~sh
python3 -B control_rigidificacion.py
~~~

Tomamos todos los conjuntos de dos a cuatro sitios enteros de suma diez.
Conservamos los que tenían exactamente un empate.
Fijamos las etiquetas de los sitios por orden lexicográfico.
Contamos una vez cada terna de órdenes débiles para esas etiquetas.
Resultaron 3, 36 y 471 paredes, respectivamente.
En 72 paredes se aplicó el primer caso del §2.
Se verificó la invariancia de las dos listas de formas.
En las demás verificamos la identidad (2) desde ambos lados.

Para el §6 calculamos los intervalos por todas las comparaciones de órdenes y signos.
Verificamos las formas en cada intervalo abierto entre semienteros consecutivos desde 1511 hasta 1932.
Toda comparación de coordenadas tiene pendiente entera de valor absoluto a lo sumo dos.
Además calculamos las isometrías reducidas antes y después de tres intercambios.
Los tres intercambios conservan $V$ y reducen la dimensión de uno a cero.
En ambos extremos del politopo de signos el denominador común mínimo es dos.
Con $c=1511$ el denominador es uno.
Los controles no intervienen en las pruebas.
