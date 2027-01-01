# Particiones con una caja por maximal y conjuntos generadores

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El problema de existencia

Sea $N$ una geometría de rango tres sobre $E=\{0,\ldots,s-1\}$.
Sean $a_p$ pesos enteros positivos, de suma $n$.
Ponga $w(A)=\sum_{p\in A}a_p$.
Buscamos un ideal de orden puro con la serie del dual de la expansión.
Lo llamamos certificado.
Cada maximal tiene grado $n-3$.
Su sitio $p$ es su terna de exponentes aumentados en uno.

Consideramos particiones del certificado en cajas enteras $[b,p)$, una por maximal.
La notación indica el producto de los intervalos semiabiertos de cada eje.
No exigimos un orden de las cajas con prefijos que sean ideales.

**Teorema candidato a mano.** Para una geometría fija son equivalentes estas afirmaciones.

1. Todos los pesos admiten un certificado con tal partición.
2. Lo admiten todos los pesos con representación única de su total.
3. Para todos los pesos existe el árbol del §2 con las dos propiedades siguientes.
   Cada conjunto generador lo reconoce exactamente un nodo.
   Ningún nodo reconoce conjuntos de rango menor que tres.
   Además las cajas del árbol son disjuntas y su unión es un ideal.

La condición sobre conjuntos puede comprobarse mediante un balance de subconjuntos.
Por sí sola siempre tiene solución.
La construcción de [Árboles ternarios](SECCION_ARBOL.md), §5, la da.
Queda abierta la existencia simultánea de la colocación geométrica.

Obtenemos además tres conclusiones sobre una partición dada.

- Cualquier partición procede geométricamente de un árbol, incluso con empates.
- Sin empates en ningún eje, si la partición existe, es única.
  Entonces respeta los límites recursivos de Árboles ternarios.
- Bajo representación única, cada partición ya reconoce exactamente los conjuntos requeridos.
  Su emparejamiento por subconjuntos es rígido en la isometría abstracta del árbol.

## 2. Árboles y conjuntos generadores

Use un árbol ternario completo con raíz etiquetada por $E$.
En cada nodo interno de etiqueta $S$, reparta $S$ en tres partes no vacías $T_1,T_2,T_3$.
El hijo $i$ lleva $S\setminus T_i$.
El nodo reconoce $A$ si $A\subseteq S$ y $A$ toca las tres partes.
Las hojas no reconocen ningún conjunto.

En la raíz ponga $b=0$.
En cada nodo interno use $t_i=w(T_i)$ y $p=b+t$.
Asigne la caja $[b,p)$ al nodo y el origen $b+t_i e_i$ al hijo $i$.
Se tiene $n-|b|=w(S)$ por inducción.
Cada sitio suma $n$.

Sea $[S]$ el vector unitario formal de un subconjunto no vacío.
Sea $d_q$ la cantidad de rectas por el punto $q$.
La condición de reconocimiento equivale al balance
$$
 \sum_{f\text{ hoja}}[S_f]-\sum_{v\text{ interno},i}[T_{vi}]
 =\sum_{L\text{ recta}}[L]-\sum_{q\in E}(d_q-1)[\{q\}].              \tag{1}
$$

En efecto, evalúe cada símbolo $[S]$ mediante el indicador de $A\subseteq S$ para $A$ no vacío.
La familia de evaluaciones es invertible por triangularidad según inclusión.
El lado derecho da uno si $A$ tiene rango uno o dos.
Para rango dos existe una única recta que lo contiene.
Para rango uno la sustracción deja una copia.
En rango tres da cero.

Reste el lado izquierdo de $[E]$ y desarrolle por nodos.
Cada nodo interno aporta
$$
 [S]-\sum_i[S\setminus T_i]+\sum_i[T_i].
$$
La evaluación da exactamente el indicador de que reconoce $A$, por inclusión y exclusión.
Esto prueba la equivalencia.
Sustituir $[S]$ por $X^{n-w(S)}$ en (1) da el balance de masas.
Si se cumple la colocación, [Árboles ternarios](SECCION_ARBOL.md), §2, da la serie requerida.
Cada caja tiene máximo $p-(1,1,1)$.
Son máximos distintos del mismo grado y cubren por divisores toda la unión.
Así queda probada la implicación de 3 a 1.

**Recíproca sin árbol previo.**
Parta de una lista de ternas de partes disjuntas no vacías.
En cada terna llame $S$ a su unión.
Suponga que la lista reconoce exactamente los generadores, una vez cada uno.
Por la misma evaluación triangular,
$$
 \sum_v[S_v]+\sum_{v,i}[T_{vi}]+\sum_L[L]
 =[E]+\sum_{v,i}[S_v\setminus T_{vi}]+\sum_q(d_q-1)[\{q\}].
$$
Empareje símbolos idénticos de ambos lados.
El símbolo $[E]$ exige una raíz con $S_v=E$.
Toda otra ocurrencia de $[S_v]$ exige un lugar de hijo, pues tiene cardinalidad al menos tres.
Enlace cada nodo al lugar obtenido.
La cardinalidad crece estrictamente hacia los padres.
No hay ciclos y todos los caminos ascendentes llegan a la única raíz.
Complete los lugares vacantes con hojas.
Se recupera un árbol simbólico, sin afirmar que las cajas estén bien colocadas.

## 3. Recuperación del árbol sin hipótesis sobre los pesos

Tome cualquier ideal puro de grado $n-3$ con una partición de esta clase.
Por ahora no exigimos la serie matroidal.
En cada caja escriba $t=p-b$.
Use las tres variables $X=(X_1,X_2,X_3)$ y el polinomio
$$
 G=1-\prod_i(1-X_i)\sum_{u\text{ en el ideal}}X^u
  =1-\sum_{[b,p)} X^b\prod_i(1-X_i^{t_i}).
$$
Cada origen $b$ está dentro del ideal y da coeficiente cero en $G$.
En efecto, todos sus divisores pertenecen al ideal.
Exactamente una caja tiene origen cero.
Para cualquier otro origen, el término $-X^b$ necesita al menos un término positivo.
Los sitios tienen grado $n$, superior al de $b$.
Por tanto existe otra caja $[b',p')$ y un eje $i$ tales que
$$
                         b=b'+t'_i e_i.                                 \tag{2}
$$
Elija una de esas posibilidades para cada origen distinto de cero.
Enlace cada caja con su predecesora por (2).
El grado del origen decrece al retroceder, luego se llega a la raíz.
Dos cajas distintas no pueden pedir el mismo hijo del mismo nodo.
En efecto, coincidirían sus orígenes y se solaparían.

Complete los hijos que falten con hojas.
Resulta exactamente el árbol geométrico de Árboles ternarios, §2.
Todavía no lleva etiquetas de subconjuntos.
Escriba $M=n-|b|$ para la masa de un nodo.
En cada nodo interno vale $M=t_1+t_2+t_3$.
Cada hoja tiene por masa la suma de dos lados de su padre.

## 4. Sin empates

Suponga que ningún par de sitios comparte valor en un eje.
Si $b_i>0$, mire la celda con coordenada $b_i-1$ y restantes $p_j-1$.
Está en el ideal y pertenece a otra caja de sitio $q$.
Necesariamente $q_i=b_i$.
Si fuera mayor, esa caja cubriría también la celda siguiente en dirección $i$.
Esa celda pertenece a $[b,p)$.
Además $q_j\ge p_j$ para $j\ne i$.

Por (2), $b_i$ es la coordenada del último ancestro que avanzó en el eje $i$.
La ausencia de empates identifica $q$ con ese ancestro.
Así se cumple la condición de caras de Árboles ternarios, §3.
La disjunción garantiza la otra condición para cualquier orden de ancestros antes que descendientes.
Por el §4 de aquella nota valen los límites recursivos.

Para ver la unicidad, use el numerador multigraduado del árbol.
Tiene $2h+1$ términos positivos anteriores al grado $n$ y $3h$ negativos, contando multiplicidades.
Aquí $h$ es el número de sitios.
Por [Isometría](ISOMETRIA_MASAS.md), §2, no pueden cancelarse términos.
Los negativos del árbol son $p-t_i e_i$ por cada sitio y eje.
Los de Isometría son $q-d_j(q)e_j$ para las duraciones $d_j(q)$.
Dos expresiones iguales conservan al menos una coordenada común de sus sitios.
Por tanto proceden del mismo sitio, y entonces del mismo eje.
Luego $t_i=d_i(p)$ para todo sitio y eje.
Esto determina todas las cajas.

## 5. Rigidez y recuperación de las etiquetas

Vuelva a permitir empates y exija la serie matroidal.
En símbolos numéricos $[m]$ de masas positivas se cumple
$$
 \sum_{f\text{ hoja}}[M_f]-\sum_{v\text{ interno},i}[t_{vi}]
 =\sum_L[w(L)]-\sum_q(d_q-1)[a_q].                                     \tag{3}
$$
Esto sigue de (2) de Árboles ternarios.
La cantidad de sitios queda fijada por el coeficiente superior del numerador.

**Todo lado es suma de pesos**, permitiendo repeticiones.
En efecto, por (3) cada lado tiene la masa de algún punto o de una hoja.
En el segundo caso es suma de dos lados estrictamente menores.
Induzca en la masa.

Suponga ahora que la única representación de $n$ usa cada punto una vez.
Toda suma de un subconjunto tiene representación única, agregando el complemento.
En la raíz, represente los tres lados por sumas de pesos.
Como suman $n$, dan una partición de $E$.
Así el hijo $i$ recibe la masa de $E\setminus T_i$.
Prosiga por inducción.
En cada nodo interno la representación de sus tres lados reparte su conjunto.
Las hojas tienen etiquetas de al menos dos puntos.
Todas las masas de (3) son ahora sumas de subconjuntos.
La unicidad convierte (3) en (1).

**Rigidez abstracta.**
En (1) reserve una hoja por recta y los lados unitarios exigidos por los puntos.
Empareje las hojas restantes con los lados de la misma etiqueta.
Cada lado así emparejado es suma de dos lados de cardinalidades estrictamente menores.
Esto vale porque la hoja es hija de un nodo que reparte su conjunto.
Los lados con etiqueta de un solo punto ya están fijados.

Considere la isometría $U_T$ del árbol con las parejas elegidas.
En una solución homogénea con hojas libres nulas, la conservación de la norma anula los lados libres.
Las parejas se cancelan en ambos miembros de la norma al cuadrado.
Las relaciones de suma en cada nodo son identidades de $U_T$.
Por inducción en las cardinalidades se anulan todos los lados, y por tanto las parejas.
El núcleo de la eliminación es trivial.
La misma asignación resuelve las ecuaciones para cualquier peso, luego $VJ=K$.
La rigidez corresponde a $U_T$, no necesariamente a una cámara adyacente a los sitios dados.

## 6. Descenso de la partición entera

La implicación de 1 a 2 es inmediata.
Para pasar de 2 a 3, fije pesos $a$ de total $n$.
Use la [perturbación de Ciclos](DESCENSO_CICLICO.md), §4.
$$
 Q=2^s,\qquad D=8nQ,\qquad a'_p=D a_p+Q-2^p.
$$
El total perturbado tiene representación única por aquella nota.
Tome una partición para $a'$ y recupere el árbol etiquetado mediante los §§3 y 5.
Por (1) reconoce exactamente los conjuntos exigidos.

Mantenga el árbol y sus etiquetas, reemplazando $a'$ por $a$.
Cada extremo de intervalo es suma de pesos de un subconjunto.
En efecto, el origen acumula partes excluidas en el camino y el sitio agrega partes disjuntas.
La perturbación de cualquier subconjunto es menor que $D$ y no negativa.
Luego cada extremo se transforma mediante $c\mapsto\lfloor c/D\rfloor$.
Ningún lado desaparece.

Una celda $u$ pertenece a una caja descendida exactamente cuando
$$
             D(u+(1,1,1))-(1,1,1)
$$
pertenece a la caja original correspondiente.
Esto vale eje por eje para intervalos semiabiertos de extremos enteros.
Por tanto las cajas siguen siendo disjuntas y su unión sigue siendo un ideal.
Se obtiene 3, completando la prueba.

## 7. Control finito

El [programa](control_particion_maxima.py) produce el [registro](particion_maxima.log).
Los controles no intervienen en las pruebas.
Se usó Python 3.12 con aserciones activas.

Para masas de tres a siete tomamos todos los ideales con uno a seis maximales.
Por sitio y eje se probaron el origen cero y los valores admitidos por la cara inferior del §4.
Ese argumento sobre la cara no requiere órdenes estrictos.
Se recorrieron todas las particiones y se recuperó un árbol en cada caso.
Sin empates también se verificaron la unicidad y los lados por duraciones.

| Masa | Ideales | Con partición | Particiones |
|---|---:|---:|---:|
| 3 | 1 | 1 | 1 |
| 4 | 7 | 7 | 12 |
| 5 | 63 | 63 | 375 |
| 6 | 847 | 845 | 16216 |
| 7 | 9948 | 9784 | 231861 |

También se recorrieron los árboles simbólicos con raíz interna sobre tres a cinco puntos.
Se admitió cualquier parada, sin distinguir permutaciones de hijos.
Para cada árbol se calcularon las evaluaciones sobre todos los subconjuntos no vacíos.
Las ternas no reconocidas determinan las únicas rectas posibles.
Para cada geometría compatible se compararon (1) y el reconocimiento.
De los 7775 árboles, exactamente 2524 cumplieron el balance con alguna geometría.
