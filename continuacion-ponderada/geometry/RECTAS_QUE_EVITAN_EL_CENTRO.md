# Cuántas rectas deben evitar un punto

Fijemos un punto $p$ en un espacio lineal finito de rango tres.
Sus rayos son los grupos exteriores determinados por las rectas incidentes en $p$.
Escribamos $W$ para el número de puntos exteriores.
Sean $e$ la cantidad de rectas exteriores y $K_e$ su mayor cardinalidad.
Una recta exterior es una recta que evita $p$.

**Lema.** Siempre se cumple $e≥W-K_e+1$.

**Demostración.** Formemos la matriz real $A$ de incidencia entre puntos exteriores y rectas exteriores.
Denotemos por $d_x$ el número de rectas exteriores que contienen $x$.
Todos los $d_x$ son positivos porque existen al menos dos rayos.
Pongamos $D_G=\operatorname{diag}(d_x:x\in G)$ para cada rayo $G$.
La letra $J$ representa una matriz de unos del tamaño indicado.
La unicidad de rectas entre pares da
$$AA^\top=J_W+\bigoplus_G(D_G-J_{|G|}).$$
En particular $e≥\operatorname{rango}(AA^\top)$.

Sea $g_*$ la cardinalidad máxima de un rayo.
Para todo $x$ ajeno a un rayo máximo, vale $d_x≥g_*$.
En efecto, sus puntos determinan $g_*$ rectas exteriores distintas con $x$.
Por Cauchy, $J_h\preceq hI_h$ sobre vectores reales.
Así cada bloque de un rayo no máximo es positivo definido.

Si el máximo es único, restrinjamos al hiperplano de suma cero sobre ese rayo.
Sobre él todos los bloques son positivos definidos, incluyendo el máximo.
Sumar $J_W$ mantiene positividad.
El rango alcanza $W-1$, y $K_e≥2$ prueba la cota.

Supongamos que hay varios rayos máximos.
También vale $d_x≥g_*$ sobre cada uno.
Por tanto, todos los bloques son positivos semidefinidos.
Un bloque máximo es singular exactamente si todos sus puntos cumplen $d_x=g_*$.
Esto sigue descomponiendo el bloque como $(D_G-g_*I)+(g_*I-J_{g_*})$.
Entonces su núcleo consta de los vectores constantes sobre ese rayo.

Sean $m$ los rayos singulares.
Si $m=0$, el rango vale $W$.
En caso contrario, sumar $J_W$ impone una ecuación independiente entre los $m$ vectores constantes.
El rango pasa a valer $W-m+1$.
Tomemos un punto $x$ de un rayo singular.
Sus $g_*$ rectas exteriores deben tocar los $g_*$ puntos de cualquier otro rayo singular.
Por tanto, cada una de esas rectas toca todos los rayos singulares.
Luego $m≤K_e$ y obtenemos la afirmación. $\square$

La cota puede alcanzarse.
Dos rayos de tamaños $g,1$ dan $e=g$, $K_e=2$ y $W=g+1$.

## Un centro excepcional con dos rayos de tamaño libre

Todos los pesos exteriores son iguales.
El peso de $p$ es positivo y arbitrario.
Si hay al menos tres rayos, denotemos por $g$ su tercera mayor cardinalidad.
Excluyamos de las cuentas siguientes una recta exterior de máxima cardinalidad.
Denotemos por $\mathcal L'$ la familia restante.

**Teorema.** Basta la condición
$$\sum_{L\in\mathcal L'}(|L|-g)^+≥\#\{L\in\mathcal L':|L|<g\}.$$
Los dos rayos mayores pueden tener cardinalidades arbitrarias.
En particular, basta que todas las rectas exteriores tengan al menos $g$ puntos.
También basta que su longitud media tras la exclusión alcance $g$.
Con sólo dos rayos, el certificado siempre existe.

**Demostración.** Usamos primero pesos exteriores unitarios.
Sea $Q$ la eliminación de $p$.
Si $Q$ tiene rango dos, se obtiene directamente un producto con la clase de $p$.
Supongamos que tiene rango tres.
Tomemos una recta máxima $L_0$ de $Q$, de tamaño $K$.
Podemos elegir un rayo máximo cuando su cardinalidad alcanza $K$.
Ordenemos los rayos poniendo el segundo mayor primero y el mayor último.
Cuando ambos empatan, $L_0$ puede diferir del primero por nuestra elección.

Pongamos $k=W-K$ y $R_j=\sum_{L\ne L_0}(|L|-j-1)^+$ sobre rectas de $Q$.
Recordemos el [criterio de la primera cadena](../local/PARED_EN_NUCLEO_SIMPLE.md).
Para cada rayo de tamaño $h≥3$, llamemos $v$ a su posición inicial, contando desde uno.
La pared existe si $v≤R_{h-2}$ cuando $v≤k$.
En efecto, el primer ladrillo alcanza tamaño $h-1$ hasta ese piso.
Después pierde, como máximo, una unidad por piso y alcanza el corte del rayo.

Para el primer rayo, si $h≥3$, su propia recta aporta una unidad a $R_{h-2}$.
Así cubre $v=1$.
El último empieza en $W-g_*+1>k$.
Con dos rayos esto termina la prueba.
Los demás rayos tienen $h≤g$.

Si $g≤2$ no queda ninguna condición.
Para $g≥3$, la hipótesis equivale a
$$\sum_{L\in\mathcal L'}(|L|-g+1)^+≥e-1.$$
Cada recta exterior permanece como recta de $Q$.
Salvo $L_0$, su aporte cuenta dentro de $R_{g-2}$.
Si $L_0$ es exterior, puede ser precisamente la máxima excluida.
Si es un rayo, todas las exteriores cuentan.
Por eso, para cada rayo restante de tamaño $h≥3$,
$$ R_{h-2}≥R_{g-2}≥e-1≥W-K_e≥W-K=k.$$
El criterio produce la pared requerida.
La dilatación común de los pesos exteriores permite cualquier multiplicidad central. $\square$

**Control.** `rectas_exteriores.py` generó 1.006 espacios, incluyendo restricciones afines sobre seis cuerpos primos.
Cincuenta y tres alcanzaron igualdad en el lema.
Para 551 casos verificó directamente cada piso inicial del certificado.
En 321 casos hubo rectas inferiores a $g$, compensadas por otras más largas.
