# Revisión de intervalos y obstrucción de la sección

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

Revisé [Intervalos de centros](INTERVALOS_SECCION.md) y [Obstrucción de dos pesos](OBSTRUCCION_SECCION.md) a mano sin leer programas del autor.

## Ronda 1. Intervalos y proyecciones

En [Reducción de pesos, §6](REDUCCION_PESOS.md) ya se usa la sustitución de los uniformes de los intervalos. Verifiqué el refuerzo que se necesita aquí para trasladar también las esquinas. La masa del primer intervalo completo es $u$, la del segundo $v$. La primera pieza tiene $x\ge v$ y la segunda $y\ge u$. Los otros exponentes están por debajo de los respectivos umbrales. En el rectángulo que queda, el último corte por derecha y el primero por izquierda determinan la altura de la caja del uniforme. Si los cortes coinciden en el límite de los intervalos la altura es cero. Las proyecciones requeridas de las dos piezas son exactamente las escaleras en esos límites.

La franja del primer punto del segundo intervalo es la única del rectángulo en la que hace falta mirar la cota de $y$ del primero. Allí la altura es positiva solo antes del comienzo de la última letra de $U$. Las dos esquinas nuevas se obtienen precisamente en los cortes interiores más próximos al límite, mirando a izquierda o derecha según el centro de la terna de posiciones. Si falta ese corte interior tampoco hay tres posiciones con ese centro y sus dos vecinos. Las demás esquinas son las anteriores con la suma de la masa del otro intervalo en una coordenada. Las proyecciones se conservan porque los cortes de las palabras concatenadas son los iniciales y los finales trasladados por la masa inicial. Comprobé también los casos degenerados con un intervalo de una o dos letras y el de un grupo colineal mayor. En este último no existe arista de dos centros interior al grupo. Para los grupos monocromos de rango tres se usa el resultado asistido de Cara completa, sin repetir el cómputo.

Para el emparejamiento y dos clases, [Dos primeras, §1](DOS_PRIMERAS.md) permite un perfil arbitrario y entrega cada corte a distancia entre cero y el peso del último centro. Esa comparación recibe todas las cajas de la pila por anidamiento. No se necesita que el perfil venga de una ampliación por un punto real. Las cuatro desigualdades de presupuesto se obtienen en la geometría interna contando pares distintos y emparejamientos por letra. La aplicación permite elegir después un orden de los centros y mantiene la restricción sobre rectas largas. Se usa el lema de Dos primeras con su dependencia de la tabla de Cinco tipos sin cota.

## Ronda 2. Obstrucción y tamaño mínimo del peso en el ejemplo

Sumar sobre todos los subconjuntos en la fórmula de los independientes del dual da $(1-v)^{-3}$ al factorizar por copia. La primera pérdida es en el grado de la masa exterior mínima de una recta. Aun si hay varias rectas con ese máximo, los coeficientes iniciales perdidos son positivos. La caja excluiría cualquier pérdida si sus tres anchuras fueran mayores. El argumento no usa pureza.

En el ejemplo comprobé los pares de las cinco ternas, la obligación de alternar en un camino que usa los cuatro sitios y la orientación inversa. La terna pesada tiene masa $3H$, al menos la de cualquier par para los $H$ considerados. Para $H\ge3$ la esquina central ya viola la cota de grado. Para $H=2$ conté por filas las dos secciones de las cajas. Sus longitudes son $(5,5,3,2,2)$ y $(5,3,3,1,1)$ y dan un total de 30 monomios, con distribución conjunta $(1,3,5,7,9,5)$. La diferencia con la serie del uniforme es $(0,0,1,3,3,1)$ en esos grados, exactamente el descuento por la recta. Así se verifica también la parte positiva para ese peso. El caso negativo solo afecta a una condición del método.

Dictamen favorable para las dos notas.
