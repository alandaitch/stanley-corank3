# Control de cadenas con filas asignadas y saturaciones prefijadas

Cada cadena tiene longitud prescrita $l$.
El número máximo de su primera etiqueta considera las dos capacidades asignadas.
Se exige una etiqueta positiva dentro de cada capacidad.
Con etiquetas estrictamente decrecientes, fijemos $C_i=\min(u_i,C_{i-1}-1)$, empezando en $C_1=u_1$.
Aquí $u_i$ es la capacidad individual efectiva.
Si $C_i<l-i+1$, la fila es inviable.
Las otras filas tienen escalera mínima $m_i=l-i+1$.

**Proposición.** Sea $d_i$ el número de filas presentes en el nivel $i$.
Sean $R_i$ las sumas pedidas y $R_{J+1}=0$.
Hay una realización estricta exactamente bajo las condiciones
$$R_i-R_{i+1}\ge d_i,\qquad R_i\le\sum_{a:\, l_a\ge i} C^a_i.$$

**Prueba.** Restemos la escalera mínima en cada fila.
Los residuos forman particiones limitadas término a término por $C^a_i-m^a_i$.
Cada columna del diagrama maximal permite cualquier duración inferior, inclusive cero.
Su duración máxima es la cantidad de niveles que alcanza en dicho diagrama.
Las columnas pueden elegirse independientemente.
Ordenarlas luego por duración recupera una partición bajo todas las capacidades.

Se necesitan exactamente $R_i-R_{i+1}-d_i$ columnas de duración $i$.
Estas cantidades deben ser no negativas.
Pueden emparejarse con las columnas disponibles según la comparación de sus duraciones.
Los vecindarios son anidados. Hall sólo exige capacidades para las colas $i,i+1,\ldots,J$.
La suma de necesidades en esa cola es $R_i-\sum_{j\ge i}d_j$.
El número de columnas disponibles allí es $\sum_a(C_i^a-m_i^a)$.
Como $\sum_a m_i^a=\sum_{j\ge i}d_j$, obtenemos la segunda desigualdad. □

## Etiquetas iguales sólo en el máximo $k$

En cada fila elijamos cuántas etiquetas iniciales valen $k$.
Sus capacidades deben alcanzar $k$. Las demás etiquetas tienen techo inicial $k-1$.
Sea $s$ el primer nivel residual de una fila, después de sus saturaciones.
Al fijar todas esas cantidades, las necesidades pierden las etiquetas saturadas y escaleras mínimas.
Llamemos $X_i$ a la cobertura sobrante. Debe ser no negativa.
Tomemos $X_0=X_{J+1}=0$.

Cada columna residual tiene un nivel fijo de inicio $s$ y un último posible $e$.
Puede terminar en cualquier $j\in[s-1,e]$. Terminar en $s-1$ representa una columna vacía.
Escribamos $A_i$ para la cantidad de columnas con inicio $i$, y $A_{J+1}=0$.
Las cantidades de terminales exigidas en los tiempos $0,\ldots,J$ son
$$Y_i=X_i-X_{i+1}+A_{i+1}.$$
En efecto, la cobertura siguiente suma las nuevas columnas y resta las terminadas.
La identidad incluye las que terminan vacías antes de comenzar.

Por tanto, basta emparejar cada columna con un puesto terminal dentro de su intervalo.
La cantidad de puestos en $i$ es $Y_i$, que debe ser no negativa.
Esto es necesario y suficiente, pues los terminales reconstruyen todas las coberturas $X_i$.
Se resuelve cronológicamente, usando primero los plazos más próximos entre columnas disponibles.
Si otro emparejamiento usa una con plazo mayor, intercambiamos sus terminales.
Ambas estaban disponibles y el plazo mayor admite la posición posterior.
El intercambio justifica el algoritmo voraz, incluyendo los tiempos cero y $J$.
Enumerar las cantidades iniciales de etiquetas $k$ da un criterio exacto para cualquier plantilla fija.
Esto no decide todavía qué filas asignar a cada cadena de una geometría.

[Verificador independiente](rev_plantillas_cadenas.py) · [Registro sobre 42.982 objetivos](rev_plantillas_cadenas.log)
