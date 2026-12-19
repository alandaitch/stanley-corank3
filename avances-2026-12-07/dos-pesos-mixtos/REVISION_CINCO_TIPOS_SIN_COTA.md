# Revisión de los cinco tipos sin la cota del prefijo

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [CINCO_TIPOS_SIN_COTA](CINCO_TIPOS_SIN_COTA.md) y [su verificador](control_cinco_sin_cota.py). La prueba combina una tabla finita y una inducción sobre tamaños.

## 1. Tabla y reducción

Si $H>S(r)$, el mínimo $k$ con $S(k)\ge H$ es mayor que $r$ y no excede $\min(b-1,c)$. Por tanto $1\le l\le\min(p-1,q)$. Las dos estimaciones de capacidad de [CINCO_TIPOS_TRES_COLORES](CINCO_TIPOS_TRES_COLORES.md), §2, solo usan la fórmula de $h_s$ y las cotas por pares. Siguen valiendo aquí.

El programa lee la propia tabla y elimina cada terna de parámetros de un conjunto inicial exacto. Comprueba las masas en letras, los máximos de parejas puras, las cantidades de X y la forma de cada salida. Abre L y S solo en el destino. El test sobre los dos coeficientes garantiza el intervalo $[0,\beta]$ porque $\beta-\gamma$ y $\gamma$ son no negativos y suman $\beta$. Cubre todos los pasos superiores decrecientes, los de igualdad y la salida desde cero.

**Comprobado.** Repetí el verificador por la cola con tope interno de cinco segundos. Pasaron las 14 filas y las 92 ventanas entre listas. Son doce filas con siete comparaciones y dos con cuatro. No se enumeraron matroides.

**Inducción.** La reducción simultánea conserva $p-l$ y $q-l$. Para $l\ge2$ termina con $l_0=2$ o $3$, sin bajar $q$ de dos. Para $l=1$ se conserva $q=1$ si era uno y en otro caso se llega a dos o tres. Las paridades de las diferencias dan exactamente las filas de base. Nunca se requiere una lista superior ausente.

Al anteponer LS y XX la masa añadida coincide. El corte medio de XX alcanza el final de L con diferencia $\beta-\gamma$. Al añadir una pareja pura al final, el inicio viejo de esa pareja supera al nuevo en $\beta$. El corte interior nuevo alcanza el inicio viejo con diferencia $\beta-w$, donde $w$ es el peso de la letra añadida. El final alcanza el anterior con diferencia $\beta$. Los aumentos en dos de cada cantidad de letras agregan exactamente una pareja pura superior por clase aumentada.

## 2. Salida y colas

Las salidas ordinarias empiezan con todas las X. En el resto se pueden fijar parejas disjuntas de letras iguales contiguas, con la posible C suelta al principio. Añadir dos letras iguales al final conserva esa propiedad sin exigir que cada clase forme un único intervalo.

Desde CX la forma general es una serie de X, luego C y X, y por último una cola formada por pares de letras iguales. En particular la C excepcional queda siempre inmediatamente antes de la última X. Eliminar una B externa a las X no altera esa adyacencia. En cualquier cola se puede quitar la B suelta o, si falta, un miembro de una pareja dejando su compañero suelto. Se mantienen todas las demás parejas.

Al bajar por primera vez el número de X se elimina la B de la última X. La C liberada toca la posible C suelta, a su derecha en el caso ordinario y a su izquierda en el excepcional. Las X restantes forman un prefijo regular. En las bajadas siguientes $s=h_s$ antes del paso y la cola es exclusivamente de C. De aquí salen simultáneamente las dos capacidades. Las parejas puras pueden cerrarse o abrirse según el piso por la ventana de la palabra con una B máxima suprimida.

La serie y la proyección final se conservan por el pegado de la nota anterior. El resultado no incluye las ternas con dos puntos de $A$ ni rectas internas de $B$ de longitud mayor que tres.
