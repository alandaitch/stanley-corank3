# Cuatro colores con geometrías internas

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Resultado

Usamos las cuatro clases no vacías $A,B,C,D$, de tamaños $a,b,c,d$ y pesos $\alpha\ge\beta\ge\gamma\ge\delta>0$ de [CUATRO_COLORES_TERNAS](CUATRO_COLORES_TERNAS.md), abreviada CT. Todas las rectas **mixtas** de tres o más puntos son ternas con tres colores distintos. Escribimos $Y$ para la cantidad de ternas $BCD$.

Decimos que una clase de $n$ puntos tiene primer piso libre si su problema unitario admite una pila virtual en un eje de espesores uno y masas $n-1,\ldots,0$, con la primera composición de puras unidades. Usamos la convención de la pieza vacía en rango menor que tres. Los pisos positivos posteriores a una caída de rango deben seguir realizándose en el formato indicado hasta llegar a masa cero.

**Teorema.** El vector $h$ del dual de la expansión es una O-sucesión pura bajo estas hipótesis.

- Las clases $A,D$ admiten geometrías internas arbitrarias.
- La clase $C$ tiene primer piso libre.
- La clase $B$ no tiene ternas ni rectas mayores internas, o bien tiene primer piso libre y $Y\le (b-1)\min(c,d)$.

En particular siempre se admiten las dos clases extremas arbitrarias si las otras dos no tienen rectas internas de tres o más puntos. En §2 se permiten muchas ternas internas de $B,C$. La construcción es a mano, usando el resultado unitario [D′](../../continuacion-2026-11-27/informe.md).

## 2. Cómo verificar el primer piso

Si todas las rectas internas tienen a lo sumo tres puntos, basta y es suficiente en el formato de composiciones de unos y doses que la cantidad de ternas internas sea a lo sumo
$$
 \sum_{r=1}^{n-2}\lfloor r/2\rfloor
 =\lfloor (n-2)^2/4\rfloor
$$
para $n\ge2$. Con un punto sirve la lista vacía. En efecto, reservamos el primer piso sin parejas y distribuimos en los demás tantas parejas como ternas haya. En masa $r$ caben $\lfloor r/2\rfloor$. La ventana unitaria es automática porque entre cortes hay distancia a lo sumo dos. Cada pareja resta una unidad del polinomio de Tutte, exactamente la corrección por terna. Esto también fuerza la cantidad necesaria de parejas en este formato.

En particular basta $n\ge9$. Para $n=9$ caben doce, el máximo por los pares. Para $n\ge10$, $(n-2)^2/4\ge n(n-1)/6$ y la cantidad de ternas es entera. Para otras geometrías se puede usar [GIRO_EXTERIORES, §2](GIRO_EXTERIORES.md) bajo sus hipótesis.

## 3. Preparar las columnas de $A$

Usamos las listas de CT, §§2 y 3, sobre $B,C,D$ sin las letras pendientes de $A$. Se construyen únicamente con las frecuencias mixtas. Los argumentos sobre emparejamientos siguen siendo válidos porque en una terna mixta nunca se usan dos puntos del mismo color.

Ponemos $T=B\cup C\cup D$, de masa $M$. Para cada lista sobre $T$ usamos su escalera de altura $g_j(z)=M-P_j(z)$, donde $P_j(z)$ es el primer corte estrictamente mayor que $z$, incluidos los finales. Numeramos las listas por $0\le j<a$ en el orden de CT. Cada corte de la lista siguiente tiene uno de la anterior en la ventana de ancho $\alpha$. Esto se demostró en CT, §4, dentro de la palabra sin letras de $A$, con sus extremos incluidos. Así $g_{j+1}(z)\le g_j(z)+\alpha$.

Aplicamos [COLORES, §2](COLORES.md). En $j\alpha\le x<(j+1)\alpha$ y $0\le z<M$ ponemos altura en $y$ igual a
$$
 (a-1-j)\alpha+g_j(z).
$$
Adjuntamos la pieza interna de $A$ trasladada en $M$ por $z$ y la pieza de $T$ trasladada en $a\alpha$ por $x$. La primera cabe por el grado del ideal unitario dilatado de D′. La segunda debe caber en la escalera de $g_{a-1}$, lo que verificamos en §4.

La cuenta de COLORES admite estas listas virtuales. Sin fusiones se cuentan los soportes que tocan ambas clases de la partición $A,T$ en ausencia de rectas mixtas entre ellas. Cada fusión resta la corrección por terna con un punto de $A$. CT realiza las frecuencias exactas. Los soportes de $A$ o de $T$ se cuentan en las piezas adjuntas. La prueba de pureza de COLORES solo requiere las masas, las ventanas y las dos inclusiones.

## 4. La pieza de $T$

Construimos una pila por $x$, con escaleras en $z,y$, empezando por los $b$ pisos de $B$. El último orden de CT sobre $T$ se abre y se quita la letra designada de $B$. En los dos casos siguientes la primera lista de $B$ es esa palabra con algunas parejas marcadas de $C,D$ fusionadas o ninguna. La ventana desde la última columna de $A$ vale por la verificación de CT, §4, al suprimir una letra de peso máximo $\beta$.

1. Si $B$ no tiene rectas internas largas, seguimos CT en todos los pisos de $B$. Usamos $Y$ activaciones en las $b$ filas de $\min(c,d)$ parejas marcadas. La última palabra abierta, después de eliminar todas las letras de $B$, se usará para el primer piso de $C$.
2. Si se aplica la segunda hipótesis sobre $B$, el primer piso va totalmente abierto, incluso en las letras de $C,D$. Puede recibir cualquier lista siguiente de masa menor en $\beta$, pues sus partes miden a lo sumo $\beta$. Desde el segundo piso usamos delante la composición interna de $B$ de ese piso dilatada por $\beta$, y detrás una palabra fija de $C,D$ con $\min(c,d)$ parejas disjuntas disponibles. Para alcanzar $Y$ las cerramos de forma creciente, sin reabrirlas. Esto es posible porque hay $b-1$ pisos disponibles. Basta llenar las posiciones desde el último piso hacia el segundo, completando una pareja antes de pasar a la siguiente. Los cortes del prefijo tienen la ventana interna. Los de la cola estaban desplazados en $\beta$ en el piso anterior porque solo se han quitado cortes en esa palabra. Si $b=1$ no hay pisos adicionales y $Y=0$.

En ambos casos el primer piso de $C$ se obtiene abriendo la última palabra, quitando una letra de peso $\gamma$ y dejando todo lo demás individual. La ventana de CT se aplica con esa letra máxima. Esta lista se permite porque $C$ tiene primer piso libre. Conserva el multiconjunto de partes previsto, aunque se intercalen las letras de $D$ de otra manera. Como todos los saltos miden a lo sumo $\gamma$, a partir del segundo piso podemos usar las composiciones internas de $C$ dilatadas por $\gamma$ y después todas las letras de $D$ en un orden fijo. La ventana vale por la misma verificación de prefijo y cola. Al terminar los pisos de $C$ quedan solo las letras de $D$, todas sueltas. Dan la cara necesaria para el ideal unitario de $D$ dilatado por $\delta$, que se coloca después. Esto incluye $c=1$.

Para la serie de esta pila, sin fusiones la lista de cada piso corresponde al uniforme sobre los puntos restantes. Sustituir las letras de una clase por su composición interna cambia el polinomio de la lista solo por sus términos de partes. En efecto, en variable $u$ de Tutte, para lista de masa $S$ y partes $l$ el numerador de rango dos es
$$
 u^S-1-\sum_l(u^l-1)
$$
con denominador $(u-1)^2$. Así las diferencias por las listas internas de $B,C$ son las mismas que si esas clases estuviesen solas. Se multiplican por el factor del pivote correspondiente y se suman como en [PILA_ARCOIRIS, §2](PILA_ARCOIRIS.md). Dan sus correcciones internas exactas. La pieza de $D$ ya lleva la suya. Las $Y$ fusiones restantes dan las de las ternas $BCD$. La masa y las ventanas dan la pureza y la inclusión en la última columna de $A$. Esto concluye el teorema. $\square$

## 5. Límite

Para usar la segunda opción de $B$ se deja un primer piso sin fusiones. Si $Y>(b-1)\min(c,d)$ las filas restantes no alcanzan por la cota de un emparejamiento. Esto ocurre, por ejemplo, cuando $b=c=d$ y las ternas de esas tres clases forman un cuadrado latino completo. La primera opción no pierde ese piso, pero tampoco paga correcciones internas de $B$.

[Revisión independiente](REVISION_CUATRO_COLORES_INTERNAS.md).
