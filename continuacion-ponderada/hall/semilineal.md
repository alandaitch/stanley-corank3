# Decidibilidad exacta con simplificación fija

Sea S un espacio lineal no colineal sobre m puntos.
Para cada vector positivo a, N(a) repite sus puntos con esas multiplicidades.
Su dual tiene rango n−3, donde n es la suma de los pesos.

**Proposición.** Los pesos que admiten cualquier certificado puro forman un conjunto efectivamente semilineal.
Existe un procedimiento para decidir la afirmación universal para cada S fijo.
El procedimiento admite todas las formas de ideales puros en tres variables.

*Demostración.* Sean d_p los grados de incidencia y ℒ las rectas.
Escribamos

    t = 1−|ℒ| + Σ_p(d_p−1).
    w_L = Σ_{p∈L} a_p.

Clasificar los subconjuntos por su clausura da el numerador

    (1−y)³ H(y) = 1−Σ_L y^{n−w_L}+Σ_p(d_p−1)y^{n−a_p}−t y^n.

Comparando coeficientes máximos resulta H_(n−3)=t.
Este número es positivo: la evaluación T_N(1,0) es positiva para toda matroide sin lazos.
También equivale al valor absoluto de Möbius entre los extremos del retículo de planos.
Una demostración directa fija un punto o.
Cada otro punto pertenece a una sola recta por o.
De la fórmula se obtiene t=Σ_{L sin o}(|L|−1), positivo por no colinealidad.
En efecto, Σ_p(d_p−1)=Σ_L |L|−m, y las rectas por o aportan Σ(|L|−1)=m−1.

Un ideal puro certificado tiene exactamente t maximales del grado n−3.
Requiere hasta tres variables, pues H₁≤3.
En efecto, el dual tiene hasta n vértices y rango n−3.
Si n=3, basta el monomio constante.
Agregamos variables no usadas cuando sea necesario.
Cada maximal equivale a una caja de anchos u_s=(u_s1,u_s2,u_s3) positivos.
Exigimos Σ_j u_sj=n. Su maximal tiene coordenadas u_s−(1,1,1).

Ordenemos los t anchos de cada eje.
Hay un número finito de elecciones, que sólo depende de S.
Para cada elección, barremos las capas entre dos anchos z sucesivos.
Cada capa proyecta la unión de las cajas cuyo ancho z la alcanza.
Barremos esa proyección entre anchos x sucesivos.
El ancho y en cada banda es el máximo entre los anchos y disponibles.
El orden fijado identifica ese máximo.
Entonces la unión se descompone, sin solapamientos, en hasta t(t+1)/2 bloques.
Los empates producen franjas vacías, que no alteran la identidad.

Cada bloque aporta al numerador una expresión

    (y^{z_lo}−y^{z_hi})(y^{x_lo}−y^{x_hi})(1−y^{y_max}).

Cada exponente es una forma lineal homogénea en los anchos.
Pedimos la igualdad con el numerador matroidal.
Llevamos todos los términos positivos a un lado y todos los negativos al otro.
Una igualdad de sumas de monomios con coeficientes unitarios equivale a emparejar sus exponentes.
Repetimos cada término según su multiplicidad.
Para un emparejamiento fijo sólo quedan ecuaciones lineales homogéneas.
El conjunto de emparejamientos es finito y depende únicamente de S.

Así la existencia del certificado es una disyunción finita de sistemas lineales enteros.
Los sistemas sólo usan sumas, comparaciones y constantes enteras.
Las variables libres son a; los anchos u están cuantificados existencialmente.
La decidibilidad de Presburger permite decidir la clausura universal en a.
El teorema de Ginsburg y Spanier identifica estos conjuntos con conjuntos semilineales.
La enumeración de órdenes, barras y emparejamientos es efectiva.
También puede obtenerse efectividad enumerando presentaciones semilineales y comprobando equivalencia mediante Presburger. □

Fuente del resultado de lógica: Ginsburg y Spanier, *Pacific Journal of Mathematics* 16 (1966), 285–296.
https://msp.org/pjm/1966/16-2/pjm-v16-n2-p09-p.pdf

**Versión racional.** Permitir anchos reales caracteriza la existencia después de alguna dilatación común.
Más precisamente, se fija a positivo entero y se usa el mismo sistema lineal.
Si tiene solución real con anchos positivos, tiene solución racional positiva.
Esto sigue porque el sistema tiene coeficientes racionales y desigualdades racionales.
Una solución real positiva puede aproximarse en su cara mediante soluciones racionales.
Multiplicamos por un denominador común y obtenemos anchos enteros para los pesos dilatados.
Recíprocamente, dividimos los anchos de cualquier testigo dilatado por su factor.
Las ecuaciones homogéneas y comparaciones preservan la validez del sistema.

La dimensión y el número de sistemas crecen con t.
La decidibilidad para S fijo no decide conjuntamente todos los espacios.
No obtuvimos un certificado racional universal ni un redondeo general.

**Control.** semilineal.py compara la descomposición con el conteo explícito de monomios.
Además busca maximales directamente sobre incidencias genuinas de rango tres.
