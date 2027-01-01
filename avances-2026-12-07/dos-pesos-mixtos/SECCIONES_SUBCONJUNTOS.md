# Subconjuntos y tramos en secciones impuras

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Use la notación de [Secciones impuras](SECCIONES_IMPURAS.md), §§1–3.
Escriba $w(U)=\sum_{v\in U}a_v$ y $n=w(E)$ para el conjunto de puntos $E$.
En un eje fijo, cada espesor cuenta las secciones consecutivas iguales.
Es representable si es suma de pesos con posibles repeticiones.
Un sitio es una terna de exponentes maximales aumentados en uno.

**Resultados candidatos a mano.**
Suponga que $n$ tiene representación única como suma de pesos con posibles repeticiones.
Tome un certificado con todos los espesores representables en un mismo eje.
Por la necesidad de [Secciones impuras](SECCIONES_IMPURAS.md), §§4–6, se recupera una construcción por filas.
Cada centro inserta un punto y su peso es el espesor.
Cada hueco tiene la masa de un grupo real o de una edad positiva.

- Cada sitio da una partición de $E$ en tres conjuntos no vacíos.
  Las masas de esos conjuntos son las tres coordenadas.
- La transición a una fila impura se separa en tramos.
  Tras una asignación de huecos especiales, cada tramo resuelve sus propias ventanas.
- Si la fila anterior es pura, las posibles herencias se restringen por componentes conexas.
- Para la perturbación de [Secciones puras](SECCIONES_PURAS.md), §5, el certificado desciende.
  Se conservan los centros, sus filas y la condición de los huecos con edades.
  Algunas esquinas heredadas pueden desaparecer.

La hipótesis de los espesores no es automática.
La [revisión de Secciones impuras](REVISION_SECCIONES_IMPURAS.md) da ejemplos sobre un eje fijado.
Nada de lo anterior demuestra que siempre exista un certificado así.

## 2. Extremos de los intervalos

En una fila con conjunto anterior $S$ y masa $M=w(S)$, escriba
$$
 q_l=M-y_l,\qquad \delta_l=q_l-x_l,\qquad u_l=q_l-x_{l-1}.
$$
Se usan los intervalos $[x_l,q_l]$ y los extremos auxiliares $[0,0],[M,M]$.
Llamaremos puntuales a los intervalos de longitud cero.
Los interiores puntuales son las esquinas nuevas.
Las otras esquinas heredan un intervalo de la fila anterior.

Cada hueco $u_l$ es la masa de un subconjunto $U_l\subseteq S$.
Para los grupos reales use los rayos de la contracción sobre $S$.
Para cada edad positiva use los centros desde el nacimiento hasta la fila anterior inclusive.
Esto da las etiquetas de todos los huecos, contando repeticiones.

**Afirmación.** Cada intervalo es $[w(X_l),w(Q_l)]$ con $X_l\subseteq Q_l\subseteq S$.
La diferencia $Q_l\setminus X_l$ es el conjunto de centros de su edad.
Además,
$$
 Q_l=X_{l-1}\sqcup U_l.                                                \tag{1}
$$

Proceda por inducción en las filas.
Los extremos auxiliares corresponden al vacío y a $S$.
Las esquinas heredadas ya tienen ambos conjuntos.
En efecto, si $p$ es el centro anterior, se conserva $X_l$.
Al extremo derecho anterior se añade $p$, que aún no pertenecía al conjunto.

Divida la fila en tramos separados por esas esquinas heredadas.
Cada tramo empieza en el extremo izquierdo del intervalo inicial.
Termina en el extremo derecho del intervalo final.
Dentro solo hay cortes puntuales.
Para la primera fila hay un único tramo.
Si $X$ corresponde al comienzo y $Q$ al final, se tiene
$$
 w(X)+\sum_{l\text{ del tramo}}u_l=w(Q).
$$
Al agregar $w(E\setminus Q)$ queda una representación de $n$.
La unicidad obliga a que $X$ y los $U_l$ particionen $Q$.
Los prefijos dan los conjuntos de todos los cortes puntuales y prueban (1).

Cada sitio nace en una esquina nueva.
Los conjuntos de sus coordenadas son
$$
 E\setminus S,\qquad X_l,\qquad S\setminus X_l.
$$
Son no vacíos porque cada anchura es positiva.
Esto prueba la afirmación sobre los sitios.

## 3. Criterio de transición por tramos

Fije la fila anterior con centro $p$ y la próxima con centro $v$.
Ponga $S$ para el conjunto anterior a $v$, que incluye $p$.
Seleccione las $r$ esquinas anteriores que desea heredar, en orden.
En la fila de $v$ escriba sus intervalos como
$$
 [w(X_i),w(Q_i)],\qquad C_i=Q_i\setminus X_i\quad (1\le i\le r).
$$
Se obtienen sumando $a_p$ al extremo derecho anterior.
Cada $C_i$ contiene a $p$, cada $X_i$ lo excluye.
Agregue los auxiliares $X_0=Q_0=\varnothing$, $X_{r+1}=Q_{r+1}=S$.
Ponga $C_0=C_{r+1}=\varnothing$.

Los huecos con $p$ son el grupo real $H$ que lo contiene y las copias $C_1,\ldots,C_r$.
Llame ordinarios a los demás grupos reales.
Los siguientes pasos son necesarios y suficientes para la transición.

1. Para cada tramo $i=1,\ldots,r+1$, exija $X_{i-1}\subseteq Q_i$.
   Ponga $D_i=Q_i\setminus X_{i-1}$.
2. Asigne biyectivamente los $r+1$ huecos con $p$ a los tramos.
   El asignado $G_i$ debe satisfacer $G_i\subseteq D_i$.
   Exija que $D_i\setminus G_i$ sea unión de grupos ordinarios completos.
3. En cada tramo ordene $G_i$ y sus grupos ordinarios.
   El primer hueco debe superar en masa a $C_{i-1}$.
   El último debe superar a $C_i$.
   Si hay un solo hueco, se aplican ambas comparaciones.
4. Desde $w(X_{i-1})$ sume los huecos del tramo.
   Cada suma parcial propia no vacía da un corte puntual.
   Cubra con esos cortes las ventanas de las esquinas anteriores intermedias.
   Son las esquinas entre las dos seleccionadas que limitan el tramo.
   Cada ventana se obtiene extendiendo $a_p$ a la derecha el intervalo anterior.

**Necesidad.** Por el §2, los huecos del tramo particionan $D_i$.
Como $p\in D_i$, hay exactamente un hueco con $p$ por tramo.
Las comparaciones extremas garantizan el aumento estricto de ambos extremos de los intervalos.

Una esquina anterior no seleccionada no puede quedar cubierta por otra heredada.
Sus dos extremos extendidos están estrictamente ordenados respecto de los de cada heredada.
Un corte puntual de un tramo anterior queda a la izquierda de su ventana.
En efecto, queda antes de $w(X_{i-1})$.
Uno de un tramo posterior queda después de $w(Q_i)$.
Por tanto solo sirven cortes del mismo tramo.

**Suficiencia.** Escriba $\mathbf 1_T$ para el vector indicador de un conjunto $T$.
Por telescopaje,
$$
 \sum_{i=1}^{r+1}\mathbf 1_{D_i}
 =\mathbf 1_S+\sum_{i=1}^r\mathbf 1_{C_i}.
$$
Al quitar los $G_i$, queda $\mathbf 1_{S\setminus H}$.
Así los restos particionan todos los grupos ordinarios, sin repetir ninguno.
Los huecos del tramo van desde $w(X_{i-1})$ hasta $w(Q_i)$.
El paso 3 da el orden estricto de ambos extremos.
El paso 4 da las ventanas restantes.
Hay tantas esquinas nuevas como grupos reales menos uno.
Hay al menos dos grupos reales porque $S$ ya tiene rango tres.
Se cumplen todas las condiciones de [Secciones impuras](SECCIONES_IMPURAS.md), §2, y su balance (3).

Esta suficiencia vale también sin unicidad, partiendo de las etiquetas indicadas.
No exige seguir un mismo orden de grupos entre tramos distintos.

## 4. Primera fila impura

Suponga pura la fila de $p$.
Sobre el conjunto $S\setminus\{p\}$ considere dos particiones.
La primera consta de los grupos reales por $p$.
La segunda usa los grupos por $v$, restringidos al mismo conjunto y descartando vacíos.
Forme un grafo bipartito con estas dos familias de grupos como vértices.
Cada punto es una arista que une los grupos que lo contienen.

Para toda esquina heredada, el prefijo anterior debe reunir componentes completas del grafo.
En particular, si hay $c$ componentes, $r\le c-1$.

En efecto, antes todos los cortes eran puntuales.
Para este apartado use $Y_i=X_i$ si $0\le i\le r$.
Ponga $Y_{r+1}=S\setminus\{p\}$.
Así $Q_i=Y_i\sqcup\{p\}$ para $1\le i\le r+1$.
Por el §3 los $Y_i$ crecen por inclusión.
Cada diferencia $Y_i\setminus Y_{i-1}$ reúne grupos de la segunda partición.
Esto incluye $H\setminus\{p\}$ en el tramo asignado a $H$.
Cada $Y_i$ es también prefijo de grupos de la primera partición.
Ser unión de grupos de ambas particiones equivale a reunir componentes completas.
Las diferencias son no vacías por el orden estricto de los cortes anteriores.

Si existe algún punto anterior sobre la recta $pv$, sus puntos anteriores forman una componente.
En ambos lados se agrupan exactamente entre sí.
Si el resto es conexo y no vacío, solo cabe una herencia.
Debe separar ese grupo común de todo el resto, en un extremo del orden anterior.
Los pasos 3 y 4 del §3 aún pueden impedir la transición.

## 5. Descenso que conserva las filas

Parta de pesos originales $a_v$ y levántelos según [Secciones puras](SECCIONES_PURAS.md), §5.
Numere los $s$ puntos desde cero.
Use $L=n2^s$ y $a'_v=La_v+2^s-2^v$.
La masa total levantada tiene representación única.
Para cada subconjunto $T$, su masa original es $\lfloor w'(T)/L\rfloor$.
Esto conserva débilmente todas las comparaciones de masas de subconjuntos.

Suponga que arriba hay un certificado con los espesores representables sobre un eje.
El §2 permite aplicar el descenso a todos sus extremos y huecos.
Conserve las etiquetas y reemplace sus masas por las originales.
Las identidades entre conjuntos, incluida (1), conservan edades y huecos.
Cada ventana compara masas de subconjuntos porque agrega un centro aún ausente.
Se conserva, pues, la cobertura de las ventanas.
Las coordenadas $x_l,y_l$ interiores siguen positivas.
En efecto, corresponden a $X_l$ y $S\setminus Q_l$, ambos no vacíos.

Queda el posible empate en
$$
 u_l\ge\max(\delta_{l-1},\delta_l).
$$
Si $u_l=\delta_l$, se tiene $x_{l-1}=x_l$.
La esquina $l$ queda dominada por la anterior.
Bórrela junto con $u_l$.
El hueco siguiente no cambia porque usa la misma coordenada izquierda.
Si $u_l=\delta_{l-1}$, entonces $y_{l-1}=y_l$.
Borre la esquina $l-1$ dominada por la siguiente, junto con $u_l$.
El hueco anterior no cambia.
Los extremos auxiliares no intervienen por la positividad de las coordenadas interiores.

Cada borrado cancela un hueco y una edad de la misma masa.
Por tanto se conserva el balance (3) de [Secciones impuras](SECCIONES_IMPURAS.md).
Las etiquetas de esas dos masas pueden diferir después del descenso.
Solo se exige el balance numérico.
Los huecos siguen positivos y nunca se elimina una esquina nueva.

Los borrados conservan los rectángulos reunidos de cada fila.
Así conservan la inclusión de secciones, equivalente a cubrir las ventanas.
Una esquina superviviente de edad positiva sigue siendo esquina en la fila anterior.
En efecto, allí estaba antes de borrar.
Si allí quedara estrictamente dominada, también lo estaría en la fila actual por inclusión.
Las coincidencias se reducen a una copia.
Se recuperan todas las condiciones geométricas estrictas.
La construcción de [Secciones impuras](SECCIONES_IMPURAS.md), §3, da el certificado descendido.
Cada fila conserva alguna esquina nueva y, por tanto, su espesor correspondiente.

Para una simplificación fija son equivalentes las dos afirmaciones siguientes.

- Para todos los pesos hay algún certificado con los espesores representables sobre un eje.
- Para todos los pesos funciona la construcción por filas con edades de [Secciones impuras](SECCIONES_IMPURAS.md).

La primera implica la segunda aplicando el descenso a los pesos levantados.
La recíproca se obtiene porque los espesores de la construcción son pesos de puntos.
Si solo interesa obtener un certificado, también sirve [Descenso cíclico](DESCENSO_CICLICO.md), §4.
Para ello use su mayor escala y aplique directamente la parte sobre los sitios del §2.

## 6. Ejemplo de borrado

Tome el uniforme de rango tres sobre cuatro puntos con pesos uno.
Los pesos levantados de $0,1,2,3$ son $79,78,76,72$.
Empiece con $0,1$ e inserte $2,3$.
En la primera fila use los grupos $0,1$ en ese orden.
Su corte es $79$.
En la segunda fila use los huecos de pesos $76,79,78,76$.
Tras el segundo hueco conserve la esquina anterior.
Su intervalo es $[79,155]$.
Los cortes nuevos son $76,157$.
Se cumplen la ventana y el balance con una edad $76$.

Al descender quedan el intervalo $[1,2]$ y los cortes $1,2$.
La esquina heredada queda dominada y desaparece.
El resultado tiene los sitios $(2,1,1),(1,1,2),(1,2,1)$.

## 7. Control finito

El [programa](control_secciones_subconjuntos.py) produjo este [registro](secciones_subconjuntos.log).
Usa funciones de los controles de [Secciones puras](control_secciones_puras.py) y [Secciones impuras](control_secciones_impuras.py).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_secciones_subconjuntos.py
~~~

Tomamos los 30 espacios etiquetados de tres a cinco puntos con $012$ base.
Usamos todos los vectores de pesos uno y dos y su levantamiento.
Comenzamos con $0,1$ e insertamos los demás en orden creciente de etiquetas.

Para cada prefijo levantado y cada elección de herencias comparamos dos recorridos.
El primero permuta las masas de huecos y reconstruye las herencias por sus extremos derechos.
El segundo aplica el criterio de tramos.
Coincidieron en las 25 448 elecciones.
Hubo 37 100 transiciones, contando repeticiones por prefijos y pesos.
De ellas, 232 tuvieron dos herencias o más.
En 16 se prolongó una herencia anterior.
Se comprobaron también las uniones de grupos de la segunda partición en el §4.

Contamos 29 932 construcciones completas levantadas, 11 812 con alguna herencia.
Al descender, 8644 perdieron alguna esquina heredada.
En total desaparecieron 9132 herencias, contadas por fila.
Se verificaron los espesores, los balances y el numerador por intersecciones de cajas.
Se hizo además una comparación para dos herencias simultáneas en el uniforme de seis puntos.
Los cálculos no intervienen en las pruebas.
