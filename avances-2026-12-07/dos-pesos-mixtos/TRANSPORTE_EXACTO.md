# Transporte exacto de una clase paralela en cualquier corrango

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N(f)$ una matroide sin lazos de rango $c\ge2$.
Una clase paralela $p$ tiene tamaño variable $f\ge1$.
Los demás elementos son fijos y suman $T$.
Ponemos $D=T-c+1\ge0$.
Sea $H_f$ el polinomio $h$ del complejo de independencia del dual.
Su grado es $r=f+D-1$.
En efecto, el dual carece de colazos porque $N(f)$ carece de lazos.
El último coeficiente es positivo por el conteo de bases sin circuitos rotos en $N(f)$.
Un certificado es un ideal de orden puro de monomios con serie $H_f$.
Usamos $c$ variables, permitiendo variables ausentes.
En efecto $h_1\le c$, y para rango cero basta el monomio uno.

Sea $w_*$ la masa máxima de los hiperplanos que evitan $p$.
Hay alguno, pues podemos extender un representante de $p$ a una base.
Al quitarlo, la clausura de los restantes es uno de esos hiperplanos.

**Teorema de transporte exacto. Prueba candidata a mano.**
Supongamos que tenemos un certificado para algún $f\ge D+2$.

1. Cada monomio maximal tiene un único exponente mayor que $D$.
2. Para cualquier $g\ge1$, cambiemos ese exponente en $g-f$ unidades.
   Los exponentes resultantes son no negativos.
   Tomemos la unión de los divisores de los monomios obtenidos.
3. Esa unión certifica $H_g$ exactamente cuando $g\ge\tau$.
   El §5 calcula $\tau$ para el certificado original.
   Siempre vale
   $$
    1\le\tau\le\max(1,w_*-c+1)\le\max(1,D).
   $$
   Por debajo de $\tau$ hay exceso en algún grado y nunca hay déficit.

En particular, todos los certificados para $f,g\ge D+2$ están en biyección.
Si existe alguno en ese intervalo, existe uno para cada $g\ge\max(1,w_*-c+1)$.
Para verificar todos los pesos de una clase basta verificar $D+2$ y los positivos menores que ese último umbral.

En corrango tres, $D+2=T$.
El [criterio de tres diagramas](../../continuacion-ponderada/raiz/ANCLA.md) ya da el umbral suficiente $w_*-2$.
La [estabilización anterior](../../continuacion-ponderada/raiz/ESTABILIDAD.md) obtiene diagramas desde un peso inicial mayor.
Aquí reducimos el peso inicial, calculamos el umbral de cada certificado y admitimos cualquier corrango.
El ejemplo del §6 alcanza $w_*-2$ incluso en una simplificación uniforme de cuatro puntos.

La prueba usa operadores de subida y bajada en cajas.
Es una aplicación de las ideas de Lefschetz para O-sucesiones puras.
Como referencia, véase [Boij, Migliore, Miró-Roig, Nagel y Zanello](https://academicweb.nd.edu/~jmiglior/BMMNZ.pdf), capítulo 2.
Damos las cuentas necesarias, sin usar resultados externos.

## 2. Meseta por contracción

Sea $P$ la contracción de un representante de $p$, quitando las demás copias.
Sea $Q$ la eliminación de toda la clase.
Escribamos $R$ y $S$ para los polinomios $h$ de sus duales.
Si $Q$ pierde rango, ponemos $S=0$.
En particular $R$ tiene grado $D$.

Para una matroide $X$ de rango $b$ con $v$ elementos, el polinomio correspondiente es
$$
 H_X(t)=t^{v-b}\sum_{A\text{ genera }X}(t^{-1}-1)^{|A|-b}.
$$
Basta tomar complementos en la definición del polinomio de independientes del dual.
Un conjunto genera si tiene rango completo.
Separando los que tocan $p$ de los que no, resulta
$$
 H_f=[f]R+t^f S,\qquad [f]=1+t+\cdots+t^{f-1}.
$$
En efecto, con $u=t^{-1}-1$, la elección no vacía de copias aporta
$\sum_{j=1}^f\binom fj u^{j-1}=(t^{-f}-1)/u$.
La parte exterior debe generar $P$.

Sea $F=R-(1-t)S$.
Entonces
$$
 (1-t)H_f=R-t^f F,\qquad
 F=\sum_{L\text{ hiperplano},\ p\notin L}t^{T-|L|}H_{N|L}.                \tag{1}
$$
En la segunda identidad se cancelan los generadores de $Q$ de rango $c$.
Los demás generadores de $P$ tienen rango $c-1$ antes de contraer.
Su clausura es un único hiperplano que evita $p$.
Recíprocamente todo generador de esa restricción genera $P$.
Esto prueba la fórmula, incluso cuando $S=0$.
El menor exponente de $F$ es $T-w_*$ porque cada restricción tiene término constante uno.

Con $f\ge D+2$ se cumple
$$
 [t^D]H_f=[t^{D+1}]H_f=R(1).                                           \tag{2}
$$

## 3. Rigidez de una meseta en la primera mitad

Sea $I$ cualquier ideal de orden puro de monomios de grado maximal $r\ge2D+1$.
Supongamos que tiene igual número de monomios en grados $D$ y $D+1$.
Cada maximal $X^a$ define una caja $B(a)$ de exponentes $0\le v_i\le a_i$.
Para un conjunto de monomios, tomemos en cada grado el espacio real con esos monomios como base.

**Operador de bajada.**
Definamos $L(X^v)=\sum_{i:v_i>0}X^{v-e_i}$.
Desde grado $D+1$ a grado $D$ es sobreyectivo en cada caja maximal.
Para verlo, en esa caja tomemos
$$
 U(X^v)=\sum_{i:v_i<a_i}(a_i-v_i)(v_i+1)X^{v+e_i}.
$$
Los operadores en coordenadas distintas conmutan.
El cálculo en cada coordenada da $(LU-UL)X^v=(r-2|v|)X^v$.
Hagamos ortogonal la base, con normas cuadradas positivas $b_v$.
Tomemos $b_0=1$ y $b_{v+e_i}=b_v/((a_i-v_i)(v_i+1))$.
Estas reglas independientes hacen adjuntos a $L$ y $U$.
En grado $D$ obtenemos
$$
 \|Ux\|^2=\|Lx\|^2+(r-2D)\|x\|^2.
$$
Luego $U$ es inyectivo y $L$ es sobreyectivo.

Como las cajas cubren $I$, la misma bajada es sobreyectiva en $I$.
Por la igualdad de dimensiones es biyectiva.
La definición de $L$ es la misma para todas las cajas.
Así, su restricción a cada caja maximal también es biyectiva.
Lo mismo vale en cada intersección de dos cajas maximales.
En efecto, las dos preimágenes de cualquier vector común coinciden por unicidad.
Los espacios comunes están generados por los monomios de la intersección.

**Crecimiento estricto de una caja.**
Para una caja de suma de exponentes máximos $s$ y máximo individual $M$, sea $b_j$ su cuenta en grado $j$.
Es simétrica respecto de $s/2$.
En los grados $0\le j\le\lfloor s/2\rfloor$, con $b_{-1}=0$, tenemos
$$
 b_j>b_{j-1}\quad\Longleftrightarrow\quad j\le s-M.                     \tag{3}
$$
Probemos la afirmación descomponiendo la serie en intervalos simétricos de coeficientes uno.
Los comienzos posibles son todos los enteros desde cero hasta $q=\min(\lfloor s/2\rfloor,s-M)$.
Para una sola coordenada es inmediato.
Agreguemos una coordenada con exponente máximo $a$.
Un intervalo que comienza en $i$ aporta $t^i[s-2i+1][a+1]$.
La identidad
$$
 [b+1][a+1]=\sum_{k=0}^{\min(a,b)}t^k[a+b+1-2k]
$$
se obtiene contando las parejas de cada suma.
Por tanto los nuevos comienzos cubren desde $i$ hasta $\min(i+a,s-i)$.
Como $i$ recorre de cero a $q$, no dejan huecos.
El máximo es $\min(q+a,s,\lfloor(s+a)/2\rfloor)$.
En efecto, para alcanzarlo con valor $j$ basta elegir $i=\max(0,j-a)$.
Al sustituir $q$ queda $\min(\lfloor(s+a)/2\rfloor,s+a-\max(M,a))$.
Esto completa la inducción y prueba (3).

**Consecuencias.**
Llamemos larga a una caja maximal con algún exponente mayor que $D$.
Si $r\ge2D+2$, cada caja maximal tiene iguales cuentas en grados $D,D+1$.
Entonces (3) implica que los exponentes salvo el mayor suman a lo sumo $D$.
Luego el mayor mide al menos $r-D\ge D+2$.
Todas las cajas son largas.
Para $r=2D+1$, toda caja larga también cumple esa cota sobre los demás exponentes.
En ambos casos, una caja larga tiene un único exponente mayor que $D$.
Llamemos dirección a su índice.

Dos cajas largas de direcciones distintas no se intersectan en grado $D$ ni superior.
En efecto, su intersección es una caja con $M\le D$ y $s\le2D$.
Para esta última cota, sumemos los exponentes salvo la primera dirección.
Dan a lo sumo $D$ por la primera caja.
El que falta mide a lo sumo $D$ por la segunda.
Si $s\ge D$, tendríamos
$$
 0\le s-D\le\min(\lfloor s/2\rfloor,s-M).
$$
Por simetría y (3) habría más monomios en grado $D$ que en $D+1$.
Esto contradice la biyección en la intersección. $\square$

**El borde $r=2D+1$.**
Aquí usamos además que la cuenta baja a lo sumo uno de $D+1$ a $D+2$.
Esta condición vale para $H_f$ cuando $f=D+2$.
En efecto, por (1) la caída vale $F(0)$.
A lo sumo un hiperplano contiene los $T$ elementos exteriores.

Supongamos que existe una caja maximal corta, con exponente máximo $M\le D$.
Su intersección con cualquier otra caja maximal tiene suma de exponentes a lo sumo $2D$.
Las cajas originales son distintas y ambas tienen suma $2D+1$.
En esa intersección el máximo no supera $D$.
Por el mismo argumento con (3), la intersección no alcanza el grado $D$.

La caja corta pierde al menos dos monomios entre $D+1$ y $D+2$.
Por simetría basta demostrar $b_D-b_{D-1}\ge2$.
Agreguemos al final la coordenada de exponente $M\ge1$.
La suma anterior es $s=2D+1-M$ y su máximo es a lo sumo $M$.
Hay cadenas anteriores de comienzos $D-M$ y $D+1-M$.
En efecto $D+1-M\le\min(\lfloor s/2\rfloor,s-M)$.
Ambas producen un intervalo que empieza en $D$ por la fórmula del producto.
Se obtienen al menos dos, contando multiplicidades.

Las cajas largas de cada dirección tampoco crecen entre $D+1$ y $D+2$.
En grado $D+1$ ya aparece una extensión de cada monomio transversal de esa dirección.
Cada extensión usa a lo sumo $D+1$ unidades en la dirección larga.
En grado $D+2$ solo pueden perderse extensiones.
Las direcciones distintas son disjuntas en esos grados.
Cada caja corta está también separada de todas las demás en esos grados.
Una sola caja corta causaría una caída de al menos dos, contradicción.
Así todas son largas también en este borde. $\square$

## 4. Prolongación en cilindros

Apliquemos el §3 al certificado de $H_f$.
Por (2) tiene la meseta requerida.
En cada dirección $i$ proyectemos los maximales de esa dirección eliminando la coordenada $i$.
Las proyecciones se llaman marcas y forman el conjunto $U_i$.
Sea $E_i$ el ideal de orden formado por sus divisores.
Puede estar vacío.
Usamos $v_{-i}$ para omitir la coordenada $i$ de $v$.
Definamos
$$
 C_i=\{v\in\mathbb N^c:v_{-i}\in E_i\},\qquad C=\bigcup_i C_i.
$$
Cada $E_i$ tiene grado a lo sumo $D$.
La unión $C$ coincide con el certificado en grados hasta $D+1$.
En efecto, los exponentes prolongados miden al menos $D+1$.

Dos cilindros distintos no se intersectan desde grado $D$.
Si hubiera una intersección, incluiría un divisor de grado $D$.
Ese divisor pertenecería a cajas originales de ambas direcciones, contradiciendo el §3.
Así cada nivel de $C$ desde $D$ tiene tamaño $\sum_i |E_i|$.
Denotemos por $H_C$ la serie de $C$.
Comparando hasta grado $D$ y usando (1), obtenemos
$$
 (1-t)H_C=R.                                                           \tag{4}
$$

Para $u\in E_i$, definamos la distancia
$$
 d_i(u)=\min_{m\in U_i,\ m\ge u}(|m|-|u|),
$$
con dominación coordenada a coordenada.
Para cambiar a $g\ge1$, una marca $m$ debe recibir exponente longitudinal $g+D-1-|m|$.
Es no negativo y cambia exactamente en $g-f$ unidades.
La fibra de $u$ conserva los exponentes longitudinales desde cero hasta
$$
 g+D-1-|u|-d_i(u).
$$
La cola eliminada empieza en grado total $g+D-d_i(u)$.
Su primer grado es al menos $g$.
Para $g=f$ no se elimina ningún punto compartido.
Restando las colas y usando (1) y (4), resulta
$$
 F(t)=\sum_i\sum_{u\in E_i} t^{D-d_i(u)}.
$$
En particular
$$
 \max_{i,u} d_i(u)=D-(T-w_*)=w_*-c+1.                                 \tag{5}
$$

## 5. Umbral exacto y exceso

Para $v\in C$ pongamos $I(v)=\{i:v\in C_i\}$.
Hay finitos $v$ en más de un cilindro.
El umbral es
$$
 \tau=\max\big(\{1\}\cup
 \{|v|+1+d_i(v_{-i})-D:\ |I(v)|\ge2,\ i\in I(v)\}\big).              \tag{6}
$$
Como $|v|\le D-1$ en las intersecciones, (5) da la cota del §1.

Fijemos $g\ge1$.
Si restáramos todas las colas con multiplicidad, obtendríamos la serie objetivo $H_g$.
Esto se sigue de (1), (4) y la fórmula de $F$.
Para calcular la serie real, tomemos un punto $v$ de $k$ cilindros.
Sean $l$ las direcciones que aún lo conservan.
La resta formal le asigna $1-(k-l)$.
El recuento real le asigna $[l>0]$.
El exceso es
$$
 k-1-\max(l-1,0).
$$
Es no negativo.
Es positivo exactamente cuando $k\ge2$ y $l<k$.
Por la fórmula de la fibra, conservar $v$ en la dirección $i$ equivale a
$$
 g\ge |v|+1+d_i(v_{-i})-D.
$$
Esto prueba la equivalencia con (6).
La unión siempre es pura porque todos los maximales propuestos tienen el mismo grado.
Si $g\ge D+2$, cada dirección sigue siendo única.
La operación inversa con los mismos ejes recupera los maximales originales.
Queda probado el teorema. $\square$

## 6. Ejemplo que alcanza la cota

Sea la simplificación $U_{3,4}$, con pesos $f,a,1,1$ y $a\ge3$.
Aquí $T=a+2$, $D=a$ y $w_*=a+1$.
Tenemos $S=[a]$ y $R=[a][2]+t^a$ por contracción y eliminación.
La primera serie viene del producto de las tres cadenas.
La segunda usa la escalera de rango dos con partes $a,1,1$.

Demos los lados de cada caja como exponentes máximos más uno.
Para $f\ge a+3$ tomemos
$$
 (f+1,1,a),\qquad (a,f+1,1),\qquad (f,1,a+1).
$$
Cada suma de lados vale $f+a+2$.
Al transportar a $g$, la primera y la tercera caja dan juntas $[g+1][a]+t^a[g]$.
Si $g+1\ge a$, la segunda agrega $t[g][a]$.
El total es $[g]R+t^g S$.
Si $g+1<a$, falta intersección con la primera en el plano inferior.
La tercera no extiende esa intersección.
El exceso es $t^{g+1}[a-g-1]$.
Así, $\tau=a-1=w_*-2$.
La construcción directa puede fallar por debajo del umbral.
Esto solo descarta esos maximales transportados, sin excluir otros certificados.

**El peso inicial para la dirección única.**
El límite $f\ge D+2$ no puede bajarse para la primera afirmación del teorema.
En corrango dos, tomemos $U_{2,3}$ con pesos $2,1,1$.
Tenemos $D=1$ y $f=D+1=2$.
Por (1), $H_f=1+2t+2t^2$.
Los maximales $X^2,XY$ dan un certificado.
El segundo no tiene exponente mayor que $D$.
Para cualquier $c\ge3$ agreguemos $c-2$ colazos unitarios a $N(f)$.
En el dual son lazos y el mismo certificado sigue sirviendo.
Tampoco cambia $D$.
El ejemplo se refiere a la dirección de cada maximal en todo certificado.
No descarta un umbral menor para la mera existencia de un certificado distinto.

## 7. Controles y alcance

[Programa](control_transporte_exacto.py), [registro](transporte_exacto.log) y [revisión independiente](REVISION_TRANSPORTE_EXACTO.md).
Con Python 3.10 o posterior, ejecutá el programa con las aserciones activas.

~~~sh
python3 -B control_transporte_exacto.py
~~~

Los controles son datos auxiliares.
No intervienen en las pruebas.

- Comprobamos (3) en 19 525 cajas de dos a seis variables con exponentes de cero a cuatro.
- Para dos cajas distintas probamos $r=2D+1$ y $r=2D+2$.
  En el primer caso exigimos también la cota sobre la caída siguiente.
  Con dos, tres, cuatro y cinco variables usamos $0\le D\le4,3,2,1$, respectivamente.
  Comprobamos la dirección, la disjunción requerida y la serie al alargar en una unidad.
  Esta última serie duplica una capa de la meseta.
- Para $3\le a\le20$ y $1\le g\le a+5$ contrastamos el ejemplo con el recuento por subconjuntos generadores.
  Los 297 casos dieron 126 certificados transportados y 171 excesos.

La reducción es finita para una clase con las otras fijas.
El tamaño $T$ depende de las demás clases.
La prueba no proporciona los certificados iniciales ni una cota simultánea sobre todas las clases.
