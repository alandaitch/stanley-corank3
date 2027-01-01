# Independencia de las coloraciones en cualquier rango

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Los vectores

Sea $E$ un conjunto finito ordenado y sea $r\ge1$.
Una coloración $P$ usa los $r$ colores, numerados de uno a $r$.
Fije una familia $\mathcal F$ de coloraciones distintas.
Para dos coloraciones dibuje las flechas $P(e)\to Q(e)$ entre colores distintos.
Pida compatibilidad, es decir, ausencia de ciclos dirigidos en cada comparación.

Forme una matriz de $r$ filas y columnas indexadas por $E$.
En la columna $e$ ponga el vector unitario de índice $P(e)$.
Sea $v_P$ el vector de sus menores de orden $r$.
Tome siempre las columnas en el orden fijado.
Una coordenada es distinta de cero exactamente cuando usa los $r$ colores.
Llame transversal a ese conjunto de $r$ puntos.

**Teorema candidato ICOLX1.** Sobre cualquier cuerpo los vectores $v_P$ son linealmente independientes.

**Demostración.** Haga inducción en $|E|$.
Si $|E|<r$ no hay coloraciones.
Si $|E|=r$ dos biyecciones distintas darían un ciclo.
El único vector posible en la familia es distinto de cero.

Suponga una dependencia y tome solo los términos con coeficiente distinto de cero.
Elija en cualquiera de estas coloraciones un punto de una clase no unitaria.
Afirmamos que siempre hay algún cambio así dentro del soporte, dado el punto.
En efecto, restrinja la relación a las coordenadas que evitan ese punto.
Las coloraciones que pierden un color dan cero.
Las demás se agrupan por su restricción.
Por inducción, en cada grupo los coeficientes suman cero.
El grupo elegido contiene otro término, que da el cambio pedido.

Parta de una coloración $P$ del soporte.
Elija un color $i_0$ repetido.
Cambie un punto de ese color al color $i_1$ según la afirmación anterior.
En $i_1$ hay un punto original además del recién llegado.
Cambie ese punto original al color $i_2$ y continúe.
Mientras los colores sean distintos, cada color alcanzado conserva sus puntos originales.
Siempre puede dar otro paso.
En la primera repetición, compare $P$ con la coloración obtenida.
Los puntos cambiados son distintos y conservan sus colores de llegada.
Sus flechas forman un camino con un ciclo, contradicción. $\square$

## 2. Proyección en bases sin circuito roto

Sea $N$ una matroide sin lazos sobre $E$ de rango $r$.
Exija además que cada transversal de cada coloración sea base.
Llame admisible a la familia con ambas propiedades.
Al restringir a $S$ descarte las coloraciones que pierden colores.
Cuente una sola vez cada lista de colores restante, manteniendo el orden.
Escriba $b(S)$ para su cantidad y defina
$$
 T(S)=\sum_{A\subseteq S,\ \operatorname{rg}(A)=r}(-1)^{|A|-r}.
$$

Un circuito roto es un circuito privado de su menor elemento.
Llame NBC a una base sin circuito roto.

**Teorema candidato ICOLX2.** Los vectores siguen siendo independientes sobre las coordenadas NBC.
Además,
$$
     0\le T(S)-b(S)\le T(E)-b(E).
$$
Si hay igualdad $b(E)=T(E)$, cada restricción alcanza también la igualdad.

**Demostración.** Primero cuente las bases NBC sobre $S$ de rango pleno.
En cada conjunto generador $A$ considere los elementos $e\in S$
en la clausura de $\{a\in A:a>e\}$.
Si los hay, cambie la pertenencia del mayor de ellos a $A$.
El rango se conserva.
La elección sigue siendo la misma, pues solo dependía de elementos mayores.
Esta involución cancela términos opuestos de $T(S)$.
Quedan exactamente las bases NBC.
En efecto, la condición de clausura equivale a contener el circuito roto correspondiente.
Todo conjunto dependiente contiene alguno.
En rango menor $T(S)=b(S)=0$ por definición y admisibilidad.

Para $A=\{a_0<\cdots<a_r\}$ se cumple
$$
           \sum_{k=0}^r (-1)^k v_P(A\setminus\{a_k\})=0.            \tag{1}
$$
Agregue una fila de unos a la matriz de columnas sobre $A$.
Es la suma de las demás filas.
Desarrolle el determinante por esa fila.

Toda combinación lineal de los vectores cumple (1) y se anula en las no bases.
Si una base $B$ contiene un circuito roto, agregue el menor elemento eliminado $e$.
En $B\cup\{e\}$ solo hay un circuito.
En (1) los términos distintos de $B$ que pueden contribuir
reemplazan un elemento del circuito por $e$.
Son bases lexicográficamente menores.
Por inducción, las coordenadas NBC determinan toda la combinación.
Aplique ICOLX1 para obtener la independencia y la cota $b(E)\le T(E)$.

Ordene ahora primero los puntos de $S$.
Las bases NBC de la restricción son exactamente las bases NBC contenidas en $S$.
Un circuito roto contenido en $S$ no puede proceder de un circuito exterior.
Proyecte las $T(E)$ coordenadas en esas $T(S)$ coordenadas.
La dimensión inicial de la familia es $b(E)$.
La dimensión final es $b(S)$ por la misma independencia en la restricción.
Se pierden a lo sumo $T(E)-T(S)$ dimensiones, como se pedía. $\square$

Así se recupera [FTUPX1](FIBRAS_DE_TIPOS.md) en rango tres.

## 3. Recuperación de una coloración por sus transversales

**Corolario candidato ICOLX3.**
Suponga $b(E)=T(E)$ para una familia admisible.
Tome una coloración sobreyectiva $R$ de $S\subseteq E$.
Para cada transversal de $R$ suponga que alguna coloración coincide allí con $R$.
Se permite una coloración distinta por transversal.
Entonces una sola coloración de la familia coincide con $R$ en todo $S$.

**Demostración.** Tome un contraejemplo de tamaño mínimo.
Debe tener más de $r$ puntos, por hipótesis.
Cada transversal es base.
Elija una clase repetida.
Para cada punto de esa clase hay una coloración que coincide fuera del punto.
En efecto, al quitarlo quedan todos los colores y se conserva la hipótesis.
Si hubiese un ciclo entre $R$ y alguna coloración restringida,
tome un ciclo simple y elija un punto por flecha.
Se evita al menos un punto de la clase repetida.
La coloración que coincide fuera de ese punto daría el mismo ciclo.
Así $R$ es compatible con todas las coloraciones restringidas.
Al agregarla se excedería $T(S)$ por ICOLX2. $\square$

## 4. Necesidad para todos los pesos

Para pesos enteros positivos $a_e$ reemplace cada punto por $a_e$ copias paralelas.
Ponga $n=\sum_e a_e$ y $a(U)=\sum_{e\in U}a_e$.
Cada coloración da un sitio de lados $a(P_i)$, uno por clase.
Los exponentes son los lados menos uno.
Cuente sin repeticiones todos los divisores de los monomios obtenidos.
Una familia es universal cuando da siempre el vector $h$ del dual de la expansión.

**Teorema candidato ICOLX4.**
Toda familia universal es admisible y tiene $T(E)$ coloraciones.
En consecuencia sus menores sobre las bases NBC forman una matriz de determinante $\pm1$.

**Demostración.** Como en [TUPX](TIPOS_POR_RESTRICCION.md), §2,
multiplique la serie por $(1-t)^r$.
El resultado requerido es
$$
  \sum_{A\subseteq E,\ \operatorname{rg}(A)=r}
       \prod_{e\in A}(1-t^{a_e})\prod_{e\notin A}t^{a_e}.             \tag{2}
$$
En efecto, los complementos de los independientes del dual son los conjuntos generadores.
Cada conjunto generador de $k$ copias aporta $(1-t)^kt^{n-k}$.
Agrupe por soporte para obtener (2).
El coeficiente de $t^n$ da $(-1)^r T(E)$.
En las cajas ese coeficiente es $(-1)^r$ por la cantidad de sitios distintos.
Tome pesos que sean potencias distintas de dos.
Todos los sitios son distintos, lo que prueba el cardinal.

Al evaluar la serie original en uno se cuentan bases con multiplicidad.
También se cuenta el volumen de la unión de las cajas
$\prod_i[0,a(P_i))$.
Se tiene por tanto
$$
   \operatorname{vol}\left(\bigcup_P\prod_i[0,a(P_i))\right)
        =\sum_{B\text{ base}}\prod_{e\in B}a_e .                    \tag{3}
$$
La homogeneidad permite pesos racionales positivos.
La continuidad da (3) para pesos reales no negativos.
Al dejar peso uno en solo $r$ puntos y cero fuera,
la unión tiene volumen uno exactamente cuando esos puntos forman una transversal.
Esto prueba que las transversales son bases y que toda base aparece.

Fije un punto $p$ y deje variable su peso $x\ge0$.
Agrupe las cajas según el color $i$ de $p$.
Sea $U_i(x)$ la unión del grupo.
En cada fibra paralela al eje $i$ con proyección presente,
la longitud es una constante más $x$.
Así cada volumen es afín en $x$.
Por (3), también es afín el volumen de la unión total.
La diferencia
$$
    \sum_i\operatorname{vol}(U_i(x))-
    \operatorname{vol}\left(\bigcup_i U_i(x)\right)
$$
es acotada, pues los cruces de grupos distintos caben en una caja fija.
Cada coordenada está acotada por la masa exterior a $p$.
Luego la diferencia es constante.
Puntualmente cuenta la cantidad de grupos presentes menos uno, con mínimo cero.
Esa cantidad nunca disminuye al crecer $x$.
Por tanto todo cruce entre grupos distintos ya pertenece a ambos grupos en cero,
salvo un conjunto de volumen cero.
Este argumento también se aplica si retirar $p$ baja el rango.

Suponga ahora un ciclo simple de longitud $l$ entre $P,Q$.
Elija un punto por flecha y tome $p$ en la flecha $i\to j$.
Dé peso uno a los otros $l-1$ puntos elegidos.
Dé pesos positivos a los demás puntos exteriores a $p$, de suma menor que uno.
Fije $x=1$.
La intersección de las cajas de $P,Q$ tiene lados positivos.
En las $l$ coordenadas del ciclo esos lados son al menos uno.
La suma de los lados supera la masa exterior a $p$.
Una región de volumen positivo junto a la esquina superior supera esa masa
en la suma de las coordenadas.
Ninguna caja en cero la contiene, contradicción.
Queda probada la compatibilidad.
Por ICOLX2, el determinante entero es no nulo sobre todo cuerpo.
Por tanto vale $\pm1$. $\square$

En rango tres [FTUPX2](FIBRAS_DE_TIPOS.md) prueba también la suficiencia.
La prueba de independencia no construye las familias que faltan.

## 5. Controles

El [programa](independencia_de_coloraciones.py) lee las catorce listas de siete puntos
del [registro de noviembre](../../avances-2026-11-29/general/registros/universal_7.txt).
Comprueba admisibilidad, cobertura de bases y cardinal.
Así [FTUPX2](FIBRAS_DE_TIPOS.md) confirma para todos los pesos las catorce listas dadas.
En cada restricción plena verifica ICOLX3 y el determinante sobre las bases NBC.
El [registro](independencia_de_coloraciones.log) reúne 1 337 restricciones plenas de esas listas.
Añade controles del determinante en familias de intervalos consecutivos de rangos uno a ocho.
Las pruebas a mano son independientes de estos controles.

~~~sh
python3 -B independencia_de_coloraciones.py | diff - independencia_de_coloraciones.log
~~~
