# Cota del primer fallo en una simplificación fija

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Fije una geometría simple de rango tres sobre $m$ puntos.
El punto $p$ está en $f_p$ rectas y se reemplaza por $a_p$ elementos paralelos.
Los pesos son enteros positivos.
Sea $n=\sum_p a_p$.
Un certificado es un ideal de orden puro de monomios con la serie del vector $h$ del dual de la expansión.
En las fórmulas siguientes usamos la letra $h$ para la cantidad de monomios maximales.

La [reducción semilineal](../../continuacion-ponderada/geometry/SEMILINEAL.md) da la decidibilidad para cada geometría fija y una cota de dilatación.
Aquí se da una cota explícita de masa total para ensayar directamente los pesos originales, con todas las representaciones por monomios.
El argumento conserva los puntos enteros en el sentido preciso del §4.
No exige que un certificado tenga un vértice entero en su sistema.

Ponga
$$
\begin{aligned}
 h&=1-m+\sum_L(|L|-1), & k&=3h,\\
 D&=\left\lfloor\sqrt{3^h6^{2h}}\right\rfloor, &
 P&=\operatorname{mcm}(1,\ldots,D),\\
 M&=\left\lfloor\sqrt{3^{h-1}(3+h)6^{2h+1}}\right\rfloor, &
 Q&=\left\lfloor\sqrt{m^m M^{2m-2}}\right\rfloor .
\end{aligned}
$$
Las mejoras por las primeras $h$ filas y por el determinante con una fila de unos se deben a la [revisión](REVISION_COTA_DEL_PRIMER_FALLO.md).

**Teorema candidato a mano.**

1. Si hay pesos sin certificado, hay pesos sin certificado con $n\le mPQ$.
   Para cada $a$ se puede calcular un $b$ entero positivo con $b\le a$ coordenada a coordenada y masa a lo sumo $mPQ$.
   De cualquier certificado para $b$ se construye uno para $a$.
2. Si para ciertos pesos no hay certificado en ninguna dilatación entera positiva, hay pesos con el mismo defecto de masa a lo sumo $mQ$.
   Se pueden exigir además todas las desigualdades $u\cdot a\ne0$ para $0\ne u\in\mathbb Z^m$ con $\|u\|_\infty\le M$.

La segunda afirmación trata otra pregunta.
Una respuesta positiva en alguna dilatación no da aquí una respuesta positiva sin dilatar.
En ambas cotas se pueden reemplazar $h$ y $m$ por cotas superiores respectivas.
Por ejemplo $h\le\binom{m-1}{2}$ porque $|L|-1\le\binom{|L|}{2}$ y cada pareja determina una recta.
La magnitud de las cotas impide usarlas como un recorrido práctico de todos los casos.

## 2. Sistemas cerrados

Recordemos el argumento de la reducción semilineal.
Por cada maximal use una terna $X_i$ de exponentes aumentados en uno.
Sus componentes suman $n$.
Las $h$ ternas dan $k$ variables.
El numerador sobre $(1-t)^3$ es
$$
 \sum_{\varnothing\ne I\subseteq[h]}(-1)^{|I|+1}
 \prod_{j=1}^3(1-t^{\min_{i\in I} X_{ij}}).
$$
El numerador pedido es
$$
 1-\sum_L t^{n-\sum_{p\in L} a_p}
       +\sum_p(f_p-1)t^{n-a_p}-h t^n .
$$
Se fija un orden débil en cada eje, eligiendo un orden total para resolver los empates.
En la diferencia desarrollada se emparejan las apariciones positivas y negativas y se igualan los exponentes de cada pareja.
Una firma especifica los órdenes y el emparejamiento.
Para cada firma se obtiene un sistema homogéneo $AX\le Ba$ con las igualdades entendidas en ambos sentidos, las sumas por terna, las comparaciones y $X\ge0$.

Con $a$ positivo entero, cualquier solución entera de cualquier firma da un certificado.
En efecto, el coeficiente de grado $n-3$ de la serie es $h$.
Si una caja fuera vacía o dos coincidieran, habría menos de $h$ monomios en ese grado.
A la inversa un certificado da una firma y una solución entera.
Se admiten pesos cero en las operaciones auxiliares, sin exigir que en esos pasos haya un ideal de orden de la geometría original.

## 3. Una subdivisión común para todas las firmas

Para $a\ge0$, la fibra en $X$ es compacta porque cada terna no negativa suma $n$.
Si no es vacía, un vértice se obtiene con $k$ filas activas independientes.
Se pueden incluir primero las $h$ filas de las sumas, pues son independientes y siempre activas.
Escriba la base como $EX=Fa$.

Las primeras $h$ filas de $E$ son ortogonales de norma $\sqrt3$.
Toda fila restante tiene norma a lo sumo $\sqrt6$, incluso si se agrega una columna del segundo miembro.
En efecto, comparar dos exponentes de cajas usa a lo sumo seis coeficientes de módulo uno y ningún peso.
Comparar una caja con un exponente pedido usa hasta tres coordenadas y la entrada adicional tiene módulo a lo sumo uno.
Comparar dos exponentes pedidos solo usa esa entrada.
Las demás filas son de orden o de no negatividad.

Por Hadamard, $1\le|\det E|\le D$.
Para cada fila $uX\le v a$ se prueba el signo de $(v-uE^{-1}F)a$.
Después de multiplicar por $\det E$ el coeficiente de $a_i$ es el determinante de
$$
  \begin{pmatrix} E & F_{\cdot i} \\ u & v_i \end{pmatrix}.
$$
Si la fila adicional es de suma la prueba es idénticamente cero.
En otro caso las primeras $h$ filas ampliadas tienen matriz de Gram $3I+\mathbf1\mathbf1^\top$, de determinante $3^{h-1}(3+h)$.
Las $2h+1$ filas restantes tienen norma a lo sumo $\sqrt6$.
El volumen conjunto no supera el de las primeras filas multiplicado por esas normas, por proyección ortogonal sucesiva.
El valor absoluto del determinante entero es a lo sumo $M$.

Divida el ortante no negativo por los signos, incluido el cero, de todas las formas enteras no nulas con coeficientes de módulo a lo sumo $M$.
Una celda es un conjunto no vacío de signos fijados.
Si una base sirve en un punto de una celda, sirve en toda la clausura, pues sus pruebas de signo conservan las desigualdades débiles.
Esto vale incluso en celdas de dimensión menor y para todas las firmas a la vez.

## 4. Resta de rayos y extensión

Sea $C$ la clausura de la celda de $a$.
Es un cono poliédrico sin rectas.
Por cada rayo extremo tome su vector primitivo entero no negativo $r$.
Elija $m-1$ filas independientes que se anulan en el rayo entre las restricciones activas.
Las de los ejes ya están incluidas.
El vector de cofactores con signo es un múltiplo entero no nulo de $r$.
Al completar las filas con una fila de unos, el valor absoluto del determinante es al menos la suma de las coordenadas de $r$.
Por Hadamard es a lo sumo $(\sqrt m M)^{m-1}\sqrt m$, así que $\sum_i r_i\le Q$.

Escriba $a=\sum_{j=1}^l\lambda_j r_j$ con $l\le m$, rayos linealmente independientes y coeficientes positivos.
Esto se obtiene al cortar por la sección de suma uno, expresar un punto del politopo como combinación convexa de vértices y eliminar dependencias.
Ponga
$$
 c_j=\lceil\lambda_j/P\rceil-1,\qquad
 b=a-P\sum_j c_j r_j .
$$
Los $c_j$ son enteros no negativos.
Los coeficientes restantes están en $(0,P]$, incluso si $\lambda_j$ es múltiplo de $P$.
Se conservan los signos de todas las formas.
En efecto, todos los rayos usados están del mismo lado débil de cada hiperplano y todos conservan coeficiente positivo.
Por tanto $b$ es entero, está en la misma celda, es positivo y $b\le a$.
Su masa es a lo sumo $lPQ$.

Sea $Y$ cualquier certificado para $b$, escrito con sus anchuras, y fije una firma que lo describe.
En esa firma elija una base de un vértice de la fibra de $b$ como en el §3.
No se necesita que $Y$ sea ese vértice.
Cada $X_j=E^{-1}F r_j$ es factible en el rayo por la regla de la clausura.
Todas las entradas de $PX_j$ son enteras por la cota de $|\det E|$ y la elección de $P$.
En el mismo sistema, por suma de soluciones,
$$
                      Y+\sum_j c_j P X_j
$$
es entero y factible para $a$.
Por el §2 da el certificado buscado.
La contraposición prueba la primera afirmación. $\square$

## 5. Cuando se permiten dilataciones

Para $a$ positivo entero, una dilatación entera positiva admite certificado si y solo si alguna firma tiene fibra real no vacía sobre $a$.
Una dirección usa homogeneidad.
Para la otra, multiplique un vértice racional por un denominador común, por ejemplo $P$.

Suponga que ninguna fibra es factible en $a$.
Elija una celda de dimensión $m$ cuya clausura contenga $a$.
Existe al perturbar ligeramente en el ortante positivo fuera de la unión finita de hiperplanos.
Ninguna firma es factible en esa celda por el §3.
Elija $m$ rayos extremos independientes de su clausura y sume sus vectores primitivos.
La suma está dentro de la celda, pues ninguna forma no nula puede anularse en todos los rayos y los signos débiles son comunes.
Resulta un punto entero positivo de masa a lo sumo $mQ$ con las desigualdades requeridas.
Esto prueba la segunda afirmación. $\square$

## 6. Controles

El [programa](control_cota_del_primer_fallo.py) y el [registro](cota_del_primer_fallo.log) ilustran las dos operaciones aritméticas de la prueba.
La [revisión](REVISION_COTA_DEL_PRIMER_FALLO.md) contiene un control separado.
