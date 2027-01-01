# Recorte por esquinas máximas y permutación de tramos

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Criterio exacto

Use [Rectángulos por rectas](RECTANGULOS_POR_RECTAS.md).
Fije el orden de los puntos y un árbol binario de intervalos por recta.
Cada bifurcación da una pieza de anchura $b$ y altura $d$.
Ambos son enteros positivos.
Permita en este apartado cualquier lista de piezas y cualquier tablero finito ideal en dos variables.

Una celda maximal $(u-1,v-1)$ del tablero da la esquina $(u,v)$.
Su etiqueta es $u+v$.
Cada celda de una pieza recibe la etiqueta de su esquina superior derecha.
Llamamos monótono a un recubrimiento exacto cuyas etiquetas crecen débilmente hacia arriba y hacia la derecha.

**Teorema candidato a mano.**
Existe un recubrimiento monótono si y solo si se puede vaciar el tablero con todas las piezas mediante estas reglas.

1. Elija una esquina de etiqueta máxima entre las esquinas actuales.
2. Retire una pieza todavía disponible con esa esquina superior derecha.
   Debe caber entera y dejar un ideal.
3. Repita hasta agotar el tablero y la lista.

Además todo recubrimiento monótono se obtiene así.
No se afirma que cualquier elección de esquina o pieza permita terminar.
El §3 expresa las reglas como intercambios de tramos.
El §4 da una versión suficiente que trabaja con puntos enteros, sin dividir sus pesos.

## 2. Existencia de un primer recorte

Si se retiran piezas por estas reglas, las etiquetas de los recortes no aumentan.
En efecto, cada celda restante estaba dominada por alguna celda maximal del tablero anterior.
Si dos celdas son comparables, la mayor no puede retirarse después de la menor.
Esto prueba la monotonía.

Recíprocamente, fije un recubrimiento monótono de un tablero no vacío.
El mayor valor de las etiquetas de piezas coincide con el máximo de $u+v$ sobre las esquinas del tablero.
Cada esquina maximal del tablero es esquina de su pieza.
Y toda esquina de pieza está dominada por una esquina maximal del tablero.
Llame $M$ a ese valor máximo.

Ordene las piezas de etiqueta $M$ por abscisa final creciente.
Sus ordenadas finales decrecen estrictamente, pues las esquinas son distintas.
Toda pieza que toca a una de ellas por la derecha o arriba tiene también etiqueta $M$.
Se entiende contacto en un segmento de longitud positiva.

Sea $R$ una pieza de esta lista, con esquina $(u,v)$ e inicio $(x,y)$.
Si alguna pieza la toca por la derecha, su ordenada final supera $y$.
Por tanto la pieza siguiente $S$ de la lista tiene ordenada final mayor que $y$.
Su abscisa inicial vale al menos $u$ por disjunción.
Suponga que fuera mayor que $u$.
En la última fila de $S$, la celda de abscisa $u$ estaría en el tablero.
Tocaría a $R$ por la derecha y pertenecería a una pieza de etiqueta $M$.
Esta pieza terminaría después de $u$ y a lo sumo donde empieza $S$.
Contradice que $S$ sea la siguiente.
Así $S$ toca a $R$ por la derecha.

Análogamente, si alguna pieza toca a $R$ por arriba, lo hace la inmediatamente anterior.
Trace flechas desde cada pieza bloqueada hacia esos vecinos inmediatos que la bloquean.
Entre piezas consecutivas no pueden aparecer flechas en ambos sentidos.
El contacto lateral y el superior exigirían simultáneamente solapamiento y separación en el mismo eje.

El grafo subyacente es parte de un camino.
Hay por tanto una pieza sin flechas salientes.
No tiene vecinos arriba ni a la derecha.
Al retirarla queda un ideal, pues ningún vecino inmediato mayor de una celda retirada permanece.
Las piezas restantes siguen dando un recubrimiento monótono.
Concluya por inducción.

## 3. La frontera como palabra

Para el tablero de parejas considere la trayectoria desde $(0,n)$ hasta $(n,0)$.
La letra $V_i$ desciende $a_i$ unidades y $H_i$ avanza $a_i$ unidades a la derecha.
La palabra inicial es
$$
                  V_1H_1 V_2H_2\cdots V_sH_s .
$$
La región bajo la trayectoria es exactamente $D$.
Conserve los extremos durante los recortes, permitiendo tramos sobre los ejes.

Una esquina corresponde a una sucesión de pasos horizontales seguida de pasos verticales.
Su etiqueta es $x+y$ en el cambio de dirección.
Equivalentemente, reste de $n$ el descenso acumulado menos el avance acumulado.
Maximice la etiqueta solo entre esos cambios de horizontal a vertical.

Escriba $H^b,V^d$ para tramos de las longitudes indicadas, sin referencias a puntos.
En la esquina elegida, la única operación con una pieza $b\times d$ es
$$
                    H^b V^d\quad\longmapsto\quad V^d H^b.             \tag{1}
$$
Puede usar partes de los tramos disponibles.
Es posible exactamente si caben ambas longitudes en los respectivos tramos contiguos.
En efecto, la anchura no puede exceder la longitud horizontal expuesta de la esquina.
De otro modo quedaría una celda sin su vecina inferior.
Análogamente la altura no puede exceder el tramo vertical expuesto.
Con ambas cotas el intercambio describe el nuevo ideal y se retira exactamente la pieza requerida.

La palabra final debe ser $V^nH^n$.
El área quitada en cada operación es $bd$.
Con las piezas de los árboles, la suma de áreas es la del tablero.
En efecto, cada pareja se separa en exactamente una bifurcación de su recta.
Por tanto basta poder usar todas las piezas.

## 4. Variante con letras indivisibles

Conserve una letra horizontal y otra vertical por punto.
Permita permutar letras consecutivas de igual dirección.
Eso no altera la trayectoria sin etiquetas de puntos.

En cada recta mantenga una partición en intervalos de su propio orden.
Comience con los puntos separados.
En cada paso elija dos bloques vecinos $P<Q$ de una misma recta.
Exija que en una esquina de etiqueta máxima estén disponibles las siguientes letras.

- En el tramo horizontal anterior, todas las letras $H_p$ con $p\in P$.
- En el tramo vertical siguiente, todas las letras $V_q$ con $q\in Q$.

Acerque esas letras al vértice permutando dentro de cada tramo.
Intercambie los dos grupos mediante (1), con $b=w(P)$ y $d=w(Q)$.
Una los bloques en esa recta y conserve las demás particiones.

Si se termina con todas las rectas completas, las uniones forman los árboles binarios requeridos.
Por los §§1–3 hay recubrimiento monótono y por Rectángulos por rectas hay certificado.
La variante conserva la interpretación de cada pareja.
En efecto, $H_p$ cruza $V_q$ exactamente al reunirse sus bloques en la única recta común.
Los pares con $q\le p$ no cruzan.
La versión del §3 admite además intercambios que cortan una letra en dos.
No se demostró que la variante pueda terminar siempre.

## 5. Control

El [programa](control_recorte_esquinas.py) produce el [registro](recorte_esquinas.log).
Los controles no intervienen en las pruebas.
Usamos Python 3.12 y los controles de [Rectángulos](control_rectangulos_por_rectas.py) y [Sumideros](control_sumidero_tablero.py).
Recorrimos los recubrimientos por palabras de tres a cinco puntos en el orden de los índices.
Para cada uno probamos pesos $128-2^{i-1}$, unos y $3^{i-1}$.
En cada turno retiramos la primera pieza máxima extraíble por abscisa.
Comparamos la terminación de esa regla sobre el recubrimiento dado con la monotonía por contactos.

| Puntos | Pruebas | Terminaciones | Terminaciones con alguna elección múltiple |
|---|---:|---:|---:|
| 3 | 9 | 9 | 7 |
| 4 | 321 | 274 | 252 |
| 5 | 47196 | 30187 | 29733 |

Las terminaciones coincidieron exactamente con los recubrimientos monótonos.
Este control no impone la variante del §4.
