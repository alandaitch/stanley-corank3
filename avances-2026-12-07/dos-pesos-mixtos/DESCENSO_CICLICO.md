# Ciclos de tres lados y descenso de certificados en corrango tres

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ una matroide simple de rango tres con $s$ puntos.
Reemplace cada punto $v$ por $a_v$ copias paralelas y ponga $n=\sum_v a_v$.
Denote por $H_a$ la serie del vector $h$ del dual.
Un certificado es un ideal de orden puro con esa serie, en tres variables.
Llame sitio a cada terna de exponentes maximales aumentados en uno.
Todo sitio $p$ tiene coordenadas positivas de suma $n$.
Un exponente $u$ pertenece al ideal cuando algún sitio lo supera estrictamente en las tres coordenadas.

**Resultado candidato a mano.**
Un ciclo estricto se detecta en un ausente mínimo mediante tres comparaciones del §2.

- Si el certificado carece de ciclos estrictos, cada coordenada de cada sitio es suma de pesos.
  Se permiten repeticiones.
- Si todos los pesos son múltiplos de $k$, tal certificado proviene de una dilatación por $k$.
- Para pesos arbitrarios damos una perturbación entera.
  Cualquier certificado sin ciclos estrictos para la perturbación desciende a los pesos originales.
  No hace falta que sus secciones sean puras.
- La condición local importa.
  Seis puntos de peso dos admiten un certificado con ciclos y coordenadas impares.

La primera conclusión vale también con algunos ciclos.
El §3 precisa cuáles pueden intervenir.
No se demuestra que siempre exista un certificado sin ellos.

## 2. Duraciones y lados

Sea $P$ el conjunto de sitios.
Para $p\in P$ y una coordenada $i$ ponga
$$
 \lambda_i(p)=p_i-\max\big(\{0\}\cup
 \{q_i:q\in P\setminus\{p\},\ q_j\ge p_j\text{ para }j\ne i\}\big).
$$
La duración $\lambda_i(p)$ es positiva por la igualdad de sumas.
En las secciones perpendiculares al eje $i$, cuenta los niveles donde la proyección sigue siendo esquina.
Cada coordenada $p_i$ es suma de duraciones.
En efecto, siga un sitio que alcanza el máximo hasta llegar a cero.
La coordenada disminuye estrictamente en cada paso.

Un ausente mínimo $b$ es un exponente fuera del ideal con todos sus divisores propios dentro.
Su masa es $m=n-|b|$.
Solo usaremos masas positivas.
Para cada $i$ con $b_i>0$ defina el lado
$$
 S_i=\{p\in P:p_i=b_i,\ p_j>b_j\text{ para todo }j\ne i\}.
$$
No está vacío, pues $b-e_i$ pertenece al ideal.
Si $b_i=0$, el lado se omite.

Compare dos lados $S_i,S_j$ por la coordenada restante $k$.
El lado $S_i$ gana si su máximo en $k$ supera estrictamente al de $S_j$.
Si los máximos coinciden, ninguno gana esa comparación.
Llamaremos **útil** a un lado que no gana ninguna comparación.
Si no hay lado útil, necesariamente hay tres lados y tres victorias en ciclo estricto.
En efecto, hay a lo sumo una victoria por pareja.
Con uno o dos lados, o con algún empate, no alcanzan las victorias.
Siempre hay algún lado porque el origen pertenece al ideal.

**Lema del lado menor.**
Si $S_i$ es útil, $m$ es suma de duraciones estrictamente menores que $m$.

Sean $j,k$ las otras coordenadas.
Liste los sitios $p^1,\ldots,p^h$ de ese lado por $j$ creciente.
La coordenada $k$ decrece estrictamente.
Para $l>1$ se cumple
$$
 \lambda_j(p^l)=p^l_j-p^{l-1}_j.
$$
En efecto, sirve el sitio anterior.
Otro candidato con mayor coordenada $j$ debería tener coordenada $i$ igual a $b_i$.
Si la superara, cubriría $b$.
Por tanto pertenecería al mismo lado, contradiciendo la consecutividad.

Para $l=1$ se tiene $\lambda_j(p^1)=p^1_j-b_j$.
Ningún candidato puede superar $b_j$ por la misma razón.
Si $b_j>0$, algún sitio de $S_j$ alcanza al menos $p^1_k$ en la coordenada $k$.
Esto usa que $S_i$ no gana esa comparación.
Sirve para alcanzar $b_j$.
Si $b_j=0$, sirve el cero de la definición.
Simétricamente $\lambda_k(p^h)=p^h_k-b_k$.
Al sumar se obtiene
$$
 \sum_{l=1}^h\lambda_j(p^l)+\lambda_k(p^h)
 =p^h_j-b_j+p^h_k-b_k=m.
$$
Hay al menos dos sumandos positivos. $\square$

## 3. Cancelaciones obligatorias

Sea $I$ el ideal de orden y use $X^u$ para el monomio de exponente $u$.
Considere el polinomio
$$
 G(X)=1-\prod_{i=1}^3(1-X_i)\sum_{u\in I}X^u.
$$
Es también el producto de los tres factores por la serie de los ausentes.
Escriba $g(b)$ para su coeficiente en $b$.

**Dos signos.** Para $|b|<n$, los únicos coeficientes positivos son los ausentes mínimos.
En ellos el coeficiente vale uno.
Además, cada duración produce un coeficiente estrictamente negativo en
$$
 b=p-\lambda_i(p)e_i.                                                 \tag{1}
$$
Distintas duraciones pueden señalar el mismo exponente.
No se suman por separado.

Para la primera afirmación basta considerar $b$ ausente.
Cuente los vecinos ausentes $b-e_j$ con coordenadas no negativas.
Cualquier sustracción doble ausente requiere ambos vecinos ausentes.
Con cero, uno o dos vecinos ausentes resulta respectivamente uno, cero o un coeficiente no positivo.
Con tres vecinos ausentes solo podría haber coeficiente positivo si faltaran las tres sustracciones dobles.
También debería pertenecer al ideal $b-(1,1,1)$.
Entonces sería maximal y $|b|=n$, excluido aquí.

Para (1), sean $j,k$ las coordenadas restantes.
Los vecinos $b-e_j,b-e_k$ están ausentes por la definición de la duración.
Cubrir uno exigiría otro sitio con coordenada $i$ mayor que $b_i$ y las restantes al menos $p_j,p_k$.
También está ausente $b$.
En cambio $p$ cubre $b-e_j-e_k$.
Con solo dos vecinos ausentes esto da coeficiente $-1$.
Si hay tres, entonces $b_i>0$.
Un sitio que alcanza el máximo en la definición tiene coordenada $i$ igual a $b_i$.
En alguna coordenada restante supera estrictamente a $p$, por la suma común.
Así cubre además una de las otras dos sustracciones dobles.
El coeficiente sigue siendo estrictamente negativo. $\square$

**Criterio del ciclo estricto.**
Sea $A$ cualquier conjunto de enteros no negativos cerrado bajo suma y que contenga cero.
Suponga que incluye todas las masas $m>0$ con coeficiente negativo de $t^{n-m}$ en $G(t,t,t)$.
Si alguna duración queda fuera de $A$, la menor de ellas es masa de un ausente mínimo cíclico.

En efecto, llame $m$ a esa duración.
Por (1) aparece un coeficiente negativo en grado total $n-m$.
La suma del grado es no negativa por hipótesis.
Hace falta un coeficiente positivo, luego un ausente mínimo de esa masa.
Si tuviera lado útil, su masa sería suma de duraciones menores, todas en $A$.
Es imposible.
De hecho, todos los ausentes mínimos de esa masa deben ser cíclicos. $\square$

El [numerador por rectas](DIFERENCIAS.md), §2, da en masas positivas
$$
 [t^{n-m}]G(t,t,t)=\#\{L:w_L=m\}-\sum_{v:a_v=m}(d_v-1),
$$
donde $w_L$ suma los pesos de la recta y $d_v$ cuenta las rectas por $v$.
Vale incluso para $m=1,2$ porque el soporte vacío solo afecta al grado $n$.
Véase [Secciones puras](SECCIONES_PURAS.md), §2.
Tome para $A$ las sumas no negativas de pesos.
Sin ciclos estrictos, todas las duraciones pertenecen a $A$.
También todas las coordenadas por el §2.

## 4. Dos descensos

**Divisor común.**
Si cada peso es múltiplo de $k$ y no hay ciclos estrictos, divida cada sitio por $k$.
Las ternas resultantes son positivas y suman $n/k$.
En el numerador de una unión de cajas, esto divide todos los exponentes por $k$.
En efecto, por inclusión y exclusión cada término de intersección usa mínimos coordenada a coordenada.
Su numerador es el producto de los tres factores $1-t^{\min p_i}$, con el mínimo sobre esa intersección.
En el numerador matroidal ocurre lo mismo al dividir los pesos.
El coeficiente de grado $n$ es el opuesto de la cantidad de sitios.
Esta cantidad solo depende de las incidencias, por evaluación del numerador en uno.
Por tanto los sitios divididos dan el certificado requerido.

**Perturbación para pesos arbitrarios.**
Numere los puntos desde cero y tome
$$
 q=2^s,\qquad D=8nq,\qquad a'_v=D a_v+q-2^v.
$$
Es la perturbación de [Secciones puras](SECCIONES_PURAS.md), §5, aumentando el factor de escala.
La masa $n'=\sum_v a'_v$ tiene una sola representación como suma de los $a'_v$.
En efecto, cualquier representación usa a lo sumo $n$ sumandos, pues cada uno supera $D$.
Sus perturbaciones suman menos de $nq$.
Al reducir módulo $D$, su suma debe valer $(s-1)q+1$.
Si hay $t$ sumandos, sus potencias de dos suman $(t-s+1)q-1$.
Luego $t\ge s$.
Combine potencias iguales hasta dejar sin repeticiones las inferiores a $2^{s-1}$.
Por el residuo deben quedar todas las inferiores una vez y $2(t-s)+1$ copias de $2^{s-1}$.
Quedan $2t-s$ sumandos, a lo sumo $t$.
Así $t=s$, sin combinaciones, y aparece cada punto una vez.

Tome un certificado sin ciclos estrictos para estos pesos.
Cada coordenada de cada sitio es suma de pesos levantados, por el §3.
Como el sitio suma $n'$, sus tres coordenadas corresponden a una partición de los puntos.
Divida cada coordenada por $D$ tomando la parte entera.
Así se recuperan las masas originales de sus tres bloques.
El sitio resultante tiene coordenadas positivas de suma $n$.

La operación preserva el numerador completo.
En cada intersección de cajas, el mínimo coordenado conmuta con la parte entera tras dividir.
Todo exponente del numerador es suma de hasta tres mínimos.
Sus perturbaciones suman menos de $3nq<D$, aunque se repitan puntos entre los tres mínimos.
Por tanto reemplazar linealmente cada $t^e$ por $t^{\lfloor e/D\rfloor}$ produce el numerador de las cajas descendidas.
No se supone que ese reemplazo respete productos arbitrarios.
Aplicado al numerador matroidal, produce exactamente el de los pesos originales.
Se obtiene así un certificado, pues la igualdad incluye el número de maximales.
La conclusión requiere existencia arriba y control de los ciclos.
No presupone que una selección arbitraria de sitios admita redondeo.

## 5. Seis puntos y un ciclo efectivo

Tome las ternas $012,034,135$ y complete las parejas restantes con rectas ordinarias.
Las ternas no comparten parejas, por lo cual definen una geometría de rango tres.
Duplique cada punto.
Tome como sitios las permutaciones de $(2,5,5)$ y $(3,3,6)$, junto con $(4,4,4)$.

Verifiquemos las cuentas a mano.
Los tres máximos de coordenada son seis.
Para cada par de coordenadas las proyecciones máximas son $(3,6),(5,5),(6,3)$.
Los ausentes mínimos con algún cero son las permutaciones de $(0,0,6)$ y $(0,3,5)$.
Para tres coordenadas positivas ordénelas como $x\le y\le z$.
Un sitio domina estrictamente si y solo si la terna cabe, con desigualdades estrictas, en uno de los tres sitios ordenados.
Esto sigue al permutar las coordenadas.
Si $x=1$, basta probar la proyección sobre las otras dos.
Si $x=2$, queda cubierto cuando $y\le2,z\le5$ o $z\le3$.
Si $x\ge3$, solo queda cubierto $(3,3,3)$.
Así los otros ausentes mínimos son las seis permutaciones de $(2,3,4)$.
En efecto, todo ausente positivo con proyecciones presentes domina alguna de ellas.

Para evitar depender de las proyecciones en el cálculo de la serie, cuente por el menor exponente $x$.
Con mínimo cero use inclusión y exclusión sobre los tres planos coordenados.
Cada plano tiene serie $P=[3][6]+t^3[2][5]+t^5[3]$, donde $[a]=1+\cdots+t^{a-1}$.
La contribución total es $3P-3[6]+1$.
Con mínimo uno, reste uno a las tres coordenadas.
En cada plano restante las proyecciones máximas dan $P'=[2][5]+t^2[2][4]+t^4[2]$.
Su contribución es $t^3(3P'-3[5]+1)$.
Con mínimo al menos dos, quedan los tres segmentos que parten de $(2,2,2)$ hasta cinco en un eje.
Agregue el cubo $\{2,3\}^3$.
Su unión aporta $t^6([2]^3+3t^2[2])$.
El total da
$$
 (1,3,6,10,15,21,25,27,21,7).
$$
Coincide con la fórmula de las tres rectas de masa seis y seis de masa cuatro.
En $b=(2,3,4)$ los lados contienen respectivamente $(2,5,5),(3,3,6),(4,4,4)$.
Las comparaciones forman un ciclo.
Por ejemplo $\lambda_1(3,3,6)=3$ numerando coordenadas desde uno.
Esa duración impar no es suma de los pesos.
Otro certificado se obtiene duplicando los sitios del simplex de grado tres sin las tres potencias puras.
Ese simplex recortado tiene serie $(1,3,6,7)$ antes de dilatar.

## 6. Control

El [programa](control_descenso_ciclico.py) y su [registro](descenso_ciclico.log) acompañan las pruebas a mano.
Se recorrieron los 33 861 conjuntos no vacíos de sitios con $3\le n\le7$.
Se verificaron 753 255 duraciones, 354 367 ausentes con lado útil y 1776 ciclos.
En esas familias se tomó el semigrupo generado por las masas de coeficiente agregado negativo.
Se verificó aparte el ejemplo de seis puntos.
También se comprobaron 351 descensos de certificados uniformes de tres a cinco puntos con pesos originales de uno a tres.
El control de esos descensos usa las cajas de tres segmentos consecutivos de [Bloques](../../continuacion-ponderada/raiz/BLOQUES.md).
Las comprobaciones finitas no intervienen en las pruebas.
