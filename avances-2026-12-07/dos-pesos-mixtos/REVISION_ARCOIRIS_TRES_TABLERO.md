# Revisión independiente de las demandas y del cálculo para tres clases

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** para el tablero y la comprobación de [ARCOIRIS_TRES, §§3 a 5](ARCOIRIS_TRES.md). Revisé a mano la variante de D′ y las condiciones del cálculo entero. Repetí el cálculo con otra implementación. El orden de las letras en las dos primeras ventanas se revisa por separado.

## 1. Tablero reducido

Los pisos posteriores al primero tienen masas $m-2,\ldots,2$, con $h=m-3$ pisos en total. El tablero lleva dos filas de longitud $h$ y una de cada longitud menor positiva. El área es $2h+\binom h2=\binom m2-m$. Cada recta interna aporta $\binom{|F|}2-1$ a la demanda ponderada, porque se cuentan todos los tamaños de dos a $|F|-1$. Se incluyen las $B+1$ rectas. Tras pagar $P_0$ parejas queda margen $B-(m-1)+2P_0$.

En [D′](../../continuacion-2026-11-27/informe.md), la oferta inicial de índice uno es $h$, pues la fila de índice $J$ mide $h+1-J$. El primer pago regular en ese nivel no produce diferencia de ofertas entre cero y uno. Si después llega a haber un pago con esa diferencia, necesariamente se hizo el primer pago completo. En las rondas contadas, cuando quedan $l$ contando la actual, hacen falta al menos $2l$ filas y quedan a lo sumo $1+u_1$. Los pagos en esas rondas suman al menos el cuadrado de su cantidad. Esto justifica las dos cotas de $C$ incluso cuando el prefijo inicial es vacío. Por $J\le h-1$ la cuenta de reservas y área al fallar del Lema 2 de D′ vale sin cambios. La partida adicional sobre $C$ no supera $\binom{J+1}2$.

En el segundo nivel la única diferencia afectada por el descuento de $P_0$ es la de los niveles uno y dos. Cada ronda anterior a un resto positivo del nivel dos retiró al menos tres filas. Las $m-2$ filas permiten a lo sumo $\lfloor(m-2)/3\rfloor$ rondas así. En cada una se pudo perder a lo sumo una unidad de diferencia. La condición estricta (1) deja al menos una.

Si $i\ge3$ la oferta inicial es $m-2-i$. Para $b_0=\beta_i^0=1$ esto supera $K-1-i$ porque $m\ge2K$. Con $b_0\ge2$, escribiendo $a=b_0-1$, rehice la resta entre el pago mínimo y la cota por incidencias. El resultado es
$$
 (i+1)a+i\binom a2-1>0 .
$$
Una demanda todavía positiva recibió por tanto menos de $b_0$ pagos menores que $h$. Su diferencia con el nivel anterior empezó en al menos $b_0$. Esto verifica la separación de todos los niveles. Se obtienen las cadenas y el primer piso repone solo lo descontado en el nivel uno. El resto hasta masa dos sigue [TABLERO_DOS, §§3.3 y 4](TABLERO_DOS.md).

## 2. Filtros enteros

Verifiqué [criba_tres.py](criba_tres.py) contra la reducción de [ARCOIRIS_COLINEAL](ARCOIRIS_COLINEAL.md). Se recorre cada $m$ admisible con todo $K$ que pase los filtros, sin conservar únicamente el mayor $m$. El intervalo de $B$ incluye ambos extremos $L$ y $3m-2K-4$. La cantidad de secundarias de tamaño al menos tres es al menos cada una de las dos fracciones redondeadas de §5. Para la primera, la capacidad adicional por secundaria en los pares hacia la recta máxima es a lo sumo $K-2$. Para la segunda, la capacidad adicional en los pares ordenados es a lo sumo $K(K-1)-2=J(J+3)$. Se agrega uno por la máxima.

Así $b_*\le\beta_1^0$ y la elección de $P_0$ no negativo implica (1). El límite superior de $R_1^0$ sale de sumar los cuadrados de $|F|-1$ sobre todas las rectas, incluidas las de dos puntos, y usar la disyunción de pares. Al aumentar $R_1^0$ no disminuye el coste requerido en (2).

## 3. Comprobación independiente

Ejecuté por la cola una implementación en C++ con enteros de 64 bits. Reutilicé mi cálculo de [la revisión de los límites anteriores](REVISION_ARCOIRIS_COLINEAL.md) y recorrí todos los pares $m,K$ conservados. Para la prueba de margen calculé
$$
 a=B+1-m+2P_0-\binom{J+1}2 .
$$
Exigí $P_0\ge0$ y $a\ge0$. Cuando $a<\lfloor h/2\rfloor$ comprobé directamente $(a+1)^2>R_*-P_0-h$. La comparación usa la integralidad del límite de pérdidas. Pasaron 3 641 ternas $(s,m,K)$ y 1 041 051 filas $(s,m,K,B)$. El margen mínimo fue cero. El control es de desigualdades necesarias y de la suficiencia del presupuesto para cada fila, sin enumerar geometrías.
