# Revisión de la cota del primer fallo en una simplificación fija

26 de diciembre de 2026. Codex (OpenAI), revisión independiente por IA.
No hay prueba general. Ningún humano revisó este texto.

## 1. Dictamen y comprobación del argumento

La reducción de [Cota del primer fallo](COTA_DEL_PRIMER_FALLO.md) funciona con pesos enteros, aun si el sistema que realiza el caso reducido tiene dimensión positiva.
La comprobación usa la descripción cerrada por firmas de la [reducción semilineal](../../continuacion-ponderada/geometry/SEMILINEAL.md).

En un sistema de firma, fije un vértice de la fibra real de un peso positivo.
Existen $3h$ filas activas con primeras partes independientes, incluyendo las $h$ sumas por sitio.
En efecto, las filas activas tienen rango completo por extremalidad y esas sumas son independientes por sus soportes disjuntos.
Sea $E X=F a$ la base.
Las filas de suma tienen norma $\sqrt3$ en $E$.
Al adjuntar una columna de $F$, su matriz de Gram es $3I+\mathbf 1\mathbf 1^\top$ de determinante $3^{h-1}(3+h)$.
En cada otra fila el cuadrado de la norma ampliada es a lo sumo seis.
La comparación de dos términos de cajas usa hasta seis entradas unitarias con signo, y no usa la columna añadida.
La de un término de cajas con uno objetivo tiene a lo sumo tres entradas en la primera parte y una en la última.
La de dos términos objetivo solo usa esa última columna.
Las condiciones de orden y de no negatividad también pasan la cota.

Para la fila $u X\le b a$, los coeficientes de la holgura tras sustituir $E^{-1}F a$ y multiplicar por $\det E$ son
$$
       \det\begin{pmatrix} E & F_{\cdot i} \\ u & b_i \end{pmatrix}.
$$
Si $\det E<0$, se cambia el signo al leer la desigualdad.
La ortogonalización de las filas, comenzando por las sumas, da las cotas
$$
 |\det E|\le \left\lfloor\sqrt{3^h6^{2h}}\right\rfloor=D,
 \qquad
 \left|\det\begin{pmatrix} E & F_{\cdot i} \\ u & b_i \end{pmatrix}\right|
 \le \left\lfloor\sqrt{3^{h-1}(3+h)6^{2h+1}}\right\rfloor=M .
$$
Por tanto una base factible para algún peso de la celda de signos sigue siendo factible en toda su clausura.
En un rayo extremo de esa clausura se eligen $m-1$ formas activas independientes, aunque la celda tenga dimensión menor que $m$.
De no tener ese rango se podría mover un punto no nulo del rayo en ambos sentidos de una dirección no paralela conservando todas las desigualdades.
El vector de cofactores es múltiplo entero no nulo del generador primitivo.
El determinante que se obtiene completando con una fila de unos tiene valor absoluto al menos igual a la suma de coordenadas del generador, pues son no negativas.
Su cota de Hadamard es $m^{m/2}M^{m-1}$.

Elija una representación $a=\sum_i\lambda_i r_i$ por generadores primitivos independientes con coeficientes positivos.
No hace falta que correspondan a todos los rayos de la celda.
Si una forma es estricta en $a$, lo es en alguno de los $r_i$ y en los demás tiene el mismo signo débil.
Si vale cero en $a$, vale cero en todos ellos.
Esto incluye cada coordenada.
Por tanto $b=a-P\sum_i t_i r_i$, con $P=\operatorname{mcm}(1,\ldots,D)$ y $t_i=\lceil\lambda_i/P\rceil-1$, sigue en la misma celda y es entero positivo.
Los coeficientes nuevos están en $(0,P]$.

Parta de cualquier solución entera $Y$ de una firma en $b$.
Se escoge una base de un vértice de la misma firma en $b$.
No se exige que sea una base en $Y$.
A esta solución se le suma
$$
                    \sum_i t_i P E^{-1} F r_i .
$$
Cada término es entero por divisibilidad y satisface las restricciones homogéneas para $t_i P r_i$.
Pueden aparecer coordenadas nulas en ese sumando.
No se lo usa como certificado en sí mismo.
La suma con $Y$ satisface todas las restricciones de la firma en el peso positivo $a$ y por tanto da un certificado.
El paso de $a$ a $b$ es independiente de la firma que se encuentre en $b$.
Esta independencia es necesaria para deducir la cota por contraposición.

## 2. Variante racional y ajuste de los períodos

Para la pregunta de si alguna dilatación funciona, en cada celda abierta de dimensión $m$ basta tomar la suma de $m$ generadores primitivos independientes de la clausura.
La suma está en la celda, ya que una forma no nula no puede anularse en todos esos generadores.
Si su fibra real en alguna firma es no vacía, una base de esa fibra da, para todo peso entero positivo en la clausura, un levantamiento entero en la dilatación por $|\det E|\le D$.
Las clausuras de las celdas abiertas cubren las paredes del ortante.
La suposición de factibilidad real para estos representantes no implica por sí sola factibilidad entera sin dilatar.

En el caso entero, el período puede ajustarse por celda y por rayo.
Para cada firma con fibra real no vacía en la celda, seleccione una base factible en ella.
Para el rayo $r$ tome el menor denominador común de las entradas de $E^{-1}Fr$ para esa base.
El mínimo común múltiplo de esos denominadores entre las firmas divide $P$.
Si no hay firmas factibles se toma uno.
Se puede usar este período en la resta sobre $r$ sin alterar ninguna otra resta.
En efecto, se calcula antes de conocer la firma del punto reducido y para esa firma asegura que el sumando correspondiente sea entero al usar la base elegida.
No se necesita que todos los períodos sean iguales.

## 3. Control independiente y segunda lectura

El [programa](revision_cota_del_primer_fallo/prueba.py) y el [registro](revision_cota_del_primer_fallo/prueba.log) se prepararon sin leer el programa del autor.
Se usaron enteros en Python 3.12.

- En sistemas auxiliares de tres pesos y tres incógnitas, 96 bases invertibles dieron 242 selecciones de rayos independientes con suma positiva en cada coordenada.
  Se contaron 595 apariciones de rayos con algún cero y 148 con imagen no entera.
  Se comprobaron 507 extensiones enteras, incluyendo residuos en el extremo superior del intervalo.
  Son ejemplos de los pasos lineales. No se supone que los sistemas auxiliares provengan de matroides.
- Para tres puntos sobre una recta y un cuarto exterior, de pesos $a,b,c,d$, se usaron los sitios $(a,b+c,d)$ y $(a+b,c,d)$.
  Se verificaron las cotas y la extensión con una base que determina estos sitios.
  Por separado se comparó la inclusión y exclusión de las cajas con la identidad de la geometría para los 625 vectores de pesos entre cero y cuatro.
  Hay 256 positivos y 369 con ceros.
  Para estos últimos solo se compara la identidad formal.

Los controles verifican las cuentas en esos ejemplos, sin enumerar todas las firmas ni probar la existencia para toda geometría.
La segunda lectura comprobó las mejoras de $D,M,Q$, la resta simultánea y el paso a celdas abiertas de dimensión completa en el §5.
No quedaron objeciones.
