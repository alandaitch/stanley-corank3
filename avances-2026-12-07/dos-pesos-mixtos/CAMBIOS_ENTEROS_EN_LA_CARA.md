# Cambios enteros en la cara de separación arbitraria

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

En el plano entero, avancemos un paso arriba o a la derecha.
Marquemos algunas celdas.
La edad de cada celda es la distancia mínima a una marca alcanzable.
El histograma de un patrón periódico cuenta las edades en un período.
Usemos la norma
$$
                   \nu(x,y)=\max(|x|,|y|,|x+y|).
$$
Fijemos dos enteros $a\ge3$ y $B\ge 2a-2$.
Exijamos separación al menos $a$ entre marcas distintas según $\nu$.
Exijamos edad a lo sumo $B$.

Cada marca tiene $j+1$ predecesoras de distancia $j$ para $0\le j<a$.
Ninguna puede llegar a otra marca en menos de $a$ pasos.
En efecto, dos desplazamientos de suma menor que $a$ difieren en norma menor que $a$.
Por tanto el histograma cumple $q_j=(j+1)q_0$ en esos índices.
Llamemos $\mathcal L_{a,B}$ al retículo
$$
 \left\{v\in\mathbb Z^{B+1}:\ \sum_{j=0}^B v_j=0,\quad
                     v_j=(j+1)v_0\ \ (0\le j<a)\right\}.
$$

**Teorema candidato a mano.**
Con patrones periódicos y operaciones locales se genera todo $\mathcal L_{a,B}$.
Cada operación modifica una sola marca, mediante borrado o traslado vertical de un paso.
Admitimos también las inversas.
Antes y después valen la separación $a$ y la cota $B$.
Solo cambian las edades en una región finita.
El cambio cuenta las diferencias allí, sobre todas las edades de cero a $B$.
Basta una lista fija de patrones.
Para obtener $v$ se requieren $O_{a,B}(\|v\|_\infty)$ operaciones en total.

Como en [Parches con dobles](PARCHES_CON_DOBLES.md), §2, se pueden separar las operaciones.
En cada patrón tomemos sitios equivalentes por traslaciones de períodos rectangulares grandes.
Exijamos entre ellos distancia mayor que $10(B+a)$ en la norma del máximo.
Una celda solo consulta marcas a distancia hasta $B$, antes y después.
Los entornos de influencia no se tocan y no hay conflictos de separación entre sitios.
Efectuemos inicialmente la operación en sitios alternos de cada fila.
Esto sigue siendo periódico tras duplicar el período horizontal.
Así quedan disponibles ambos signos en cada patrón, independientemente.

La afirmación se refiere al plano.
No garantiza un procedimiento para pegar patrones en un tablero con la misma cota $B$.

## 2. Borrado de una marca

Pongamos $r=\lfloor a/2\rfloor$ y $s=a-r$.
En particular $r\le s\le r+1$ y $s\le 2r$.
Marquemos la retícula generada por
$$
                    (a,-s),\qquad(-r,a).
$$
Dos marcas distintas distan al menos $a$.
En efecto, una combinación no nula con coeficientes de signos opuestos alcanza esa norma.
Lo mismo ocurre con un solo coeficiente no nulo.
Si ambos tienen el mismo signo, la suma de coordenadas alcanza $a$ en valor absoluto.

La suma de los generadores es $(s,r)$, de modo que siempre hay marcas alcanzables.
Para una celda, tomemos una marca más próxima.
Sean $i,j$ los pasos horizontales y verticales hasta ella.
Si $i\ge a$, trasladar la marca por $(-a,s)$ da otra más próxima.
Si $j\ge a$, sirve $(r,-a)$.
Luego $i,j<a$ y la edad no supera $2a-2$.
Tampoco puede ocurrir $i\ge s$ y $j\ge r$, por el traslado $(-s,-r)$.

Borremos la marca del origen.
Solo necesitamos cubrir las celdas $(-i,-j)$ que tenían esa marca entre las más próximas.

- Si $j\ge s$, se llega a $(a,-s)$ en $i+j+r$ pasos.
  Aquí $i<s$, de modo que el total no supera $2a-2$.
- Si $j<s$ e $i<r$, se llega a $(s,r)$ en $i+j+a\le2a-2$ pasos.
- Si $j<s$ e $i\ge r$, se llega a $(-r,a)$ en $i+j+s$ pasos.
  Si $i\ge s$ tenemos $j<r$, como se vio antes.
  Si $i<s$ tenemos $i+j\le2s-2\le a+r-2$.
  En ambos casos alcanza la cota $2a-2$.

Así se obtiene un cambio con coordenada cero igual a $-1$.

## 3. Traslado en filas alternadas

Elijamos uno de los siguientes pares de parámetros.
$$
         r=2,\quad 2\le v\le a-1,
         \qquad\text{o}\qquad
         r=3,\quad v=2,\quad a\ge4 .
$$
Pongamos $w=2a-1$, $h=a+1$.
Para $i,k\in\mathbb Z$, sean $x=iw-kr$ e $y=kh$.
Marquemos los dos sitios
$$
            (x,y),\qquad (x+a-1,y+v_i),\qquad
     v_i=\begin{cases} v & i\text{ par},\\ 2 & i\text{ impar}.\end{cases}
$$
Llamemos a estas marcas baja y alta respectivamente.
El índice $k$ designa una fila de tales parejas.
El patrón tiene períodos $(2w,0)$ y $(-r,h)$.
Consideremos el traslado de la marca baja del origen a $(0,1)$.

**Separación.**
En una misma fila, de baja a alta hay distancia horizontal $a-1$.
La altura aumenta al menos uno, incluso después del traslado.
De alta a la siguiente baja hay distancia horizontal $a$.
Entre filas no consecutivas la distancia vertical supera $a$.
Entre dos filas consecutivas las bajas se separan verticalmente al menos $a$.
Una alta superior queda también al menos $a$ por encima de cualquier baja inferior.
Para dos altas con el mismo $i$ la distancia vertical es $h$.
Con distinto $i$ la distancia horizontal es al menos $w-r\ge a$.

Comparemos una alta de índice $i$ con una baja de la fila siguiente.
Solo puede faltar distancia horizontal en el caso del índice $i+1$.
Allí el avance horizontal es $a-r$ y el vertical al menos $h-v_i$.
La suma alcanza $a$ porque $r+v_i\le a+1$.

**Cobertura.**
Antes del traslado usemos coordenadas locales con origen en una baja.
Basta cubrir los puntos $(X,Y)$ con
$$
                   1-a\le X\le a-1,\qquad 1\le Y\le h.
$$
Tales rectángulos particionan el plano al variar $i,k$.
En las coordenadas locales de cada uno se tienen estos caminos.

- Para $X\le-r$, ir a $(-r,h)$.
  La longitud no supera $2a-r-1\le2a-3$.
- Para $X>-r$ e $Y\le v_i$, ir a $(a-1,v_i)$.
  La longitud no supera $a+r+v_i-3\le2a-2$.
- Para $-r<X\le a-1-r$ e $Y>v_i$, ir a $(a-1-r,h+v_i)$.
  La longitud no supera $2a-2$.
- Para $X>a-1-r$ e $Y>v_i$, ir a $(w-r,h)$.
  La longitud no supera $2a-v_i-1\le2a-3$.

Los caminos que terminan en una baja tienen una unidad de margen.
Si se traslada su destino, agreguemos un paso arriba.
Queda probada la cota $2a-2$ en ambas opciones.

**Cambio exacto.**
Escribamos $[j]=1+t+\cdots+t^{j-1}$.
Calculemos el cambio del histograma como polinomio nuevo menos anterior.
En $(-i,-j)$ con $i,j\ge0$ la edad sube uno exactamente bajo estas condiciones.
$$
    i<a,\qquad j<a+1,\qquad
     \text{no se cumplen simultáneamente }i\ge a-r,\ j\ge a-1.        \tag{1}
$$
En efecto, necesitamos que el origen sea la única marca más próxima.
Toda otra marca alcanzable con suma de coordenadas no positiva impide el aumento.
Las marcas
$$
               (-a,2),\qquad (r,-a-1),\qquad (r-a,1-a)
$$
dan respectivamente las tres restricciones de (1).
Dentro de los dos primeros límites, solo falta revisar las filas $k=0,-1$.
Las superiores tienen ordenada mayor que $i$.
Las inferiores a $-1$ tienen ordenada menor que $-j$.
En la fila cero solo compite el origen.
En la fila $-1$ la única competidora posible es $(r-a,1-a)$.
La alta siguiente $(r+a-1,v-a-1)$ tiene suma positiva.
Por tanto el aumento aporta
$$
       (t-1)\big([a][a+1]-t^{2a-r-1}[r][2]\big).
$$

Solo resta la posible disminución en $(-i,1)$ para $i\ge0$.
Desde $i=a$ ya se llega a $(-a,2)$ en menos de $i$ pasos.
Para $0\le i<a$ la nueva edad es $i$.
La edad anterior es
$$
           \begin{cases}
              i+a+v-2 & 0\le i<r,\\
              i+a-r   & r\le i<a .
           \end{cases}
$$
En efecto, en la fila cero la mejor marca es $(a-1,v)$.
En la fila uno, $(-r,h)$ mejora ese camino exactamente si $i\ge r$.
La alta siguiente tiene suma mayor que $(a-1,v)$.
Las filas posteriores tienen ordenada al menos $2h$.
Para $i<r$ su sola distancia vertical supera $i+a+v-2$, por $r+v\le a+1$.
Para $i\ge r$ supera $i+a-r$.
Así el aporte de la disminución es
$$
           [a]-t^{a+v-2}[r]-t^a[a-r].
$$
Sumando y simplificando obtenemos el cambio total
$$
        \Delta_{r,v}=t^a\left(-1+t^{a-r}[r-1]+t^{a-r-1}[2]-t^{v-2}[r]\right).   \tag{2}
$$

## 4. Generación hasta $2a-2$

Escribamos $E_i=t^{a+i}$ para $0\le i\le a-2$.
Por (2),
$$
  \Delta_{2,v+1}-\Delta_{2,v}=E_{v-2}-E_v
                \qquad (2\le v\le a-2).
$$
Esto genera las diferencias dentro de cada paridad de los índices $i$.

Si $a$ es impar, $\Delta_{2,a-1}=-E_0+E_{a-2}$ une ambas paridades.
Si $a$ es par, tenemos $a\ge4$ y podemos usar
$$
       \Delta_{3,2}-\Delta_{2,2}
          = E_{a-4}+E_{a-3}-E_{a-2}-E_2 .
$$
Módulo las diferencias de una misma paridad queda $E_1-E_0$.
Así obtenemos todas las diferencias entre los $E_i$.

Sea $v\in\mathcal L_{a,2a-2}$.
Primero eliminemos su coordenada cero mediante el cambio del §2.
Las restantes hasta $a-1$ también quedan nulas.
El resto tiene suma cero y se genera con las diferencias recién obtenidas.
Esto prueba el enunciado para la cota mínima.

## 5. Edades superiores

Para cada $b>2a-2$ obtendremos un cambio sin términos superiores a $b$.
Su última coordenada será uno.
Esto permite eliminar esas coordenadas en orden decreciente.

**Edad $2a-1$.**
Usemos el patrón del §3 con $r=v=2$.
Sustituyamos solo $v_i=2$ por $v_i=1$ en los índices impares.
Traslademos otra vez la marca baja del origen a $(0,1)$.
La separación sigue valiendo.
La alta a la derecha del origen empieza dos unidades más arriba.
Para las otras bajas alcanza una unidad.
La prueba de cobertura previa sigue dando $2a-2$.
En el último camino puede faltar la unidad de margen.
Después del traslado la edad es a lo sumo $2a-1$.

Solo puede aparecer esa edad en una celda que antes usaba exclusivamente el origen.
Escribámosla como $(-i,-j)$ con $i+j=2a-2$.
Las marcas $(-a,1)$ y $(2,-a-1)$ obligan a $i<a$ y $j<a+1$.
Quedan las dos posibilidades
$$
                  (i,j)=(a-2,a),\qquad (a-1,a-1).
$$
La alta $(2-a,-a)$ de la fila $-1$ descarta la primera.
En la segunda no se alcanza esa marca ni la baja de la fila $-1$.
La alta siguiente tiene suma positiva.
Como en (1), ninguna otra fila da una competidora.
Así aparece exactamente una celda de edad $2a-1$.

**Edad $b\ge2a$.**
Tomemos la retícula rectangular de pasos $a,c$ con $c=b+1-a\ge a+1$.
Su edad máxima es $b-1$.
Traslademos la marca del origen un paso arriba.
La separación sigue valiendo y cada edad aumenta a lo sumo uno.
Entre las celdas que usaban el origen solo $(-(a-1),-(c-1))$ tenía edad $b-1$.
Su distancia sube a $b$ porque el origen era su única marca más próxima.

Todos los cambios conservan la separación requerida y el área.
Por tanto pertenecen al retículo.
La eliminación termina con el §4.
Cada uno de los pasos usa una lista fija de vectores enteros.
En dimensión fija, estas eliminaciones sucesivas tienen coste lineal en la norma inicial.
Esto termina la prueba. $\square$

## 6. Controles auxiliares

La prueba es a mano.
El [programa](control_cambios_enteros_en_la_cara.py) calcula distancias por sucesores antes y después de cada operación.
Ejecutá con Python 3.10 o posterior, con aserciones activas.

~~~sh
python3 -B control_cambios_enteros_en_la_cara.py
~~~

Ensayamos $3\le a\le22$ y $2a-2\le B\le3a+3$.
Para un cambio con cota $b$ usamos las marcas dentro de $[-b,b+1]^2$.
Comparamos las edades en $[-b,1]^2$.
Esa caja incluye toda celda cuyo camino puede usar la marca modificada.
Comprobamos la separación local, la fórmula (2) y las coordenadas de eliminación.
Con semilla fija corregimos 4440 vectores enteros.
El [registro](cambios_enteros_en_la_cara.log) da las cantidades por operación.
