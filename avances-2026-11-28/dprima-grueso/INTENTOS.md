# Intentos que no salieron

Fecha: 28 de noviembre de 2026. `PU` abrevia `avances-2026-11-28/pesos-uno-y-dos`.

| Intento | Qué pasó |
|---|---|
| Probar la Conjetura 10.4 (regla M). | Es falsa. Tres perfiles de 9 puntos la refutan. El Lema B explica la falla: el piso fino de arriba suma $K$ y no alcanza el presupuesto cuando $\sigma>K$. |
| Corregir la regla M bajando $g$. | Con los gruesos al fondo, $g=3$ sirve en los tres contraejemplos. Preferí M↑: con $g$ máximo y los finos abajo funcionó en todo el catálogo. |
| Modelo de filas enteras (Lema P) como prueba general. | Las cadenas de particiones no siempre existen. Fallan en 435 de 3.391 perfiles con la regla M y en 27 de 300 con M↑ al azar. Hacen falta partes que se dividen, como $w\to(w-1,1)$ en D′. |
| Pila toda gruesa como dilatación con marcas. | Con todas las unidades en $L_0$, la pila es $2\pi_s$ menos una marca por unidad y por piso. Cada unidad pide un ladrillo de haz: sus tamaños forman el haz de rectas por la unidad. Reduce el problema a D′ con cadenas prescritas. No reescribí el Lema 2 del informe para esas cadenas. |
| Marcar la primera y la última parte de cada piso. | El anidamiento queda automático con una o dos unidades. Pero la sucesión de primeras partes de D′ no tiene el multiconjunto del haz. D′ no controla esa sucesión. |
| Concatenar dos pilas finas (de $S$ y de $S-U$) en una gruesa. | La concatenación anida: cada región corre a lo sumo uno. Los conteos no coinciden con los de $N$. La suma alineada exige entrelazado parte a parte. Eso vuelve al problema de las cadenas de haz. |
| Teorema F5 (unidades en $L_0$, demás rectas de masa $\le5$) como novedad. | Es correcto, pero ya sale del Teorema I con la base 3 y $m=L_0$. Lo dejé como caso $F=0$ de F6. |
| F6 sin la condición (C). | Con $a_0\le1$ y rectas de masa seis, la paridad de $R_j-s_j$ puede pedir más doses que los disponibles. La cota de capacidad se rompe. No busqué otro orden. |
| Rectas de masa siete por unidades. | Aparecen partes impares de tamaño cinco. El anidamiento deja de ser automático. Hace falta controlar caídas de a una entre ladrillos de haz. Sólo resolví el caso con conjuntos de etiquetas disjuntos, demasiado angosto para incluirlo. |
| Teorema "masa cinco" con unidades arbitrarias. | Con unidades de rango tres casi todo lo cubre D6. Lo que queda nuevo son unidades colineales, que es F6. |

Ninguna obstrucción de esta tabla es un contraejemplo a Stanley.

## Segunda ronda

| Intento | Qué pasó |
|---|---|
| G0 entera por dilatación marcada de D′ de $S$. | Las marcas deberían seguir ladrillos de haz. D′ no los produce. |
| G0 con D′ de $S'=S-U$ y la cola impar al final (Teorema 9.1). | Funciona. Pide que las colas de unidades de D′ alcancen para las $E$ secantes. No probé que alcancen siempre; nunca faltaron. |
| Primera versión del Teorema 9.1 con $s_j\le\min(r_j,u_0)$. | Los ideales dieron bien, pero la prueba no cerraba. Cuando la cola crece de golpe, una marca puede caer en la zona dilatada vieja. Agregué $s_j\le r_{j-1}$. |
| F6 con rectas de masa ocho por dobles (partes de seis). | El orden seis, cuatro, dos anida si el número de seises baja de a uno y le sigue un cuatro. La capacidad conjunta pide hipótesis nuevas. Lo dejé. |
| Rectas por unidades de masa siete. | Las partes impares de cinco rompen el anidamiento automático de la cola. Sin resolver. |
| Análogos gruesos de (2) con $\Lambda_3$. | Falsos. La holgura gruesa es $\sigma$, no un conteo de rectas. |
