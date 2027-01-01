# Integridad con dos cambios de destino

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

Use [Una altura adicional y los destinos](UNA_ALTURA_Y_LOS_DESTINOS.md),
con $\operatorname{rg}D=d$, $d=r+1$, $r=m-K$, $K\ge5$ y exclusión de
relaciones cortas. Suponga pesos enteros.

**Teorema candidato a mano.** En el caso 2 de esa nota todos los sitios son
enteros. En el caso 3 también lo son si las columnas exteriores son no negativas.
Esta condición del caso 3 se cumple en particular cuando $r\le 2K-4$.

La última cota fue observada en la revisión independiente. En efecto,
si $c_x<0$ es el mínimo exterior de una columna, por Una altura adicional, §4, la recta
por $x$ y el punto de clase cero $z$ tendría al menos $K-1$ puntos,
de los cuales al menos $K-2$ serían exteriores.
Las $K-1$ rectas por $x$ que van a los puntos anclados de $L$
deben contener cada una otro exterior, pues la suma de coeficientes
exteriores de cada rayo cuenta pasos y es no negativa.
Esos exteriores son distintos entre sí y están fuera de la recta por $x,z$.
Resultaría $r\ge (K-2)+(K-1)=2K-3$.

## 2. La única posibilidad de denominador dos

Por Una altura adicional, §§3–4, basta considerar la partición de un peso
exterior $a_x=b_i+b_j$, con $i<j$. Escriba $I=b_i$, $J=b_j$.
Los demás espesores son los pesos de los otros exteriores.
En el caso 2 la forma adicional $a_p-a_q$ tiene coeficientes en
$\{-1,0,1\}$ sobre los espesores. En el caso 3 ocurre lo mismo con la
forma adicional $a_z$. Los coeficientes de $I,J$ son distintos.
Basta excluir que tengan signos contrarios y ambos sean no nulos.
En los otros casos la sustitución $J=a_x-I$ da espesores enteros y se
aplica [Descenso por fracciones](DESCENSO_POR_FRACCIONES.md).

Suponga esos signos contrarios. Use como etiquetas los puntos de $L$
y las filas, dando dos etiquetas $i,j$ al exterior $x$.
La expresión de la forma adicional es la relación de etiquetas $\rho$,
orientada para que $\rho_i=1,\rho_j=-1$.
Es única salvo escala porque hay $m+1$ etiquetas y se recuperan los $m$ pesos.
Las relaciones se entienden como formas lineales, usando las igualdades
de rango de [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md), §2.

Para cada camino, el residuo fuente menos destino menos pasos es múltiplo
de $\rho$, usando los puntos de la recta, los índices de una duración y el
indicador de $L$ para $B$. En efecto $L$ termina en $B$ sin pasos, pues
la suma de los espesores es la suma exterior.
La suma de residuos es cero por conteo de incidencias como en
[Partes consecutivas](PARTES_CONSECUTIVAS.md), §2.
Para cada hueco use el vector del destino más los pasos posteriores.
Llame $U_{ab}$ a la suma de las entradas $b$ en los huecos de la fila $a$.
Como en Partes consecutivas, §3, la suma de los vectores de huecos de la fila $a$
es
$$
       P_a+\sum\delta+t_a\rho ,
$$
donde $P_a$ indica los puntos de $L$ y las filas anteriores, y las edades
$\delta$ son los intervalos desde cada nacimiento hasta la fila anterior.

Para $a\le i$ se tiene $U_{ai}+U_{aj}=0$.
Por no negatividad ambos se anulan y $t_a=0$.
En particular ningún camino puede repetir el paso de $i$.

**Caso 2.** En el camino de una recta por $p$ cambiado hacia $q$,
el número de pasos de una fila $l$ es el indicador de que la recta contiene
al exterior de $l$, más el coeficiente de $b_l$ en $a_p-a_q$.
En el cambio opuesto se resta ese coeficiente.
Ambas rectas deben contener $x$, pues cada una resta una unidad
en una de las dos filas $i,j$. Una de ellas usa entonces dos pasos
de $i$, contradicción.

## 3. El caso 3

Sea $z$ el punto de clase cero de $L$.
Toda recta por $z$ cambiada hacia un exterior tiene que contener $x$
para absorber el coeficiente negativo de la forma de $a_z$.
El destino no puede ser $x$ porque restaría otra unidad.
Hay exactamente una recta cambiada, por unicidad de la recta por $z,x$.
Su paso repetido es necesariamente $j$. Por ello
$$
           a_z=-I+J+\sum_{l\ne i,j} c_l b_l,
           \qquad \rho_z=1,\qquad \rho_l=-c_l\quad(l\ne i,j)
$$
para los índices de fila $l$ distintos de $i,j$.

Por la coordenada de $z$ en cada residuo, el camino de la recta cambiada
es el único positivo, de residuo $\rho$. Hay un único negativo, de
residuo $-\rho$, que termina en $z$ desde una fuente sin $z$.
Los demás son neutros. El negativo debe contener $j$ en su fuente
y no puede contener $i$, pues de otro modo usaría dos pasos de $i$.
Por tanto es una duración nacida después de $i$ y activa en $j$.
Usa un paso de $i$.

Para $k\ne i,j$ sean $N_+(k),N_-(k)$ los indicadores de que la respectiva
fuente contiene $k$, y $H_{ik}$ el número de duraciones activas en ambas filas.
La cuenta por parejas de Partes consecutivas, §4, da
$$
 U_{ik}+U_{ki}=1+H_{ik}-N_+(k)+N_-(k)+\rho_k.
$$
En efecto la recta por los dos puntos da la unidad, las duraciones dan
$H_{ik}$ y los destinos no contienen conjuntamente $i,k$.
El producto de las dos coordenadas pierde $N_+(k)$ al restar $\rho$
de la fuente positiva, y gana $N_-(k)+\rho_k$ al sumarlo a la negativa.

Si $k<i$, el lado izquierdo es $1+H_{ik}$.
La fuente negativa no contiene $k$, luego $N_+(k)=\rho_k$.
El destino del positivo no puede ser anterior a $i$, porque su destino
más pasos carece de esas etiquetas.

Si $i<k<j$ se obtiene
$$
                 U_{kj}=-t_k=N_+(k)-N_-(k)-\rho_k\le1 .
$$
En efecto $U_{ik}=0$ y $U_{ki}=1+H_{ik}+t_k$.
Si $\rho_k=-1$, la fuente negativa debe contener $k$ y se cancelan los
dos términos finales. En otro caso la cota es inmediata.

Sin embargo, de los $f_x-1$ destinos en $x$, al menos $K-1$ reciben
duraciones. Los $K$ rayos por $x$ hacia $L$ ya tienen destinos prescritos
distintos de $x$, y ninguna otra recta que no contenga $x$ puede ir a $x$
por neutralidad. Una duración terminada en $x$ es neutra y contiene $i,j$,
luego también $k$. Usa un paso de $k$ con el destino $x$ en su hueco,
lo que aporta una copia de $j$. Esto contradice $U_{kj}\le1$.

Por tanto $j=i+1$. Sea $l$ el exterior al que termina el positivo.
Se tiene $l>j$, pues no es $x$ y no puede ser anterior a $i$.
Solo el positivo repite $j$ y lo usa dos veces. Los caminos terminados en $x$
no tienen paso de $j$ por neutralidad. Así $U_{jj}=1$ y $t_j=-1$.
Se deduce $U_{jl}=-\rho_l\le1$, imposible porque los dos pasos de $j$
del positivo llevan el destino $l$ en sus huecos. Esto prueba el teorema.
$\square$

## 4. Control

Ejecute `python3 control_integridad_con_dos_cambios.py`.
Vea `integridad_con_dos_cambios.log`.
Se comprueban las dos orientaciones del cambio entre puntos y la identidad
de pares en la alternativa de clase cero. Los controles son locales.
