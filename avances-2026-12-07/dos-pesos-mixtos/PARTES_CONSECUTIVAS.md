# El posible denominador dos exige dos partes consecutivas

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Hipótesis y resultados

Conserve [Haces y recta dominante](HACES_Y_RECTA_DOMINANTE.md), §§1–2, con $\operatorname{rg}D=r=m-K$.
En particular $K\ge5$, $d=r+1$ y se excluyen las relaciones cortas de esa nota.
Fije los caminos.
La recta inicial $L$ tiene $K$ puntos.
Hay $r$ exteriores.
Se usa $B=w_L$ y la lectura simultánea de los haces del §4 de esa nota.

Suponga que los espesores son los pesos exteriores con un único peso partido en dos.
Esto se cumple, por ejemplo, bajo la hipótesis de rayos unitarios del §5 de esa nota.
Sea $x$ el exterior partido.
Sean $i<j$ las posiciones de sus dos partes en orden de inserción.
Las filas se enumeran desde uno.
Así $a_x=b_i+b_j$.
Cada otro espesor coincide con el peso de un exterior distinto.

**Teorema candidato a mano.**
Para pesos enteros todos los sitios son semienteros.
Son enteros salvo posiblemente cuando se cumplen simultáneamente estas condiciones.

1. Las dos partes son consecutivas, es decir, $j=i+1$.
2. Hay al menos una fila antes de $i$ y al menos dos después de $j$.
3. Ningún haz separa las dos partes.

En particular, si hay hasta tres exteriores, el caso excepcional es imposible.
No se decide aquí si puede haber sitios no enteros en el caso restante.

El argumento de residuos del §2 es una aportación de la instancia coordinadora.
Los demás apartados estudian cuándo puede aparecer el denominador dos.

## 2. Una relación con coeficientes pequeños

Use una etiqueta inicial por punto de $L$, y una etiqueta por cada fila.
Represente cada punto por sus etiquetas.
Los puntos de $L$ y los exteriores distintos de $x$ llevan una sola etiqueta.
El punto $x$ lleva $i,j$.
Cada recta lleva todas las etiquetas de sus puntos.
Cada duración lleva su intervalo de filas activas.
El destino $B$ lleva las etiquetas iniciales.

Las etiquetas tienen por masas los pesos iniciales y los espesores.
Como formas sobre los pesos, hay una sola relación entre las masas, salvo factores.
En efecto, se recuperan todos los pesos y hay $m+1$ etiquetas.
Ninguna etiqueta inicial participa en la relación.
Los espesores son formas de los pesos exteriores por Haces, §4.

Para cada camino use vectores de multiplicidades de etiquetas.
Denote por $S$ su fuente y por $T$ su destino.
Sea $F$ el vector que cuenta los pasos por fila.
El **residuo** es $S-T-F$.
Se anula al tomar masas, como identidad de formas.
La suma de todos los residuos es el vector cero.
En efecto, una etiqueta inicial cuenta todas las rectas de su punto en las fuentes.
En los destinos aparecen sus copias y $B$.
Una etiqueta de fila cuenta las rectas de su punto y las duraciones activas.
En los destinos aparecen las copias del punto.
Además, los pasos superan en uno a las duraciones activas.

No todos los residuos son nulos.
De serlo, se podrían sustituir pesos por etiquetas formalmente independientes en $Da=Eb$.
Esto daría $\operatorname{rg}E\le\operatorname{rg}D$, imposible.
Cada entrada de un residuo es a lo sumo uno.
Como hay múltiplos de ambos signos de la relación primitiva $\rho$,
todas sus entradas están en $\{0,1,-1\}$.
Además $\rho$ debe tener ambos signos por positividad.
Cada residuo no nulo vale entonces $\rho$ o $-\rho$.

Se tiene $\rho_i\ne\rho_j$.
De lo contrario, la relación se escribiría sobre los pesos independientes.
Sustituya $b_j=a_x-b_i$.
Queda para $b_i$ una ecuación con coeficiente de valor absoluto uno o dos.
Para pesos enteros, duplique si hace falta y aplique
[Descenso por fracciones](DESCENSO_POR_FRACCIONES.md), §2.
Queda probada la semienteridad.

Resta tratar
$$
                           \rho_i=1,\qquad \rho_j=-1,                 \tag{1}
$$
cambiando el signo si hace falta.
Bajo (1), la forma de $b_i$ tiene coeficiente $1/2$ sobre $a_x$.
Lo mismo vale para $b_j$.
En cada haz por $L$ la masa de cada rayo es la suma de sus pasos.
Es una identidad de formas sobre los pesos.
Por el coeficiente de $a_x$, las dos partes siempre van juntas.
Todos los caminos de los haces tienen entonces residuo cero.
También lo tiene el camino vacío de $L$.

## 3. Los huecos hasta la primera parte

Llame positivos y negativos a los caminos de residuo $\rho$ y $-\rho$, respectivamente.
Hay $n_*$ de cada clase, con $n_*>0$.
Los demás se llaman neutros.

Para cada hueco $G$ use el vector de su destino más los pasos posteriores del camino.
Este vector tiene multiplicidades no negativas.
Puede repetir etiquetas.
Denote por $U_{ab}$ la suma de las multiplicidades de $b$ en los huecos de la fila $a$.
Para una etiqueta inicial se usa la misma convención en el segundo índice.

En cada fila la suma de vectores de huecos es
$$
                 P_a+\sum_{\text{edades en }a}\delta + t_a\rho,     \tag{2}
$$
donde $P_a$ indica las etiquetas iniciales y las de filas estrictamente anteriores.
Cada edad $\delta$ indica el intervalo desde el nacimiento hasta la fila anterior.
Esto sigue de (1) de Haces y de la unicidad de la relación de formas.

En toda fila $a\le i$ resultan $U_{ai}=U_{aj}=0$.
En efecto, los dos valores suman cero por (1) y (2).
Por no negatividad se anulan ambos.
Luego $t_a=0$ y cada hueco de esa fila solo contiene etiquetas anteriores.

Ningún camino contiene dos pasos de $i$.
Tampoco contiene uno de $i$ seguido de uno de $j$.
De lo contrario el hueco del primer paso de $i$ contendría una de esas etiquetas.
Un camino que termina en $x$ es neutro.
En efecto, su destino contiene $i,j$ y cada coeficiente de la fuente es a lo sumo uno.
Sus pasos no pueden incluir $i$ ni $j$.

En un camino negativo se tiene $S_j=1$ y $S_i=0$.
La primera igualdad sigue del residuo en $j$.
Para la segunda, $S_i=1$ exigiría dos pasos de $i$.
La fuente debe ser una duración nacida después de $i$ y activa en $j$.
Hay exactamente un paso de $i$.
Su hueco contiene el destino y solo etiquetas anteriores a $i$.
Este destino es un exterior, pues los haces y $L$ ya agotan los demás destinos.
Por tanto hay una etiqueta de fila anterior a $i$ con signo positivo en $\rho$.
Llame $P$ al conjunto de esas etiquetas de signo positivo.
No hay signo negativo antes de $i$ porque la fuente negativa carece de etiquetas anteriores.

## 4. Un conteo de parejas

Para $k\notin\{i,j\}$ sea $N_+(k)$ el número de fuentes positivas que contienen $k$.
Defina $N_-(k)$ de la misma forma.
Sea $H_{ik}$ el número de sitios activos tanto en $i$ como en $k$.

Afirmamos que
$$
 U_{ik}+U_{ki}=1+H_{ik}-N_+(k)+N_-(k)+n_*\rho_k.                 \tag{3}
$$
En cada camino recorra los pasos hacia atrás desde el destino.
El incremento del producto de las multiplicidades de $i,k$ cuenta exactamente los huecos del lado izquierdo.
Por ello se resta el producto en $T$ del producto en $T+F$.

Si se usara $S$ en vez de $T+F$, el saldo sería $1+H_{ik}$.
La unidad corresponde a la recta de los dos puntos distintos.
Un camino positivo pierde $S_k$ al pasar de $S$ a $S-\rho$.
En efecto, se pierde la coordenada $i$.
Un negativo gana $S_k+\rho_k$ al pasar de $S$ a $S+\rho$.
Su coordenada $i$ pasa de cero a uno.
Esto prueba (3).

Para $k<i$, se tiene $U_{ki}=0$ y $U_{ik}=1+H_{ik}$ por (2).
Las fuentes negativas no contienen $k$.
Así $N_+(k)=n_*\rho_k$.
Todas las fuentes positivas contienen exactamente $P$ entre las etiquetas anteriores a $i$.
No pueden contener etiquetas iniciales, pues no proceden de los haces ni de $L$.
Hay a lo sumo una recta como fuente positiva.
Debería contener a $x$ y a un punto fijo de $P\ne\varnothing$.

## 5. La primera fila partida

Los huecos de la fila $i$ se identifican, como conjuntos de etiquetas, con

- los demás puntos de cada recta por $x$, restringidos a los puntos anteriores y omitiendo conjuntos vacíos,
- una copia de cada edad positiva de la fila.

Para probarlo, examine las fuentes con $i$ y alguna etiqueta anterior.
En un camino neutro, si termina en $x$, no puede usar pasos de filas anteriores.
Tal paso tendría al destino $x$ en su hueco.
Por tanto este caso no tiene etiquetas anteriores en la fuente.
En otro camino neutro con tal fuente hay un paso de $i$.
Todos los pasos anteriores en índice ocurren después de ese paso a lo largo del camino.
En efecto, sus huecos no pueden contener $i$.
Así el hueco en $i$ recupera exactamente la parte anterior de la fuente.
Un camino neutro con fuente sin etiquetas anteriores no puede aportar un hueco en $i$.
Su destino sería positivo y estaría contenido en ese hueco.

Una fuente positiva no aporta paso de $i$ y tiene parte anterior $P$.
Cada camino negativo aporta un paso de $i$ con hueco exactamente $P$.
Para esto use $T+F=S+\rho$ y el orden recién probado para los pasos.
El intercambio conserva la lista porque las dos cantidades de caminos son iguales.

Llame $C$ al número de sitios nacidos en $i$.
Entonces hay $C+1$ huecos reales de la primera clase.
Como $L$ tiene $K$ puntos en rectas distintas por $x$, se cumple $C\ge K-1$.
Al menos $C$ duraciones terminan en $x$.
En efecto, hay $f_x-1$ destinos de ese tipo.
A lo sumo $f_x-(C+1)$ rectas pueden servirles de fuente, por la identificación anterior.
Cada duración que termina en $x$ contiene $i,j$.

**Cota por las edades.**
Se tiene
$$
                            C\ge2n_*-2.                              \tag{4}
$$
Use intervalos $[X_l,M_i-Y_l]$ para las esquinas $(X_l,Y_l)$ de la fila.
Agregue los extremos auxiliares $[0,0]$ y $[M_i,M_i]$.
Llame heredadas a las esquinas de edad positiva.
Los tramos se delimitan por intervalos heredados o auxiliares consecutivos.

Cada tramo contiene exactamente un hueco con la etiqueta $i-1$.
En efecto, la suma de sus huecos es el extremo derecho final menos el extremo izquierdo inicial.
Ambos extremos de una esquina heredada provienen de su proyección en la fila anterior.
La abscisa y la ordenada de esa proyección no usan la etiqueta $i-1$.
Basta sumar prefijos o sufijos de huecos y restar edades en aquella fila.
La coordenada $M_i$ sí contiene esa etiqueta una vez.
Así la diferencia indicada contiene una vez $i-1$, también con auxiliares.

La comparación es válida como igualdad de coeficientes.
En las filas hasta $i$ solo se usan etiquetas anteriores, correspondientes a pesos distintos.
Cada coordenada de hueco tiene multiplicidad a lo sumo $h+2$ al leer el camino.
Hay a lo sumo $h+1$ huecos y $h$ edades por fila.
Al pasar los términos de la igualdad de tramo al mismo lado,
el módulo de cada coeficiente queda acotado por $6(h+2)^2<m!(h+1)^m$.
Basta la exclusión de relaciones cortas.

Hay al menos $n_*-1$ duraciones positivas.
Todas tienen la misma edad en $i$, de masa $A$ dada por $P$.
Si hay una recta positiva, el único hueco real con $i-1$ pesa también $A$.
En efecto, $n_*\ge2$ garantiza entonces una duración positiva,
por lo que $P$ contiene $i-1$.
Para $n_*=1$ la cota (4) es inmediata.

Cuente incidencias de extremos de tramos con edad al menos $A$.
Si hay $m_0$ edades iguales a $A$ y $m_1$ mayores, hay $2(m_0+m_1)$ incidencias.
Cada hueco especial del tramo, el que contiene $i-1$, puede atender ambos extremos si supera $A$.
Hay a lo sumo $m_1+1$ de esos huecos mayores que $A$.
Si hay recta positiva, hay a lo sumo $m_1$.
Cada incidencia restante exige un hueco distinto sin $i-1$.
En efecto, el hueco adyacente debe superar estrictamente la edad de su extremo.
Cuando ambos extremos lo necesitan, el hueco especial los separa.
Solo hay $C$ huecos sin $i-1$.
Se obtiene $C\ge2m_0-2$ sin recta positiva y $C\ge2m_0$ con ella.
Esto implica (4).

## 6. Exclusión de las partes no consecutivas

Si $i<k<j$, entonces $U_{ik}=0$.
Por (2) se tiene $U_{ki}=1+H_{ik}+t_k$ y $U_{kj}=-t_k$.
De (3) se deduce
$$
             U_{kj}=N_+(k)-N_-(k)-n_*\rho_k\le n_* .
$$
Si $\rho_k=-1$, todas las fuentes negativas contienen $k$ y los dos últimos términos se cancelan.
Para $\rho_k\ge0$ la cota es inmediata.

Cada duración que termina en $x$ contiene también $k$, por consecutividad.
Su paso en $k$ tiene al destino $x$ en el hueco.
Así aporta una copia de $j$ a $U_{kj}$.
De aquí $C\le n_*$.
Por (4), $C\ge2n_*-2$, de modo que $C\le2$.
Esto contradice $C\ge K-1$.

## 7. Dos etiquetas posteriores

Queda $j=i+1$.
No hay pasos de $j$ en caminos que terminen en $x$.
Los caminos neutros restantes tienen a lo sumo un paso de $j$.
Los negativos no tienen ninguno.
Cada positivo tiene uno o dos.
Sea $M$ el número de positivos con dos pasos de $j$.
Se tiene $U_{jj}=M$, pues solo cuenta la repetición.
Por (2), $t_j=-M$.

Cada destino de un positivo está después de $j$.
En efecto, $T+F=S-\rho$ se anula antes de $i$ y en $i$.
El destino no es $x$.
La consecutividad impone la afirmación.
Si $z$ es la etiqueta de ese destino, (2) da
$$
                            U_{jz}=-M\rho_z .
$$
Es positivo, porque el paso de $j$ contiene el destino en su hueco.
Así $M>0$, $\rho_z=-1$ y $U_{jz}=M$.
Los pasos de $j$ de los positivos cuentan en total $n_*+M>M$ copias de sus destinos.
No pueden corresponder a una única etiqueta $z$.
Se requieren por lo menos dos etiquetas posteriores distintas.
Esto prueba el teorema. $\square$

## 8. Control

Ejecute `python3 control_partes_consecutivas.py`.
Consulte `partes_consecutivas.log`.
Los controles no intervienen en la prueba.

El programa ensaya caminos individuales para tres relaciones.
Usa índices desde cero y verifica las contribuciones a (3).
También examina 200715 tramos sintéticos para la cuenta de extremos de (4).
Se prueban distribuciones de destinos en tres etiquetas.
Estos ejemplos comprueban pasos locales, sin afirmar la existencia de familias de caminos completas.
