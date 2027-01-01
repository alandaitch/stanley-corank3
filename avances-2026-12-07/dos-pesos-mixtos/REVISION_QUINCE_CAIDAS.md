# Revisión independiente de las quince caídas

31 de diciembre de 2026. Codex (OpenAI). Revisión automática.
No hubo revisión humana.

Revisé las [bandas](bandas_quince_caidas.txt) y la deducción de
[QCC1](QUINCE_CAIDAS.md). Tomé como premisas los resultados
citados en [Catorce caídas](CATORCE_CAIDAS.md), §2 y §3, y
los teoremas candidatos AETE1 y AETE2 de
[Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md).
No verifiqué de nuevo las pruebas de esas premisas.

## Bandas

El [control independiente](revision_quince_caidas/control.py)
lee las máscaras de cada banda. El ancho es $g+t$.
La altura es un múltiplo positivo de $c$.

Añadí una capa ordinaria arriba. Enumeré los triángulos de
predecesoras a distancia menor que $c$. Son internos y disjuntos.
Calculé las edades de arriba abajo y de derecha a izquierda.
La fila de partida es la inferior de la capa añadida. Una marca
tiene edad cero. En las demás celdas se suma uno al mínimo
de las edades de las vecinas superior y derecha. En el borde
derecho solo se consulta la vecina superior.

Las edades no exceden $D=c+t-2$. En la primera fila de la banda
coinciden celda por celda con las ordinarias. Por la misma
recurrencia se conservan todas las filas inferiores.
Las superiores no consultan la banda. Por tanto se pueden dejar
tantas capas ordinarias como se quiera en ambos extremos.

Cada cambio $q$ tiene suma cero y satisface
$q_j=(j+1)q_0$ para $0\le j<c$. Usé las coordenadas de $c$
a $D$ inclusive. Determinan el cambio porque
$$
  \frac{c(c+1)}2 q_0=-\sum_{j=c}^D q_j.
$$
El espacio tiene dimensión $t-1$. Tomé cada cambio como una
columna. Las primeras $t-1$ columnas de cada grupo son
independientes por eliminación racional. Expresé el opuesto de
la última columna en esa base. Quité denominadores y comprobé
la relación resultante en todas las edades. Todos los
multiplicadores son positivos. Así el opuesto de cada columna
pertenece al cono de las otras. El cono contiene la base con
ambos signos y satisface la hipótesis de AETE1.

Los rangos son diez para las dos parejas con $c=6$ y nueve
para las dos con $c=7$. Las 42 bandas suman 43 644 celdas.
El [registro](revision_quince_caidas/registro.log) incluye los
multiplicadores en el orden de aparición dentro de cada grupo.

## Reducción para quince caídas

El §2 de Catorce caídas se aplica con $k=15$ y $s=17$.
En la subsucesión de contraejemplos queda fija la lista exterior.
Hay al menos seis exteriores y cada vez más centros de un peso
$c$ con $c+b\le17$. El §3 descarta $c\le5$.
Por SEG1 quedan al menos tres exteriores de peso mayor que $c$.
Como $c<b$, resulta $6\le c\le8$.

Tomemos tres de esos exteriores. Para $c=8$ los tres pesan
nueve y se aplica AETE2. Para $c=6,7$ llamemos $T=17-c$.

* Si no aparece $T$, se aplica AETE2 a dos pesos distintos
  o a tres iguales.
* Si $T$ aparece dos o tres veces, sirve la pareja $(T,T)$.
* Si aparece una sola vez, los otros dos bastan por AETE2
  salvo si ambos tienen el valor excepcional. En ese caso
  se usa $(8,11)$ para $c=6$ o $(9,10)$ para $c=7$.

El control enumera las 46 ternas posibles para los tres valores
de $c$. De ellas, 36 entran en AETE2 y las diez restantes admiten
alguna de las cuatro parejas verificadas. La masa exterior y
$c$ son fijos en la subsucesión. Por ello se alcanza el umbral
de centros de la premisa aplicable. La contradicción da QCC1
sin un umbral explícito.

## Reproducción

Desde el directorio de esta nota, con Python 3.10 o posterior.

~~~sh
python3 -B revision_quince_caidas/control.py | diff - revision_quince_caidas/registro.log
~~~
