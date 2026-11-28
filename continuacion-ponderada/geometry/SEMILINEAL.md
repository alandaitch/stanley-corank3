# Una reducción exacta para todos los pesos de una simplificación fija

Sea S un espacio lineal finito de rango tres, sobre m puntos.
Para pesos enteros positivos a, escribimos N(a) para su ampliación paralela.
Sea H(a) el polinomio h de su dual.
Sea W la suma de los pesos.

**Teorema.** Para S fija, los pesos que admiten un testigo puro forman un conjunto efectivamente semilineal.
Más precisamente, restringimos al ortante positivo una unión finita efectiva de monoides afines.
Cada monoide está generado por un conjunto finito de vectores enteros no negativos.
Existe un algoritmo que decide la conjetura para todos los pesos sobre S.
El test considera cualquier ideal puro posible.

**Número de maximales.** Para cada punto p, sea \(d_p\) el número de rectas incidentes.
Para cada recta L, denotemos su peso por \(a(L)\).
El conteo de subconjuntos generadores da
\[
 (1-t)^3 H(a;t)=1-\sum_L t^{W-a(L)}
       +\sum_p(d_p-1)t^{W-a_p}-Tt^W,
 \quad T=1-m+\sum_L(|L|-1).
\]
Para comprobarlo, sumamos \((x-1)^{|A|}\) sobre todos los subconjuntos.
La suma completa vale \(x^W\).
Los subconjuntos no generadores pertenecen a una recta.
Los soportados en p aparecen \(d_p\) veces.
Al corregirlos y corregir el vacío, multiplicamos por \(t^W\), con \(x=1/t\).
Esto produce la identidad.
La constante final también resulta evaluando su numerador en \(t=1\).

El grado de H es a lo sumo \(W-3\), por la definición del vector h.
El coeficiente de \(t^W\) en el numerador determina exactamente \(h_{W-3}=T\).
Aquí \(T>0\).
Por ejemplo, equivale a \(T_{N(a)}(1,0)>0\), pues N(a) carece de lazos.
Esta positividad sigue por eliminación-contracción y vale inicialmente para la matroide vacía.
Un colazo introduce el factor uno, y un lazo anula la contribución.
Por consiguiente, cualquier testigo puro debe tener exactamente T maximales.
En grado uno hay a lo sumo tres monomios, pues el corrango es tres.
Todo testigo se escribe usando tres variables, permitiendo variables ausentes.

**Cajas.** Numeremos esos T maximales.
Sean \(X_{ig}\) sus exponentes incrementados en uno, con \(1\le g\le3\).
La pureza exige
\[
 X_{ig}\ge1,\qquad \sum_g X_{ig}=W.
\]
Los divisores de cada maximal forman una caja de anchuras \(X_{ig}\).
El numerador de la unión tiene expresión exacta por inclusión-exclusión:
\[
 U(X;t)=\sum_{\emptyset\neq I\subseteq[T]} (-1)^{|I|+1}
     \prod_{g=1}^3 \left(1-t^{\min_{i\in I}X_{ig}}\right).
\]
Proviene de intersectar las cajas coordenada a coordenada.

Inicialmente podemos permitir \(X_{ig}=0\), interpretando entonces la caja como vacía.
Si ambos numeradores coinciden, aparecen T monomios de grado \(W-3\).
Cada caja no vacía sólo aporta su esquina a ese grado.
Así, todas las cajas son no vacías y sus esquinas son distintas.
Esta observación permite usar conos cerrados.

**Firmas finitas.** Elegimos un orden de las T anchuras para cada coordenada.
Permitimos empates mediante comparaciones débiles.
En cada orden, todo mínimo de la fórmula es una variable fijada.
Expandimos la diferencia entre los dos numeradores.
Cada término tiene signo fijo y exponente lineal homogéneo en \((a,X)\).
Repetimos los términos según la magnitud entera de sus coeficientes.
La suma se anula si cada término positivo puede emparejarse con uno negativo del mismo exponente.
Una firma fija tres órdenes y uno de esos emparejamientos.
Hay finitas firmas, enumerables para cualquier S.
Cada firma define un cono racional poliédrico mediante igualdades y desigualdades homogéneas.
Añadimos las sumas de anchuras y la no negatividad de todas las variables.

**Paso a enteros.** Los puntos enteros de un cono racional no negativo forman un monoide finitamente generado.
Recordemos la prueba del lema de Gordan.
Tomamos generadores enteros de los rayos del cono.
Todo punto es una combinación real no negativa de esos generadores.
Restamos las partes enteras de los coeficientes.
Para puntos enteros, queda otro punto entero del cono, dentro de un conjunto acotado.
Sólo existen finitos restos posibles.
Los rayos y los restos suministran generadores computables.
Podemos hallar los rayos enumerando intersecciones de restricciones; el cono cero se trata aparte.

Proyectar a las coordenadas a preserva la generación finita.
Se proyectan los generadores, y sólo después se restringen los pesos a valores positivos.
Esto demuestra exactamente la descripción anunciada.
La validez para todos los pesos es una sentencia de Presburger:
para todo a positivo existe X entero satisfaciendo alguna firma.
La teoría de Presburger es decidible.
La correspondencia efectiva entre conjuntos semilineales y fórmulas de Presburger también prueba esa conclusión. [Ginsburg y Spanier, 1966](https://doi.org/10.2140/pjm.1966.16.285).

**Una cota para las dilataciones.** Si alguna dilatación entera de a admite testigo, existe una racional sobre a.
Basta dividir las anchuras por el mismo factor, conservando la firma.
La recíproca vale multiplicando por un denominador común.
Más precisamente, pongamos
\[
 D_T=\operatorname{mcm}\{1,\ldots,\lfloor 6^{3T/2}\rfloor\}.
\]
Siempre que algún múltiplo funcione, también funciona \(D_T a\).

En efecto, la fibra de la firma sobre a es un poliedro racional no vacío.
Es acotado porque todas las anchuras son no negativas y suman W por caja.
Tiene un vértice determinado por \(3T\) restricciones linealmente independientes.
Cada fila, considerando sólo las incógnitas X, contiene hasta seis coeficientes no nulos.
Sus valores son uno o menos uno.
Esto resulta restando dos exponentes, con hasta una anchura por cada coordenada.
Las restricciones restantes también cumplen la cota.
Hadamard acota cada determinante absoluto por \(6^{3T/2}\).
Por Cramer, el denominador común del vértice divide uno de esos determinantes no nulos.
Escalando por \(D_T\) resultan anchuras enteras.
Esta construcción usa una sola dilatación para todos los pesos del mismo tipo T.

**Qué falta.** No probamos que esos monoides cubran el ortante para toda S.
Tampoco demostramos que todo certificado racional admita redondeo sin dilatar.
El procedimiento exacto puede crecer rápidamente con m.

**Control.** El script `presburger.py` compara los numeradores mediante aritmética entera lineal.
Comprueba simbólicamente una familia completa de cuatro puntos y dos maximales.
En una segunda prueba obtiene anchuras directamente desde los pesos.
Como control negativo, exige una caja vacía y confirma imposibilidad.
El registro identifica la versión de Z3 utilizada.

## Decisión uniforme bajo una cota de tipo

En rango tres simple vale \(T\ge m-2\).
Empecemos por una base, con tres puntos y T igual a uno.
Agreguemos los puntos restantes de a uno.
Sea p el nuevo punto y sea d su número de rectas en la restricción aumentada.
Sobre cada recta por p, el aporte \(|L|-1\) aumenta exactamente una unidad.
Una recta ordinaria nueva también cumple esta cuenta, partiendo del aporte cero.
Las demás rectas persisten.
Como aumenta m en uno, el aumento de T vale \(d-1\ge1\).
Esto prueba la desigualdad.

Para tipo acotado por t hay hasta \(t+2\) puntos y finitas estructuras de incidencia.
Podemos enumerarlas, verificando rango tres y unicidad de recta por par.
El procedimiento anterior decide todos los pesos de todas esas estructuras.
No necesitamos fijar cotas para los pesos.
