# Una obstrucción de dos pesos a las esquinas de la sección

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.** No hay prueba general.

## 1. Una condición necesaria

Sea $T$ una restricción de rango tres, con pesos positivos de suma $A$. Sea

$$\delta=A-\max_{L}w(L),$$

con máximo sobre sus rectas, incluidas las de dos puntos. En un ideal de orden en tres variables con la serie del dual de la expansión de $T$, toda caja contenida tiene al menos una anchura menor o igual a $\delta$.

**Prueba.** Sobre el conjunto expandido $E$ de $A$ copias, la fórmula del polinomio $h$ del dual es

$$
 \sum_{U\subseteq E\ \text{generador}}
 v^{A-|U|}(1-v)^{|U|-3}.
$$

En efecto los complementos de los generadores son los independientes del dual. Si sumamos sobre todos los subconjuntos se obtiene $(1-v)^{-3}$ como serie formal. Los subconjuntos no generadores de mayor tamaño tienen $A-\delta$ elementos, pues su soporte está contenido en una recta. Cada uno aporta una unidad al coeficiente de $v^\delta$ y los demás no generadores no aportan en ese grado. Por tanto el coeficiente buscado es estrictamente menor que $\binom{\delta+2}2$. Una caja de tres anchuras mayores que $\delta$ ya contendría todos los monomios de ese grado. $\square$

Con la notación de [Aristas en la sección, §2](ARISTAS_EN_LA_SECCION.md), se deduce que (2) exige

$$\min(S_i,P_{i-1},a_{i-1})\le\delta\qquad(i-1,i\in I).$$

El argumento solo usa el cierre por divisores. No depende de cómo se construya el ideal de los centros ni de la proyección (1).

## 2. Cinco centros en un camino

Sean los centros, en orden de camino,

$$p,\ r,\ q,\ s,\ t,$$

de pesos $H,1,H,1,H$. En $T$ la única recta no ordinaria es $pqt$. Tomemos una base $Q=\{u,v\}$ con pesos uno y las cuatro ternas mixtas

$$pru,\quad rqv,\quad qsu,\quad stv.$$

No hay pares repetidos. Se obtiene una simplificación de rango tres tomando como bases todas las ternas salvo estas cuatro y $pqt$. La base $Q$ tiene rango inferior a tres y también se puede agregar un punto libre de peso uno para hacerla uniforme de rango tres. Los pesos de las marcas son constantes y todos los centros alcanzan el umbral. No hay ternas mixtas de un centro.

Para hacer consecutivos todos los pares indicados solo están disponibles los dos sentidos del camino. Ambos dan el mismo orden de pesos. Incluso si se asignan de nuevo las cuatro aristas atendiendo solo a sus pesos, en una lista de cinco centros se necesitan las cuatro vecindades y en cada una deben alternar ambos pesos. Con tres pesados y dos livianos la sucesión sigue siendo la misma.

Aquí $A=3H+2$, $\delta=2$ y la condición (2) con $i=4$ exige una caja de anchuras

$$(H+1,H+1,H).$$

Por tanto **para todo $H\ge3$ es imposible la condición (2)**. En grado dos la serie tiene solo cinco monomios, mientras que la esquina exigiría seis. Con $H\ge5$ se detecta también por volumen. La caja pide $H(H+1)^2$ monomios y la serie completa en 1 vale $6H^2+3H$, contando las bases distintas de $pqt$.

## 3. El umbral en este ejemplo

Para $H=2$ las condiciones (1) y (2) sí se alcanzan. Tomamos las cajas de anchuras

$$(5,2,1),\quad(3,3,2),\quad(2,5,1),\quad(1,5,2),\quad(5,1,2).$$

Las tres primeras son las esquinas de (2) y la proyección de las últimas ya está en la de aquellas. Las alturas respectivas de la proyección en las franjas de $i=5,4,3,2,1$ son $5,3,2,0,0$, que son las cotas exactas de (1). Todas las anchuras suman ocho por caja. La sección $z=0$ tiene recuentos por grado $1,2,3,4,5,2$ y la de $z=1$ tiene, en sus dos coordenadas, $1,2,3,4,3$. La suma de estas secciones con el desplazamiento de la segunda da $1,3,5,7,9,5$. El uniforme de los mismos pesos tiene recuentos $1,3,6,10,12,6$ por la fórmula de soportes. Al restar $v^2(1+v)^3$ por la única terna interna se obtiene precisamente la serie de las cajas.

El resultado negativo para $H\ge3$ se refiere únicamente al criterio de la sección con los dos ideales separados. No refuta la conjetura de Stanley ni descarta otros modos de recibir las aristas.


[Revisión independiente](REVISION_INTERVALOS_SECCION.md).
