# Dos grillas impiden una extensión directa del teorema de masa seis

Tomemos dos productos cartesianos de coordenadas racionales.

| Grilla | Abscisas | Ordenadas |
|---|---|---|
| Primera | 0, 1, 7, 31 | 0, 2, 11, 41, 73 |
| Segunda | 67, 103, 181, 353 | 131, 283, 457, 563, 811 |

Asignemos peso unitario a los cuarenta puntos.
Agreguemos los dos puntos del infinito de las direcciones horizontal y vertical.
Ambos tienen peso dos. Cada recta pesa hasta siete.
El [control](dos_grillas_masa_siete.py) determina las rectas mediante productos vectoriales enteros.
Hay 638 ordinarias, una triple, diez quíntuples y ocho séxtuples. [Registro](dos_grillas_masa_siete.log)

Supongamos que incorporamos ambos dobles después del fondo, usando el mismo eje.
Su primera escalera tiene diez partes cuatro, u ocho partes cinco.
El segundo centro tiene las partes del otro tamaño y una parte dos.
La primera incorporación incluye toda su escalera en la proyección del ideal.
En efecto, bajo cada esquina incorpora una caja con espesor dos.
La condición necesaria entre escaleras es encontrar un nuevo corte en cada ventana $[s,s+2]$.

Sea $j$ la cantidad de partes completas anteriores al dos en la segunda etapa.
Si la primera tenía partes cuatro, $j$ recorre $0,\ldots,8$.
Los primeros cortes antiguos que carecen de testigo son, respectivamente,
$$4,8,24,12,12,12,12,12,12.$$
Si la primera tenía partes cinco, $j$ recorre $0,\ldots,10$.
Los correspondientes cortes fallidos son
$$15,15,5,5,5,5,5,5,5,5,5.$$
Cada lista se comprueba por sumas parciales de enteros.
Esto descarta ambos órdenes de los dobles y todos los órdenes de grupos.

El ejemplo sólo afecta esta estrategia con eje común.
La conjetura de Stanley sí vale aquí por el [teorema de dos clases dobles](DOS_CLASES_DOBLES.md).
