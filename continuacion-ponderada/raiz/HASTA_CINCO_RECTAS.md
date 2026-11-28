# Hasta cinco rectas no ordinarias, con multiplicidades independientes

**Teorema.** Sea $N$ una matroide sin lazos de rango tres.
Si su simplificación tiene hasta cinco rectas no ordinarias, su dual satisface la conjetura de Stanley.
Una recta no ordinaria contiene al menos tres puntos distintos de la simplificación.
No hay cota sobre el número total de puntos, ni sobre sus multiplicidades.

**Demostración.** Para hasta cuatro rectas sirve el [teorema de cuatro rectas](../hall/CUATRO_RECTAS.md).
Sean entonces cinco rectas distintas.
Si cuatro pasan por un punto, todas las rectas largas salvo posiblemente una pasan por él.
Aplicamos [el teorema del lápiz y la transversal](LAPIZ_TRANSVERSAL.md), incluyendo el haz completo.

Supongamos que cada punto pertenece a lo sumo a tres de las cinco rectas.
Dos concurrencias triples distintas comparten a lo sumo una recta.
Una primera terna deja dos rectas fuera.
Cualquier terna adicional debe contener ambas, pues sólo puede usar una recta de la primera.
Una tercera concurrencia distinta obligaría a esas dos rectas a encontrarse por segunda vez.
Así hay exactamente cero, una o dos concurrencias triples.

Con cero concurrencias triples usamos [las cinco rectas en posición general](../geometry/CINCO_RECTAS_GENERALES.md).
La elección de los papeles de las rectas se prueba ordenando diez pesos.
El argumento distingue una estrella y un triángulo en el grafo de pares.
No necesita una enumeración por computadora.

Con una o dos concurrencias triples se aplican [las dos construcciones respectivas](../hall/CINCO_CONCURRENTES.md).
En cada caso se comprueban los tres planos de la construcción monomial.
Los puntos que faltan en intersecciones se recuperan asignando cero a auxiliares.
Este paso se justifica por la [especialización de las anchuras](EXTENDER_TRES_RECTAS.md).
Los puntos fuera de todas las rectas se añaden refinando una pared en partes individuales.
Todos los casos permiten todos los pesos positivos sobre los puntos reales. $\square$

**Nivel de control.** La demostración procede por construcciones y desigualdades, con verificación independiente.
Se contrastaron además incidencias, grados maximales y coeficientes completos con programas distintos.
[Control general](../geometry/cinco_lineas_real.py) · [Segunda implementación](../hall/rev_cinco_general.py)
· [Control concurrente](../hall/cinco_concurrentes.py) · [Revisión por otra instancia](../local/rev_cinco_concurrencias.py)
