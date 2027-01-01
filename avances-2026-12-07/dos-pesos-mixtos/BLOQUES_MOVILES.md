# Abrir parejas con pesos próximos y residuos distintos

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Criterios

Sea un matroide simple de rango tres cuyas rectas tienen hasta tres puntos. Hay $n$ ordinarios de peso común $w$ y $r\ge2$ marcas. Todos los pesos son enteros positivos. Medimos las masas en unidades de $w$ y escribimos las de las marcas en orden $M=a_1\ge\ldots\ge a_r=B$, con $D=M-B$. Pueden ser fracciones.

Para la marca $i$ sea $F_i$ el emparejamiento sobre las marcas posteriores formado por las ternas de tres marcas que empiezan con $i$. Sea $k_i=|F_i|$. En el paso de $i$ a $i+1$ ponemos $b=a_{i+1}$.

**Teorema.** Supongamos
$$
 B\ge D+5,\qquad n\ge \max(22,r(D+r+9)).
$$
El vector $h$ del dual de la expansión es una O-sucesión pura si para cada paso se da al menos una de estas condiciones.

1. $k_i\le k_{i+1}$ o $k_{i+1}=0$.
2. En $F_i$ hay a lo sumo una pareja con algún miembro de masa mayor que $b-1$.
3. Las marcas cubiertas por $F_{i+1}$ forman una unión de parejas completas de $F_i$.
4. Se satisface el test de prefijos de §2.

Las condiciones pueden variar de un paso al siguiente. No se restringen las ternas con ordinarios. En particular, si cada marca es la primera de a lo sumo una terna interna, no se necesita comprobar los pesos más allá de las cotas del teorema. La prueba es a mano.

## 2. Test para un paso

Llamamos $P,R$ a las filas de pivote $i,i+1$. Las parejas de $F_i$ son partes fusionadas en $P$. Las demás marcas posteriores van individuales, con una unidad adherida si tienen una terna con el pivote y un ordinario. Lo mismo se hace en $R$ con $F_{i+1}$.

En cada fila van primero las parejas fusionadas. Cada una forma un bloque. Las partes individuales marcadas van después, en bloques de dos, con una sola al final si hace falta. Se conserva el corte entre las dos. Se podrán insertar partes puramente ordinarias entre ellas. Sea $p_j$ la suma de las masas de las marcas de los bloques anteriores al $j$ en $P$. Sea $q_j$ la suma análoga en $R$. No contamos las unidades.

**Test.** Sean $k=k_i$ y $l=k_{i+1}$. Elegir un orden de las $k$ parejas de $P$ y un orden de las individuales marcadas de $R$ de modo que, para $l<j\le k$,
$$
 H_j\ge h_j-b+\{p_j-q_j\}. \tag{1}
$$
Aquí $h_j$ es la masa de la pareja $j$ en $P$, $H_j$ es la masa de la primera parte del bloque $j$ en $R$, incluida su posible unidad, y $\{x\}=x-\lfloor x\rfloor$. Hay al menos $k$ bloques en $R$ porque sobreviven al menos $2k-1$ marcas.

Las elecciones son independientes entre pasos. En (1) no importan las individuales de $P$ ni el orden de las parejas de $R$. Cuando $j\le l$ y $j\le k$ la misma desigualdad vale para cualquier orden porque $h_j-b\le b\le M$ y $H_j\ge2B\ge M+5$.

### Cómo asegurar el test

Si $k\le l$ no hay desigualdades. En el caso 3 ponemos primero las $l$ parejas de $P$ que forman la unión. Para las otras parejas de $P$ tomamos en $R$ los dos miembros como bloque abierto, en el mismo orden de bloques. Si la marca de índice $i+1$ pertenecía a una de esas parejas la dejamos última entre las parejas de $P$. En $R$ su compañero va primero en su bloque. Si queda sitio se completa con otra individual antes de colocar el resto. Así $p_j=q_j$ en todos los índices pedidos y cada miembro pesa al menos $h_j-b$. Esto incluye $l=0$.

En el caso 2 ordenamos las parejas de $P$ por masa decreciente. En $R$ ordenamos las individuales por masa de su marca decreciente, sin contar la unidad. Sea $t=h_j-b$. Si $H_j\ge t+1$ basta. Si no, las marcas de masa al menos $t+1$ que sobreviven están en los primeros $j-1$ bloques de $R$. Entre las primeras $j$ parejas de $P$ hay al menos $j-1$ con ambos miembros de masa a lo sumo $b-1$. Cada uno de esos $2j-2$ miembros pesa por tanto al menos $t+1$. Todos sobreviven y llenan los primeros $j-1$ bloques de $R$.

La pareja restante de las primeras $j$ de $P$ tiene masas $u,v$ con $u+v\ge b+t$. Al menos uno de ellos sobrevive y ninguno de los que sobreviven puede estar entre los $2j-2$ anteriores. Así $H_j$ alcanza a cada sobreviviente de la pareja. Por tanto
$$
 0\le p_j-q_j=u+v-(b+t)\le H_j-t
$$
porque el otro miembro pesa a lo sumo $b$. Esto prueba (1). No hizo falta separar entre sí las masas de todas las marcas.

## 3. Posiciones de los bloques

Usamos el prefijo de [RESIDUO_COMUN, §2](RESIDUO_COMUN.md) con $T=r+2$ pivotes ordinarios y todas las marcas abiertas en su último piso. Usamos $u_i=\min(T-1,f_i)$ en la notación de esa nota. Quedan $n-T$ unidades en total y al menos $T-2=r$ sueltas, por $2f_i+d_i\le n$ y $n\ge 2T+r$. Las primeras $u_i$ filas del prefijo pagan las fusiones con la marca correspondiente. Así el último piso del prefijo solo tiene partes de masa a lo sumo $M$ y no impone restricciones al siguiente.

Sean $s_j$ los inicios de los bloques de una fila. En la primera fila de marca tomamos $s_1=2r$. Para el siguiente inicio usamos el menor número congruente módulo uno con la masa de las marcas anteriores y a distancia al menos
$$
 W=2M+4+2r
$$
del inicio previo, hacia la derecha. En la transición de $P$ a $R$ el inicio de cada bloque que sigue existiendo retrocede
$$
 \{p_j-q_j\}+\mathbf1_{j>k}.
$$
El número de bloques nunca crece. Por tanto se conserva la congruencia requerida y cada retroceso es inferior a dos. Los inicios son no negativos y cada espacio se mantiene de longitud al menos $2M+4$.

En un bloque abierto con dos individuales iniciamos la segunda en el primer sitio después de la primera, con hueco entero no negativo, en el que la distancia al comienzo del bloque alcance $M+1$. Esa distancia pertenece a $[M+1,M+2)$. El bloque mide menos de $2M+3$. Todos los huecos miden enteros en nuestra escala.

El hueco inicial mide a lo sumo $2r$. Antes del último bloque cada espacio entre inicios mide menos de $W+1+2r$. Para una cota global usamos que el último inicio nunca supera el de su mismo índice en la fila inicial. Si hay $m$ bloques, se han usado $2(m-1)$ marcas antes del último. Por tanto el coste total en unidades hasta el final del último, incluidas las adheridas, es a lo sumo
$$
 2r+(m-1)(2D+5+2r)+D+3\le n-T.
$$
En el último bloque el hueco interior es menor que $D+2$ y hay hasta dos unidades adheridas. Más precisamente, el coste hasta el segundo inicio es menor que $D+2$, incluida la primera unidad adherida si existe. La cota se sigue de $2m\le r$ y del presupuesto del teorema. Hay a lo sumo $r-1$ huecos contando el inicial y los internos, pues cada uno precede una parte marcada distinta. Se rellenan con tantas parejas ordinarias como quepan y se completan con las unidades sueltas. Si sobran parejas basta una unidad por hueco. El resto va al final.

## 4. Ventana

Una parte anterior de masa $h$ con inicio $x$ prohíbe los cortes nuevos en $(x,x+h-b)$. Solo consideramos $h>b$. Las parejas fusionadas de marcas tienen su intervalo cubierto por la primera parte nueva de su índice, por (1) y el retroceso prescrito. Las partes puramente ordinarias miden a lo sumo dos.

Para una individual con una unidad adherida el intervalo tiene longitud a lo sumo uno.

- Si es primera en su bloque y el bloque siguiente del mismo índice existe, su primera parte nueva empieza a menos de dos hacia atrás y mide al menos $B$.
- Si es segunda y el bloque nuevo está fusionado, este termina a distancia por lo menos $2B-2\ge M+3$ del inicio anterior. Basta por la posición de la segunda.
- Si es segunda y el bloque nuevo tiene dos individuales, el segundo inicio nuevo retrocede estrictamente entre cero y tres respecto del antiguo. En efecto el inicio del bloque retrocede entre uno y dos, y la diferencia de los desplazamientos internos tiene módulo menor que uno. La nueva segunda parte mide al menos $B$.
- Si desaparece el bloque o se pierde la segunda posición, la parte en cuestión es la última marcada de $P$. Cuando desaparece el bloque, todos los bloques nuevos terminan antes de $x$ por las distancias entre inicios y sus retrocesos. Cuando se pierde la segunda posición, la única parte marcada del último bloque nuevo comienza antes de $x$. En ambos casos todos los cortes nuevos posteriores a $x$ son congruentes con la masa total de $R$. También lo es $x+h-b$ porque después de la parte antigua solo quedaban unidades y parejas ordinarias. El intervalo abierto de longitud a lo sumo uno no puede contener ninguno.

La última fila de marca deja solo partes ordinarias. El paso al sufijo y el resto de las ventanas siguen [POSICIONES_FIJAS, §4](POSICIONES_FIJAS.md). La capacidad para ternas ordinarias allí es suficiente porque $rT+n+1\le n(n-1)/6$ por las cotas de §1. Cada piso tiene al menos dos partes. El balance por rectas conserva la serie y las esquinas alcanzan la masa total original menos tres al volver a la escala de pesos enteros. Esto prueba el teorema. $\square$

## 5. Límite del orden

Tomemos $w=10$ y marcas $p,q,x,y,u,v$ de pesos $101,100,99,99,98,98$. Las ternas internas son $pxu,pyv,qxy$. Completamos los pares y agregamos los ordinarios sin ternas. En el paso de $p$ a $q$, $k=2,l=1$. Ambas parejas de $P$ miden $19.7$. La pareja de $R$ mide $19.8$. El residuo en (1) es $0.9$. El lado derecho vale $10.6$, mientras que la individual mayor alcanza $9.8$. Falla cualquier orden del test. Si abrimos el primer bloque con $u,v$ y ponemos la pareja de $R$ al final, el primero alcanza $9.7$ y la pareja cubre el segundo. Se pierde la exigencia de que todas las parejas vayan primero. La obstrucción es de ese orden.

[Revisión independiente](REVISION_BLOQUES_MOVILES.md).
