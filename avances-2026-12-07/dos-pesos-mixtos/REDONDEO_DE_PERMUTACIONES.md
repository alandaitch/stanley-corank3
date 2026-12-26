# Redondeo de permutaciones con control de todos los prefijos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Para una lista $x$ de $k\ge1$ números reales escriba $S_x(j)$ para la suma de los $j$ mayores y $X_j$ para la de los $j$ primeros en el orden dado.
Se admiten empates y prefijos vacíos.
Use $x\preceq y$ si las listas tienen el mismo tamaño y total y $S_x(j)\le S_y(j)$ para cada $j$.
Es la mayoración usual, distinta del orden sobre subconjuntos del puente.
El contexto geométrico es el permutoedro, como en [Goemans, Smallest compact formulation for the permutahedron](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf).
El argumento siguiente es directo.

**Teorema candidato a mano.**
Si $x\preceq y$, ponga $R=\max y-\min y$.
Para cualquier $0\le t\le R$ se puede permutar $y$, sin tocar $x$, de manera que
$$
                 -t\le Y_j-X_j\le R-t\qquad(0\le j\le k).              \tag{1}
$$
Si $t<R$ puede pedirse desigualdad estricta a la derecha en todos los índices.
Si $t>0$ puede pedirse, alternativamente, desigualdad estricta a la izquierda.
Para $t=0$, con datos enteros, basta un avance de $\max(0,R-1)$.
Ese límite es exacto en general.
Para cada entero $R\ge2$, con $R$ entradas, una sola igual a $R$ y el resto cero, frente a $R$ unos, hay que usar primero la entrada $R$ para no retroceder.
Se puede sumar una constante a ambas listas para hacer positivos todos los números.

El §3 admite una violación cuantificada de la mayoración.
El §4 da una aplicación a los rayos del puente, incluso con rectas largas.
El §5 permite dos cadenas de perfiles con una unión arbitraria entre sus mínimos.

## 2. Prueba por compresiones

Mantenga una lista de valores auxiliares ordenados.
Al inicio son los de $y$.
En cada paso elimine la primera demanda pendiente $a$ de la lista $x$.
La lista auxiliar mayoriza las demandas pendientes antes del paso.
Si hay un valor igual a $a$, elimine una copia.
En otro caso tome los dos valores consecutivos $p<a<q$ que encierran a $a$.
Existen porque la mayoración controla el máximo y el mínimo.
Reemplace ambos por
$$
                            w=p+q-a\in(p,q).
$$

La lista restante mayoriza las demandas restantes.
En la compresión, para las primeras $j$ mayores auxiliares, si $w$ no se usa se conservan las $j$ mayores originales.
Si se usa, su suma es la de las $j+1$ mayores originales menos $a$.
Ambas cantidades dominan la suma de las $j$ demandas restantes más grandes.
Para el caso de igualdad se usan las mismas dos cuentas según se haya eliminado un elemento de los $j$ mayores o no.
El total se conserva al descontar $a$ en ambos lados.

**Emitir los valores originales.**
Cada ficha auxiliar representa un intervalo de índices en la lista original de $y$ ordenada, con extremos de valores $l,r$.
Los intervalos activos son disjuntos y siguen el orden de las fichas.
El valor auxiliar pertenece a $[l,r]$.
La ficha guarda exactamente un valor original sin emitir, también de ese intervalo.
Puede haber índices ya consumidos entre fichas que se fusionan.
Use como nuevo intervalo la envolvente de los dos intervalos.

Fije $\alpha=\min y+t$ y defina $\beta=\max(l,\min(\alpha,r))$ en cada intervalo.
Si $w$ es el valor auxiliar y $u$ el original guardado, mantenga
$$
                        l-\beta\le w-u\le r-\beta.                    \tag{2}
$$
Inicialmente el error es cero.
Al eliminar por igualdad emita el valor guardado.
En una compresión puede guardarse cualquiera de los dos originales y se emite el otro.
Llámelos $u_1,u_2$ en orden de sus intervalos.
Para la nueva ficha, $w-u_1$ supera estrictamente la cota inferior y $w-u_2$ es estrictamente menor que la superior.
En efecto $p<w<q$, y al ampliar un intervalo sus dos márgenes respecto de $\beta$ no disminuyen.
Si $w-u_1<r-\beta$ guarde $u_1$.
En caso contrario guarde $u_2$, pues $u_2-u_1\le r-l$.
Así toda compresión satisface estrictamente la cota superior.

El exceso de la suma emitida sobre la demandada es la suma de $w-u$ sobre las fichas activas.
Esto resulta de restar las dos sumas todavía pendientes.
Los márgenes positivos de los intervalos suman a lo sumo $\max y-\alpha$ porque son longitudes de partes disjuntas salvo extremos por encima de $\alpha$.
Los negativos se acotan análogamente por $\alpha-\min y$.
Queda (1).
Si hay una ficha comprimida la cota superior se mantiene estricta al sumar.
Si no, el exceso es cero.
Para la otra elección de extremo estricto aplique el resultado a los negativos, con parámetro $R-t$.
$\square$

## 3. Cuánto cuesta no tener mayoración

Sean ahora $x,y$ enteras de igual tamaño y total.
Ponga
$$
         \delta=\max_{0\le j\le k}(S_x(j)-S_y(j)),\qquad
         R=\max y-\min y .
$$
Sean $g\ge0,c$ enteros.
Hay una permutación de $y$ con
$$
                0\le c+Y_j-X_j\le g\quad\text{para todo }j            \tag{3}
$$
si se cumplen
$$
           \delta\le c\le g-\delta,\qquad R+\delta\le g+1.             \tag{4}
$$
Es un criterio suficiente.

Construya una lista $z\preceq y$ en el orden de $x$ recortando los valores de $x$ al intervalo $[L,U]$.
Elija $L\le\mu\le U$ donde $\mu$ es la media común, de modo que
$$
               \sum(x_i-U)^+=\sum(L-x_i)^+=\delta.
$$
Es posible porque $S_y(j)\ge j\mu$ y $\max_j(S_x(j)-j\mu)=\sum(x_i-\mu)^+$.
Para las sumas mayores que incluyen todo el tramo recortado por arriba y nada del recortado por abajo se obtiene $S_z(j)=S_x(j)-\delta$.
En los tramos de extremos constantes, $S_z$ interpola linealmente y queda por debajo de $S_y$ por concavidad.
Esto demuestra la mayoración, incluso si $L=U$.

Sean $-l$ y $u$ los extremos de $Z_j-X_j$, incluyendo el cero inicial.
La diferencia entre ellos se obtiene en un segmento de índices con algún signo.
Luego $l+u\le\delta$, pues la suma de las diferencias positivas es $\delta$ y la de las negativas es $-\delta$.
En (1) para $z,y$ use $t=\min(R,c-l)$.
Se obtiene la cota inferior de (3).
Si $t<R$ se tiene
$$
                     c+Y_j-X_j<c+u+R-t=R+l+u\le g+1.
$$
El lado izquierdo es entero.
Si $t=R$ use $c+u\le g$.
Esto prueba (3).
En realidad basta $l\le c\le g-u$ y $R+l+u\le g+1$.
Puede usarse cualquier lista $z\preceq y$ con estos límites.

## 4. Aplicación a filas arbitrarias

Use las listas de masas de los rayos en las filas de [Puente con herencia](PUENTE_CON_HERENCIA.md), §2, sin herencias.
En el paso de la fila vieja a la nueva se agrega una letra de peso $g$.
Denote por $x$ la lista de masas vieja ya ordenada, seguida de $g$.
Sea $y$ la lista de masas nueva.
Complete la más corta con ceros al final.
Si $x\preceq y$ y $\max y-\min y\le g+1$, cualquier orden previo admite continuación.
En efecto (1) con $t=0$ sirve todos los cortes viejos, incluso el que precede a $g$.
Eliminar los ceros no altera los valores disponibles.
Los extremos globales no sirven a un corte interior viejo.
La prueba no usa el tamaño de los rayos.

Más generalmente se puede dividir una fila y su sucesora en las mismas partes consecutivas de masas conservadas, con una sola parte que recibe la letra.
Para una parte conservada cuyo origen aumenta en $c$, aplique (3) a las dos listas internas, completadas con ceros si hace falta.
Para la parte que recibe la letra use el criterio precedente.
Basta comprobar todas las partes, pues los extremos de cada una se incluyen en los cortes.
También se admite una parte de masa cero que permanece vacía, o que solo recibe la letra nueva.

Con partes fijas en el mismo orden, el aumento de origen del último párrafo solo puede ser cero o $g$.
Admiten valores intermedios, por ejemplo, las siguientes tres partes.
La central conserva su masa y todas sus letras.
Las exteriores de la izquierda y la derecha, de masas $A,B$ antes del paso, tienen masas $A+c,B+g-c$ después.
Se permite reorganizar sus letras por completo.
Si $0\le c\le g$ y todos los huecos exteriores nuevos miden a lo sumo $g+1$, solo hace falta (3) en la parte central.
En la izquierda, tome el primer corte nuevo al menos tan grande como el viejo.
En la derecha aplique la misma regla tras reflejar.
La integralidad acota el avance por $g$ en las dos orientaciones.

## 5. Dos cadenas de perfiles

Tome un conjunto inicial $Q$ de al menos tres puntos en posición general, de pesos positivos de máximo $B$, mínimo $a$ y amplitud $\Delta=B-a$.
Se agregan centros en posición general o todos sobre una misma recta exterior a $Q$.
Las únicas rectas mixtas de tres o más puntos son ternas de un centro y dos puntos de $Q$.
Los rayos sobre $Q$ de cada centro forman una lista de parejas y sueltas.
Su **perfil** será aquí la lista de sus masas como multiconjunto.
La amplitud de un perfil es su entrada máxima menos su mínima.

Parta los centros en una o dos cadenas para $\preceq$.
En una misma cadena los perfiles deben tener iguales longitudes.
Entre distintas cadenas las longitudes pueden diferir.
Tome la primera cadena de mayor a menor en el orden de mayoración y la segunda de menor a mayor.
Si hay una sola use el primer orden.
En cada paso de centro a centro, sea $g$ el peso del centro anterior.

- Dentro de una cadena pida $g\ge R-1$, donde $R$ es la amplitud del perfil que mayoriza al otro.
- En la unión de las dos cadenas pida $g\ge B$.
  Si los dos emparejamientos de la unión son perfectos basta $g\ge\Delta$.

**Corolario candidato a mano.**
Con estas condiciones hay certificado para el dual de la expansión ponderada.
El peso del último centro es libre.
En particular, con todos los emparejamientos perfectos y dos cadenas basta $\max(\Delta,2\Delta-1)$ en cada centro salvo el último.
En el caso general de dos cadenas basta $\max(B,2B-a-1)$.
[Centros alternados](CENTROS_ALTERNADOS.md) no requiere las cadenas, con otras cotas.

**Prueba.**
Elija primero los órdenes de los dos perfiles mínimos.
Para ello use el Lema 3 de [Filas sueltas](FILAS_SUELTAS.md), §2, sin agregar letra.
En los emparejamientos perfectos, las componentes no triviales son ciclos alternados.
Al comenzar cada ciclo por un mínimo y recorrerlo con una pareja del primer emparejamiento, los cortes sucesivos nuevos menos los viejos son la masa de una letra menos la de ese mínimo, o cero al terminar.
Por ello basta $\Delta$.
Si solo hay una cadena, dé cualquier orden al mínimo.

En la segunda cadena avance desde el mínimo usando (1) con $t=0$ para cada perfil siguiente, que mayoriza al anterior.
El nuevo corte de igual índice sirve al viejo.
En la primera cadena trabaje hacia atrás, también desde el mínimo.
Ahora se elige el orden del perfil anterior, que mayoriza al siguiente.
Se aplica la versión de (1) con $t=R$ y extremo izquierdo estricto para $R>0$.
Así el corte elegido queda a lo sumo $R-1$ por debajo del corte siguiente.
Con $R=0$ los cortes coinciden.
De esta forma todas las ventanas se cumplen hacia adelante.

En cada fila ponga primero la lista sobre $Q$.
Después van los centros anteriores en orden de entrada, o un solo bloque con ellos si son colineales.
Estos cortes adicionales se conservan, salvo el extremo total que puede avanzar en $g$.
La frontera con $Q$ se conserva.
Para iniciar, abra las parejas del primer centro y use la construcción uniforme de [Reducción de pesos](REDUCCION_PESOS.md), §5.
Como en [Centros alternados](CENTROS_ALTERNADOS.md), §3, la proyección cabe en la primera escalera porque ninguna fusión borra dos cortes consecutivos.
Las filas anidadas dan la serie y la pureza por la regla de inserción.
Las cotas numéricas usan amplitud a lo sumo $2\Delta$ en un perfil perfecto y $2B-a$ en general. $\square$

**Una familia con muchos perfiles diferentes.**
Para $m\ge2$ use $m$ grupos de cuatro clases cada uno, con $m$ puntos por clase.
En un grupo dé los pesos $p<q<r<s$ a las cuatro clases.
Pueden cambiar entre grupos.
La versión baja empareja las clases primera con cuarta y segunda con tercera.
La alta empareja primera con segunda y tercera con cuarta.
Las dos sumas de la alta mayorizan a las dos de la baja, por igualdad de total y comparación de máximos.

Use $m$ centros con índices $j=0,\ldots,m-1$.
En el centro $j$ use la versión alta en los primeros $j$ grupos y la baja en los demás.
Cuando se emparejan dos clases, una el índice $i$ de la primera al índice $i+j$ módulo $m$ de la segunda.
No se repite una pareja.
Las ternas resultantes, con todas las demás parejas ordinarias, dan una geometría de rango tres.
Los perfiles son perfectos y forman una cadena estricta.
En efecto una sustitución por una lista que mayoriza conserva esa relación al agregar una misma lista a ambas.
Para la suma de los $k$ mayores basta maximizar sobre cuántos se toman de cada una.
La estricta diferencia se sigue de que aumenta la suma de los cuadrados.
Así pueden usarse $4m$ pesos diferentes en $Q$ y pesos de los centros desde $2\Delta-1$, sin cota en $m$.

**Elección de signos.**
En la comparación local sobre $Q$ se puede prescribir por separado el signo de cada paso.
Para el signo positivo pida que todo corte viejo tenga un corte nuevo entre él y su aumento en $g$.
Para el negativo pida uno entre él y su disminución en $g$.
Si el paso entre los dos mínimos necesita signo negativo, refleje ambas listas mínimas antes de construir el resto.
Para avanzar hacia cualquiera de los dos extremos de la cadena use la versión de (1) con el signo adecuado, invirtiendo el sentido de comparación si se construye hacia atrás.
Dentro de cada cadena se comparan siempre los cortes de igual índice.
La afirmación es sobre las listas locales, sin los centros exteriores.

Por lo tanto en [Intervalos de parejas](INTERVALOS_DE_PAREJAS.md) se puede usar también un rectángulo de cualquier cantidad de pesos si sus filas en el orden dado cumplen las condiciones de dos cadenas de este apartado, con $Q$ reemplazado por el intervalo.
Se mantienen las condiciones globales de esa nota, incluido el umbral de peso de sus centros.
Para el criterio booleano no hace falta demanda ni variable de inversión para ese rectángulo.
Sí se mantienen las exclusiones de fronteras interiores.
Una vez elegidas las fronteras, prescriba el signo de cada paso interno según el lado donde entra el centro.
Prepare la primera fila por expansión de su lista ya definida.
No se exige que unas listas determinadas admitan todos los signos a la vez.

## 6. Controles

El [programa](control_redondeo_de_permutaciones.py) usa aritmética entera y racional.
El [registro](redondeo_de_permutaciones.log) cubre todos los pares de listas de igual suma y longitud de uno a cinco con entradas de cero a tres, en todos los órdenes de $x$ y sin distinguir órdenes iniciales de $y$.
De los 6444 datos, 3344 ya cumplían mayoración.
Se verificaron 18.728 redondeos de listas recortadas, con parámetros en los extremos y el centro.
Además se comprobaron 23.458 elecciones de márgenes de transición.
En la familia de $m$ grupos se ensayaron de dos a seis grupos, en cada caso con los $2^{m-1}$ patrones de signos de una cadena.

Estas pruebas auxiliares no se usan en la demostración.
La [revisión](REVISION_REDONDEO_DE_PERMUTACIONES.md) incluye un método por flujo para elegir $z$ sin limitarla al recorte del §3.
