# Un criterio finito para toda la cola de una multiplicidad

Retenemos $P,Q,W$ del [teorema de estabilización](ESTABILIDAD.md).
Escribamos $D=W-2$, y $w_*$ para el mayor peso de recta que evita $p$.
Sea $a_*=5L+1$ la cota de aquel teorema.

**Proposición.** Las siguientes tres afirmaciones son equivalentes.

1. Existe un certificado puro para algún $a\ge a_*$.
2. Existen tres diagramas con marcas que satisfacen las condiciones siguientes.
3. Existe un certificado puro para cada $a\ge\max(1,w_*-2)$.

Para cada eje $r$, elegimos un ideal finito bidimensional $E_r$ en grado hasta $D$.
Puede ser vacío.
Marcamos puntos $U_r\subseteq E_r$, incluyendo cada esquina maximal.
Sea $C_r$ el cilindro que prolonga $E_r$ infinitamente en el eje $r$.
Escribamos $C=\bigcup_r C_r$. Pedimos
$$(1-y)H_C=H_P.$$
Asimismo, con las distancias noreste del [criterio planar](MARCAS.md), pedimos
$$\sum_r\sum_{x\in E_r} t^{d(x,U_r)}
      =\sum_{L\not\ni p}t^{w_L-2}H_{N|L}(1/t).$$

**Prueba.** Un certificado en el régimen estable proporciona cajas con un eje longitudinal designado.
Tomemos sus caras transversales y marquemos las esquinas de cada rectángulo proyectado.
Incluimos aun aquellas dominadas por otras marcas del mismo eje.
La descomposición de estabilización da $(1-y)H_C=H_P$.
Además, cada fibra transversal aporta a $F$ un término $y^{W-2-d(x,U_r)}$.
En efecto, minimizar la suma de lados transversales equivale a minimizar el grado de la marca.
Como $F=H_P-(1-y)H_Q$, la identidad por rectas da exactamente el segundo requisito.

Sean $K(y)$ los solapes de los cilindros, contando multiplicidad menos uno.
Esta corrección tiene soporte finito y coeficientes no negativos.
Entonces
$$H_P=\sum_r H_{E_r}-K+yK.$$
El mayor grado entre las contribuciones $H_{E_r}$ e $yK$ tiene coeficiente positivo.
Por tanto, las secciones tienen grado hasta $D$.
Los solapes tienen grado hasta $D-1$.

Recíprocamente, dada una marca $(i,j)$ del eje $r$, usemos lados transversales $i+1,j+1$.
El tercer lado medirá $a+W-i-j-2$, positivo para $a\ge1$.
Al recortar todos los cilindros así, cada fibra pierde una cola infinita.
Su primer grado es $a+W-2-d(x,U_r)$.
El menor grado perdido es $a+W-w_*$, por la identidad positiva de las rectas.
Cada $H_{N|L}$ tiene término constante uno.
Así, para $a\ge\max(1,w_*-2)$, todas las colas empiezan en grado al menos $D$.
Allí ningún monomio pertenece a dos cilindros. Podemos restar las colas individualmente.
El numerador en denominador $1-y$ de la unión finita es $H_P-y^a F$.
Por eliminación y contracción, coincide con $(1-y)H_{N(a)}$.
Todas las cajas tienen suma de lados $a+W$ y son puras.
Esto da la tercera afirmación, que implica la primera tomando un peso suficientemente grande. $\square$

**Decisión.** El dominio de los tres diagramas sólo tiene $3\binom{W}{2}$ posiciones.
Para verificar la primera igualdad basta contar las capas hasta $D$.
Exigimos además que ningún monomio de grado $D$ esté en dos cilindros.
Si hubiera un solape posterior, un divisor de grado $D$ pertenecería a ambos.
A partir de $D$, cada capa tiene exactamente $\sum_r|E_r|$ monomios.
Esto verifica también la igualdad de las capas restantes.

El programa tres_diagramas.py codifica exactamente estas condiciones en lógica booleana.
Valida cada solución numéricamente. Usa un límite temporal explícito.
El control independiente rev_ancla.py enumera diagramas pequeños sin usar este buscador.
Para decidir **todos** los pesos de este centro basta verificar los tres diagramas
y los pesos positivos menores que $w_*-2$. La existencia universal de los diagramas sigue abierta.

La [revisión independiente del umbral](../geometry/REVISION_CILINDROS.md) incluye otra demostración de los límites de grado.
