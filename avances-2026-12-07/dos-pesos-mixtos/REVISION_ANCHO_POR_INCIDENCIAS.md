# Revisión independiente del ancho por incidencias

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

[Nota](ANCHO_POR_INCIDENCIAS.md), [control independiente](revision_ancho_por_incidencias/cortes.py) y [registro](revision_ancho_por_incidencias/cortes.log).

## Primera vuelta

Revisé los §§1 a 4 y las dependencias sobre estados y franjas.

**Condición de masa.** Una lista de largo $l-1$ pierde $\binom{(l-1-j)^++1}2$ unidades al recortar cada entrada en $j$.
La fórmula con $\phi_l$ resulta al restar de $\binom l2$ y dividir por este total.
La diferencia $\phi_n(x)-\phi_l(x)$ vale $x(1-x)(1/l-1/n)\ge0$.
La concavidad a lo largo de todos los grupos permite una sola comparación contra la suma de recortes de las filas.
El argumento no supone que las rectas de un grupo se puedan distribuir entre sus columnas sin intersecciones.

**Comparación.** La columna agregada de Suavizado puede descender.
La demostración por segundas diferencias de Diseños uniformes usa que para alcanzar un valor mayor que $k$ se ha pasado por $k$.
La columna agregada cumple esa propiedad y la comparación con las sumas de sus mayores valores es válida sin suponerla ordenada.
Cada disparo disminuye una sola suma en una unidad.
Si antes hubiera igualdad en ese lugar, la segunda diferencia del miembro mayor sería a lo sumo la del menor, contrario a la multiplicidad de la longitud.
De ahí la conservación de la desigualdad y la imposibilidad de crear una longitud $n$.
La inversión de la mayorización al pasar al hueco requiere el orden de ambos huecos, que se obtiene porque se restan estados a la lista $r$.

**Realización.** La estabilización sola no realiza las columnas iniciales.
Se exigen las condiciones adicionales de franjas o de inserciones.
En franjas, una posición que nunca disparó no transmite fichas.
Si recibe una, se la asigna al lado de procedencia.
Esto separa los saltos de cada columna como pide Bandas de saltos.
En inserciones, los intervalos disjuntos de la misma columna dan los soportes anidados requeridos en Dos pilas.
Para el ejemplo afín el ancho de cada dirección elegida es uno, los múltiplos de $c$ se separan por más de $2(p-1)$ y los extremos de todos los intervalos se mantienen entre uno y $t^2-1$.
La única cota de abundancia no vacía del tramo final es la de las largas, cubierta por $t(p+2)$.

**Programa propio.** Antes de consultar el código del autor recorrí las listas de tamaños entre dos y $n$ en tres grupos, permitiendo vacíos y ordenando los dos primeros por masa no decreciente.
Se exige masa total $\binom n2$ pero no realización geométrica.
Para $2\le n\le9$ y los anchos mínimos de (1) se verificaron 197 469 perfiles y 6 550 086 cortes iniciales.
En 69 396 perfiles los bloques de los dos primeros grupos cumplieron las condiciones de longitudes.
Se estabilizó primero la mayor longitud repetida.
Hubo disparos en 53 360 de los perfiles y se comprobaron 265 911 cortes posteriores.
Este control prueba las comparaciones solo en su recorrido.
No comprueba que se puedan realizar los dos grupos iniciales en todos esos casos.

## Segunda vuelta

Comprobé las precisiones sobre el significado numérico de la base y el uso del ancho para base cero.
Revisé el alcance del §5 y reproduje los dos registros.
No quedaron objeciones a la prueba candidata a mano.
