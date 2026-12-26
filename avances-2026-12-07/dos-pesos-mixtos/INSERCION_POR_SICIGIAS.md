# Inserción por sicigias en cualquier corrango

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El criterio local

Trabajamos en $c\ge2$ variables.
Identificamos un monomio con su exponente y usamos $H_Y(t)=\sum_{x\in Y}t^{|x|}$.
Sea $\Gamma$ un ideal de orden finito no vacío y puro de grado maximal $d=n-c$.
Para cada eje $i$, sea $U_i$ un cilindro, esto es, el producto de un ideal de orden finito en los otros ejes por todo $\mathbb N$ en $i$.
Puede ser vacío.
Ponga $C=\bigcup_i U_i$ y suponga
$$
                    \Gamma\subseteq C,\qquad
             R=(1-t)H_C,\qquad \deg R\le d+1.                            \tag{1}
$$
El factor produce un polinomio porque los cruces de cilindros distintos son finitos.
También se puede partir de $C$ y recuperar $U_i$ como el conjunto de $x$ tales que $x+\mathbb N e_i\subseteq C$.

En cada rayo paralelo a $i$ del cilindro $U_i$ tome los primeros $f$ puntos que quedan fuera de $\Gamma$, desde el extremo de coordenada $i$ cero.
Añádalos todos a $\Gamma$ y llame al resultado $\Gamma_f$.
Es un ideal de orden porque en cada cilindro se aumentan en $f$ las alturas de $\Gamma$ sobre su transversal.

Usamos el grafo $D_C(x)$ para $x\ge0$.
Los vértices son los índices $i$ con $x+e_i\in C$ y las aristas son las parejas $i,j$ distintas con $x+e_i+e_j\in C$.
Solo se controla lo siguiente.

- **Interior.** Si $D_C(x)$ tiene al menos dos componentes, se exige $x\in\Gamma$.
  Cuando $|x|<d$, en cada componente debe haber algún $i$ con $x+e_i\in\Gamma$.
- **Borde.** Si $y\in C$, $y_i=0$, $|y|\le d$ y ningún $y+e_j$ con $j\ne i$ pertenece a $C$, se exige $y\in\Gamma$.

**Teorema candidato a mano.**
Las dos condiciones equivalen a que para algún entero $f\ge1$ el ideal $\Gamma_f$ sea puro de grado $d+f$ y tenga serie
$$
                    t^f H_\Gamma+[f]R,\qquad [f]=1+\cdots+t^{f-1}.        \tag{2}
$$
En tal caso vale para todos los enteros $f\ge1$.
En el interior solo pueden aparecer grafos con dos o más componentes para $|x|\le d$.

En la aplicación, $n$ es la cantidad de elementos antes de insertar una clase paralela entera en la matroide de rango $c$ que se dualiza.
Se supone que el rango se conserva y que el punto no es paralelo a ninguno de los anteriores.
Se usa un certificado $\Gamma$ de la eliminación y se busca $C$ tal que $R$ en (1) sea la serie pedida por la contracción.
Entonces (2) es la serie de inserción de [Cilindros de inserción, §1](CILINDROS_DE_INSERCION.md).
La elección inicial son los cilindros completos, sin elegir ejes para los sitios.
El §4 determina todas las traslaciones necesarias.

## 2. Cruces y serie

La primera parte de la condición interior equivale a
$$
                           U_i\cap U_j\subseteq\Gamma\qquad(i\ne j).       \tag{3}
$$

Suponga (3).
Si $x\in C\setminus\Gamma$, tiene un único eje $i$ con $x\in U_i$.
Todo aumento de $x$ que siga en $C$ también pertenece solo a $U_i$, por divisibilidad.
Por tanto en $D_C(x)$ el índice $i$ existe y se une a todos los demás.
Fuera de $C$ el grafo es vacío.

Si falla (3), elija un punto maximal $x$ en la unión de todos los cruces fuera de $\Gamma$.
Todo sucesor $x+e_j$ en $C$ tiene un único cilindro.
En cada arista del grafo ambos sucesores tienen el mismo cilindro porque $x+e_j+e_k$ pertenece a alguno.
Pero los índices de dos cilindros que contienen a $x$ están en el grafo y sus sucesores respectivos tienen cilindros distintos.
Esto prueba la equivalencia.

Con (3), los monomios de $C\setminus\Gamma$ se reparten en colas disjuntas de rayos y por tanto
$$
                  H_C-H_{\Gamma_f}=t^f(H_C-H_\Gamma).
$$
Resulta (2).
Recíprocamente, sea $b$ la suma de los tamaños de las transversales.
Por finitud de los cruces se tiene $R(1)=b$.
Si rige (2), se añadieron $fb$ puntos distintos.
Si fallara (3), elija un punto de grado mínimo en los cruces fuera de $\Gamma$.
En dos de los rayos que lo contienen sería el primer ausente, pues sus divisores propios siguen en el mismo cruce y están en $\Gamma$.
Así se repetiría un punto ya con $f=1$, imposible.

## 3. Las sicigias que controlan la pureza

Sea $S$ el anillo de polinomios sobre un cuerpo, $K$ el ideal de los monomios fuera de $C$ y $J$ el de los monomios fuera de $\Gamma$.
Escriba
$$
                     B=S/K,\qquad A=S/J,\qquad M=J/K .
$$
En este apartado suponemos (3).
Las colas de cada dirección $i$ generan un submódulo $M_i$ de $M$, por la observación de divisibilidad del §2.
Así $M=\bigoplus_i M_i$ y $X_i$ es regular en $M_i$.
El ideal de $B$ correspondiente al complemento de $\Gamma_f$ dentro de $C$ es
$$
                 M'=\bigoplus_i X_i^f M_i \ \simeq\ M(-f)                 \tag{4}
$$
en grado total.
El cociente $A'=B/M'$ tiene base monomial $\Gamma_f$.

Escriba $T_j(P)=\operatorname{Tor}_j^S(P,S/(X_1,\ldots,X_c))$.
Usamos el complejo de Koszul en las variables, con grado de la base exterior igual a la suma de los grados de las variables correspondientes.
En particular, $T_c(P)$ es el espacio de elementos anulados por todas las variables con el grado aumentado en $c$.
Para un ideal de orden finito los elementos monomiales de ese espacio son exactamente los maximales con ese corrimiento.

Se tiene $T_c(B)=0$ y $T_{c-1}(B)$ está en grados a lo sumo $n$.
En efecto, $\ell=\sum_i X_i$ es regular en $B$.
El anillo se inyecta en la suma de los cocientes asociados a los $U_i$ no vacíos, donde $\ell$ es mónico en la variable libre.
Complete $\ell$ a una base de las formas lineales.
El cambio de base induce el mismo complejo de Koszul salvo isomorfismo y el factor correspondiente a $\ell$ tiene homología solo en posición cero, con valor $B/\ell B$.
Al tensorizar con los restantes $c-1$ factores libres queda el cálculo de Koszul en esas variables sobre $B/\ell B$.
La serie de este cociente es $R$.
En la posición $c-1$ el grado no supera $(d+1)+(c-1)=n$.

La sucesión exacta de $0\to M'\to B\to A'\to0$ da
$$
                    T_c(A')\simeq T_{c-1}(M')\simeq T_{c-1}(M)(-f).         \tag{5}
$$
En efecto la aplicación de $T_{c-1}(M')$ a $T_{c-1}(B)$ es cero.
En cada sumando de (4) se factoriza por multiplicación por $X_i^f$ en $B$ y las variables actúan por cero en la homología de Koszul.
Se puede ver directamente con la homotopía dada por producto exterior por el vector de la variable.

Por otro lado,
$$
       0\longrightarrow T_c(A)\longrightarrow T_{c-1}(M)
        \longrightarrow T_{c-1}(B)\longrightarrow T_{c-1}(A)             \tag{6}
$$
es exacta.
La pureza inicial concentra $T_c(A)$ en grado $n$.
Por la cota superior en $B$, (5) y (6), la pureza pedida equivale a que la última flecha de (6) sea inyectiva en grados menores que $n$.

**Lectura multigraduada.**
Para $u=x+\mathbf 1$, $x\ge0$, en la posición $c-1$ del complejo de $B$ hay una coordenada por índice $i$ con $x+e_i\in C$.
Corresponde a omitir $i$ en la base exterior.
En la posición $c-2$ hay una por arista de $D_C(x)$.
Tras ajustar los signos a los del borde del producto exterior completo, la diferencial toma las diferencias en los extremos de cada arista, salvo signo.
La imagen de la posición $c$ da los vectores constantes cuando hay vértices, ya que entonces $x\in C$.
Por tanto $T_{c-1}(B)_u$ es el espacio de funciones constantes por componentes de $D_C(x)$ módulo las constantes globales.
Esto prueba la cota $|x|\le d$ si hay al menos dos componentes.

La flecha a $T_{c-1}(A)_u$ restringe esas funciones al subgrafo $D_\Gamma(x)$.
Si el grafo de partida tiene dos o más componentes, la restricción es inyectiva módulo constantes exactamente si cada componente retiene algún vértice.
En efecto un componente omitido da una función indicadora no constante que se anula al restringir.
Así se obtiene la segunda exigencia interior para $|u|<n$.

Si $u$ tiene un solo cero, en el índice $i$, la única base posible en la posición $c-1$ omite $i$.
El exponente correspondiente es $y=u-\mathbf 1+e_i$.
No hay término anterior.
Hay clase no nula precisamente cuando $y\in C$ y ningún aumento por otro eje sigue en $C$.
La clase pasa a $A$ sin anularse exactamente cuando $y\in\Gamma$.
Aquí $|u|<n$ equivale a $|y|\le d$.
Con dos o más ceros no hay términos en la posición $c-1$.
Quedan demostradas las dos condiciones locales y el teorema. $\square$

## 4. Posición de los maximales

Suponga cumplido el criterio.
Los maximales nuevos son los exponentes siguientes, sin repeticiones.

- $x+f e_i$ para $x\in\Gamma$ de grado $d$ y cada $i$ con $x\in U_i$.
- $y+(f-1)e_i$ para $y\in U_i$ de grado $d+1$ con $y_i=0$.

En efecto, ambas familias están en $\Gamma_f$ y tienen grado $d+f$.
No se repiten pues los puntos agregados están en un único cilindro y dentro de cada cilindro los de la primera lista tienen coordenada $i$ al menos $f$.
Para ver que no faltan otros, por (1) en cualquier grado $k\ge d+1$ la cantidad de puntos de $C$ es $R(1)$.
Cada rayo contribuye a lo sumo uno.
Así en esos grados todos los rayos contribuyen, sin repeticiones, y todas las transversales tienen grado máximo a lo sumo $d+1$.
Sobre un rayo con algún punto de $\Gamma$ se alcanza el grado $d+f$ precisamente si su último punto antiguo tiene grado $d$.
Sobre un rayo sin puntos de $\Gamma$ se alcanza si su origen tiene grado $d+1$.
La pureza ya probada concluye la cuenta.

Esto da las parejas de [Cilindros de inserción](CILINDROS_DE_INSERCION.md).
En la primera familia se usa el sitio $x+\mathbf 1$ con eje $i$.
En la segunda se usa el origen de borde $y+\mathbf 1-e_i$ con eje $i$.
La unión sobre todos los $f$ de los ideales obtenidos recupera exactamente $C$.

## 5. Los triángulos vacíos en corrango tres

Damos otra prueba de la suficiencia en [Triángulos vacíos, §1](TRIANGULOS_VACIOS.md).
Se parte del ideal de orden $\Gamma$ con $c=3$ y de triángulos en el simplex real de masa $n$.
Cada triángulo se define por $v\ge b_l$ con $b_l$ entero de suma $n-g_l$.
Se tiene $g_l>0$, $\sum_l g_l=n$, con $s\ge2$ triángulos.
No hay sitios $x+\mathbf 1$ de $\Gamma$ en sus interiores relativos.
La unión toca las tres caras del borde y los triángulos son conexos por contactos en puntos disponibles, que son sitios o puntos enteros del borde.

Elija un árbol generador de los contactos.
Para una subfamilia conexa de ese árbol, con mínimo coordenado $b$ de sus etiquetas, la anchura $n-|b|$ es la suma de sus masas.
En efecto, al unir familias de mínimos $b,b'$ con un punto común, la diferencia entre la suma de sus anchuras y la de la unión es $n-|b\vee b'|\ge0$.
Puede empezar por cualquier subárbol y agregar los demás triángulos uno a uno por contacto.
La anchura final es $n$ por los tres lados y no puede haber pérdida en ningún paso.

Para una arista del árbol que une $l$ con $l'$ se tiene $u=b_l\vee b_{l'}$ de grado $n$.
Es el único punto de contacto y es disponible.
Si se corta esa arista y se toman los mínimos de cada parte, su máximo coordenado también es $u$.
En efecto, está por debajo de $u$ y tiene la misma suma por la aditividad de las anchuras.
Por tanto, a lo largo de un camino del árbol cada etiqueta está por debajo del máximo de las dos extremas.
Para cada arista del camino, su contacto es el máximo de dos mínimos, uno por cada lado, así que está por debajo de ese máximo de los extremos y domina las dos etiquetas incidentes.

Sea $K$ el ideal generado por los $X^{b_l}$.
El complemento $C$ contiene a $\Gamma$ por la vacuidad interior y tiene por lo menos un rayo infinito desde cada uno de sus puntos.
En efecto, si desde $x\in C$ se saliera al aumentar suficientemente cualquiera de los tres ejes, para cada $i$ habría un $b_l$ con las otras dos coordenadas a lo sumo las de $x$.
Los tres conjuntos de índices $\{l:b_{l,j}\le x_j\}$ son subárboles por la propiedad de caminos y se cortarían de a dos.
La mediana de tres intersecciones por parejas daría un índice común, contra $x\in C$.
Las transversales de los cilindros son finitas.
Para cada eje $j$ hay una etiqueta con coordenada $j$ cero por el contacto con el borde.
Para cada par de ejes $i,k$ elija tal etiqueta en el tercero.
Si $x$ está en el cilindro de dirección $i$, entonces $x_k$ debe ser estrictamente menor que la coordenada $k$ de esa etiqueta, pues de otro modo el rayo alcanzaría $K$.

El árbol da una resolución de $S/K$ con un generador en cada $b_l$ y una sicigia por arista en su contacto $u$.
En detalle, use un módulo libre en los vértices, que se envían a $X^{b_l}$, y otro en las aristas, que se envían a la diferencia de los extremos multiplicados por los monomios que llevan sus grados al contacto.
En cada multigrado el complejo que llega a $K$ es el de incidencia aumentado del subárbol de etiquetas menores o iguales a ese multigrado, o bien es cero.
Por ello es exacto.
No hay términos constantes en las diferenciales, pues $0<|b_l|<n$ y las aristas tienen grado $n$.
Así $T_2(S/K)$ solo tiene grados de los contactos.
También
$$
                (1-t)^2R=1-\sum_l t^{n-g_l}+(s-1)t^n ,
$$
por la resolución y $R=(1-t)H_C$.
Se obtiene $\deg R\le n-2=d+1$.

Por el §3, los únicos grafos con dos o más componentes proceden de contactos $u=x+\mathbf 1$ de grado $n$.
Como cada contacto interior es disponible, tales $x$ pertenecen a $\Gamma$.
No hay sicigias inferiores que controlar ni en el interior ni en el borde.
Se aplica el teorema con el $R$ requerido, sin perturbar los sitios ni elegir un dibujo.

## 6. Una sicigia interior de grado menor

Sean $a,b,c_0$ enteros positivos.
Use $U_{3,4}$ con pesos $a,a,b,c_0$ y agregue un punto de peso libre $f$ en la intersección de las dos rectas de parejas disjuntas $(a,b)$ y $(a,c_0)$.
Así $n=2a+b+c_0$ y $d=n-3$.
Tome como sitios iniciales
$$
                (2a,b,c_0),\qquad(a,a+b,c_0),\qquad(a,b,a+c_0).
$$
Con $[r]=1+\cdots+t^{r-1}$, las cajas tienen unión de serie
$$
                [2a][b][c_0]+t^b[a]^2[c_0]+t^{c_0}[a]^2[b].
$$
Al multiplicar por $(1-t)^3$ se obtiene el numerador de las seis rectas de parejas de $U_{3,4}$, con descuento doble en cada punto, según [Redes oblicuas, §1](REDES_OBLICUAS.md).

Use el ideal
$$
                K=(X^a Y^b,\ X^a Z^{c_0},\ Y^b Z^{a+c_0}).
$$
Su complemento es la unión de los cilindros
$$
  U_1:\ y<b,\ z<c_0,\qquad
  U_2:\ x<a,\ z<a+c_0,\qquad
  U_3:\ x<a,\ y<b .
$$
Contiene las tres cajas requeridas.
El camino de los tres generadores en el orden indicado da la resolución por el mismo argumento de incidencia del §5.
Los contactos tienen etiquetas
$$
                         (a,b,c_0),\qquad (a,b,a+c_0).
$$
La primera sicigia tiene el mismo grado total que el tercer generador.
Al cancelar esos términos queda
$$
                   (1-t)^2R=1-t^{a+b}-t^{a+c_0}+t^n
$$
como se requiere para las dos parejas.
El contacto superior es el tercer sitio inicial.
Al restar $\mathbf 1$ al contacto inferior queda un monomio de $\Gamma$ cuyos tres aumentos inmediatos siguen en $\Gamma$.
Se verifican todas las condiciones.

Por el §4, los dos primeros sitios aumentan en $f$ en los ejes 1 y 2 respectivamente, y el tercero da dos copias aumentadas en los ejes 2 y 3.
No hay otros maximales.
Esta familia de ideales para todos los $f$ no puede obtenerse con los mismos cilindros de una resolución sin sicigias bajas, pues su unión determina $C$ y por tanto $K$.
La separación se refiere a esta realización, sin excluir otras para la misma geometría.

**Fallo interior aun con la serie correcta.**
En el mismo ejemplo tome $(a,b,c_0)=(1,1,2)$ y cambie los sitios iniciales por
$$
                   (1,1,3),\quad (1,2,2),\quad (3,1,1).
$$
La serie sigue siendo $1+3t+3t^2$.
Se conserva $K$ y los cruces de los cilindros, formados por los divisores de $Z^2$, siguen en $\Gamma$.
El contacto inferior da $x=(0,0,1)$.
En su grafo están los tres vértices y la única arista es $23$.
El vértice 1 queda aislado y su aumento $XZ$ no pertenece a $\Gamma$.
En efecto, en la extensión $X^f Z$ es maximal de grado $f+1<d+f$ para todo $f\ge1$.

**Fallo de borde.**
En seis puntos unitarios con la única terna $123$ y las demás rectas ordinarias se puede tomar $\Gamma$ con todos los monomios hasta grado tres salvo $X^3$.
La serie $1+3t+6t^2+9t^3$ se obtiene del perfil de una terna y doce parejas.
Agregue un punto en las rectas por $14$ y $25$.
Hay rayos de tamaños $2,2,1,1$.
Use solo $U_3$, con transversal de todos los monomios en $X,Y$ hasta grado tres, y además $Y^4,XY^3,X^2Y^2$.
La serie transversal es $1+2t+3t^2+4t^3+3t^4$, la de la contracción.
No hay cruces y cada grafo interior no vacío es conexo por el eje 3.
Pero $X^3$ está en el borde del cilindro sin aumento transversal posible y falta en $\Gamma$.
Por ello $X^3Z^{f-1}$ queda maximal de grado $f+2<d+f$.

## 7. Control

Todos los argumentos son a mano.
El [programa](control_insercion_por_sicigias.py) y el [registro](insercion_por_sicigias.log) requieren Python 3.10 o posterior.

Se enumeran los ideales de orden puros de grado $d$ y los cilindros con transversal de grado máximo a lo sumo $d+1$.
Se exige que $C$ contenga al ideal inicial y que en grado $d+1$ los rayos den puntos distintos.
Estas condiciones equivalen a (1) junto con la cota de las transversales.
En efecto, una vez que todos los rayos están representados, un cruce en grado mayor implicaría un cruce en ese grado por divisibilidad.
Se calculan los grafos hasta $|x|=d$, para lo cual se conserva $C$ hasta grado $d+2$.

- Se examinaron todos los casos en dos variables hasta $d=5$, en tres hasta $d=1$ y en cuatro para $d=0$.
  Son 3162 elecciones que cumplen (1).
- Para $(c,d)=(3,2),(4,1),(5,0)$ se hicieron 4096 intentos seudoaleatorios por par, eligiendo cilindros sin repeticiones en grado $d+1$ y luego un ideal puro compatible si existía.
  Resultaron 12 287 ensayos contando repeticiones.
- En el §6 se comprobaron las 64 ternas de parámetros entre uno y cuatro y las dos fallas de pureza.

En cada ensayo se comprueban por construcción de los monomios los pesos $f=1,d+3$.
Se contrasta (3) con la parte correspondiente del criterio, la identidad de series con (3), y la serie junto con la pureza con las dos exigencias locales.
Cuando se cumplen también se verifica la lista de maximales del §4.
