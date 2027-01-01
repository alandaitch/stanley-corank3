# Segunda revisión de formas binarias, criterios y ejemplos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y primera vuelta

Revisé [Formas binarias](FORMAS_BINARIAS.md), con atención a los §§5 y 6.
Leí las hipótesis y el lema de prefijos de §§1 y 2.
Mi revisión adicional supone ese lema.
No sustituye la revisión de la exclusión con valuaciones del §4.

En §5 se puede quitar a lo sumo una forma constante.
Otra forma no plena sería también divisible por $z$ antes de deshomogeneizar.
Tras quitar la constante, las restantes son plenas.
Señalé que (4) sigue siendo exacta.
El término adicional, cuando aparece, es múltiplo del producto de todas las formas restantes.
Su anulación resulta de comparar el grado del producto con los restantes términos.

Para $i<k$ pleno, compare (4) en los pasos $k$ y $k-1$.
La diferencia entre $P_{ki}f_k$ y $P_{k-1,i}$ es divisible por $f_i$.
El grado es a lo sumo $g_i$.
Por eso el multiplicador de $f_i$ en (5) es un escalar.
La recursión empieza en $P_{ii}$, escalar no nulo por (4) módulo $f_i$.
Al reducir módulo $f_k$ cada factor intermedio se vuelve un escalar invertible.
Así se conserva un término constante no nulo además de un múltiplo escalar de $f_i$.
La última ecuación obliga a que ese múltiplo tenga coeficiente no nulo.
Se deduce el resto constante.
Si la primera forma no es plena, los demás factores son invertibles.
La reducción de (4) módulo $f_k$ da también su resto constante.

En la recíproca, el telescopaje deja un sumando por índice anterior $i$.
Si $f_i$ es constante, $R_i=0$.
Si $i=1$, la identidad a insertar es trivial.
En otro caso se puede usar la inducción para $i$ pleno.
La omisión de $h$ recibe un coeficiente de grado a lo sumo $g_h-g_k$.
Esto permite homogeneizar todos los sumandos al mismo grado $G_{k-1}$.
Al agregar una constante, los factores previos son plenos y producen el otro extremo.
Los generadores de la escalera prescrita quedan incluidos.
La igualdad de dimensiones en cada grado prueba la igualdad de ideales iniciales.

## 2. Espectro

Comprobé la suma directa de $V_k$.
Un polinomio en ese espacio da una constante módulo $f_k$.
Después de restarla y dividir por $f_k$ pertenece a $V_{k+1}$.
Esto usa la invertibilidad escalar módulo cada forma posterior.
La recíproca sigue multiplicando y sumando una constante.
La sucesión de grados posibles suma prefijos hasta que se elige una constante.
Al atravesar toda la lista posterior se permite cualquier grado adicional.

En la construcción por prefijos, un índice dentro del prefijo deja resto $c_i$.
Un índice posterior deja $c_i$ más un producto de restos constantes ya determinados.
En el otro caso el producto contiene todas las formas posteriores.
Por tanto cada índice prohíbe a lo sumo una elección de $c_i$.
Sobre los racionales, con $c_i=1$, los restos construidos son enteros positivos.
La potencia de $z$ reincorporada es coprima con cada forma plena.

Para cuatro formas valuadas, la segunda combinación del §6 es exactamente
$2z^{g_1}f_3f_4$.
La cuarta es $2x^{g_3}f_1f_2$.
Con pesos cero dominan los términos monomiales indicados tras retirar ese factor escalar.
Los cuatro exponentes corresponden a la composición $(g_2,g_1,g_3,g_4)$.

## 3. Control propio

Antes de leer el programa original completé el [control](revision_formas_binarias_b/control.py) y su [registro](revision_formas_binarias_b/control.log).
Usé Python 3.12 con aserciones.

Sobre el cuerpo de dos elementos enumeré todas las listas de grados estrictos hasta cinco.
Usé de dos a cinco formas coprimas por parejas.
Permití una forma no plena.
Comprobé el criterio del §5 por eliminación de múltiplos hasta grado $G-1$.
Reconstruí el conjunto de estándares y busqué prolongaciones de cada estándar inferior.
También comprobé la necesidad del espectro para cada lista que dio pureza.

| Formas | Listas | Con inicial ordinaria pura |
|---:|---:|---:|
| 2 | 1860 | 588 |
| 3 | 7242 | 688 |
| 4 | 8280 | 152 |
| 5 | 2394 | 0 |

Sobre los racionales elegí grados estrictos de uno a diez.
Para cada índice cuyo borrado admite el criterio, construí las formas propuestas.
Conté las elecciones de borrado, permitiendo distintos índices de una misma lista.

| Formas | Borrados admisibles verificados |
|---:|---:|
| 2 | 90 |
| 3 | 360 |
| 4 | 490 |
| 5 | 234 |

Para estas elecciones fijé de antemano las columnas que deberían ser iniciales según la composición.
Reduje esas columnas por operaciones enteras invertibles sobre los racionales.
Verifiqué que cada pivote fuera el término dominante de su fila reducida.
Repetí el método con las 210 cuádruplas valuadas del §6 de grados hasta diez.
En cada fila exigí valuación estrictamente menor en el pivote.
Estos controles son datos independientes de la demostración.

## 4. Segunda vuelta

Verifiqué la aclaración de (4) y el alcance desde dos formas.
Leí el §7 y el programa original después del control propio.
Los ejemplos valuados y la enumeración original tienen los alcances indicados.
Reproduje ambos registros sin diferencias.
No quedaron objeciones.
