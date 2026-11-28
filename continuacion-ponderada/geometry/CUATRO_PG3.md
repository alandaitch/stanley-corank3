# Cuatro clases excepcionales en PG(2,3)

**Teorema.** En el plano proyectivo ternario, cuatro clases cualesquiera admiten pesos individuales positivos arbitrarios.
Las restantes reciben cualquier peso común $b>0$.
El vector $h$ del dual es una O-sucesión pura.

**Reducción por simetría.** El caso colineal se prueba en COLINEALES.md.
En otro caso elegimos tres puntos independientes como base $B$.
Podemos usar las clases $0,1,4$ en la numeración de CONO_PG13.md.
Denotemos por $p$ el cuarto punto.
Si tres de ellos son colineales, elegimos dos sobre esa recta en $B$.
En la base proyectiva, $p$ tiene exactamente dos coordenadas no nulas.
Reescalando las coordenadas y permutándolas obtenemos el representante $p=2$.
Si no hay tres colineales, las tres coordenadas de $p$ son no nulas.
El mismo argumento produce $p=8$.
Esta clasificación vale para todos los pesos porque los transportamos junto a sus puntos.

**Construcción con parámetros.** Sea $a$ el peso de $p$.
Primero borramos $B$ y $p$, dejando nueve puntos ordinarios $M$.
Una plantilla elige un ideal puro $G$ para el dual de $M$ unitario.
El certificado lo especifica mediante las tres anchuras positivas de cada caja maximal.
Las esquinas de esas cajas tienen grado seis.

Dilatamos $G$ por $b$ y apilamos el punto $p$ según el eje indicado.
Previamente elegimos un orden de los tamaños de los grupos sobre $M$ en ese centro.
Para cada corte $c$ unitario, el bloque inferior tiene anchuras transversales $b(9-c),bc$.
Su profundidad longitudinal es $a$.
Los maximales superiores tienen anchuras $bG$ más $a$ en el eje longitudinal.
Esta unión realiza el dual sobre $M\cup\{p\}$ cuando su proyección previa cabe abajo.
El control verifica esa inclusión antes de variar los parámetros.

Cada cara exterior en los tres centros de $B$ tiene una composición de peso $9b+a$.
Las plantillas guardan las partes como pares $(k,e)$, con peso $kb+ea$.
Aquí $e$ indica si el grupo contiene $p$.
Para cada par de centros, las partes extremas correspondientes deben alcanzar el peso común de su recta.
Al menos una debe igualarlo.
Estas condiciones y las inclusiones de las tres proyecciones permiten aplicar el pegado cúbico.
La justificación de las condiciones de extremos está en el informe sobre ese pegado.
La identidad entonces vale para todos los pesos asignados independientemente a $B$.

**Prueba de todas las razones.** La pertenencia de un punto de anchuras $(u,v)$
a una pared equivale a encontrar un corte $c$ con $v\le c\le9b+a-u$.
Cada ancho y corte es una forma entera $kb+ea$, con $0\le k\le9$.
Cada forma comparada tiene $e\in\{0,1\}$.
Esto vale también después de restar el ancho $u$ del total.
Al normalizar por $b$, las comparaciones sólo cambian en enteros entre cero y nueve.
Las comparaciones de extremos satisfacen la misma propiedad.
Basta verificar una razón interior por intervalo y cada frontera.
La razón final representa todo el intervalo sin cota superior.

El archivo cuatro_pg3.json contiene tres plantillas diferentes por representante.
El verificador compara el histograma de cada núcleo contra el numerador por rectas.
Reconstruye cada partición, cada extremo y cada inclusión de cajas frente a las tres caras.
Verifica los dos representantes en las razones $j/2$, $1\le j\le22$.
Al menos una plantilla funciona en cada razón probada.
El argumento precedente extiende la conclusión a todos los $a,b$ positivos.
Esto prueba el teorema. $\square$

**Controles.** validar_cuatro_pg3.py usa solamente la biblioteca estándar y las incidencias.
La revisión independiente rev_cuatro_pg.py comprobó el cubrimiento de cada semirrecta con aritmética lineal exacta.
El buscador cuatro_pg3.py empleó SAT únicamente para encontrar los núcleos.
