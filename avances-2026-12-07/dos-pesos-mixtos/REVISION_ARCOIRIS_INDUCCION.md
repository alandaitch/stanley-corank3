# Revisión de la inducción con una cara de emparejamiento

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [ARCOIRIS_INDUCCION](ARCOIRIS_INDUCCION.md) a mano, incluido el corolario para clases de un punto.

## 1. Serie e hipótesis inductiva

Cada recta que contiene al menos dos puntos del color nuevo y algún punto anterior impediría la unicidad del color máximo en una terna mixta. Por eso todo soporte con esos puntos genera. Para un único punto nuevo, las clases de la contracción en los puntos anteriores son sus parejas y las letras sueltas. Las parejas son disjuntas por unicidad de la recta de dos puntos. Esto justifica ambas contribuciones mixtas de §3.

La fórmula de la intercalación se obtiene separando las partes de la clase nueva y las de la anterior. Al sumar los rectángulos de masa $D$ por $(m-j)b$ con sus espesores y traslaciones, resulta $[D]H_{E(b^m)}$. Las escaleras de $F_j$ llevan todas el mismo factor $t^{(m-1)b}[b]$. Las demás contribuciones son las internas con la masa ausente como desplazamiento. Una restricción de rango menor que tres no aporta soportes generadores. El último piso $F_m$ contiene la proyección pedida por inducción. El grado en los extremos de los rectángulos y en el ideal trasladado es el anunciado.

En la primera clase de rango tres la dilatación deja al menos dos enteros consecutivos disponibles para el corte en unidades, porque la suma de los dos exponentes unitarios proyectados es a lo sumo $m_1-3$. Los grupos en $N_2$ tienen tamaño uno o dos. Alguno de esos enteros es corte y la última parte pesa al menos $b_1$. En rango menor basta el ideal vacío, con la misma elección de orden.

## 2. Clase unitaria

La última parte del orden ya fijado de $F_m$ pesa al menos $b_{i-1}$. La parte final prescrita en el nuevo orden pesa $b+a$ con $a\le b_{i-1}$. Así cada corte distinto del total de la primera lista queda a lo sumo en $D-a$, comienzo de la última parte de la segunda. Hasta allí todos los saltos de la segunda miden a lo sumo $b+1$. Todo entero de ese tramo alcanza un corte a distancia a lo sumo $b$. El total $D$ alcanza $D+b$. La nueva lista termina con una parte de peso al menos $b$.

## 3. Clases de al menos dos puntos

La condición 2 deja al menos $m-1-h_i$ letras nuevas sueltas en $P$. Sus extremos respaldan los cortes del tramo inicial de masa $L$ en el primer piso. Para el resto quedan $h_i+1$ letras nuevas en $P$. En la comparación de los dos emparejamientos basta agregar una letra de ese peso al primer piso sin emparejarla allí.

En un camino las dos lecturas conservan el mismo orden de vértices. Si un corte de la primera falta en la segunda, lo separa de su testigo una sola letra de peso a lo sumo $b$. En un ciclo la diferencia tras $j$ parejas es $v_{2j+1}-v_1$ por cancelación. La elección del mínimo como primer vértice la deja entre cero y $b$. El componente de la letra agregada es camino o punto aislado. Leerlo al final permite borrar esa letra en la primera lista sin crear cortes y asegura el peso final de la segunda lista.

Las ventanas entre las composiciones monocromas se siguen del anidamiento. Para un corte propio $l$ del piso siguiente, la esquina correspondiente está en un rectángulo anterior con corte entre $l$ y $l+b$. En el paso al segundo piso, si un testigo de $B_1$ supera $L$ para un pedido hasta $L$, se lo reemplaza por $L$. Si el corte es de la segunda parte de $C_2$ pero aún no supera $L$, dista a lo sumo $b$ de $L$ porque $L\le(m-1)b$. Después de $L$ se usa que $F_1$ cumple la condición 1. Esto vale porque $m\ge2$ y el punto excepcional va último. En los pasos posteriores el desplazamiento de la masa inicial convierte la ventana en $[l-b,l]$ para las coordenadas de $F_j$. Sus saltos de a lo sumo $b+1$ alcanzan hasta el paso que entra en $F_m$. No se modifica el orden heredado de esa última lista.

## 4. Corolario

Con clases individuales solo queda la condición 3. En una terna de índices $j<l<i$, el paso pertinente es el que ya incluyó $i-1$ y prepara la cara para $i$. La pareja evita a $i-1$ exactamente cuando $l<i-1$. Su masa está entonces acotada por $b_{i-3}+b_{i-2}$ si $i\ge4$. Para $i=3$ necesariamente $l=2$. Así resultan las dos condiciones suficientes del corolario. La prueba requiere las restricciones indicadas sobre las rectas mixtas y los emparejamientos.
