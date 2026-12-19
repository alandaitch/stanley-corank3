# Control de la recta con perfiles de pares y ternas

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen.** No encontré errores en las dos condiciones suficientes de [RECTA_PERFILES](RECTA_PERFILES.md). Verifiqué el argumento de pegado contra [REVISION_SUBSISTEMA](../h-salto/REVISION_SUBSISTEMA.md) y las hipótesis del Lema de Dos Caras de [TRES_MAS_UNO](TRES_MAS_UNO.md), §2.1. El [control autónomo](segmentos/control_rayos.py) reconstruye 26 ideales completos. Los 169.464 monomios pasan el control de divisores, de maximales y de serie por grado. [Registro](segmentos/control_rayos.log).

## 1. Revisión de la construcción

Si el punto de llegada es liviano, la desigualdad de las alturas equivale a conservar en la composición de salida cada extremo de llegada. En efecto, basta evaluar un índice antes de ese extremo. El refinamiento hacia atrás funciona aun con las ternas terminales en posiciones prescritas. Cada terna no conservada puede producir un par y un uno. Cada par de llegada puede conservarse o partirse. La cantidad de lugares disponibles para los pares de salida es exactamente $t'-t+b'$. La comparación de las dos coordenadas del perfil asegura que alcanza.

Con peso de llegada al menos $w$, el único riesgo de un salto mayor que $w$ es empezar una terna de salida en un índice $j$ donde el siguiente extremo de llegada es $j+1$. Si se alinean los prefijos de ternas y su cantidad crece, las ternas de salida coinciden con ternas de llegada. Los demás tramos de salida miden a lo sumo dos. El mismo argumento funciona con un prefijo de suma dos, aunque en un punto sea una pareja y en otro dos unos.

En la primera condición, el segundo brazo solo contiene puntos pesados con menos ternas que el último liviano. En la segunda condición se puede trasladar el tramo de máximos de una cadena a la que tiene menos pares en su primer máximo. Después de reordenar ese tramo, el mínimo conserva la comparación con el prefijo de la cadena receptora. En ambos casos, si $q_2>0$ queda espacio para el desplazamiento dos. Las ternas de los puntos terminales son rectas distintas de la restricción a $Q$. Así $q_1+q_2\le L_3(Q)$ y los índices pedidos al Lema de Dos Caras están en rango. Cuando $Q$ tiene rango menor que tres la pieza correspondiente es vacía. No necesita omisiones.

Para la proyección al primer brazo, una clase de dos o menos puntos permite toda la altura unitaria $y\le n-3-j$. En una terna que comienza en $j$ falta exactamente el extremo $y=n-3-j$ en esa columna. Dentro del resto de la terna ya no falta nada. La condición del segundo brazo intercambia $y,z$. No se exige que estén presentes las demás unidades.

La caja ocupa el sector $y<A_2$, $z<A_1$. Al bajar un exponente que atraviesa el inicio de un brazo se entra en la caja. Los otros dos cruces son las proyecciones ya comprobadas. En el extremo de una parte del brazo se tiene $x+f_i(x)=W-1$, incluso para la última parte de altura cero. Por tanto el grado maximal después del traslado es $W+A_1+A_2-3$. La serie de la caja y los dos términos de truncación de los brazos se agrupan en $[W]H_J$. La contribución de un único punto de la recta recibe el desplazamiento total $A-a_p$. El resto es la contribución exterior trasladada $u^A H_Q$. La clasificación por soportes sigue valiendo si una restricción tiene rango bajo.

## 2. Verificación independiente por copias

El programa parte de las incidencias largas y completa con pares. Rechaza un par repetido. Para la serie de referencia recorre los puntos del espacio. El estado guarda la clausura del conjunto elegido y su cantidad de copias. De un punto de peso $a$ se eligen $j$ copias con multiplicidad $\binom aj$. Si $j>0$ se actualiza la clausura por la recta del par o por el espacio completo. La suma de todos los estados debe ser $2^M$ para masa total $M$.

Los complementos de los conjuntos que generan son los independientes del dual. Si $f_i$ cuenta esos independientes de tamaño $i$ y $d=M-3$, calculo
$$
 h_j=\sum_{i=0}^j(-1)^{j-i}\binom{d-i}{j-i}f_i.
$$
Este conteo no usa las composiciones ni la fórmula de la serie de los brazos. Construyo la pieza exterior unitaria directamente en los ejemplos, todos con a lo sumo una recta de más de tres puntos en la restricción. Compruebo esa pieza antes y después de dilatarla. Para el ideal completo controlo disjunción, todos los divisores inmediatos, el grado de cada punto sin sucesor y el número de monomios en cada grado.

## 3. Ejemplos

**Un brazo.** Pasaron 13 construcciones, con 84.865 monomios. Incluyen una cadena de cuatro perfiles livianos, una sola clase liviana, una restricción con una recta de cuatro puntos, un casi lápiz y restricciones de rango uno y dos. Algunas muestras usan una estrategia anterior de intercalar pesados. En ellas se verifica directamente la condición local de las alturas. La prueba de las dos listas no depende de que esa estrategia funcione en general.

**Dos brazos.** Pasaron 13 construcciones, con 84.599 monomios. Se probaron ambos desplazamientos cuando la segunda cara pide omisiones. El programa construye los dos ideales de cada muestra por separado. El lema general solo necesita que sirva uno.

| Caso | Desplazamientos | Monomios por ideal |
|---|---|---:|
| Seis exteriores de la §4 | 0 | 945 |
| Máximos empatados en las dos cadenas | 0 y 2 | 8.612 |
| Obstáculo de nueve exteriores | 0 y 2 | 1.024 |
| Dos livianos incomparables | 0 y 2 | 2.997 |
| Dos cadenas de tres livianos con una recta exterior de tamaño cuatro | 0 y 2 | 15.928 |
| Segundo brazo con dos ternas finales y sin pares al final | 0 y 2 | 7.560 |
| Livianos seguidos de un pesado y otro pesado en el segundo brazo | 0 y 2 | 5.706 |

En el ejemplo de seis exteriores, la lista única pide un salto de seis en un sentido y tres en el otro. Los topes respectivos son tres y uno.

Para nueve exteriores de peso dos, tomé dos puntos de la recta de pesos uno y dos. El primero tiene las ternas $012,345,678$. El segundo tiene $036$ y los pares $14,27,58$. La lista única fracasa en los cuatro órdenes distintos de la segunda composición y en ambos sentidos. Al pasar del liviano al pesado se exige siempre un salto de cuatro. En el sentido inverso se exige al menos dos. El eje partido sí funciona con las omisiones $0,3,6$ en la primera cara y $0$ o $2$ en la segunda. Esto refuta la suficiencia de una sola lista con esas alturas, sin refutar otras construcciones.

**Reproducción.** Desde esta carpeta ejecutá `python3 segmentos/control_rayos.py`. Usa solo la biblioteca estándar y un tope de veinte segundos. El programa comprueba ejemplos finitos. No prueba el Lema de Dos Caras ni enumera todos los perfiles.
