# Revisión de Exceso de parejas en el canje de rayos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Exceso de parejas](EXCESO_DE_PAREJAS.md), en adelante EP, junto a [Canje de rayos](CANJE_DE_RAYOS.md), en adelante CR. El [programa independiente](revision_exceso_de_parejas/prueba.py) quedó escrito antes de consultar el del autor.

El caso $B\le u\lfloor s/2\rfloor$ corresponde a CR. Si se supera ese valor, las filas de peso $a$ no pueden ser todas de unos y doses. En particular $R_1>0$. La cantidad de doses y la de unos en (2) de EP se obtienen restando el aporte de las partes largas a $B$ y luego imponiendo la masa $us$. Los cambios de opción suman algebraicamente canjes de CR, incluso en sentido inverso, sin requerir particiones intermedias.

Para $u=1$ se tiene $B\ge R+1$ y $B\ge R+L/2$. El prefijo existe porque la suma original en la primera opción alcanza $L$. Si el último término del prefijo mínimo vale uno, la suma es $L$ y la cantidad original de partes largas no podía ser menor que su longitud. Si vale al menos dos y la longitud $i$ supera uno, entonces $L\ge2i-1$ y por integridad $B\ge R+i$. Para el alargamiento hasta $\lceil n/2\rceil$ basta restar el mínimo de la suma de la cola. El resultado permite asociar cada parte no trivial de la segunda fila a una parte mayor distinta de la primera. La subdivisión se puede hacer dentro de cada parte, cualquiera que sea el orden inicial.

## 2. Los dos repartos para $u\ge2$

En ambas paridades $B\ge s\ge2R$ deja suficientes doses. Para el exterior impar se necesita que haya al menos un uno en cada fila sin una parte larga impar. Este mínimo está garantizado por las filas originales cuando $o\le u$, y cuando $o>u$ basta la hipótesis sobre las entradas uno y $J_*$. La primera fila acepta una única parte impar junto a todas las pares porque $2R+1\le s$. Para las subdivisiones, una parte larga impar de llegada debe obtenerse de la **impar** anterior. Elegir sin cuidar la paridad una parte par de mayor tamaño puede perder una plaza de dos. El argumento de EP usa la parte impar y funciona también cuando se parte una cantidad intermedia de doses de una fila, pues en todas las siguientes ya se partieron todos.

En el exterior par, para $l=1$ la única terna que deba pasar a $W$ deja $H=s-2$ par en $V$. Para $l=2,3,4,5$ se tiene $l/3\le2\le\min(l,s/3)$ por $s\ge6$. Desde seis hay un entero par en $[l/3,2l/3]$ por su longitud y $2l\le s$. El número de unos del llenado máximo es cero o uno, y la paridad de la longitud total garantiza que se pueda llegar a $J_*$. Para las transiciones desde $p$ las capacidades solicitadas son, según la rama, a lo sumo uno, dos o tres. El corte exterior de llegada inmediatamente anterior o igual al de salida deja un avance entre cero y el peso del centro de salida. El mismo cálculo sirve al pasar de peso $a+b$ a los grupos de hasta dos.

## 3. Verificación del núcleo

Dos tamaños que no aumentan se identifican con dos originales distintos al comparar partes largas. Si uno crece a $q+2$, esa entrada era de un centro de peso $a+b$ antes del canje y hay otra entrada de la primera opción original, luego $q\le R-1$. Entre dos entradas la cota es $R+4\le s+1$ por $s\ge6$. Con las partes de $p$ o de las rectas sin centros las cotas de (1) dan a lo sumo $s+3-R\le s+1$. Además $R+2<s$ y la existencia original de una parte larga de los $u$ centros excluye que toda la restricción ordinaria sea colineal. Esto verifica también el margen para las partes de tamaño dos.

El coste de los conos de las dos caras y el doble de los anchos libres es a lo sumo $2d_p+3R+2R_0\le2s-R$. En [Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), §3, esta desigualdad estricta impide el caso que mueve una parte de fila. El resto de la prueba de proyecciones, incluida la cota de grados por parejas de longitudes, solo necesita los tamaños y la cuenta de parejas, como en CR, §3. El argumento de CR en (3)–(4) conserva la serie al invertir los canjes. No se pide que la nueva lista de tamaños sea realizable por una geometría.

## 4. Control y segunda lectura

El [registro independiente](revision_exceso_de_parejas/prueba.log) se reproduce desde su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~

El control elige el mayor $x$ par admisible en el exterior par cuando $l\ge2$. Completa con los doses disponibles de las primeras filas hacia las últimas y verifica la subdivisión conservando cortes. Para $u=1$ asocia las partes de llegada de tamaño al menos tres a partes distintas. Para las filas sucesivas del exterior impar con $u\ge2$ prioriza la parte larga impar al subdividir. El recuento de 7 909 pares de tamaño y lista y los cuatro recuentos coinciden entre programas.

| Caso | Repartos |
|---|---:|
| 1 | 45 160 |
| 2 | 157 428 |
| 3 | 97 206 |
| 4 | 32 205 |
| Total | 331 999 |

Como control adicional construí 63 ideales para siete geometrías con tres elecciones de pesos y tres cantidades de ordinarios en $A$. El procedimiento de comprobación por alturas se adapta del usado en la revisión de CR. Verifiqué las inclusiones de las escaleras, la pureza y 1 945 coeficientes por comparación con las rectas de partida. Entre los casos están el canje inverso de una terna a una parte de cuatro, el caso par con $l=1,\ H=s-2$, y el caso impar con una entrada que debe pasar a una fila de peso $a+b$.

En segunda lectura comprobé la precisión de EP sobre la longitud par de $W$ para $l\ge2$, el cálculo numérico de los anchos y los órdenes de inserción. Reproduje el registro del autor. No quedaron objeciones.
