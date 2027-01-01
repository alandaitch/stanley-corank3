# Revisión de Tres exteriores grandes y dos órdenes de las alturas

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [TGR1 y TGR2](TRES_GRANDES.md). Se sostienen como
candidatos a mano. Para tres grandes no colineales las listas
de las parejas son distintas, pues si dos parejas estuvieran
en la del mismo centro los dos grupos tendrían que coincidir.
Los pequeños contados en cada $H_t$ son disjuntos entre pasos.
Se sigue (5), que permite reordenar los tres rectángulos en
la columna de $X$. Al proyectar a la derecha las parejas que
quedan por pagar son todas salvo las internas a los grupos
del último paso. Esto coincide con la cuenta de la escalera
con tapas. Cada capa ordinaria agregada encima conserva los
desniveles entre columnas y da una nueva suma común de
coordenadas en las marcas.

Las tres consecuencias del §2 se leen de (4). En TGR1
el paso dos usa $Z+p_2+c-1\le Y$ y en el tercero el exceso
$s_3$ está acotado por $S$. En la segunda consecuencia
la cota sobre el valor absoluto de la diferencia de bases
permite intercambiar las alturas aun con el mayor desfase.
En la tercera la recta libre de dos puntos da $H_2=Z$.

### Control independiente

Escribí y ejecuté [mi programa](revision_tres_grandes/prueba.py)
antes de consultar los controles del autor. Usé los sectores
de mi revisión de NGR1 con tres listas sintéticas y el resto
de las parejas libres de dos puntos. Ensayé órdenes de las
alturas, repartos de los pequeños de $E$, cambios por rotación
con las dos elecciones de primer grande a la derecha y ambas
desigualdades de (4). Recalculé el histograma desde las cuentas
por lista y desde las distancias a las marcas.

El [registro](revision_tres_grandes/prueba.log) contiene 144
tableros, 7 942 333 celdas, 65 permutaciones no triviales,
171 desfases positivos, 69 rotaciones del primer exterior y
17 usos de la segunda desigualdad. Se reproduce con Python
3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_tres_grandes/prueba.py
~~~

## Segunda vuelta

Revisé la separación vertical y el contacto de los dos lados.
Las abscisas positivas en una rotación que mueve al primero
son al menos $c$ por la forma de las alturas parciales y el
ancho del segundo grande. En el orden que alcanza el máximo
de (2) la suma de coordenadas de las marcas a la derecha
es al menos $B_t+U_t$ en el paso, por encima de $B_t$.
Recomendé precisar que esta última cota se usa en ese orden.
En la segunda alternativa basta la distancia horizontal.

Los residuos (3) garantizan las capas ordinarias enteras de
la columna de $X$. La separación indicada tras la base en
cada paso da cantidades no negativas y la suma por (5) es
el número nominal de capas ordinarias. Por ello cada cantidad
individual también queda acotada sin imponer cota a las bases
$d_t$. El contacto inicial se ajusta a la salida del último
cambio de orden.

Reproduje el registro del autor de 9 135 087 celdas. Ambos
controles son auxiliares. No encontré objeciones pendientes.
