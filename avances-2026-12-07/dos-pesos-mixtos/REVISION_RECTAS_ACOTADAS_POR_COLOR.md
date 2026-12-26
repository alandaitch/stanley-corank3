# Revisión independiente de Rectas acotadas por color

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

[Nota](RECTAS_ACOTADAS_POR_COLOR.md), [programa independiente](revision_rectas_acotadas_por_color/cortes.py) y [registro](revision_rectas_acotadas_por_color/cortes.log).

## Primera vuelta

Revisé la prueba para $n\ge 16384K^7$ y $m\ge2$, con dos pesos y la condición de que ninguna recta por un exterior tenga dos centros.
Reparto global, §2, permite concluir con la tabla. El §1 de la nota separa correctamente las dos condiciones numéricas que usará.

**Capacidad.** El hueco tiene una copia de cada valor desde cero al máximo $D$ porque empieza en cero y sus variaciones tienen módulo a lo sumo uno.
Al subir a $D$ una copia sobrante del valor $x$, el cociente entre el incremento del exceso y el de la masa es al menos $(D-t)/D$ para $0\le t\le D$.
Esto domina el cociente previo y justifica (2).
Para una lista de altura $h$ la pérdida al recortar en $j$ es $\binom{(h-j)^++1}2$.
Así la expresión con $G_h$ y el uso de concavidad son exactos.
El número de repeticiones adicionales del hueco es a lo sumo $2K$.
La cota (3) usa además que la suma de alturas de todos los grupos es a lo sumo $2(K-1)^2$.

**Pocos centros.** Al igualar frecuencias se retira siempre en el último nivel de un tramo máximo.
Queda un histograma no creciente y los valores por encima de $H$ desaparecen.
Los restantes llegan al menos a $L$.
Si la columna se llenó, cualquier otro nivel sufrió a lo sumo un retiro adicional más que el primero.
La razón es que cuando se elige el otro nivel hay igualdad de frecuencias actuales y se partió de una frecuencia a lo sumo igual.
La pérdida del primero basta para (4), porque $(m-1)(1+4K)+1\le n/(2K)$ en el rango del §4.
Si no se llenó, $KL<n/8$ basta ya que $m-1\ge1$.
Luego se puede usar Suavizado con $m-1$ columnas.

**Muchos centros.** Los grupos altos fuera de $B$ cuestan entre todos menos de $K(2K+1)$ columnas.
Para exceso positivo queda $M_B-E>m/2$, de modo que $M_B-1>m/2$ y se cumple (6).
Al comparar los anchos reducidos con los anchos reales $p_g$, solo el de $B$ puede quedar por debajo.
En los marcados la diferencia total es al menos $-\rho$, y donde se pierde altura es la menor.
Esto da la desigualdad para el corte total.
Para los demás cortes verifiqué (8) usando $0\le t<n-1$.
La desigualdad con $U$ pequeño se apoya en $SU\ge P_0$, ya que no todos los topes están completos.
Para $U$ grande, cada tipo de $B$ contribuye en el paréntesis al menos $1/(8K^2)$ si $\eta^2\ge1/(8K^2)$.
Por (6) esta ganancia supera $1/(256K^4)$.
La pérdida de redondeo es como máximo $27K^2/n$ y entra en ese margen.

**Datos.** Escribí el control antes de consultar el código del autor.
Se usaron 468 perfiles aritméticos, incluidas repeticiones, para $2\le K\le10$.
Los valores de $n$ van del umbral al umbral más 51.
Para la primera columna se buscó el umbral de truncación por búsqueda binaria.
En cada corte se usó la capacidad total si $t\ge n-1-\max A$ y en otro caso la cota inferior de (2).
Se comprobaron 1 499 762 cortes, con 234 perfiles de pocos centros y 234 de muchos.
En 191 perfiles se redujo un ancho. En 257 hubo dos columnas extremas no vacías.
No se exige que estos datos procedan de geometrías. No intervienen en la prueba.

## Segunda vuelta

Revisé las precisiones sobre el desempate y el redondeo del exceso.
Contrasté el control del autor, que suma la capacidad real por tramos, con el uso de la cota inferior en el mío.
Reproduje los dos registros.
No quedan objeciones dentro del alcance de la prueba candidata a mano.
