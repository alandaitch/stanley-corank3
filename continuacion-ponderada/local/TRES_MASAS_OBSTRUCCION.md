# Tres masas constituyen una obstrucción para la semilla uniforme ordenada

**Proposición.** La ampliación directa de TRES_CENTROS_DOS_PESOS.md a tres masas falla.
Falla la hipótesis que encierra las cajas uniformes de un orden común en tres paredes.
El ejemplo admite seis exteriores con pesos 2,2,3,3,4,4.
Los tres centros independientes tienen pesos libres.

Etiquetemos los exteriores desde 0 hasta 5, en el orden de pesos indicado.
Las triples del primer centro provienen de las parejas 01,24,35.
Las del segundo provienen de 02,13,45.
Las del tercero provienen de 04,15,23.
Completamos con rectas ordinarias todos los pares que falten.
Ningún par pertenece a dos triples y cada color constituye un matching.
Esto define un espacio lineal de rango tres.
Su núcleo exterior es uniforme.

Las tres composiciones tienen masas R=(4,7,7), V=(5,5,8), T=(6,6,6).
En cada fila se permiten todas las permutaciones.
Los pares posibles de cortes de R son (4,11),(7,11),(7,14).
Para V son (5,10),(5,13),(8,13).
Para T solamente existe (6,12).

**Prueba finita.** Fijemos una palabra de los seis pesos w_1,…,w_6.
Sea P_i su suma hasta i. El peso total es 18.
La proyección XZ necesita cubrir [P_i,P_(i+1)] para 1≤i≤4.
Cuenta solamente dos cortes y cada corte cubre a lo sumo dos intervalos.
Por tanto los dos cortes deben valer P_2 y P_4.
Esto deja doce palabras candidatas para cada elección del color XZ.
La proyección XY necesita cubrir [P_i,P_i+w_6] para 1≤i≤4.
La proyección YZ necesita cubrir [P_(i+1)−w_1,P_(i+1)] para 1≤i≤4.
Ambas equivalencias resultan de las cajas (P_i,P_j−P_i,18−P_j).
En XY se maximiza j; en YZ se minimiza i.

En la tabla, cada cadena representa la palabra puntual de seis pesos.
Las últimas dos columnas ya exigen además la condición de XZ.

| XZ | XY | YZ | Palabras admisibles para XY | Palabras admisibles para YZ |
|---|---|---|---|---|
| R | V | T | 432234 | 433422 |
| V | T | R | 233244, 323244 | 442323, 443223 |
| T | R | V | 334224 | 423324 |

Para verificarla, formemos las palabras con P_2,P_4 fijados por cada pareja de cortes XZ.
En cada palabra contrastemos los cuatro intervalos con cada pareja de cortes de la fila correspondiente.
Esto entrega directamente las dos columnas.
Invertir la palabra intercambia XY con YZ, invirtiendo adicionalmente las dos listas de cortes.
Cada lista de posibilidades admite esa inversión.
Así quedan contempladas las seis asignaciones de ejes.
Ningún renglón contiene una palabra común a las dos columnas.
Esto prueba la imposibilidad solicitada. ∎

falla_tres_paredes.py contrasta directamente cada esquina de todas las cajas uniformes.
busca_tres_masas.cpp compara intervalos en las tres paredes sobre ternas genuinas de matchings.
La revisión independiente rev_tres_fallas.py utiliza programación dinámica por subconjuntos.
Esta obstrucción deja abierta la posibilidad de elegir otro ideal del núcleo.

**Realización racional.** En el plano afín tomemos los seis puntos siguientes, respetando sus índices.
$$(1,1),\ (-1,1),\ (1,2),\ (-1,-2),\ (2,2),\ (2,-2).$$
Los centros son los puntos horizontales y verticales del infinito, y el origen.
El control semilla_tres_masas.py verifica los 84 determinantes.
Solamente se anulan los nueve correspondientes a las triples indicadas.

**Solución mediante otro núcleo.** El mismo espacio admite un ideal para cualquier peso central.
Elijamos en XY los cortes (4,11); en YZ, (5,10); en XZ, (6,12).
Tomemos los divisores de los siguientes diez exponentes maximales.
$$
(1,3,11), (1,8,6), (3,9,3), (4,1,10), (5,2,8),
(5,5,5), (7,3,5), (7,6,2), (9,3,3), (10,4,1).
$$
Cada terna suma 15. En cada plano, su proyección cabe en una de las dos esquinas.
Contar los divisores da el histograma de 516 monomios
$$
(1,3,6,10,15,21,28,36,45,55,65,71,68,52,30,10).
$$
El numerador del uniforme exterior se obtiene de todas las parejas como rectas.
En grados hasta quince es
$$
1-\sum_{i<j}t^{18-w_i-w_j}+4\sum_i t^{18-w_i}.
$$
Al dividir por $(1-t)^3$ se recupera exactamente el mismo histograma.
Por tanto, este ideal tiene el polinomio requerido y las tres paredes exigidas.
El pegado cúbico realiza el vector h para cualquier multiplicidad positiva de los tres centros. ∎

El buscador busca_ideal_tres_masas.py encontró el testigo.
semilla_tres_masas.py verifica todos sus datos mediante enteros, sin usar el buscador.
rev_tres_masas_y_binario_impar.py confirma separadamente el núcleo positivo de 516 monomios.
