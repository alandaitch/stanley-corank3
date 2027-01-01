# Revisión de Siete cajas sin prefijos

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [la nota](SIETE_CAJAS_SIN_PREFIJOS.md) en dos vueltas, con
comprobación simbólica y recorrido completo de las orientaciones posibles.
No encontré brechas. La afirmación es sobre las realizaciones de la
serie, una distinción más fuerte que la separación para un solo ideal.

## 1. Partición y rigidez

En el §2 los exponentes de las doce perturbaciones son todos distintos y
menores que doce. En una igualdad con coeficientes de valor absoluto menor
que $B$, las reducciones sucesivas módulo $B$ los anulan, incluso cuando
los valores de referencia se repiten. La desigualdad $l_i\le c_j-d_h$
equivale a $g_i+k_i\ge d_h$. Las tres instancias, junto con
$k_i\le d_h\le g_h$, garantizan la cobertura de las caras inferiores de
$P_i$ fuera de la central. Para $Q_i$ basta $d_i\le g_i$ en la cara que se
apoya en $P_i$. La comprobación simbólica independiente comprime por todas
las coordenadas de las fronteras y encuentra un ideal de 87 celdas
comprimidas disjuntas.

En la expansión invertida cada caja aporta tres términos positivos de
parejas de lados, tres negativos de lados, el negativo del total y una
constante positiva. Comprobé las cancelaciones del §3 y la unicidad de
las escrituras de las 30 formas relevantes. Un total que no supera
$300M$ necesita menos de 34 sumandos de $\mathcal R$ por su mínimo. Tras
pasar a formas lineales el grado auxiliar restringe esas escrituras a lo
sumo a tres sumandos.

El §4 justifica la rigidez sin suponer que la realización alternativa use
los mismos sitios. El origen de una nueva caja es ausente mínimo, por lo
que su coeficiente en el numerador del complemento es uno. Una ocurrencia
de una pareja anterior cubre esa cancelación y no puede ser necesaria
para otro origen de la misma colección. El saldo de 15 parejas y 21
lados difiere de las listas finales en tres ocurrencias por lado, con
los mismos valores. Un lado adicional se descompone en dos menores y por
descenso estricto se escribe en $\mathcal R$. No puede coincidir con
ningún lado de $\mathcal R$ por indecomponibilidad de estos últimos.
Así los dos pares con $l_i$, y los dos con $a_i$, tienen que usar su
única ocurrencia, forzando en cada caso la terna indicada. Los seis
totales son menores que $n$. Para la caja inicial la identidad de
multiconjuntos fuerza que todo $n-c_i$ aparezca entre los $n-b_i'$,
pues ninguno está entre los $c_j$. Esto da la central hasta permutación.

## 2. Franjas y exclusión de matroides

En el §5 la primera caja posterior en cada franja, si la hay, solo puede
tener origen sobre su eje. Una segunda debe empezar en el desplazamiento
correspondiente a $l_i$ sobre el eje que lleva ese lado en el
sitio anterior. Las dos sumas de referencia 80 quedan separadas por
las perturbaciones. En la franja de $z$ los lados de las dos cajas no
contienen $c_2$ ni $g_1$, lo que excluye la suma de origen de la tercera.
En la de $y$ basta la cota inferior al terminar sus dos cajas. Verifiqué
el argumento de apoyo entre ambas, incluidos los límites estrictos
$x<25$ cuando $z=c_2$ en la primera y $\min(x,y)<45$ en la segunda.
En esta última el mayor lado de $P_2$ queda sobre $z$ y el desplazamiento
$l_2$ para $Q_2$ es horizontal. Por eso la condición de apoyo en ese
desplazamiento acota por 40 de referencia el otro eje horizontal.

Como control adicional del §6, en esta perturbación exacta también
$w_2+l_0>n$. En efecto la diferencia tiene referencia cero y término
principal $B^8$ con coeficiente uno. El argumento por una recta de masa
máxima de la nota es suficiente sin ese detalle. Por tanto la separación
numérica no da aquí un contraejemplo para una matroide.

## 3. Recorrido independiente

Escribí el [programa](revision_siete_cajas_sin_prefijos/prueba.py) antes
de consultar el del autor. Usa formas lineales y compara primero la parte
de referencia y luego la perturbación de mayor exponente diferente. En
cada comparación se exige que la suma de valores absolutos de coeficientes
sea menor que 1000, de modo que sirve para todos los $B$ indicados.

Para cada prefijo se generan todos los ausentes mínimos por producto de
coordenadas de sitios ya colocados y cero. Se prueba toda caja restante de
suma correcta en sus seis orientaciones con la condición de apoyo del §5.
Con la central ya orientada hay $1,4,14,36,54,0,0$ prefijos por longitud.
Al identificar estados por sus sitios y cajas pendientes se obtienen
$1,4,10,12,9,0,0$, como en el control del autor, cuyo registro también
reproduje. El [registro independiente](revision_siete_cajas_sin_prefijos/prueba.log)
se comprueba desde el directorio de esta nota.

~~~sh
python3 -B revision_siete_cajas_sin_prefijos/prueba.py | diff - revision_siete_cajas_sin_prefijos/prueba.log
~~~
