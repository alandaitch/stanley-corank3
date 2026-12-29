# Revisión de los espesores independientes

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Revisión del argumento

Leí [Espesores independientes](ESPESORES_INDEPENDIENTES.md) y las notas previas indicadas.
Preparé un control propio antes de consultar los programas del autor.
No encontré objeciones al teorema ni al corolario.
La hipótesis sobre las rectas de dos puntos importa.
El §3 muestra qué ocurre si se suprime.

**Sistema.**
La sustitución de $B$ resta unos a ambas filas cuando el destino es $B$.
Una duración resta además su indicador en $E$.
Una entrada de $E$ queda entre $-2$ y $h+1$.
Como $h\ge1$, sirve la cota indicada.

Por cada punto de $L$ se consumen exactamente todas sus copias.
Los caminos restantes terminan en los exteriores.
Para los exteriores aún desconocidos, las fuentes que los contienen son insuficientes.
En efecto, cada exterior está en $s$ rectas que tocan $L$.
De ahí el déficit mínimo $(s-1)|H|$ frente a los destinos de $H$.
Se obtiene un pivote $-1$ sucesivamente.
Las formas son enteras.
La suma de sus normas máximas se duplica como máximo, más $h+1$, en cada paso.
Los dos criterios del teorema justifican que las demás igualdades sean identidades.

**Signos.**
Por cada punto de $L$, sus rayos exteriores particionan los exteriores.
El coeficiente total $q$ es no negativo.
También es $1-\lambda_j\le1$ por el camino de $L$.
Si aparece el mínimo $-u<0$, las rectas por ese punto exigen $q+u\ge su$.
Esto usa que cada recta disjunta de $L$ termina en un exterior.
Para $s\ge3$ la desigualdad es imposible.
Para $s=2$ solo deja $u=q=1$.
En ese caso un rayo de un único exterior basta para excluir el signo negativo allí.

**Etiquetas.**
Recorra cada camino hacia atrás.
El destino y la fuente llevan vectores indicadores.
La diferencia cuenta pasos no negativos por fila.
Ninguna etiqueta agregada puede repetirse.
Las columnas nulas se agregan al punto elegido de $L$.
Esto conserva la cancelación en cada recta por ese punto.

La primera cuenta de etiquetas usa un par fijo $(\tau,j)$.
Una duración cuenta cuando contiene ambas etiquetas.
Esto exige precisamente la herencia con $\tau$ en su edad.
Las contribuciones sobre las etiquetas anteriores ya agotan la masa de los huecos.
Los pesos iniciales auxiliares pueden ser negativos sin afectar esa igualdad.
Las etiquetas restantes son posteriores y estrictamente positivas.
Por ello quedan excluidas.
La segunda cuenta exige $j$ y alguna etiqueta anterior, sin multiplicar por su cantidad.
Resulta uno más el número de nacimientos.
Si el punto ya tuviera una etiqueta, daría uno.
Se excluyen columnas nulas y repeticiones.
La cuenta por superconjuntos recupera las multiplicidades de los rayos.

## 2. Rango y clases

La igualdad de clases de fuentes y destinos se obtiene en el cociente racional.
Si la suma total de clases es cero, el cociente carece de torsión.
Se aplica [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §3.
Con suma no nula, el destino $B$ consume una clase no nula adicional.
El lado izquierdo de la cuenta de incidencias pasa de $l$ a $l-1$.
Tres puntos no colineales ya impiden esa igualdad.
Este segundo argumento no requiere excluir torsión.

Por tanto el cociente tiene dimensión a lo sumo $K$.
En la igualdad, las $K$ clases no nulas son independientes.
Esto determina los destinos pedidos para la recta máxima.
Si $K=2$, todo exterior es unitario en cada rayo incidente.
El teorema se aplica también en ese caso.

Con una altura adicional, si $E$ perdiese rango, las dependencias usan hasta $d$ filas.
El cofactor máximo está acotado por $(d-1)!(h+1)^{d-1}$.
Multiplicar por $D$ cuesta un factor máximo $d$.
La exclusión entre pesos anula las imágenes de todas esas dependencias.
Entonces el rango conjunto sería menor que $m-K+1$, contradicción.

## 3. Dos extremos sin rayos unitarios para un exterior

**Contraejemplo candidato a mano para el enunciado sin la hipótesis adicional.**
Use los cinco puntos $p,q,x,y,z$.
Las rectas largas son $pxy,qxz$.
Las demás son $pq,pz,qy,yz$.
Cada pareja aparece exactamente una vez.
Hay $h=4$ sitios.
Tome $L=pq$, luego $s=2$ y $r=3$.
El punto $x$ no forma una recta de dos puntos con ningún extremo de $L$.

Fije $P,Q,J>0$, $Z\ge0$, $R>J+Z$.
Use los pesos, en ese orden,
$$
                (P,Q,R-J,J,J+Z).
$$
Tome $\Delta=R-J$.
Cuando $Z=0$ también se admite $\Delta=J$.
Use los sitios
$$
\begin{aligned}
 A&=(P,Q,R+Z+J),\\
 B'&=(P,Q+R,Z+J),\\
 C&=(P+\Delta,Q+R+Z-\Delta,J),\\
 F&=(P+R+Z,Q,J).
\end{aligned}
$$
Sus sumas son $n=P+Q+R+Z+J$.
Los cuatro sitios son positivos y distintos.
La masa inicial es $B=P+Q$.

**Caso $Z>0$.**
Los espesores descendentes son $R,Z,J$.
La primera fila solo tiene la proyección de $A$.
En la segunda, $B'$ domina a $A$.
En la tercera quedan $B',C,F$.
Sus abscisas crecen y sus ordenadas decrecen porque $R>J+Z$.
La única edad positiva es $Z$, en $B'$ de la última fila.
Los huecos son
$$
             (P,Q),\qquad(P,Q+R),\qquad(P+Z,R-J,J+Z,Q).
$$

La tabla exhibe los caminos.
Cada paso resta el espesor indicado.

| Fuente | Pasos | Destino |
| --- | --- | --- |
| $pq$ | ninguno | $B$ |
| $pxy$ | $R$ | $p$ |
| $qxz$ | $Z,R$ | $q$ |
| $pz$ | $J,Z$ | $p$ |
| $qy$ | $J$ | $q$ |
| $yz$ | $J$ | $z$ |
| Duración $R$ de $A$ | $J$ | $x$ |
| Duración $Z+J$ de $B'$ | ninguno | $z$ |
| Duraciones $J$ de $C,F$ | ninguno | $y,y$ |

Por espesor, las llegadas de los pasos son exactamente los huecos.
Los destinos cumplen todas las multiplicidades.
Al sumar las diferencias entre fuentes y destinos se obtiene (2) de la nota revisada.
La descomposición de las cajas por capas da así el numerador pedido.

Se cumplen las condiciones de destinos sobre $L$.
También se cumple $d=r=3$.
Sin embargo, la masa exterior total es $R+J+Z$ con descomposición distinta.
En particular $R$ supera los tres pesos exteriores.
La forma del peso de $x$ es $R-J$ y tiene un coeficiente negativo.

**Caso $Z=0$.**
Quedan los espesores $R,J$.
La última fila contiene $B',C,F$, todas nacidas allí.
Sus huecos son $(P,\Delta,R-\Delta,Q)$.
Suprima los pasos $Z$ de la tabla.
Los demás pasos todavía usan una vez cada hueco.
Los pesos de $y$ y $z$ coinciden.
Se pueden intercambiar sus destinos, conservando dos copias de cada punto.
Ahora $d=2<r$.

En ambas versiones las ecuaciones de caminos son identidades en los parámetros.
Las filas de $D$ de las cuatro duraciones incluyen los tres unitarios exteriores negativos.
Las columnas de $p,q$ se anulan.
Así $\operatorname{rg}D=3$.
La expresión de los pesos exteriores mediante espesores da $\operatorname{rg}(D\mid E)=3$ también.

**Independencia.**
La cota de la nota para estos espesores es $(4+1)2^3=40$.
Tome $J=1$, $R=c^2$, $P=c^3$, $Q=c^4$ y $Z=c$ o $0$.
Para cualquier entero $c>40$, la reducción sucesiva módulo $c$ excluye las relaciones cortas.
Con $Z=c$ pueden excluirse además todas las relaciones entre pesos hasta cualquier cota prefijada.
En efecto, las cifras de una relación de coeficientes $v_p,v_q,v_x,v_y,v_z$ serían
$$
          -v_x+v_y+v_z,\quad v_z,\quad v_x,\quad v_p,\quad v_q.
$$
Basta tomar $c$ mayor que tres veces la cota.
Las cifras deben anularse sucesivamente.
Así el ejemplo con tres espesores admite pesos distintos sin relaciones cortas.

El ejemplo explica por qué no basta fijar cualquier recta de dos puntos.
No contradice el teorema ni su corolario sobre una recta máxima.

## 4. Controles y segunda vuelta

Ejecute `python3 revision_espesores_independientes/prueba.py`.
Vea [el registro](revision_espesores_independientes/prueba.log).
Se calculan rangos exactos para asignaciones de destinos en cuatro geometrías.
No se exige factibilidad de las asignaciones en ese control de rango.
Se comprueban 560 ejemplos con dos espesores y 2800 con tres.
Se verifica el numerador por inclusión y exclusión.
También se extraen filas y duraciones directamente de los sitios.
Se comprueba cada flecha y cada destino de la tabla.
Con dos espesores se usa $\Delta=J$ y se intercambian destinos de $y,z$.

Otra instancia comprobó ambas versiones mediante [formas lineales](control_dos_extremos.py).
Consulte [su registro](dos_extremos.log).
Ese programa contempla ambos valores de $\Delta$ permitidos con dos espesores.
Repetí ese control y el control original de la nota.
Ambos reprodujeron sus registros.
No encontré objeciones en la segunda lectura.
La revisión es de IA.
