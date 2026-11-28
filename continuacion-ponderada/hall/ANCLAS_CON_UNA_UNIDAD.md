# Cantidad arbitraria de clases ponderadas alrededor de un núcleo certificado

El fondo B consta de n clases unitarias. Las demás clases se dividen en A y X.
Cada recta que toca A o X tiene a lo sumo tres clases simplificadas.
Ninguna triple enteramente excepcional toca X. Los pesos de X son enteros positivos independientes.
Las rectas dentro de B tienen tamaño arbitrario.

Supondremos una pila certificada para las clases de A y su contaminación efectiva.
Sus filas comienzan con los grupos que contienen clases anteriores de A.
Para cada corte interno de esa parte, la fila siguiente ofrece un corte excepcional compatible.
Su frontera derecha también cuenta como testigo.
Suponemos asimismo el [control de las costuras](ANCLA_AISLADA_DE_PESO_LIBRE.md).
Concretamente, sea H la masa excepcional ya presente y η la contaminación de sus grupos.
Si la próxima contaminación es η′, deben cubrirse los cortes positivos H+j con η≤j<η′.
Las tablas de [ocho regulares](OCHO_REGULARES_Y_FONDO.md) cumplen estas condiciones.
También las cumplen las [pilas para nueve clases con diez triples](NUEVE_CON_DIEZ_TRIPLES.md).

**Teorema.** Incorporamos primero las clases de X en cualquier orden, después las de A.
Para cada centro q, denotemos por t_q la cantidad de clases de X ya incorporadas.
Sea s_q el número de triples qBB, y sea η_q la contaminación excepcional de A.
Durante la incorporación de X vale η_q=0.
Si para cada centro se cumple
$$n\ge t_q+2s_q+\eta_q,$$
el h-vector dual admite un ideal puro.

**Demostración.** Primero construiremos las composiciones de contracción.
Conservemos los grupos excepcionales de A en el orden certificado, cuando existan.
Cada ancla anterior x forma un grupo propio, de masa w_x+δ_x.
Aquí δ_x vale uno si lo acompaña una unidad, y cero en otro caso.
Si δ_x=1, dejemos dicho grupo como una sola parte.
Si δ_x=0, antepongamos una parte individual unitaria a la parte w_x.
Ambos bloques tienen masa w_x+1.
La cantidad disponible de partes unitarias individuales es n−η_q−2s_q−Σδ_x.
La hipótesis asegura las t_q−Σδ_x partes requeridas.

Situemos todos esos bloques al extremo derecho, en orden inverso de incorporación.
Entre ellos y la parte excepcional de A van los grupos puramente unitarios restantes.
Tienen tamaños uno o dos. Esta composición utiliza exactamente los grupos de contracción reales.

Para la primera clase de X, todos los grupos tienen tamaño uno o dos.
Cada ventana de una caja previa contiene al menos dos enteros consecutivos propios.
Así aparece un corte de la nueva composición. En rango menor la base puede estar vacía.

Consideremos ahora la transición inmediatamente posterior a una incorporación de ancla p.
El tramo puramente unitario anterior termina en m=n−t_p.
El nuevo tramo termina en m−1. Después empieza el nuevo bloque, de masa w_p+1.
Termina en m+w_p; todos los bloques antiguos quedan trasladados por w_p.
Para un corte antiguo c<m−1, el nuevo tramo tiene corte en c o c+1.
Si c=m−1, sirve su extremo. El caso c=m usa m+w_p.
Este testigo es propio cuando c era propio, pues entonces quedaba algún bloque antiguo.
Esto incluye la transición desde la última ancla hasta la primera clase de A.

Toda frontera entre bloques antiguos se trasladó exactamente w_p.
Un corte interno de un bloque está un sitio después de su inicio.
Si desaparece, la nueva frontera inicial cubre el corte mediante un traslado w_p−1.
Es propia porque aún queda el bloque. Esto verifica todas las ventanas durante esa fase.

Pasemos a una transición después de incorporar p∈A.
Entonces el número de anclas t ya es fijo.
Hasta el principio de sus bloques, el fondo efectivo suma n−t.
Las partes excepcionales y las costuras de A conservan sus testigos certificados.
Para los restantes cortes H+j de la cola unitaria, tenemos η′≤j≤n−t.
En la nueva cola, j o j−1 es corte relativo; su frontera izquierda también sirve.
El desplazamiento obtenido vale w_p o w_p−1. Al final todavía quedan los bloques de anclas.
Más a la derecha, las fronteras entre bloques se trasladan exactamente w_p.
Sus cortes internos se cubren de la misma manera que antes.
Así todas las transiciones cumplen las ventanas del lema de pegado.
Aplicándolo en cada incorporación se obtiene el ideal puro requerido. □

El caso X vacío se reduce directamente a la pila original.
Cuando X tiene una sola clase existe además el [lema sin reserva disponible](ANCLA_AISLADA_DE_PESO_LIBRE.md).
La [prueba por incidencias](anclas_reservadas_ilimitadas.py) usa pesos independientes y mezcla las tres clases de triples mixtas.

## Reservar únicamente anclas que lo necesitan

Elegimos un subconjunto T de anclas.
Si una triple xqB aparece con x anterior a q, exigimos x∈T.
Esta regla vale también para q∈A.
Reemplacemos t_q por el número de anclas anteriores pertenecientes a T.
Entonces el mismo teorema sigue vigente.

En efecto, un ancla sin reserva nunca aparece fusionada con una unidad en filas posteriores.
Recibe un bloque individual de masa w_x, sin consumir ningún fondo adicional.
Al incorporarla, el tramo puramente unitario conserva su último corte en m.
Su nuevo bloque termina en m+w_x y traslada exactamente los anteriores.
En los pasos de A el fondo efectivo vale n−|T|.
Las demás comparaciones permanecen idénticas. □

Podemos tomar una cubierta por vértices de las parejas xx′ que tienen unidad acompañante.
Agregamos a esa cubierta todas las anclas ligadas a A mediante una unidad.
Al procesar primero la cubierta, toda pareja xx′ tiene su extremo anterior reservado.
Si la cubierta es vacía, las restricciones numéricas se cumplen automáticamente por disyunción de grupos.
