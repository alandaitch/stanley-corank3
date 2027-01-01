# Incrustación de listas en árboles de reconocimiento

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Adoptamos la regla de [Reconocimiento local](GENERADORES_LOCALES.md), §1, en rango $r\ge3$.
Un registro reparte un soporte en $r$ partes no vacías.
Reconoce los subconjuntos de su soporte que tocan las $r$ partes.
La regla exige un reconocimiento para cada conjunto generador y ninguno para los demás.

Usamos los árboles de [Particiones con una caja por maximal](PARTICION_MAXIMA.md), §2.
La raíz recibe todo el conjunto de puntos.
Cada nodo interno es un registro sobre la etiqueta recibida.
Sus $r$ hijos reciben los complementos de las partes dentro de esa etiqueta.
Las hojas carecen de registro.
Solo estudiamos las etiquetas, sin exigir la colocación geométrica de las cajas.

Trabajamos con matroides $N$ de rango $r$ donde todo conjunto de tamaño $r-1$ es independiente.
Estas matroides se denominan *paving*.
Incluyen las uniformes y toda geometría simple de rango tres.
Escriba $h(N)$ para el número requerido de maximales en la conjetura.
En la matroide uniforme $U_{r,s}$ vale $h=\binom{s-1}{r-1}$.

**Resultado candidato a mano.**
Toda lista no vacía de registros se incrusta en un árbol agregando puntos genéricos.
El reconocimiento original se conserva con todas sus multiplicidades.
Se cumple la regla en cada conjunto que use algún punto nuevo.
La diferencia entre la cantidad de registros y $h$ se conserva.

En rango tres, las pruebas locales de tamaño cuatro y cinco siguen siendo necesarias.
Esto vale incluso para árboles con exactamente $h$ nodos internos.

- En $U_{3,16}$ hay un árbol de 105 nodos internos que cumple la regla hasta tamaño cuatro.
  Falla en un conjunto de cinco elementos y en uno de seis.
- En $U_{3,14}$ hay un árbol de 78 nodos internos con solo dos fallas.
  Ambas ocurren en cuaternas.
  Una queda omitida y la otra se reconoce dos veces.

Estas construcciones no dan contraejemplos a la conjetura de Stanley.
Tampoco resuelven qué pruebas se pueden ahorrar cuando se exige la colocación de las cajas.

## 2. Incrustación con puntos exteriores

**Cuenta de maximales.**
Si $\rho$ es la función de rango de $N$, vale
$$
                 h(N)=\sum_{B:\rho(B)=r}(-1)^{|B|-r}.                       \tag{1}
$$
En efecto, reemplace cada punto por una cantidad positiva de copias paralelas.
Sea $n$ la cantidad total de copias.
En la serie $h$ del dual cada independiente $I$ aporta
$t^{|I|}(1-t)^{n-r-|I|}$.
Su complemento es un conjunto generador de la expansión.
Para el coeficiente de grado $n-r$, agrupe esos complementos por su soporte original $B$.
Cada punto usado con $w$ copias disponibles aporta
$\sum_{j=1}^w(-1)^j\binom wj=-1$.
Resulta (1).
En la uniforme, la suma alternada da $\binom{s-1}{r-1}$ por la identidad de Pascal.

Agregue un punto genérico $z$ sobre un conjunto anterior de $s$ puntos.
El rango nuevo en $D$ es
$$
               \min\{r,\rho(D\setminus\{z\})+{\bf1}_{z\in D}\}.
$$
Esto corresponde a agregar un colazo y truncar al rango original.
La hipótesis de independencia se conserva.
Todo conjunto con $z$ de tamaño al menos $r$ genera.
Por (1), el incremento de $h$ es
$$
             \sum_{j=r-1}^s(-1)^{j-r+1}\binom sj=\binom{s-1}{r-2}.            \tag{2}
$$

**Árbol uniforme auxiliar.**
En un conjunto ordenado de $s$ elementos y para $d\ge2$ construimos un árbol de aridad $d$.
Reconoce exactamente una vez cada subconjunto de tamaño al menos $d$.
No reconoce ninguno menor.
Cada sufijo de tamaño al menos $d$ aparece como etiqueta de un nodo interno.
Hay $\binom{s-1}{d-1}$ nodos internos para $s\ge1$.

Si $s<d$ basta una hoja.
Para $d=2$ divida en el primer elemento y el resto, continuando sobre el resto.
Cada subconjunto de tamaño al menos dos lo reconoce el nodo de su primer elemento.

Para $s\ge d\ge3$ sea $z$ el primer elemento y $A$ el resto.
Por inducción en $s$ use sobre $A$ el árbol de aridad $d-1$.
En cada nodo interno agregue la parte $\{z\}$.
Los hijos que conservan $z$ continúan el árbol auxiliar con $z$ agregado a sus etiquetas.
El hijo sin $z$ queda como hoja salvo en la raíz.
En la raíz, ese hijo recibe el árbol de aridad $d$ sobre $A$, también por inducción.

Los conjuntos con $z$ los deciden los nodos con esa parte unitaria.
Basta quitar $z$ y aplicar la regla del árbol de aridad $d-1$.
Los conjuntos sin $z$ quedan a cargo del otro árbol.
La raíz y este último árbol proporcionan todos los sufijos pedidos.
La cuenta resulta de sumar $\binom{s-2}{d-2}$ y $\binom{s-2}{d-1}$.

**Inserción de cada registro.**
Parta del conjunto de puntos de $N$ con una sola hoja.
Recorra la lista de registros, incluso si tiene repeticiones.
En cada paso agregue un punto genérico $z$.
Sea $A$ el conjunto de los $s$ puntos anteriores.
Sea $S\subseteq A$ el soporte del registro a insertar.

Ordene $A$ dejando $S$ como sufijo.
Use sobre $A$ el árbol uniforme auxiliar de aridad $r-1$.
Esto requiere $r\ge3$.
Como $|S|\ge r$, existe un nodo interno de etiqueta $S$.
Es único, pues dos de ellos reconocerían a $S$.

Agregue la parte $\{z\}$ en cada nodo interno del árbol auxiliar.
Proceda como antes para los hijos que conservan $z$.
Los hijos sin $z$ quedan como hojas con dos excepciones.

- En la raíz, coloque el árbol completo del paso anterior.
- En el nodo de etiqueta original $S$, coloque el registro elegido con $r$ hijos hojas.

Ambas instrucciones coinciden en un mismo puesto solo si $S=A$.
Esto solo puede ocurrir en el primer paso, cuando el árbol anterior era una hoja.
En ese caso coloque el registro en ese puesto.

Los conjuntos que contienen $z$ cumplen la regla por la construcción auxiliar y la hipótesis sobre $N$.
Sobre los puntos anteriores se conservan los reconocimientos previos y se agrega exactamente el registro elegido.
Como cada soporte elegido está en el conjunto inicial, ningún registro posterior usa puntos nuevos.
La cuenta de nodos aumenta en $\binom{s-1}{r-2}+1$.
Por (2), cada paso agrega un registro más que el incremento de $h$.
Así la diferencia final entre nodos internos y $h$ coincide con la diferencia inicial entre lista y $h$. $\square$

La restricción $r\ge3$ importa.
En un árbol binario con hojas unitarias, cada conjunto de al menos dos elementos se divide una sola vez.
Para encontrar esa división, baje mientras un solo hijo contenga al conjunto.
Si se reconocen todas las parejas, ninguna hoja puede contener dos elementos.
Por tanto, con todas las parejas reconocidas, el árbol ya reconoce cada conjunto mayor una sola vez.

## 3. El ciclo y la prueba de tamaño cinco

Para $m=4,5$ use un núcleo uniforme sobre $A=C_m\cup\{q\}$.
Numere los vértices de $C_m$ módulo $m$.
Tome un registro por cada $i$ con soporte $A\setminus\{i\}$ y partes
$$
       \{i+1\}\mid\{i+2\}\mid A\setminus\{i,i+1,i+2\}.
$$
Por cada diagonal del ciclo agregue un registro de tres partes unitarias.
Su soporte contiene los dos extremos de esa diagonal y $q$.
La cantidad de registros es
$$
                 m+\binom m2-m=\binom m2=h(U_{3,m+1}).
$$

Primero considere los subconjuntos de $C_m$.
Para $m=4$ cada terna la reconoce solo el registro del vértice omitido.
Para $m=5$ cada cuaterna la reconoce solo el registro del vértice omitido.
Para una terna en $C_5$ nombre $i,j$ a los dos vértices omitidos.
El registro de $i$ la reconoce si $j-i$ vale $3$ o $4$ módulo cinco.
El de $j$ la reconoce si $i-j$ vale $3$ o $4$.
Se cumple exactamente una de las dos condiciones.
En ambos tamaños el ciclo entero queda sin reconocimiento.

Ahora agregue $q$.
Con dos vértices del ciclo hay un único reconocimiento.
Para vértices adyacentes sirve el registro donde son las dos partes unitarias.
Para una diagonal sirve su registro propio.
Con al menos tres vértices del ciclo, agregar $q$ no cambia la respuesta.
En efecto, dentro del soporte, tocar ambas partes unitarias ya obliga a tocar la tercera.
Ningún registro de diagonal puede contener ese conjunto.

Las únicas fallas son las omisiones de $C_m$ y $A$.
Al aplicar el §2 se obtienen los siguientes árboles completos.

| $m$ | Puntos originales | Exteriores | Total de puntos | Nodos internos | Tamaños omitidos |
|---:|---:|---:|---:|---:|---|
| 4 | 5 | 6 | 11 | 45 | 4 y 5 |
| 5 | 6 | 10 | 16 | 105 | 5 y 6 |

El segundo árbol muestra que no alcanza llegar hasta las cuaternas.
Como [Reconocimiento local](GENERADORES_LOCALES.md) prueba suficiencia hasta cinco, el umbral es exacto.

## 4. Fallas solo en cuaternas

Usaremos una unión de dos árboles sobre conjuntos disjuntos $A,B$ de tamaños $a,b$.
Suponga $a,b\ge3$ y geometría uniforme.
Queremos conservar las respuestas en cada parte y reconocer exactamente cada generador mixto.

Divida $A$ binariamente hasta hojas unitarias.
Por cada división $D=D_1\sqcup D_2$ ponga el registro
$$
                         D_1\mid D_2\mid B
$$
sobre $D\cup B$.
En la raíz, el hijo sin $B$ lleva el árbol dado sobre $A$.
En las demás divisiones, el hijo sin $B$ es una hoja.
Los hijos que conservan $B$ continúan las divisiones.
Al llegar a $\{x\}\cup B$ divida $B$ binariamente usando registros $\{x\}\mid D_1\mid D_2$.
Una sola vez, para un $x$ elegido, el hijo sin $x$ de la primera división recibe el árbol sobre $B$.
Los demás hijos sin $x$ son hojas.

Todo generador mixto con al menos dos puntos de $A$ queda reconocido en la primera etapa.
El que tiene solo uno queda reconocido en la segunda.
La unicidad sigue de las divisiones binarias.
Los registros nuevos no reconocen conjuntos puros de ninguna de las dos partes.
Se agregaron
$$
           (a-1)+a(b-1)=ab-1=h(U_{3,a+b})-h(U_{3,a})-h(U_{3,b})
$$
nodos internos.

Parta ahora de dos núcleos disjuntos de cuatro puntos cada uno.

- En el primero tome las cuatro ternas con partes unitarias.
  Solo se omite la cuaterna y sobra un registro respecto de $h(U_{3,4})=3$.
- En el segundo numere los puntos de uno a cuatro.
  Use los registros $1\mid2\mid34$ y $3\mid4\mid12$ sobre el soporte completo.
  Cada terna se reconoce una sola vez y la cuaterna se reconoce dos veces.
  Falta un registro respecto de $h(U_{3,4})$.

El §2 con cuatro y dos exteriores da árboles sobre ocho y seis puntos.
Tienen 22 y 9 nodos internos respectivamente.
La unión agrega 47 nodos y da $22+9+47=78=h(U_{3,14})$.
Solo falla la regla en las dos cuaternas originales.
Por tanto ni siquiera comprobar todos los demás tamaños sustituye la prueba de cuaternas.

## 5. Control

El [programa](control_incrustacion_generadores.py) construye los tres árboles completos.
También controla la inserción de tres registros para cada rango de tres a seis.
En cada caso usa un núcleo de $r+2$ puntos, un soporte total y dos soportes propios.
Verifica las particiones, las etiquetas de todos los hijos y los reconocimientos de cada subconjunto.
El [registro](incrustacion_generadores.log) incluye las listas exactas de fallas.
Las comprobaciones no intervienen en las pruebas a mano.
