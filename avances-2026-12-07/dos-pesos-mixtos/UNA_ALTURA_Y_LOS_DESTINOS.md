# Una altura adicional y los destinos de los caminos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Use [Espesores independientes](ESPESORES_INDEPENDIENTES.md), §§1–2, y sus matrices $Da=Eb$.
Fije una simplificación simple de rango tres con $m$ puntos.
Llame $K$ al tamaño de una recta máxima.
Suponga $K\ge5$.
Pida $d=m-K+1$ alturas distintas en el eje elegido.
Pida también la exclusión de relaciones cortas entre los pesos,
como en [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §1.
Su cota es $m!(h+1)^m$, donde $h$ cuenta los sitios.

Fije una elección de caminos.
En esta nota suponga
$$
                            \operatorname{rg}D=d.                      \tag{1}
$$
También es posible estudiar $\operatorname{rg}D=d-1$.
En ese caso los espesores tienen una relación corta por Espesores independientes.
Aquí tratamos únicamente (1).

**Clasificación candidata a mano.**
Se presenta alguno de estos casos.

1. Se recuperan las filas de inserción con una recta inicial de tamaño $K-1$.
2. Hay una recta máxima $L$ y dos puntos $p,q\in L$.
   Se intercambian los destinos de exactamente dos rectas.
   Una recta por $p$ termina en $q$ y otra por $q$ termina en $p$.
   Las demás por puntos de $L$ conservan sus destinos, y $L$ termina en $B$.
   Los espesores son los pesos exteriores a $L$, salvo uno partido en dos.
   La diferencia $a_p-a_q$ tiene coeficientes $0,1,-1$ sobre los espesores.
3. Hay una recta máxima $L$ con un punto $z$ de clase cero, definido abajo.
   La recta $L$ termina en $B$.
   Las demás por puntos de $L$ distintos de $z$ conservan sus destinos.
   Si ninguna otra recta tiene $K-1$ puntos o más, hay dos posibilidades.
   Los espesores son los pesos exteriores con un espesor adicional, o uno partido en dos.
   La forma de $a_z$ tiene coeficientes $0,1,-1$.
   Sin la separación de tamaños queda la alternativa del §4.
4. La recta máxima $L$ termina en un punto de $L$ o en un exterior.
   Hay una restricción sobre las filas con menos de $(K-1)^2$ huecos.
   En tales filas la columna exterior es no negativa.
   Fuera de la recta que termina en $B$, suma a lo sumo uno.
   Si $B$ recibe una duración, la columna completa suma a lo sumo dos.

En los casos 2 y 3, bajo la separación indicada cuando corresponda,
los espesores de pesos enteros son enteros o semienteros.
Al partir un peso, basta resolver una ecuación de coeficiente $1,-1,2$ o $-2$.
En general, una columna exterior da los coeficientes de un espesor en los pesos exteriores.
Esos coeficientes son enteros en todos los casos.

El §6 da además una cota geométrica sin hipótesis de rango ni de genericidad.
Toda duración es estrictamente menor que la segunda mayor masa de recta.
Cuente las masas con multiplicidades.

## 2. Clases posibles y formas enteras

El corolario de Espesores independientes da $\operatorname{rg}E=d$.
Tome una base de filas de $E$.
Para cada otra fila, forme la dependencia por cofactores.
Usa $d+1\le m$ filas y coeficientes de módulo a lo sumo $d!(h+1)^d$.
Aplicada a $D$, produce una relación entre los pesos dentro de la cota excluida.
Así $\operatorname{rg}(D\mid E)=d$.
Por (1), los dos espacios de filas tienen dimensión $d$.
Sus dependencias de filas coinciden.

Más precisamente, todo vector del espacio racional de filas de $D$ tiene una forma única sobre $b$.
Si $c$ es una combinación racional de filas de $D$, tome la misma combinación en $E$.
Las dependencias coinciden y el resultado evaluado en $b$ da $c\cdot a$.
El paso de un espacio de filas al otro es un isomorfismo.
Por eso las ecuaciones se vuelven identidades al efectuar las sustituciones.

Use ahora las clases $v_x$ de los unitarios en el cociente por las filas de $D$.
Ponga $v=\sum_x v_x$ y $S=\{x:v_x\ne0\}$.
El §5 de Espesores independientes muestra que $S$ es colineal.
La dimensión del cociente es $K-1$, de modo que $K-1\le |S|\le K$.
Llame $L$ a la recta completa que contiene a $S$.

Si $|S|=K-1$, las clases de $S$ son independientes.
La única fuente de clase $v$ es $L$.
Las otras rectas por cada punto de $S$ terminan en ese punto.
Si $L=S$, se aplica el criterio de rango de Espesores independientes.
Esto da el caso 1.
En otro caso queda un solo punto de clase cero en $L$.
Es el caso 3.

Si $|S|=K$, sus clases tienen una sola relación, salvo factores.
Las siguientes coincidencias posibles se excluyen mutuamente.

- Dos clases coinciden.
- $v$ coincide con una clase individual.
- $v=0$.

En efecto, sus vectores de relación no son proporcionales.
Tampoco pueden coincidir dos parejas distintas.
Si no hay coincidencias, todos los destinos sobre $L$ están prescritos.
Entonces las $K$ columnas de $D$ en $L$ serían nulas.
Esto contradice (1).
Las coincidencias llevan a los casos 2 y 4, como detallaremos abajo.

**Exterior.**
Desde ahora $|L|=K$.
Llame **anclado** a un punto de $L$ si cumple la siguiente condición.
Todas las rectas por él distintas de $L$ terminan en ese punto.
Escriba $X$ para los $r=m-K$ puntos exteriores.
Para cada $x\in X$ exprese su peso mediante formas enteras
$$
                            a_x=\sum_{j=1}^d c_{xj}b_j.               \tag{2}
$$
Justificamos la integridad sin suponer independencia de todos los pesos.

En el caso 2 las fuentes para destinos exteriores son duraciones y rectas disjuntas de $L$.
En el caso 4 puede quedar además la propia $L$.
Para cualquier conjunto $H$ de exteriores aún desconocidos, cuente las fuentes utilizables.
Las rectas disjuntas que tocan $H$ son a lo sumo $\sum_{x\in H}(f_x-K)$.
Incluso sumando una por $L$, faltan fuentes frente a $\sum_{x\in H}(f_x-1)$.
Así se puede usar una duración o una recta disjunta con puntos ya expresados.
La sustitución da una forma entera.
Repita hasta agotar $H$.

En el caso 3 incluya también $z$ entre los desconocidos.
Las rectas por los $K-1$ puntos anclados tienen destinos prescritos.
Cada exterior aparece en a lo sumo $f_x-(K-1)$ rectas restantes.
El punto $z$ aparece en a lo sumo $f_z-1$.
Persiste un déficit si queda algún exterior desconocido.
Si solo queda $z$, alguna de sus copias recibe una duración o una recta disjunta.
En efecto, si todas recibieran rectas por $z$, la columna de $z$ sería nula.
Eso contradice (1).
Esto completa la eliminación entera.

Fije una columna $j$.
Abrevie $c_x=c_{xj}$ y $Q=\sum_{x\in X}c_x$.
Para una recta $U\ne L$, escriba $s_U=\sum_{x\in U\cap X}c_x$.
Si $U$ pasa por un punto anclado, cancele ese punto con el destino.
Entonces $s_U$ cuenta pasos de la fila $j$.
En particular $Q\ge0$ sumando un haz anclado.
Siempre hay al menos $K-2$ haces anclados.
En el caso 2 solo pueden fallar los dos puntos con clases iguales.
En los casos 3 y 4 falla a lo sumo uno.
Es el de clase cero o el de clase $v$, si existe.
Escriba $\lambda\ge0$ para los pasos de la fila $j$ en el camino de $L$.
Cuando $L$ termina en $B$, se tiene $Q=1-\lambda\in\{0,1\}$.

## 3. Dos clases iguales

Sean $v_p=v_q$ las clases coincidentes.
La recta $L$ termina en $B$.
Las demás rectas por $p,q$ solo pueden terminar en esos dos puntos.
El número $k$ de cambios de $p$ hacia $q$ iguala el de $q$ hacia $p$.
Debe haber algún cambio, por (1).
La diferencia $a_p-a_q$ tiene forma entera.
Basta usar uno de los caminos cambiados y (2).
Llame $t$ a su coeficiente en la columna elegida.

Las rectas por $p$ cambiadas tienen $s_U+t\ge0$.
Las cambiadas por $q$ tienen $s_U-t\ge0$.
Las no cambiadas tienen $s_U\ge0$.
Sume el segundo haz si $t\ge0$ y el primero si $t<0$.
Se obtiene $k|t|\le Q\le1$.
Como la diferencia no es cero, alguna columna tiene $t\ne0$.
Por tanto $k=1$.

Suponga que el mínimo exterior es $c_x=-u<0$.
Las $K$ rectas por $x$ que tocan $L$ tienen suma exterior total al menos $-1$.
Solo uno de los dos cambios puede causar pérdida.
Al quitar $x$ se obtiene al menos $Ku-1$.
Cada recta restante por $x$ termina en un exterior.
Al quitar $x$ aporta al menos cero.
Por tanto $Q+u\ge Ku-1$, imposible.
Así la columna exterior es cero o unitaria.

Una columna exterior cero tendría $t=0$.
Pero las formas de los exteriores y de $a_p-a_q$ generan las filas de $E$.
En efecto, sus correspondientes en $D$ son $r+1=d$ vectores independientes.
Una columna nula en todas ellas contradice el rango de $E$.
Como cada exterior tiene peso positivo, aparece al menos una vez.
Hay $r+1$ columnas, luego aparece exactamente un exterior dos veces.
Esto da el caso 2.

## 4. Un punto de clase cero sobre la recta máxima

Sea $z$ ese punto y sea $t$ el coeficiente de $a_z$ en la columna.
Hay $k\ge1$ rectas por $z$ distintas de $L$ que terminan en exteriores.
Otras tantas copias de $z$ reciben duraciones o rectas disjuntas de $L$.

Suponga que el mínimo exterior es $c_x=-u<0$.
Si $t<-u$, cada recta cambiada por $z$ cumple $s_U\ge-u-t\ge1$.
Las no cambiadas tienen $s_U\ge0$.
Como $Q\le1$, esto obliga a $k=1$, $Q=1$ y $t=-u-1$.

Sume ahora los coeficientes sobre los demás exteriores y sobre $z$.
Por las rectas que unen $x$ con los $K-1$ puntos anclados,
se obtiene al menos $(K-1)u$.
En las demás rectas por $x$ quite el término de $x$.
Si el destino es exterior, queda al menos cero.
Si el destino es $z$, queda al menos $t+u=-1$.
Este último caso afecta como máximo dos rectas.
La recta por $x,z$ cuenta solo si no fue cambiada.
También podría contar la única disjunta que termina en $z$, si existe.
Resulta $0=Q+t+u\ge(K-1)u-2$, imposible.

Así $t\ge-u$.
Sea $U$ la recta por $x,z$.
Excluya $U$ del conteo.
Las otras $K-1$ rectas ancladas vuelven a exigir $(K-1)u$.
Las disjuntas aportan al menos cero tras quitar $x$, incluso si terminan en $z$.
Luego
$$
                  Q-s_U\ge(K-1)u.
$$
Como $s_U\ge-(|U|-1)u$, se deduce $|U|\ge K-1$.
Esta es la alternativa pendiente si falta la separación de tamaños.

En cualquier columna exterior no negativa se tiene $|t|\le1$.
Una recta cambiada exige $t+s_U\ge0$, luego $t\ge-1$.
Una copia de $z$ recibe una duración o una recta disjunta.
Ambas fuentes tienen coeficiente a lo sumo uno, luego $t\le1$.

Si todas las columnas exteriores son no negativas, son ceros o unitarios.
Hay a lo sumo una columna cero, pues los $r$ exteriores requieren algún unitario.
Si existe una columna cero, su coeficiente $t$ vale uno.
En efecto, $t\ge0$ por una recta cambiada.
Además no puede ser cero por el rango de $E$.
Los unitarios exteriores y el de $z$ forman una base del espacio de filas de $D$.
Si no hay columna cero, exactamente un exterior aparece dos veces.

**Espesores de los casos 2 y 3.**
En cualquier partición de un peso $a_x=b_i+b_j$ de estos casos,
los coeficientes adicionales $t_i,t_j$ son distintos por el rango de $E$.
De lo contrario las columnas completas coincidirían en una base de filas.
Sustituya $b_j=a_x-b_i$ en la forma de $a_p-a_q$ o de $a_z$.
Queda una ecuación con coeficiente $t_i-t_j$ de valor absoluto uno o dos.
Si hay una columna exterior cero, la forma de $a_z$ la determina con coeficiente uno.
Los espesores quedan así determinados y son semienteros para pesos enteros.
Por [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §2, también los sitios son semienteros.
Aplique ese resultado después de duplicar todas las masas.

## 5. Clase total excepcional

**El total coincide con $v_p$.**
La propia $L$ termina en $p$.
Si terminara en $B$, todos los destinos sobre $L$ serían los prescritos, contra (1).
Una única recta $U$ por $p$ termina en $B$.
Los demás destinos sobre $L$ son los prescritos.

La forma de $w_L-a_p$ tiene coeficiente $\lambda$.
Por el camino de $U$ se cumple
$$
                  0\le Q-s_U\le1-\lambda .
$$
La primera desigualdad usa las otras rectas por $p$.
Si $c_x=-u<0$ es mínimo, no puede ser $x\in U$.
En efecto, las otras $K-1$ rectas ancladas exigirían $Q-s_U\ge(K-1)u$.
Las disjuntas no pueden reducir esta cota, pues terminan en exteriores.
Si $x\notin U$, las $K$ rectas por $x$ que tocan $L$ tienen suma no negativa.
Al quitar $x$ y agregar las disjuntas se obtiene $Q+u\ge Ku$.
Así $Q\ge K-1$.

**El total es cero.**
La recta $L$ termina en un exterior $z$ por la misma exclusión de (1).
Todos los demás destinos sobre $L$ son los prescritos.
La forma de $w_L$ tiene coeficiente $\gamma=c_z+\lambda$.
Entonces la de $B$ tiene coeficiente $\gamma+Q-1$.
Sea $U$ la fuente de $B$.
Puede ser una recta disjunta de $L$ o una duración.

Si $U$ es recta se cumple $Q-s_U\le1-\gamma$.
Si es duración se cumple $Q\le2-\gamma$.
Para una columna no negativa se tiene $\gamma\ge0$, dando las cotas anunciadas.

Suponga que $c_x=-u<0$ es mínimo.
Entonces $\gamma\ge-u$.
Si $U$ es recta y $x\in U$, las $K$ rectas ancladas exigirían $Q-s_U\ge Ku$.
Esto contradice $Q-s_U\le1+u$.
En otro caso $Q+u\ge Ku$, igual que antes.
Si $U$ es duración, resulta $(K-1)u\le2+u$, imposible para $K\ge5$.
En todo caso posible de mínimo negativo se tiene $Q\ge K-1$.

En ambas situaciones hay al menos $K-1$ haces anclados.
Cada haz utiliza $Q$ pasos de la fila.
Los pasos de haces distintos provienen de rectas distintas.
Por ello una columna negativa exige al menos $(K-1)^2$ huecos.
Queda probada la clasificación. $\square$

## 6. Una cota de las duraciones

Ordene las masas de recta de mayor a menor, con repeticiones.
Llame $w_2$ a la segunda.
Afirmamos que cada duración es menor que $w_2$.

Para pesos y sitios enteros, use el ideal de monomios ausentes.
Hay a lo sumo un generador mínimo de grado menor que $n-w_2$.
Si las dos primeras masas empatan, no hay ninguno.
Si no empatan, hay un único generador del menor grado $n-w_1$.
En efecto, cada peso individual es menor que $w_2$.
Cada punto pertenece a dos rectas distintas de masa mayor que su peso.
Así en grados menores que $n-w_2$ el numerador del ideal solo permite $t^{n-w_1}$,
si $w_1>w_2$.
En esos grados los múltiplos del único monomio inicial ya agotan toda la dimensión.

En la última fila donde el sitio es esquina $i$, denote su duración por $\ell$.
La altura inferior de la capa es $n-M_j-b_j$.
Considere los dos monomios de vectores
$$
 (x_{i-1},y_i,n-M_j-b_j),\qquad
 (x_i,y_{i+1},n-M_j-b_j).
$$
Están ausentes por los huecos adyacentes.
Sus grados son $n-u_i-b_j$ y $n-u_{i+1}-b_j$.
Ambos son menores que $n-\ell$.
En efecto, ambos huecos superan la edad $\ell-b_j$.
Su máximo común divisor está presente.
Sus exponentes son estrictamente menores que las coordenadas del sitio.
Por ello no pueden ser ambos múltiplos del único generador de grado menor que $n-w_2$.
Se deduce $\ell<w_2$.

Para datos reales, suponga que falla la cota.
Fije los órdenes débiles de las coordenadas y de las masas de rectas.
Fije las coincidencias entre exponentes del numerador por inclusión y exclusión y del pedido.
Conserve también $\ell\ge w_2$, separando la igualdad de la desigualdad estricta.
Las condiciones son igualdades y desigualdades estrictas lineales homogéneas con coeficientes enteros.
Las igualdades admiten una base racional del espacio de soluciones.
Aproxime racionalmente en ese espacio conservando todas las desigualdades estrictas.
Los órdenes mantienen las mismas esquinas y duraciones por fila.
Al multiplicar por un denominador común se contradice el caso entero. $\square$

Cada espesor pertenece a alguna duración.
Por tanto también es menor que $w_2$.
Si la recta máxima en masa es única, se obtiene otra consecuencia.
Ninguna duración puede iniciar un camino que termine en $B\ge w_2$.
Solo esa recta podría hacerlo.

## 7. Control

Ejecute `python3 control_una_altura_y_los_destinos.py`.
Vea `una_altura_y_los_destinos.log`.
Los controles no intervienen en la prueba.

Se ensayan siete asignaciones formales de destinos con dos exteriores.
Las seis primeras usan una recta como fuente de $B$.
La última usa una duración.
El ensayo de columnas solo impone restricciones necesarias.
No asegura que se realicen las asignaciones.

Se examinan además 28035 conjuntos de cuatro sitios, para masas de seis a nueve.
Se comparan los perfiles con una recta de cinco puntos y un exterior.
En las coincidencias se controlan 5346 ejes para la cota del §6.
