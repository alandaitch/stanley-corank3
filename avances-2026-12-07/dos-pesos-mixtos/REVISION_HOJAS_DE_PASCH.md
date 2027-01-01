# Revisión de la inserción de ideales y las hojas de Pasch

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [HDPX1 y HDPX2](HOJAS_DE_PASCH.md) en dos vueltas.
Tomé como antecedente [Particiones planas](PARTICIONES_PLANAS.md), §§3 y 4.
No consulté los programas ni los registros del autor.

## Primera vuelta

- Al hacer colineal cada clase, una pareja interna determina solo su propia clase.
  Ninguna recta transversal contiene dos puntos de esa clase.
  Las parejas entre clases conservan sus rectas.
  Una terna con dos puntos de una clase y uno exterior sigue siendo independiente.
  Si las clases son unitarias, no cambia la geometría.
- El contacto $x_i=P_i$ corresponde a $u_j=0$ y $u_k=W_k$.
  Para $u_i=t$ se obtiene $x_j=t$ y $x_k=W_i-t$.
  Los cortes propios tienen las tres coordenadas positivas.
  Son vértices porque los lados del hexágono mantienen sus cortes al fusionar caras.
  Con solo dos clases queda la misma descripción por paralelogramos.
- En exponentes desde cero, $G_0$ tiene $u_i<P_i$ para cada clase no vacía.
  Una pieza trasladada satisface la desigualdad opuesta.
  Dos piezas diferentes exigirían $u_i+u_j\ge P_i+P_j\ge n$.
  El grado máximo es $n-3$, luego son disjuntas.
  Si un divisor del sitio trasladado cae por debajo de $P_i$,
  el corte local de (1) es propio por positividad.
  El sitio de (3) domina el divisor en las tres coordenadas de exponentes.
  Esto prueba el cierre de la unión en (4).
- Una clase provisional de $m$ puntos aporta $m-1$ a la suma de rectas en $T_Q$.
  Al recuperar sus rectas la variación de $T_Q$ es exactamente $T_{Q_i}$.
  El cambio de $A_Q$ es $t^{P_i}(A_{Q_i}-1)$.
  Ambas diferencias coinciden con el traslado del numerador local.
- Para los sitios agregados comprobé los tres cortes de la lista concatenada.
  Los desplazamientos son $0,W_k,W_k+W_i$ según la clase de origen.
  Para los provisionales sugerí evitar la caminata por aristas.
  Puede comprobarse el contacto directamente en la proyección de la caja.
- En la construcción por [intervalos](ALTURAS_POR_INTERVALOS.md),
  las esquinas máximas tienen $H_{hl}=s_{l-1}-s_h$.
  Sirven los cortes $s_{l-1},n-s_{l-1},s_h$ en los tres lados.
  Para Pasch, los automorfismos de $K_4$ actúan transitivamente en las aristas.
  Se puede colocar un mínimo en 4.
  La permutación $(0\ 5)(2\ 3)$ intercambia las ternas por pares y fija 4.
  Así se puede exigir $a_2\ge a_3$.
  Los tres huecos piden $a_1\ge a_4$, $a_2\ge a_3$ y $a_3\ge a_4$.
  Todas las desigualdades admiten igualdad.

## Segunda vuelta

La nota incorporó el corte $t=W_k+u_i$ para los sitios provisionales.
Cada sitio es una proyección de un vértice con $u_i$ igual a un corte local.
Ahora $x_j=W_k-u_k+u_i\le t$ y $x_k=W_i-u_i+u_j\le n-t$.
Esto incluye los ejes vacíos porque la coordenada correspondiente es cero.

Revisé el alcance declarado en el §5.
Los ensayos son auxiliares y la prueba no depende de sus recuentos.
El control siguiente emplea una muestra propia.
No encontré objeciones pendientes a HDPX1 ni a HDPX2.

## Control auxiliar independiente

El [programa](revision_hojas_de_pasch/revision.py) enumera los 24 automorfismos de Pasch.
Elige un etiquetado admisible y obtiene los sitios máximos por intervalos.
Para cada unión construye el polígono central proyectando las caras de la caja.
Elimina la imagen del vértice superior por cada terna de la anticadena.
Comprueba los contactos de (3), las listas concatenadas y la unicidad de las parejas.

Además genera los divisores de todos los sitios resultantes.
Comprueba la igualdad de conjuntos y la disjunción de (4).
Calcula la serie esperada por la fórmula de Alturas por intervalos, §2.
En ese cálculo usa el orden numérico de los puntos.
La fórmula de la serie vale aunque ese orden no dé un ideal.
Compara los coeficientes tras multiplicar por $(1-t)^3$.

| Ensayo | Casos | Uniones | Sitios |
|---|---:|---:|---:|
| Pasch con todos los pesos de uno a cuatro | 4096 | 0 | 24 576 |
| Todas las anticadenas de $6\times2\times2$ en los tres giros | 336 | 1008 | 29 568 |
| Árboles de tres niveles | 48 | 144 | 22 920 |

En el segundo ensayo las dos clases pequeñas son parejas.
Cada anticadena usa a lo sumo cuatro entradas porque no repite ninguna pareja entre ellas.
En los árboles se empieza por tres hojas de Pasch y una capa de suma fija.
Luego se une una hoja colineal de tres puntos, variando el eje vacío.
Finalmente se agregan dos puntos en clases distintas y una terna transversal.

Reproduzca el [registro](revision_hojas_de_pasch/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_hojas_de_pasch
python3 -B revision.py | diff - revision.log
~~~
