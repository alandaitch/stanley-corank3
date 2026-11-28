# Revisión del umbral uniparamétrico

Fijemos un certificado del régimen estable, con un lado longitudinal en cada caja.
Los otros dos lados, de anchuras v y w, permanecen fijos.
La anchura longitudinal varía como \(a+W-v-w\).
La descomposición del régimen estable da los polinomios \(A=H_P\) y
\(F=H_P-(1-t)H_Q\).
Revisamos aquí la ampliación del intervalo de validez.

**Cilindros.** Prolonguemos infinitamente cada lado longitudinal.
Agrupemos las cajas por su orientación r.
Las secciones transversales forman un ideal finito \(E_r\) en dos variables.
Fuera del cubo inicial, los tres cilindros son disjuntos.
Por tanto el numerador unidimensional del ideal infinito coincide con A.
Esto también resulta reemplazando cada cola de longitud finita por una serie geométrica infinita.

En cualquier punto compartido, contemos cuántos cilindros lo contienen, menos uno.
Sea K el polinomio de esos puntos con tales multiplicidades.
Sus coeficientes son no negativos y su soporte es finito.
Entonces
\[
 A=\sum_r H_{E_r}-(1-t)K.
\]
Si K es nulo, omitamos su grado.
El mayor grado entre las contribuciones positivas nunca recibe cancelación de \(-K\).
Por ello, cada \(E_r\) tiene grado máximo a lo sumo \(W-2\).
Cada rectángulo satisface \(v+w\le W\).
Los puntos realmente compartidos tienen grado a lo sumo \(W-3\).

**Recorte.** Elijamos un nuevo peso \(a'\ge1\).
Todas las nuevas anchuras longitudinales son positivas.
En la fibra transversal \((s,t)\in E_r\), sea M su menor suma de anchuras transversalmente admisible.
Sólo se permiten rectángulos que contengan \((s,t)\).
El recorte empieza en coordenada longitudinal \(a'+W-M\).
Su grado inicial es \(a'+W+s+t-M\).
Por la definición previa de F, el menor grado recortado vale \(a'+\operatorname{ord}F\).
Los coeficientes de F cuentan fibras y son no negativos.

Si ese mínimo alcanza \(W-2\), las colas recortadas evitan todo solape.
En cada fibra se resta entonces su serie geométrica exactamente una vez.
El nuevo polinomio queda determinado por \((1-t)H=A-t^{a'}F\).
Sus cajas siguen siendo puras por la suma fija de anchuras.

**Primer grado de F.** Sean los grupos de la contracción de p en el núcleo Q.
Cada grupo con dos puntos o más es una recta de Q.
Las rectas restantes son precisamente las que no inciden en p.
Restando los numeradores de rango dos y tres, obtenemos
\[
 (1-t)^2 F=(1-t)^2H_P-(1-t)^3H_Q.
\]
Cada recta no incidente aporta \(+t^{W-w_L}\).
Los otros términos sólo aparecen en grados \(W-a_q\) o W.
Esto incluye los grupos de un solo punto.
Cada punto q pertenece a alguna recta no incidente.
Para construirla, elegimos un punto de otro grupo y lo unimos con q.
Su peso supera estrictamente \(a_q\).
Por ello el mínimo exponente es \(W-w_{\max}\), con coeficiente positivo.
Aquí \(w_{\max}\) es el máximo peso de una recta no incidente.
Dividir por \((1-t)^2\) conserva el menor grado.
Así, resulta admisible todo \(a'\ge\max(1,w_{\max}-2)\).

**Controles.** `revision_cilindros.py` verificó 150 patrones artificiales, distinguiéndolos del ejemplo matroidal.
Varios patrones generales fallan abajo del umbral correspondiente.
El uniforme ponderado del segundo ensayo utilizó efectivamente las tres orientaciones.
Sus pesos exteriores fueron 2, 3, 1 y 2.
Su máximo no incidente fue cinco, dando umbral tres.
Los recortes desde tres hasta 35 coincidieron con el cálculo directo.

`revision_estabiliza.py` verificó separadamente los límites del primer régimen y la descomposición por fibras.
