# Revisión independiente de la inserción de centros en un eje

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [MASAS_H](MASAS_H.md) en sus tres apartados. La desigualdad (1) basta para la inducción en un eje. Es suficiente, sin pretensión de necesidad. La revisión es matemática y toma como antecedentes el cierre de H y las propiedades de pared indicadas en [PARED_H](PARED_H.md). No repetí el cómputo de CIERRE_H.

## 1. Descuentos de la primera cara

En el [Lema 15 de RY](../../avances-2026-11-29/rayos/RESULTADO.md), la torre tiene $n-g_f$ posiciones y la última altura es $g_f>0$. La mayor altura es $n-1-j_1$. En la torre mixta la parte alta, si existe, empieza por el mayor valor $g_j-1$ de los rayos no finales. Si la parte alta es vacía, el primer descenso de la parte baja también empieza por ese valor. Por tanto los descuentos unitarios son exactamente $g_f$ y $\max_{j\ne f}g_j$.

Comprobé la elección de $f$ en las rutas de PARED_H. En el pegado directo se usa el primer rayo. En [SALIDAS_H](SALIDAS_H.md) se usa el cuarto o el pegado directo. La aplicación de [EXTERIOR_H](EXTERIOR_H.md) usa el cuarto. Los dos tableros de [UMBRAL_H](UMBRAL_H.md) usan el primero y el cuarto. La variante de [CIERRE_H](CIERRE_H.md) cambia las filas de pago sin cambiar el final de la torre. Cuando todas las exteriores son pares, las demandas ordinarias se anulan y se puede usar el primero. Los descuentos son así el máximo y otro valor al menos igual al cuarto. Si faltan rayos para definir un cuarto, ambos tamaños son al menos uno. Hay al menos dos rayos porque $Q$ tiene rango tres.

La dilatación multiplica los largos por $w$ y deja grado a lo sumo $nw-2$ en la pared. Los maximales defectuosos siguen cubiertos por la proyección. El [Lema 14 de RY](../../avances-2026-11-29/rayos/RESULTADO.md) coloca la pared en todo el primer tramo de anchura $a_1$. La cara inicial es exactamente esa pared, incluso si contiene un maximal bajo.

## 2. Paso en el mismo eje

Al insertar $p_i$, la masa $d_i$ adicional en la última clase proviene de la recta $p_ip_{i-1}$. Si es positiva, era una clase entera en la contracción anterior, de donde $d_i\le M_{i-1}$. Si $d_i\le m_{i-1}$, asignamos el descuento menor a la dirección horizontal y el mayor a la vertical. Si $d_i>m_{i-1}$, invertimos la asignación. Así los dos límites de la cara son simultáneos. La transposición no cambia el grado ni los bloques de la grilla.

Las partes de masa mayor que $a_{i-1}+g_{i-1}$ fuera de la clase final ocupan el prefijo. La menor altura en ese prefijo es $W+a_{i-1}-S_i$, que por (1) cubre el largo vertical. El límite horizontal excluye la parte final, incluido el caso $d_i=0$.

Antes de la última clase, cada prefijo previo $c$ es múltiplo de $g_{i-1}$ porque allí solo se usan puntos anteriores a $p_{i-1}$. Si un bloque de la cara llega a $z\ge c$, su extremo derecho es al menos $c+g_{i-1}-1$. Por grado $W-2$, la altura necesaria es a lo sumo $W-c-g_{i-1}$. La nueva parte de masa $l\le a_{i-1}+g_{i-1}$ ofrece al menos esa altura. En la igualdad, la última celda entra sin perder una unidad.

Se aplica [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md). La escalera nueva tiene al menos dos partes. Su primer y último tamaño son $L_i$ y $a_{i-1}+d_i$. El mayor de ambos es $M_i$ y el menor es $m_i$. Sus cortes y alturas son múltiplos del nuevo máximo común divisor. Esto restituye las hipótesis para la siguiente inserción.

## 3. Extremos y alcance

Con dos puntos, fuera de la clase de $p$ todas las masas de la segunda contracción son a lo sumo $hw$. Por tanto $a_p\ge(h-1)w$ da $S_2=0$. Si el fondo es de rango dos se completa su recta y se aplica [CUBO](../h-salto/CUBO.md) con hasta dos exteriores. Si tiene un único punto, los tres puntos del sistema deben ser independientes. Se puede elegir la recta de dos de ellos y usar el mismo resultado.

En el ejemplo positivo de §3 solo puede exceder el umbral el rayo de masa $sw$. El control de $d$ habilita $D_2=M_1\ge sw$. En el ejemplo negativo los ocho ordinarios están en dos rectas disjuntas de cuatro. Agregar $q$ a ambas respeta la unicidad de los pares. El punto libre $p$ deja descuentos uno y uno. Para el orden indicado, cada una de las dos clases de cuatro supera el umbral tres. Resulta $S_2=8>3$. Al invertir el orden solo hay clases unitarias fuera de la última. El fallo afecta a esa elección de orden y a ese criterio.
