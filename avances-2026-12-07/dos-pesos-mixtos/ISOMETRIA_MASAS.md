# Isometría de las masas y eliminación de cancelaciones

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Qué se puede separar

Considere un ideal de orden puro en tres variables con $h$ maximales de grado $n-3$.
Un sitio es una terna de exponentes maximales aumentados en uno.
Sus tres coordenadas positivas suman $n$.
Podemos rotular los sitios de uno a $h$.
Al principio supondremos que dos sitios nunca empatan en una coordenada.

**Resultado candidato a mano.**
Fijados los tres órdenes de coordenadas, hay una isometría lineal racional
$$
 U:\mathbb R^{2h+1}\longrightarrow\mathbb R^{3h+1}.
$$
Sus entradas son las masas de los ausentes mínimos.
Sus salidas son las duraciones de los sitios y la masa total $n$.
Se conservan tanto la suma como la suma de cuadrados.

El numerador permite cancelar masas de entrada con duraciones iguales.
Cualquier emparejamiento parcial entre entradas y duraciones determina otra isometría racional.
La ecuación para las masas canceladas siempre tiene solución real.
Las salidas restantes no dependen de la solución elegida.
Aquí solo se afirma solubilidad de ecuaciones lineales, sin positividad ni órdenes.

La aplicación a matroides separa tres exigencias.

1. Una identidad de incidencia, sin incógnitas de sitios.
2. Las desigualdades de los órdenes.
3. La integridad de las masas canceladas.

El §5 especifica cuándo se pide una identidad para todos los pesos.
Los empates se incorporan mediante clausuras.
La [reducción semilineal](../../continuacion-ponderada/geometry/SEMILINEAL.md) ya permite trabajar con órdenes y emparejamientos.
Aquí las masas positivas determinan los sitios y las cancelaciones se eliminan por álgebra lineal.

## 2. Masas y duraciones

Sea $I$ el ideal de orden.
Escriba $P$ para los sitios y use el polinomio
$$
 G(X)=1-\prod_{i=1}^3(1-X_i)\sum_{u\in I}X^u .
$$
Para cada ausente mínimo $b$ tome $m_b=n-|b|$.
Como todo monomio de grado $n-2$ está ausente, $m_b\ge2$.
Para cada sitio $p$ y cada eje $i$, tome la duración
$$
 d_i(p)=p_i-\max(\{0\}\cup\{q_i:q\in P\setminus\{p\},\ q_j>p_j\ (j\ne i)\}).
$$
En ausencia de empates coincide con la de [Ciclos y descenso](DESCENSO_CICLICO.md).

**Cuenta exacta sin empates.**
En una variable tenemos
$$
 G(t,t,t)=\sum_b t^{n-m_b}-\sum_{p,i}t^{n-d_i(p)}+h t^n.             \tag{1}
$$
La suma sobre $b$ cuenta $2h+1$ términos, con repeticiones de masas.

Por el §3 de Ciclos y descenso, los positivos en grados menores que $n$ son los ausentes mínimos.
Los negativos incluyen $b=p-d_i(p)e_i$.
En este último caso los dos vecinos $b-e_j,b-e_k$, con $j,k\ne i$ distintos, están ausentes.
La sustracción doble pertenece a $I$.
Si $b_i>0$, el sitio que alcanza el máximo cubre $b-e_i$ por las desigualdades estrictas.
Por tanto el coeficiente es $-1$ y la pareja de vecinos ausentes identifica el eje.
La coordenada $j$ identifica el sitio porque no hay empates.

Recíprocamente, para un coeficiente negativo se necesitan al menos dos vecinos ausentes.
Si hay tres, al menos dos de las tres sustracciones dobles deben pertenecer a $I$.
En efecto, con dos sustracciones dobles ausentes el coeficiente solo podría ser negativo si también faltara la triple.
Eso implicaría que faltan las tres dobles, dando coeficiente cero.
Ahora bien, si $b-e_j-e_k$ pertenece a $I$, algún sitio tiene coordenadas $b_j,b_k$ y supera $b_i$.
Las igualdades siguen de las dos ausencias simples.
Dos sustracciones dobles presentes exigirían dos sitios distintos con una coordenada igual.
Esto contradice los órdenes estrictos.

Quedan exactamente dos vecinos ausentes $b-e_j,b-e_k$, y su sustracción doble pertenece a $I$.
Sea $p$ el sitio que acabamos de describir.
Si $b_i>0$, el vecino $b-e_i$ tiene un sitio que lo cubre.
Su coordenada $i$ es $b_i$ porque $b$ está ausente.
Si $b_i=0$, usamos el cero auxiliar.
Ningún candidato de la definición de $d_i(p)$ puede superar $b_i$ porque cubriría $b$.
Así $b=p-d_i(p)e_i$, como se quería.

En grado $n$ solo contribuyen los $h$ maximales en el producto de las tres variables.
Esto prueba (1).
Evaluando en uno se obtienen $2h+1$ términos positivos anteriores al grado $n$.

## 3. Invertibilidad

Ponga $m=(m_b)_b$ y $y=((d_i(p))_{p,i},n)$.
Por (1) valen
$$
 \sum m_b=\sum y_j,\qquad \sum m_b^2=\sum y_j^2.                    \tag{2}
$$
En efecto, multiplique $G(t^{-1},t^{-1},t^{-1})$ por $t^n$.
Difiere de $t^n$ por un múltiplo de $(1-t)^3$ en el anillo de Laurent.
Aplique $t\,d/dt$ una vez y dos veces en uno.

Fije un triple de órdenes estrictos realizable por sitios positivos de suma común.
Use como variables $X$ el total $n$ y las dos primeras coordenadas de cada sitio.
La tercera queda determinada.
El dominio real es un cono abierto no vacío de dimensión $2h+1$.

Hay matrices enteras $A,B$ tales que $m=AX$ e $y=BX$ en este cono.
Para las duraciones basta conocer los órdenes.
En un ausente mínimo, cada coordenada positiva coincide con la de algún sitio.
Los órdenes deciden si el vector está ausente.
También deciden si cada vecino exigido pertenece al ideal.
Para ese vecino se usa igualdad permitida en la coordenada correspondiente y desigualdad estricta en las demás.
Así los índices de los ausentes mínimos quedan fijos.
Para puntos reales use esas mismas formas lineales.

Las identidades (2) valen en todo el espacio de variables.
En efecto, valen para los puntos enteros del cono.
Por homogeneidad valen en los racionales del cono y por continuidad en el cono entero.
Son identidades polinomiales en un abierto.
En particular,
$$
 A^{\mathsf T}A=B^{\mathsf T}B.
$$

La matriz $B$ tiene inversa izquierda entera.
Para cada coordenada siga la cadena de sitios que alcanza los máximos de su duración.
El orden estricto hace descender esa coordenada hasta el cero auxiliar.
La suma de las duraciones del camino recupera la coordenada.
Los mismos caminos sirven en todo el cono.
La identidad lineal así obtenida vale en todo el espacio.
Además $n$ es una salida.

Entonces $A$ tiene núcleo trivial y es cuadrada.
Por tanto $U=BA^{-1}$ es racional, preserva la suma y cumple $U^{\mathsf T}U=1$ con la identidad del tamaño correspondiente.
No tiene por qué ser una matriz entera.
Para un sitio, las entradas son las tres sumas de dos coordenadas.
La mitad de su suma es $n$.

Las identidades de numeradores también valen al tomar órdenes débiles en la clausura del cono.
En efecto, use inclusión y exclusión sobre intersecciones de cajas como en [la reducción semilineal](../../continuacion-ponderada/geometry/SEMILINEAL.md).
Cada exponente procede de una forma lineal según los órdenes.
Para $t>0$ fijo las potencias son continuas en los datos.
Para sitios racionales estrictos la identidad resulta aplicando el caso entero a un múltiplo y cambiando la variable.
Por densidad y continuidad vale en la clausura, aunque algunas etiquetas se cancelen.
Las duraciones se evalúan allí con $B$ del orden elegido.
No se recalculan cambiando las comparaciones en los empates.
Toda familia de sitios positivos de suma común pertenece a alguna clausura.
Basta perturbar genéricamente las dos primeras coordenadas, conservando la suma, y elegir una subsucesión de órdenes fijos.

## 4. Eliminación de las cancelaciones

Empareje $r$ entradas distintas con $r$ duraciones distintas, nunca con la salida $n$.
Permute las filas y columnas para escribir
$$
 U\binom{w}{z}=\begin{pmatrix}F&G_0\\ R&C\end{pmatrix}\binom{w}{z}
 =\binom{y_0}{z}.                                                    \tag{3}
$$
Las entradas $w$ y las salidas $y_0$ no se emparejaron.
Para $w$ dado, la ecuación es $(1-C)z=Rw$.
Aquí $1$ denota la identidad.

Sea $v$ tal que $C^{\mathsf T}v=v$.
Como la traspuesta de una isometría tiene norma a lo sumo uno,
$$
 \|R^{\mathsf T}v\|^2+\|C^{\mathsf T}v\|^2\le\|v\|^2.
$$
De ahí $R^{\mathsf T}v=0$.
Esto prueba la compatibilidad para cualquier $w$, por ortogonalidad al núcleo izquierdo.
Por eliminación gaussiana existe una elección racional lineal $z=Zw$.

Si $Cu=u$, la conservación de la norma da $G_0u=0$.
Por tanto
$$
 y_0=Vw,\qquad V=F+G_0 Z
$$
no depende de la elección.
Al cancelar las mismas componentes $z$ en los dos lados de (3), se conservan la suma y la norma.
Así $V$ también es una isometría racional.
Las soluciones completas son $z=Zw+\ker(1-C)$.
Esto incluye cancelaciones dependientes y permite libertad continua.

## 5. Geometría de rango tres

Sea $N$ simple de rango tres con pesos positivos $a$ de suma $n$.
Ponga $h=1-\#\{L\}+\sum_p(d_p-1)$, donde $d_p$ cuenta las rectas por el punto $p$.
Use $J$ para la matriz con una fila indicadora por recta.
Use $K$ con $d_p-1$ copias de la fila unitaria de cada punto y una fila final de unos.
Entonces
$$
 J^{\mathsf T}J=K^{\mathsf T}K.
$$
Ambas diagonales cuentan las rectas incidentes y las demás entradas valen uno.

Suponga que ninguna masa de recta coincide con un peso de punto.
Elija un triple de órdenes realizable para $h$ sitios.
Reserve una entrada por recta y una duración por fila individual de $K$.
Respete la última salida para $n$.
Empareje las entradas y duraciones restantes y aplique el §4.
Los números restantes coinciden por la fórmula de $h$.
Hay suficientes entradas, pues al partir de una base tenemos tres.
Al agregar un punto sobre $d$ grupos anteriores, $h$ sube $d-1$ y aparecen a lo sumo $d$ rectas.
Use $d\ge2$.

**Criterio exacto.**
Existe un certificado si y solo si alguna elección anterior cumple
$$
 VJa=Ka                                                            \tag{4}
$$
y admite $z$ entero que satisface (3) con $w=Ja$, dando sitios positivos en la clausura de los órdenes.

En efecto, el numerador matroidal exige las masas $Ja$ como positivas y las duraciones individuales de $Ka$ como negativas.
La hipótesis de no coincidencia permite reservarlas tras las cancelaciones.
Los sitios de un certificado pertenecen a una clausura por el §3.
En sentido inverso, con $z$ entero todas las duraciones son enteras por (3) y (4).
La inversa izquierda entera de $B$ recupera sitios enteros.
La identidad de numeradores en la clausura da la serie correcta.
Dos sitios no pueden coincidir porque el último coeficiente exige $h$ maximales distintos.
Esto completa el criterio.

Con coincidencias entre ambos tipos de masa, cancele primero todas las parejas posibles por valor.
Estas cancelaciones previas no usan la última fila de $K$, que da $n$.
Use en (4) las filas restantes de $J,K$ y reserve las etiquetas restantes.
La prueba para el peso dado es idéntica.

Vuelva ahora a las matrices completas $J,K$, sin cancelaciones previas.
Para órdenes y emparejamientos fijos, si (4) vale en un abierto de pesos, necesariamente
$$
 VJ=K.                                                               \tag{5}
$$
En ese caso (4) vale para todo peso.
Todavía deben satisfacerse las desigualdades y la integridad.
Si para una simplificación hay certificados con todos los pesos enteros, (5) vale para alguna elección.
En efecto, hay finitas elecciones y las coincidencias de rectas y puntos viven en hiperplanos propios.
Una unión finita de subespacios propios no cubre el ortante entero positivo.
Para verlo, evalúe en $(1,t,t^2,\dots)$ con $t$ entero suficientemente grande.
La identidad abstracta de Gram no asegura que la isometría requerida proceda de órdenes realizables.

## 6. Control

El [programa](control_isometria_masas.py) usa Python 3.10 o posterior y SymPy 1.14.
Véase el [registro](isometria_masas.log).
Son comprobaciones independientes de la prueba a mano.

Se fijó el primer orden y se recorrieron los órdenes realizados por sitios enteros de suma diez.
Para uno, dos y tres sitios se obtuvieron respectivamente uno, tres y diecisiete órdenes distintos.
Las 1170 eliminaciones de una pareja conservaron norma y suma.

Para siete sitios se usaron las ternas
$$
 (754,384,335),(332,747,394),(407,333,733),
 (254,573,646),(662,252,559),(580,638,255),(502,492,479).
$$
Las tres rectas largas son $045,135,234$ y los pesos son $256-2^i$ para $0\le i<6$.
La matriz $A$ tiene determinante de valor absoluto 250.
Las seis masas canceladas son $332,333,335,384,394,407$.
Queda una isometría de tamaño $16\times9$ con $VJ=K$ y una dimensión libre en $z$.
El cálculo verifica también la identidad para las seis columnas de incidencia por separado.
