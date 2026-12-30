# Revisión de Cinco a ocho impares

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Las incidencias con dos recuentos por triple

Revisé [Cinco a ocho impares](CINCO_A_OCHO_IMPARES.md). En la restricción a los impares, cada pareja distinta determina una recta, así que $\sum\binom i2=\binom u2$. Las incidencias entre impares y puntos de peso al menos dos tienen $ud-p$ parejas de puntos distintos. Al sumar sobre las rectas, cada coincidencia en un triple se cuenta tantas veces como rectas por ese punto, luego se añaden $p+F_3$. La suma es $ud+F_3$. Restando la cuenta de incidencias simples $u+F+F_3$ se obtiene la segunda identidad de (1). La última resulta al distinguir en esa misma cuenta simple las rectas con $i$ impar y usar $g=l+m_3-F_3$.

En las reducciones, cada uno de los tres conjuntos de pesos mencionados tiene complemento de un solo peso. Por eso puede exigirse que tenga rango tres. Si no hay unitarios, todos los impares son triples y tienen rango tres. En (2) de [Rango tres entre los triples](RANGO_TRES_ENTRE_TRIPLES.md) la letra $u$ de esa referencia vale cero y $t=p$. Sus cotas $2\tau\le p-2$ y $\tau\ge p-2$ se contradicen.

Para (2), fuera de $\mathcal S$ y con corte positivo, $(i-2)(j-2)$ solo sería positivo si $i,j\le1$, imposible por la masa. En las rectas de corte nulo $i(j-1)\le0$. La cuenta de $o$ descuenta en $\mathcal S$ la parte par $c-(c\bmod2)$. La sustitución en $F-o-2R+u$ da el lado derecho de (2) más $2l$ como cota inferior, luego se puede omitir ese último término. Para $v=20$ la expresión inicial $(u-4)v-u(u-1)$ vale respectivamente $0,10,18,24$. Si $a\ge5$ es el mayor $i$ de $\mathcal S$, una contribución positiva de $a(a-1)$ se conserva, y el descuento de toda la suma es a lo sumo $(a-4)(W-a)/2$. Se obtiene el producto del artículo, no negativo pues $u\le8$, $a\le7$ y $v\ge20$.

## 2. Transferencia

En [Perfiles de cinco a ocho unitarios](PERFILES_DE_CINCO_A_OCHO.md), abreviado PU, las restricciones sobre la lista de entradas impares dependen del rango de la restricción y de sus parejas de puntos distintos. El doble recuento de los triples no modifica esas parejas. Además la masa exterior es $(u-i)+2(d-j)$, y $(u-i)+(d-j)\ge6$ aunque algún punto esté contado dos veces. Esto conserva las cotas de asignación. La diferencia usada en la puntuación de PU queda exactamente
$$
     \sum ij-m_3-(O+3o)/2=ud-g+l-(O+3o)/2.
$$
Las contribuciones $F_3$ desaparecen. Las omisiones para $i=2,3,4$ se rigen por la masa igual que en PU. Una recta de masa tres de la simplificación posee dos o más puntos, por lo que solo cabe una pareja de pesos uno y dos o una terna de unitarios. Esto verifica también la cota superior de PU. Para $g\ge l$ y $d\le31$ se cumplen todas las condiciones de los perfiles de esa nota.

Para $d\ge32$ la segunda identidad de (1) permite separar el término de una recta $A_0$ y da la igualdad del §3. En [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md), abreviado AS, §4, las cotas de $i$ en las demás rectas usan solo la intersección en un punto a lo sumo y la maximalidad de $a$. Los descuentos de $i(j-1)$ usan la masa y las paridades. Cuando $v=1$ se preserva $z\ge5$ por los seis exteriores. Así siguen vigentes las filas de la tabla de AS y su cuenta de incidencias (10) por la restricción a los impares. Para masa exterior $T\le7$ no puede haber allí un triple. Los cinco o más unitarios exteriores ven al menos $d-1$ puntos interiores distintos en rayos distintos cada uno. Por tanto $F\ge5(d-2)$. Las demás estimaciones de colocación de AS usan las cotas transferidas, $g\ge0$ y las relaciones del tablero.

Para $u=5$ comprobé los dos casos de [Cinco unitarios](CINCO_UNITARIOS_DOS_CAIDAS.md), abreviado CU. Con a lo sumo tres impares en cada recta se conserva $i(j-1)\le3c/2-[c\text{ impar}]/2$. Las diez parejas, el número de ternas y las cuentas de CU, §5, son los de la restricción a los impares. Si $a=4$, fuera de $A_0$ se tiene $i\le2$. Con $i=1$ necesariamente $j\ge1$ porque una recta contiene al menos dos puntos. En $j=1$ la holgura $c-i(j-1)$ es cero y en $j\ge2$ es $j-2$. Para $i=0,2$ es par. Esto conserva el razonamiento de paridad de CU hasta su (7).

La conclusión sobre cuatro dobles exteriores distintos de CU no se necesita. El número de cortes de uno en la excepción es $2z+1\ge11$. Las marcas de lado diez del artículo dejan 14 celdas de edad dos en vez de diez y dan coste 13 en vez de 15. El traslado es par en ambos ejes y todos los pasos que saldrían por arriba o a la derecha caen en la diagonal eliminada. Los desplazamientos por abajo o a la izquierda no cubren una esquina inferior izquierda de los cuadrados ordinarios. El ajuste coincide con $D=q+4$ y $F=F_0-2$.

## 3. Tramo numérico y segunda lectura

Preparé el [control independiente](revision_cinco_a_ocho_impares/prueba.cpp) antes de consultar el programa del artículo. Se adaptaron los controles propios de PU y de [Tableros de dos triples](TABLEROS_DE_DOS_TRIPLES.md), abreviado TD. El [registro](revision_cinco_a_ocho_impares/prueba.log) se reproduce desde su carpeta con aserciones activas.

~~~sh
c++ -O3 -std=c++17 prueba.cpp -o prueba
./prueba ../maximales_cinco_a_ocho_impares.txt | diff - prueba.log
~~~

El programa enumera las cantidades de entradas $i=3,\ldots,7$ y calcula la de doses por las parejas que quedan. Se agrupan las listas por $R$. Dentro de cada paridad se calculan sumas de prefijos de cortes. Para una entrada de tamaño al menos cinco se reserva el mayor corte admisible y se borra del prefijo usado para las entradas menores. Si hay cuatros el intervalo de sus asignaciones se borra antes de elegir los doses. Así se obtiene la misma puntuación máxima definida en PU.

Al colocar triángulos se puede reservar el último corte de uno para el inicio del siguiente, porque los dos triángulos contiguos tienen intervalos de columnas disjuntos. Hay $C$ parciales y se consumen $\sum m$. Una pieza tiene variación de coste $3(v-b)+b$, un desarme suma dos y las marcas adicionales tres cada una, de donde sale el número de marcas adicionales del §4. El control cuenta las distancias a las marcas y admite las cinco ternas $(m,v,b)$ del artículo. Para las dos de mayor $b$ de lado diez usé otras disposiciones con las mismas cantidades. Se recorren las combinaciones por suma de sus parámetros y de los cuadrados consumidos.

La primera ejecución de revisión permitía este criterio también con $D-q>9$ y resolvió tres perfiles adicionales antes de interpolar. Con el mismo límite de nueve que usa el programa del artículo coinciden los recuentos intermedios. La interpolación toma las edades desde arriba y a la derecha, con grupos reducidos como en TD.

Para las parejas, el programa distingue los tres pesos originales y comprueba el límite sobre las cantidades de cada uno de ellos en dos rectas distintas. Al completar las líneas de masa hasta cuatro se eliminan dos variables. Con $y=-g$ ponemos
$$
       r_0=y_0-y-Z,\qquad s_0=D-m_c+l+1-Y-G .
$$
Entonces $r=r_0+2P$, $s=s_0-P$ y se requiere
$$
 \max(0,\lceil-r_0/2\rceil)
 \le P\le \min(\lfloor Z/2\rfloor,s_0,X-3r_0-6s_0).
$$
Basta probar que el intervalo es no vacío. Con el menor valor admisible se comprueba asimismo la igualdad de $3F$ de TD, §5. La etapa de los cortes positivos conserva como cota inferior de $3F$ el aporte $aW-\sum_{\rm todos}c(c+4)+\sum_{\rm elegidos}c(2j+3h)$, pues cada corte posterior añade una cantidad no negativa. No se usa la cota de TD para $V+2A'$ que requeriría restringir el número de triples.

Se obtienen 6 340 283 listas, 69 367 casos después de los criterios, 12 945 después de interpolar y 143 vectores tras considerar las parejas. Los coeficientes iniciales se recuperan por las diagonales acumuladas del tablero. Los certificados se verifican por división sucesiva desde los maximales, recuperando los 2 519 coeficientes y exactamente el conjunto pedido de vectores. En la segunda lectura revisé también las disposiciones triangulares del artículo y ejecuté su control. Reproduje su registro sin diferencias. No quedaron objeciones pendientes.
