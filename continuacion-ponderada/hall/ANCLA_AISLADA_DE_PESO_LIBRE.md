# Añadir una clase aislada a una pila con fondo unitario

Sea B un fondo unitario y A un sistema de clases excepcionales.
Cada recta por A contiene a lo sumo tres clases.
Tenemos una pila con esta forma en cada fila.

1. Primero van todos los grupos con clases previas de A.
2. Después van todos los grupos restantes, de peso uno o dos.

Para una fila llamamos H a la masa de sus clases previas de A.
Denotamos por η la cantidad de unidades dentro de sus grupos excepcionales.
El último corte del primer tramo se sitúa en H+η.

Suponemos que cada corte interno del primer tramo cumple la siguiente condición.
Encuentra un corte en la siguiente parte excepcional, incluida su frontera con el fondo.
Para las posiciones H+m con η≤m<η', pedimos también ese testigo.
Aquí η' corresponde a la fila siguiente.
Sólo exigimos esas condiciones para posiciones positivas.
El certificado de [nueve clases con diez triples](NUEVE_CON_DIEZ_TRIPLES.md) satisface exactamente estas condiciones.
Cuando η≤1 también sirve controlar directamente toda costura, como en [ocho regulares](OCHO_REGULARES_Y_FONDO.md).

**Teorema.** Añadamos una clase x ponderada libremente.
Toda recta por x contiene a lo sumo tres clases.
Ninguna triple por x contiene otras dos clases de A.
Entonces se mantiene la pureza del h-vector dual.
Se admiten arbitrariamente muchas triples con x, alguna clase de A y una unidad.

**Prueba.** Escribamos n=|B|.
Primero incorporamos x sobre B, usando un eje horizontal transversal a la futura pila.
La contracción sólo tiene partes unitarias simples o dobles.
La semilla simple tiene ventanas propias que contienen dos enteros consecutivos.
Por tanto encuentra los cortes requeridos.
En rango menor se empieza con el ideal vacío, como en las pilas anteriores.
La abscisa de la otra dirección horizontal queda a lo sumo n−1.
En las cajas antiguas sigue siendo un ancho previo.
En las cajas nuevas es un corte propio de una composición de n.

Para cada q∈A usamos la misma parte excepcional previa.
Colocamos después los grupos puramente unitarios.
Al final situamos el grupo de x, de masa w(x)+δ_q.
Aquí δ_q es cero o uno.
El grupo de x nunca incluye otra clase de A.
Así cada parte excepcional conserva todos sus cortes y contaminaciones.

En la primera fila, el último corte de la cola unitaria vale n−δ_q.
Por la cota de abscisa, cada ventana comienza antes del último corte o sobre él.
Si su extremo superior queda antes, dos enteros consecutivos alcanzan alguna brecha unitaria doble.
Si la contracción entera tiene un único grupo, el ideal anterior aún es vacío.

En pasos posteriores, los testigos de la parte excepcional y las costuras permanecen disponibles.
Un corte antiguo de su cola tiene masa H+m.
Se cumple η≤m≤n−δ_p, donde p fue el centro antiguo.
Los casos m<η' ya fueron comprobados.
Para m≥η', la cola siguiente admite posiciones relativas entre η' y n−δ_q.
Si m pertenece a este intervalo, m o m−1 es un corte de la cola.
Su extremo izquierdo η' es la costura misma.
En caso que m supere el máximo, necesariamente m=n y δ_q=1.
Entonces m−1 es el último corte de la cola.
Sea u el peso recién agregado.
Los traslados obtenidos miden u o u−1, ambos dentro de la ventana.
Los cortes al final del tramo unitario son propios porque el grupo de x viene después.
Esto completa todas las proyecciones, y el pegado habitual prueba la afirmación. □

**Aplicación.** Una configuración regular de ocho excepcionales admite una novena clase aislada ponderada.
Sus rectas mixtas pueden incorporar unidades del fondo sin restricción adicional.
El fondo admite cualquier tamaño y cualquier recta enteramente unitaria.

La [prueba sobre incidencias](ocho_regular_aislado.py) contrastó 180 geometrías completas.
Incluyó 912 grupos donde x estaba acompañado por una unidad, y 17.087.752 monomios.
[Registro](ocho_regular_aislado.log).
