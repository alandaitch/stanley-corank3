# Revisión de los tres grupos

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen.** No encontré errores en los tres casos de [TRES_GRUPOS](TRES_GRUPOS.md). También es válida la extensión de las caras a $q_3\le1$, $q_1\ge q_3$ y $q_2\le\max(0,\lfloor n/3\rfloor-1)$, tras renumerar los grupos. La prueba da una condición suficiente para Stanley en tres ejes.

## 1. Órdenes y caras

Cada recta entre grupos toca a lo sumo un punto por grupo porque dos puntos de un mismo grupo determinan la recta completa de ese grupo. Una recta que toca a $Q$ pasa a lo sumo por un punto de $T$. Los rayos de tres exteriores de los centros terminales dan rectas distintas de la restricción a $Q$. Así la suma de los tres máximos no excede la cantidad de ternas disponibles.

En una cadena de perfiles, si el siguiente centro tiene $t'$ ternas y $b'$ pares, reservar $t$ de las ternas permite obtener hasta $t'-t+b'$ pares. La desigualdad de perfiles garantiza al menos los $b$ que hacen falta. Refinar conserva todos los extremos necesarios. Si los pesos son al menos $w$, los prefijos de ternas alineados aseguran que cualquier aumento de altura sea a lo sumo $w$. El prefijo común de suma dos funciona incluso al cambiar entre un par y dos unos.

**Tercera cara con una terna.** En rango tres ponemos $d=n-3$. El Lema de Dos Caras de [TRES_MAS_UNO, §2.1](TRES_MAS_UNO.md) permite en los dos primeros brazos las omisiones
$$
 (0,d-3l,3l),\qquad (d-\sigma_2-3l,0,\sigma_2+3l)
$$
en el rango indicado para cada brazo. Si $q_3=1$, hay al menos una terna en el primer brazo. Su primera omisión es $(0,d,0)$. Para el tercero elegimos $j=1$, $k=2$ y $\sigma_3=0$. Su única omisión es el mismo punto. Este argumento no cambia nada en el segundo brazo, incluido el desplazamiento que decida el lema. No se exige la presencia de ninguna unidad. Si $Q$ tiene rango menor que tres se usa la pieza vacía.

Con rectas de a lo sumo tres puntos, la elección de $k$ entre 2 y 3 pone cada omisión en color $d$ o $-d$ módulo tres para la función $x_2-x_3$. Las coincidencias solo reducen el número de omisiones distintas. Si $3\nmid d$, la permutación cíclica reparte los colores por igual. Si $3\mid d$, cada anillo de frontera con $d>0$ aporta la misma cantidad por color y queda al final el origen. Siempre hay suficientes puntos fuera del color reservado para eliminar todas las ternas. Los tres sucesores de un punto del grado anterior tienen colores distintos.

## 2. Capacidad, cierre y pureza

En el caso 2, con tamaños $s\le t\le u$, cada terna usa un par distinto entre los dos grupos menores. El damero opuesto a la última esquina da $\lfloor m_i m_j/2\rfloor$ celdas por tabla, cada una con vecina posterior libre. Para $st\ge2$ se tiene $3\lfloor st/2\rfloor\ge st$. Cuando $st=1$ y $|T|\ge4$, las otras dos tablas ofrecen al menos una celda cada una.

En el caso 3, las dos filas de un mismo punto de $T_1$ admiten en conjunto $\lfloor m_2/2\rfloor+\lfloor m_3/2\rfloor$ posiciones alternadas con sucesor libre. Las filas de puntos distintos no se disputan celdas. El número de ternas por punto es a lo sumo $\min(m_2,m_3)$ por unicidad de pares. La suma de pisos alcanza ese mínimo salvo con tamaños impares iguales. Las posiciones usadas pueden corresponder a otros puntos de peso $b$ sin alterar el descuento.

Entre dos tramos de tabla la altura sin rebaja desciende en el peso de llegada. Absorbe la desaparición de una rebaja, y hay igualdad hacia la vecina libre prescrita. La última esquina de cada tabla queda intacta y recibe el sucesor de la esquina de la caja. En el paso de un brazo a la tabla por $X_j=0$ se usa $f_p(0)\le W-w$ y $D_{pr}\le w$. Por $X_k=0$ basta $g_i\ge D_{pr}$. De hecho, si $g_i=0$, la celda de llegada es la última esquina y tiene rebaja cero. Los dos bordes sirven con cualquier orientación de cada brazo. El paso desde $G_Q$ solo requiere omitir las unidades de los inicios de ternas en cada cara.

Una celda rebajada tiene sucesor en la vecina de igual altura. Una esquina no rebajada en los extremos de dos tramos tiene grado $M-3$. En un brazo se usa $X_j+f_p(X_j)=W-1$ al final de la parte, incluida la última de altura cero. La suma con las otras dos coordenadas da también $M-3$.

## 3. Serie y alcance

Rehice la clasificación por soportes. Las selecciones que tocan los tres grupos dejan libre la elección de copias de $Q$. Su factor es $u^{-W}$, que cancela la masa exterior en el numerador. Esto da la caja antes de descontar las ternas arcoíris.

Con exactamente dos grupos tocados y algún exterior siempre se genera. Sin exteriores se necesita tocar dos puntos en al menos uno de esos grupos. Al sumar las dos posibilidades y descontar la intersección queda
$$
 u^{A_k+W}\big(H_i[A_j]+[A_i]H_j-(1-u)H_iH_j\big).
$$
Con un solo grupo, los términos se distinguen por tocar uno o varios de sus puntos, como en [REVISION_SUBSISTEMA](../h-salto/REVISION_SUBSISTEMA.md). Sin grupos solo contribuye la pieza exterior. Por último, restaurar cada terna arcoíris solo excluye el soporte exacto de sus tres puntos. La pérdida $u^{M-a-c-b}[a][c][b]$ coincide con el bloque retirado. No hay doble descuento.

Las restricciones de capacidad corresponden a la receta de marcas. Por ejemplo, con tres grupos de un punto el damero no puede marcar ninguna celda. Si todo $T$ tiene el mismo peso, el teorema principal de TRES_MAS_UNO ya da Stanley sin esas condiciones adicionales. En efecto, los únicos tipos mixtos entre $Q$ y $T$ son $(1,1),(2,1),(3,1)$. El caso 2 proporciona otra construcción. Con pesos propios en varios grupos, la prueba de las marcas no garantiza una vecina de la altura necesaria para una rebaja arbitraria. Eso no demuestra imposibilidad para otra construcción.

## 4. Controles

Repetí las 27 construcciones del programa del autor. El registro coincidió. Para cada una recalculé la serie con una cuenta independiente por clausuras de subconjuntos de copias. Coincidieron los 27 vectores, con 76.208 monomios.

El [control adicional](segmentos/control_tercera_cara.py) ensaya la tercera cara compartida con una recta exterior de cuatro puntos. Usa nueve exteriores de peso tres, grupos de tamaños $3,3,2$ y $q=(2,1,1)$. Las ternas exteriores se numeran desde cero. Son $045,368$ en el primer brazo, $167$ en el segundo y $248$ en el tercero. La recta de cuatro puntos es $0123$. En los casos 2 y 3 se agregan seis ternas arcoíris.

El programa determina la pertenencia de cada monomio por sus coordenadas. Comprueba divisores, grado de los maximales y serie. La serie de referencia se calcula por cardinalidad y clausura al elegir copias de cada punto. Se toman los complementos que son independientes en el dual y se aplica la transformación de $f$ a $h$.

| Caso | Con $\sigma_2=0$ | Con $\sigma_2=2$ |
|---|---:|---:|
| 1 | 12.592 | 12.592 |
| 2 | 10.428 | 10.428 |
| 3 | 12.770 | 12.770 |

Pasaron los seis ideales, con 71.580 monomios. En estas muestras se pueden realizar ambos desplazamientos. La prueba general solo requiere uno. [Registro](segmentos/control_tercera_cara.log). Se reproduce con `python3 segmentos/control_tercera_cara.py`, sin optimización. El programa tiene un tope de veinte segundos.
