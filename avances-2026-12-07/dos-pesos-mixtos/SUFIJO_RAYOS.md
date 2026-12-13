# Dos listas con rayos largos al final

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

Sea $T$ una recta completa en un espacio lineal simple de rango tres. Los puntos de $T$ tienen pesos enteros positivos propios $a_p$. Los $n$ exteriores de $Q$ pesan lo mismo, $w$. Los puntos de $Q$ sobre cada recta por $p\in T$ distinta de $T$ forman un rayo. No hay cota sobre el tamaño de un rayo.

## 1. Criterio

**Teorema.** Repartamos los puntos de $T$ en una o dos listas ordenadas. Demos a cada punto una composición $P$ de $n$ con las longitudes de sus rayos. Escribimos $e_P(j)$ para el primer extremo de parte estrictamente mayor que $j$, con $0\le j<n$. Basta lo siguiente para que el vector $h$ del dual de la expansión ponderada sea una O-sucesión pura.

- Entre cada par consecutivo de una lista, con punto de llegada $p'$ y composiciones $P,P'$, se cumple
$$
 w(e_P(j)-e_{P'}(j))\le a_{p'}\qquad (0\le j<n).
$$
- Cuando $Q$ tiene rango tres, sea $K$ el tamaño de su recta mayor. En la composición final de cada lista, todas las partes de tamaño al menos tres quedan en un sufijo de suma a lo sumo $K$. Se permite el sufijo vacío.

*Prueba.* Usamos el pegado de [RECTA_PERFILES, §3](RECTA_PERFILES.md). En ambos brazos $x$ es el eje común de los cortes. Las alturas antes de sumar la masa que falta de la lista son $w(n-e_P(j))$ para $jw\le x<(j+1)w$. La primera condición es exactamente la monotonía de las alturas totales entre centros consecutivos. El cierre hacia la caja común, el grado de los maximales y la identidad de series de esa sección solo usan los extremos de las partes. No dependen de una cota sobre su longitud.

Falta el cierre desde la pieza de $Q$. Si tiene rango tres, usamos [D′](../../continuacion-2026-11-27/informe.md) con la recta mayor como final. Apilamos en $x$ y luego dilatamos por $w$. Hay $n-K$ pisos unitarios. Por tanto todo punto unitario $(j,y,z)$ antes de dilatar cumple
$$
 j<n-K,\qquad j+y+z\le n-3.
$$
Para cualquiera de las composiciones finales, el índice $j$ es anterior al sufijo. Luego $e_P(j)\le j+2$. En la cara $z=0$ se sigue que
$$
 y+1\le n-2-j\le n-e_P(j).
$$
En la cara $y=0$ se obtiene la misma cota para $z+1$. Así los dos bordes dilatados caben a la vez. Si $Q$ tiene rango menor que tres su pieza es vacía. La clasificación por soportes sigue siendo válida, incluso cuando la escalera de un centro con un único rayo es vacía. $\square$

## 2. Un rayo de tres o más y cualquier cantidad de pares

Supongamos que cada centro tiene a lo sumo un rayo de tamaño al menos tres. Escribimos $s$ para el tamaño de ese rayo o cero en su ausencia. Escribimos $b$ para el número de rayos de tamaño dos. Definimos el perfil
$$
 (s,s+2b).
$$

**Corolario.** En estas hipótesis basta cualquiera de las dos condiciones siguientes.

1. Todos los perfiles se reparten en dos cadenas crecientes coordenada a coordenada, admitiendo empates.
2. Los perfiles de los puntos con $a_p<w$ forman una cadena.

En particular, si cada centro tiene un solo rayo no unitario o ninguno, la conclusión vale para todos los pesos. También basta que haya a lo sumo dos valores distintos de $s$ entre todos los centros, contando el cero si aparece.

*Prueba.* El perfil de salida está dominado por el de llegada exactamente cuando
$$
 s\le s',\qquad b\le b'+\left\lfloor(s'-s)/2\right\rfloor .
$$
Estas condiciones equivalen a poder refinar la composición de llegada para obtener la de salida. El único bloque grande de salida, si existe, debe entrar en el único grande de llegada. Allí reservamos sus primeros $s$ lugares. El resto admite hasta $\lfloor(s'-s)/2\rfloor$ pares, además de los $b'$ ya disponibles. Elegimos exactamente $b$ y dividimos lo demás en unos. Con $s'=0$ solo se eligen pares entre los disponibles.

Podemos fijar libremente la composición final de cada cadena y refinar hacia atrás. Ponemos el rayo grande al final. Si existe y $Q$ tiene rango tres, es una recta de $Q$ de tamaño a lo sumo $K$. El refinamiento conserva los cortes de llegada y da $e_P(j)\le e_{P'}(j)$. Esto prueba la primera condición.

Para la segunda usamos una lista de livianos por refinamiento. En la otra ordenamos los demás por $s$ no decreciente. En cada composición de esa segunda lista ponemos el rayo grande al final. En el tramo largo de salida también estamos en el tramo largo de llegada, con el mismo extremo $n$. En el resto la salida tiene partes de tamaño a lo sumo dos y el salto de extremos es a lo sumo uno. El peso de llegada lo absorbe. Esto prueba la segunda condición.

Cuando solo hay un rayo no unitario, los perfiles son $(0,0),(0,2)$ o $(s,s)$ para $s\ge3$. Son una cadena. Con dos valores de $s$ basta agrupar por ese valor. $\square$

## 3. Orientación y límites

La primera propuesta intercambiaba el eje común con la altura de cada brazo entero. Eso podía sacar el brazo de la caja. La masa restante de la lista se suma a la altura, que puede superar $nw$. En la prueba se mantiene el eje común y se ponen las partes largas al final.

El refinamiento se conserva al invertir las dos composiciones. La desigualdad de saltos para pesos grandes sí puede cambiar. Por ejemplo, con $P=(1,1,1,3,1)$ y $P'=(3,2,2)$ el máximo de $e_P-e_{P'}$ es uno. Con las dos composiciones invertidas da dos. Por eso pedimos la desigualdad en la orientación usada.

[Revisión del caso con un solo rayo y de las dos listas](REVISION_UN_RAYO.md). La [segunda revisión](REVISION_SUFIJO_RAYOS.md) comprueba también seis ideales completos. La prueba es a mano y no usa los certificados de nueve exteriores.
