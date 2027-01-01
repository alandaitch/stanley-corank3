# Firmas por filas para insertar varios rayos desde la capa superior

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Construcción y criterio

Partimos de [Inserción por tres sectores](SECTORES_RADIALES.md) y de [Inserción con varios centros](SECTORES_MULTIPLES.md).
Aquí se elige una firma en una sola capa, incluso si hay varios rayos.
No se exige que esa firma provenga de sectores monótonos de todo el ortante.

Sea $G$ un certificado previo para el dual de una geometría ponderada de rango tres de masa $D$.
Su grado es $d=D-3$.
Primero se inserta un punto de peso uno.
El §4 trata la ampliación a todo peso positivo.
Sean $r_1,\ldots,r_m$ las masas de los rayos por el punto nuevo, con $m\ge2$ y suma $D$.
Use exponentes no negativos en tres variables, $\Delta_l$ para la capa de grado $l$ y $F_l=\Delta_l\setminus G$ para $0\le l\le d$.
Los vectores unitarios son $e_i$, con $i\in\{x,y,z\}$.

Para cada $j$ con $r_j\ge2$ elija $\alpha^j$ de grado $D-r_j$ fuera de $G$.
Si $r_j=2$, este grado es $d+1$ y la ausencia es automática.
Llame $C^j$ al conjunto de múltiplos de $\alpha^j$.
Exija que estos conjuntos sean disjuntos hasta el grado $d+1$ inclusive.
Equivalentemente, cada máximo coordenada a coordenada de dos centros distintos, correspondientes a índices distintos, debe tener grado superior a $d+1$.
Se prohíben centros repetidos para índices distintos.
Escriba $C=\bigcup_j C^j$, $C_l=C\cap\Delta_l$ y llame exteriores a las posiciones ajenas a $C$.

**Firma.**
En todos los puntos exteriores de $\Delta_d$, presentes o ausentes, elija un color $i(t)$ entre los tres ejes.
Se piden estas condiciones.

1. Si $t$ tiene color $i$, entonces $t+e_i$ es exterior.
   Todo exterior $u$ del mismo grado con $u_j\le t_j$ para $j\ne i$ debe tener también color $i$.
2. Para cada exterior $u\in F_{d-1}$ los sucesores inmediatos exteriores tienen todos el mismo color.
   Llámelo $i(u)$.
   En $d=0$ esta prueba es vacía.

Forme el conjunto
$$
         K=C_{d+1}\ \cup\
             \{t+e_{i(t)}:t\in F_d\setminus C\}.                         \tag{1}
$$
Tome como ideal $J$ los divisores de $\Delta_{d+1}\setminus K$.

**Teorema candidato a mano.**
Bajo las condiciones 1 y 2, $J$ da la serie pedida exactamente cuando la cuenta de grado $d$ es la pedida.
Esto equivale a la prueba local siguiente.

3. Para cada exterior $v\in\Delta_d$ con sus tres sucesores en $K$, se tiene
$$
                    v=u+e_{i(u)}\quad
                    \text{para algún }u\in F_{d-1}\setminus C.           \tag{2}
$$

Si la prueba se cumple, el procedimiento da un paso tropical.
Para los centros fijados, la existencia de una firma que cumpla las tres pruebas se decide en tiempo polinómico en $D$.
No se afirma que todos los pasos tropicales provengan de esta construcción.

## 2. Herencia del color

**Disjunción.**
Todo exterior de grado $l<d$ tiene al menos dos sucesores exteriores.
Si dos sucesores pertenecieran al mismo $C^p$, el mínimo de ambos pertenecería a $C^p$.
Ese mínimo es el punto de partida.
Si pertenecieran a conjuntos distintos, su máximo daría una intersección en grado $l+2\le d+1$.

**Herencia.**
Para $0\le l<d$ cada $u\in F_l\setminus C$ tiene un color bien definido, común a todos sus sucesores exteriores.
En efecto, esos sucesores son ausentes.
Para $l=d-1$ se usa la condición 2.
Siga por inducción descendente y tome dos sucesores exteriores $u+e_i,u+e_j$ con $i\ne j$.
Si $u+e_i+e_j$ es exterior, su color iguala los dos.
En otro caso pertenece a algún $C^p$.
Quedan por debajo de $\alpha^p$ tanto la coordenada $i$ de $u$ como la $j$, pues los dos sucesores considerados son exteriores.
Para el tercer eje $k$, ninguno de
$$
                u+e_k,\quad u+e_i+e_k,\quad u+e_j+e_k
$$
está en $C^p$.
Tampoco puede estar en otro cono, pues habría intersección en $u+e_i+e_j+e_k$, de grado $l+3\le d+1$.
Esos sucesores comunes a través del eje $k$ igualan los dos colores.

**No entrada.**
Cada $u\in F_l\setminus C$ de color $i$ cumple $u+e_i\notin C$.
En $l=d$ es una hipótesis.
En grados menores, si fallara, cualquier sucesor exterior heredaría el mismo fallo porque $C$ es cerrado por múltiplos.
Esto contradice la inducción descendente.

**Separación.**
Para dos ausentes exteriores de un mismo grado $l$, sean $u,v$ sus posiciones e $i,j$ sus colores distintos.
Entonces
$$
                       u_i>v_i\quad\text{o}\quad v_j>u_j.                \tag{3}
$$
En grado $d$ vale incluso para dos puntos exteriores cualesquiera.
Si fallaran las dos desigualdades, la comparación en el tercer eje pondría a uno en el cono monótono del otro, contradiciendo la condición 1.
En grados menores hay un eje común por el que ambos tienen sucesor exterior, pues cada uno tiene al menos dos.
Subir ambos por ese eje conserva las comparaciones y los colores.
Vale (3) por inducción.

En particular las imágenes $u+e_{i(u)}$ son distintas para distintos ausentes exteriores del mismo grado.
Para colores distintos, una coordenada difiere por al menos dos unidades entre las imágenes.
Así dos imágenes vecinas por una transferencia unitaria tienen el mismo color de origen.

## 3. Ausencias y prueba local

Ponga $F_{-1}=\varnothing$.
Para cada $0\le l\le d+1$ defina
$$
              K_l=C_l\ \cup\ \{u+e_{i(u)}:u\in F_{l-1}\setminus C\}.    \tag{4}
$$
La unión es disjunta por no entrada.
En particular $K_{d+1}=K$.

**Cuentas.**
La inserción exige la serie $tH_G+R$, donde $R$ es la serie de rango dos de los rayos por el punto agregado.
Por [Extensión por estados](../../avances-2026-11-29/extension/RESULTADO.md), lema 3.1, en grado $l\le d+1$ tiene coeficiente
$$
          R_l=l+1-\sum_j (l+1-D+r_j)_+,\qquad x_+=\max(x,0).
$$
El término de un rayo de masa uno es cero en estos grados.
Por la disjunción, la suma restada es $|C_l|-|C_{l-1}|$, usando $C_{-1}=\varnothing$.
El número requerido de ausencias es
$$
        |F_{l-1}|+l+1-R_l=|F_{l-1}\setminus C|+|C_l|=|K_l|.
$$
En particular quedan máximos en grado $d+1$, por la contribución de $G$.

**Cierre de las ausencias previstas.**
Para $0\le l\le d$ todos los sucesores de $K_l$ pertenecen a $K_{l+1}$.
Esto es inmediato sobre $C$.
Para $u\in F_{l-1}\setminus C$ con color $i$, tome $u+e_i+e_j$ exterior.
Entonces $u+e_j$ también es exterior y tiene color $i$ por herencia.
Su imagen es el punto pedido.

**Inversión por debajo del grado $d$.**
Sea $v$ exterior de grado $0\le l<d$ con sus tres sucesores en $K_{l+1}$.
Los sucesores exteriores son al menos dos.
Son imágenes por (4) y tienen el mismo color de origen $i$ porque son vecinos.
Elija $j\ne i$ con $v+e_j$ exterior.
Por la forma de la imagen se cumple $v_i>0$.
Así $l\ge1$ y podemos poner $u=v-e_i$.
Para cada $k$ con $v+e_k$ exterior se tiene $u+e_k\in F_l\setminus C$ de color $i$.

Veamos que si $v+e_k\in C^p$, entonces $u+e_k$ también es central.
Si fuese exterior, le faltaría una unidad en el eje $i$ para pertenecer a $C^p$.
Como $j\ne i$, también $u+e_k+e_j$ quedaría fuera de $C^p$.
No podría pertenecer a otro cono, por disjunción en $v+e_k+e_j$, de grado $l+2\le d+1$.
Así $u+e_j+e_k$ sería un sucesor exterior del ausente $u+e_j$ y tendría su color $i$.
Pero al subir por $i$ entraría en $C^p$, contradicción.

Todos los sucesores de $u$ faltan en $G$, sea por estar en $C$, sea por la forma de las imágenes.
La pureza de $G$ implica $u\in F_{l-1}$.
Como $v$ es exterior, $u$ también lo es y hereda el color $i$.
Queda $v\in K_l$.

**Conclusión.**
En grado $d$ las ausencias reales de $J$ contienen a $K_d$ por cierre.
La igualdad de las cuentas equivale a que no haya ausencias adicionales, que es exactamente (2).
Con esa igualdad, la inversión y el cierre prueban por inducción descendente que las ausencias reales son $K_l$ en todo grado.
Esto da el criterio.

Cada cara previa $t\in G\cap\Delta_d$ se mueve a $t+e_{i(t)}$.
Por la condición 1 y (3) esa imagen queda fuera de $K$.
Los demás máximos de $J$ cumplen la regla de la recta.
En efecto, una infracción para $t$ de color $i$ exigiría un máximo $v$ con $v_i>t_i$ y $v_j\le t_j$ para $j\ne i$.
El punto $v-e_i$ es exterior porque $v$ lo es.
Por monotonía tiene color $i$.
No puede ser un ausente ya que $v\notin K$.
Así $v$ sería una imagen previa y no un agregado.
La firma restringida a las caras da el paso tropical.

## 4. Ampliación a todo peso con una capa más

Suponga satisfechas las tres condiciones.
Sea $T'=\Delta_{d+1}\setminus K$.
Elija ahora un color $i(t)$ para cada $t\in T'$ con esta regla.

4. Si $t\in T'$ tiene color $i$, entonces para cada $j\ne i$ con $t_j>0$ el predecesor $t-e_j$ tiene color $i$.

Esos predecesores son exteriores y ya están coloreados.
Para $k\ge1$ llame $J[k]$ al ideal generado por
$$
                         \{t+k e_{i(t)}: t\in T'\}.                     \tag{5}
$$

**Criterio candidato a mano.**
Con esas etiquetas, para cualquier $k\ge1$ fijo, $J[k]$ certifica la inserción de peso $k+1$ si y solo si se cumple la prueba siguiente.

5. Cada $v\in F_d\cap J$ tiene algún sucesor en $T'$ de su mismo color.

Las pruebas 4 y 5 solo usan las capas $d$ y $d+1$.
No se afirma la necesidad de la regla 4 para formas distintas de elegir los desplazamientos.

### Colores en el ideal

Para probar el criterio, complete la firma hacia abajo en los exteriores.
Al bajar desde una capa de grado $l+1\le d$ a un exterior $v$ de grado $l$, busque algún sucesor exterior $v+e_j$ de color $i\ne j$.
Si existe asigne $i$ a $v$.
Si no, elija cualquier sucesor exterior $v+e_i$ y asigne $i$.
En este último caso el sucesor tiene color $i$ por construcción.

Comprobemos por inducción que se conservan la monotonía y la no entrada.
En el primer caso el color impuesto es único.
Si $v+e_j$ tiene color $i\ne j$, un segundo sucesor $v+e_h$ con color distinto $k\ne h$ contradiría (3).
En efecto,
$$
          (v+e_j)_i=v_i\le(v+e_h)_i,\qquad
          (v+e_h)_k=v_k\le(v+e_j)_k.
$$
Además $v+e_i$ es exterior, pues si fuera central lo sería también $v+e_j+e_i$, contra la no entrada del sucesor elegido.
El color de $v+e_i$ tiene que ser $i$, por unicidad del impuesto.

En ambos casos, desde $v$ de color $i$ se conserva el color al subir por $i$.
Para transferir una unidad del eje $j\ne i$ al $i$, suba primero por $i$ y después baje por $j$.
El punto obtenido es exterior por divisibilidad y hereda el color $i$.
Estas transferencias generan todos los puntos del mismo grado con las dos coordenadas ajenas a $i$ no mayores que las de $v$.
Así se obtiene la monotonía en la capa nueva y con ella (3) para todos sus exteriores, como en el §2.
El procedimiento respeta también los colores heredados de los ausentes, pues para cada uno había al menos dos sucesores exteriores de su mismo color.

Al restringir las etiquetas a $J$, cada color se conserva dentro de $J$ al subir por su eje o bajar por otro.
En el paso al grado $d+1$ el descenso es la regla 4 y la subida se deduce de ella.
En efecto, si $v$ tiene color $i$ pero $v+e_i\in T'$ tiene un color distinto, bajar por $i$ impondría ese color a $v$.

### Extremos y serie

Llame terminal a cada $u\in J$ con $u+e_{i(u)}\notin J$.
Son exactamente los elementos de $J\setminus G$.

- Si $u\in G$, su imagen es exterior y no coincide con la de ningún ausente por la separación de colores en esa capa.
  Por (4) pertenece a $J$.
- Si $u\in F_l\cap J$ con $l\le d$, su imagen falta en $J$ por (4).
  Los puntos de $T'$ son terminales por el grado.

Los puntos
$$
           u+a e_{i(u)},\qquad u\in J\setminus G,\quad 1\le a\le k      \tag{6}
$$
están fuera de $J$ y son distintos.
Para terminales del mismo color se usan líneas distintas, pues en cada línea solo su último punto en $J$ puede ser terminal por ese eje.
Si $u,v$ tienen colores distintos $i,j$, no pueden cumplirse $u_i\le v_i$ y $v_j\le u_j$.
En tal caso bajar hasta el mínimo coordenada a coordenada conservaría ambos colores.
Una coincidencia en (6) exigiría precisamente esas desigualdades.

Se tiene $J\subseteq J[k]$.
Cada punto de $J[k]\setminus J$ aparece en (6).
En efecto, sea $p\le t+k e_i$ con $t\in T'$ de color $i$, y $p\notin J$.
Debe ser $p_i>t_i$.
En la línea de $p$ paralela al eje $i$, el punto de coordenada $i$ igual a $t_i$ pertenece a $J$ y lleva el color $i$, por descenso desde $t$.
Avance hasta el último punto $u$ de $J$ en esa línea.
Conserva el color $i$ y es terminal.
Se tiene $1\le p_i-u_i\le k$.

Si se cumple la prueba 5, cada terminal $u$ es dominado por un $t\in T'$ de su color $i$.
Para $u$ de grado inferior a $d$, elija un múltiplo de grado $d$ en $J$, usando la pureza.
Este sigue siendo ausente en $G$ y por herencia tiene el color de $u$.
Aplique ahora la prueba 5.
En grado $d$ se aplica directamente y en $T'$ se toma el mismo punto.
Necesariamente $t_i=u_i$, ya que $u+e_i\notin J$.
Así se realizan todos los puntos de (6) en $J[k]$.

Si falla la prueba 5 en $v$ de color $i$, entonces $v+k e_i\notin J[k]$.
De lo contrario habría un $t\in T'$ de color $j$ con $t+k e_j\ge v+k e_i$.
Si $j\ne i$ se tendría $v_i<t_i$ y $t_j<v_j$, pues $v+e_i\notin J$.
Esto es imposible por el argumento del mínimo.
Si $j=i$, entonces $t\ge v$ sería un sucesor de su color, también imposible.

En consecuencia la serie máxima permitida por (6) se alcanza exactamente bajo la prueba 5.
Con $[a]=1+t+\cdots+t^{a-1}$ es
$$
 H_J+(t+\cdots+t^k)(H_J-H_G)
     =t^{k+1}H_G+[k+1]R.
$$
Esta es la serie pedida por la inserción con pesos.
Si falta algún punto de (6) hay déficit en algún coeficiente.
Queda demostrado el criterio.

## 5. Decisión por filas

Se fijan los centros.
La primera decisión exige solo las condiciones 1 a 3.
La segunda exige simultáneamente 1 a 5.
En ambos casos basta tiempo polinómico en $D$, que mide la masa y puede superar la longitud binaria de la entrada.

**Filas candidatas.**
En $\Delta_d$ tome una fila de $z$ constante y recórrala por $x$ creciente.
Las posiciones exteriores llevan en ese orden un prefijo de $y$, un tramo de $z$ y un sufijo de $x$, pudiendo ser vacíos.
En efecto, desde un punto de color $x$ se conserva ese color a su derecha por monotonía.
Para $y$ se conserva a la izquierda.
Por tanto hay $O(D^2)$ opciones por fila.

**Opciones de la capa superior.**
Para la segunda decisión, se pueden elegir los colores de $T'$ a partir de la fila correspondiente de $\Delta_d$, la fila anterior y tres bits globales.

En efecto, en cada $t\in T'$ forme la lista de colores permitidos por la regla 4.
Descarte la firma si alguna lista queda vacía.
En un vértice $t$ del triángulo hay un solo predecesor.
Se puede asignar su color porque así se cumple la regla 4 y se atiende la única posible demanda de la prueba 5.

Fuera de los vértices, dos opciones distintas $i,j$ exigen que la tercera coordenada sea cero.
De ser positiva, al bajar por ese eje se exigirían los dos colores a la vez.
Como $t_i,t_j>0$, las dos opciones requieren además
$$
               i(t-e_i)=j,\qquad i(t-e_j)=i .
$$
Es un cambio de $j$ a $i$ entre dos posiciones consecutivas del lado de $\Delta_d$, recorrido por coordenada $i$ creciente.
No hay una tercera opción.
En todo el lado puede haber a lo sumo un cambio como ese, pues el color $i$ se conserva en los exteriores restantes.
Por eso basta fijar un bit por lado para resolver las posibles ambigüedades.
Estas afirmaciones solo se necesitan para firmas que pasen las condiciones anteriores.

**Pruebas en tres filas.**
La pertenencia de cualquier punto de grado $d+1$ a $K$ se calcula por (1) con sus predecesores inmediatos.
Cuando se pide inflar, las listas anteriores usan los mismos predecesores.

- La monotonía de la condición 1 se comprueba en transferencias unitarias.
  Desde un exterior de color $i$, la no entrada garantiza que cada transferencia hacia $i$ queda fuera de $C$, pues divide al punto después de subir por $i$.
  Iterando se alcanza todo el cono de la condición 1.
- En grado $d-1$ la condición 2 usa los sucesores inmediatos.
- En $v$ de grado $d$ la condición 3 usa sus sucesores y los posibles predecesores $u=v-e_i$ con sus correspondientes sucesores.
  Por (1) todas las etiquetas necesarias están entre los niveles $v_z-1$ y $v_z+1$.
- La regla 4 usa predecesores inmediatos.
  La prueba 5 usa la pertenencia de $v\in F_d$ a $J$, decidida por sus sucesores, y las etiquetas de esos sucesores cuando están en $T'$.

Así cada prueba centrada en un nivel usa solo ese nivel y sus dos vecinos.
Añada filas vacías en los extremos, incluyendo el nivel $d+1$ para las pruebas de $T'$.
Para cada elección de los bits guarde las parejas consecutivas alcanzables de filas.
Al agregar la siguiente fila, compruebe todas las condiciones centradas en la intermedia y guarde las dos últimas si tienen éxito.
Por inducción se retienen exactamente las parejas que se pueden completar hacia atrás con todas las pruebas ya decididas satisfechas.
En el extremo final quedan comprobadas todas las condiciones.
Guardar un predecesor por estado permite reconstruir una firma.

La enumeración directa de ternas de filas, con $O(D)$ posiciones por fila y $O(D)$ niveles, da una cota de $O(D^8)$ operaciones para cualquiera de las dos decisiones.
Se puede precalcular la pertenencia a $C$ y $G$ en los grados usados.
Esta cota expresa la decisión polinómica, sin pretensión de optimalidad.
No se incluyó la búsqueda de los centros.

## 6. Separación de todos los máximos por diferencias

Hay un estado en el que las condiciones 1 a 5 admiten solución y ninguna solución puede elegir los colores de grado $d$ por una regla
$$
                    i(v)=\arg\max_j (v_j+\delta_j)                    \tag{7}
$$
con constantes reales arbitrarias y una prioridad fija.
Incluso se permite que los colores de $T'$ se elijan libremente sujetos a las reglas 4 y 5.

**Estado.**
Use once puntos numerados de cero a diez, de peso uno.
Las únicas rectas largas son
$$
       \{0,1,2,3,4\},\quad \{0,5,6,7\},\quad
       \{1,5,8,9\},\quad \{2,6,8,10\}.
$$
Las intersecciones son de a lo sumo un punto y se completan las parejas restantes con rectas ordinarias.
Agregue el punto nuevo sobre la primera recta.
Aquí $D=11$, $d=8$ y las masas de los rayos son cinco y seis unos.

Ponga $\alpha=(2,2,2)$ y use su cono $C$.
En grado ocho quite todos los múltiplos de $\alpha$, las seis permutaciones de $(4,3,1)$ y las tres potencias puras.
Los divisores de las caras restantes forman $G$.
En grado siete faltan el cono y las tres permutaciones $\gamma$ de $(3,3,1)$.
En efecto, fuera del cono cada ausente de grado siete requiere al menos dos sucesores exteriores ausentes.
Las únicas parejas vecinas de esos ausentes de grado ocho son las dos permutaciones con cada ubicación fija del uno.
Sus mínimos son las $\gamma$, y su tercer sucesor es central.
En grado seis solo falta $\alpha$, pues las $\gamma$ no son vecinas entre sí.
Los grados menores están completos.
Así la serie tiene coeficientes
$$
                        (1,3,6,10,15,21,27,30,30).
$$
Es la requerida por las rectas, por el numerador de [Abanicos](ABANICOS_FERRERS.md), §5.
El centro $\alpha$ es forzoso por ser el único ausente de grado seis.

**Una solución.**
En ambas capas pinte de $x$ cuando la primera coordenada sea al menos dos y de $y$ en otro caso.
Las reglas 1 y 4 son inmediatas.
Para cada $\gamma$, escriba los ejes como $i,j,k$, donde $k$ es la posición del uno y $i$ es el primero de los otros dos en el orden $x,y,z$.
Así, en este orden de ejes las posiciones exteriores sobre $\gamma$ son
$$
                            p=(4,3,1),\qquad v=(3,4,1).
$$
Ambas tienen color $i$.
Se cumple la condición 2 y $p$ es la imagen de $\gamma$.

Cada $v$ tiene sucesor $(3,5,1)$ en $T'$ de color $i$.
En efecto, ese sucesor no está en el cono ni es imagen de un ausente en (1).
Cada potencia pura tiene también un sucesor de su color en $T'$.
Sirven $(8,1,0),(0,8,1),(0,0,9)$ en el orden original $x,y,z$ para las potencias de $x,y,z$, respectivamente.
Esto verifica las condiciones 3 y 5, pues las caras antiguas tienen su imagen en $T'$ y las únicas ausencias exteriores antiguas restantes son los tres puntos $p$.
Sirve cualquier peso positivo.

**Imposibilidad con (7).**
En las comparaciones finitas del grado ocho absorba el desempate en una perturbación pequeña de las constantes.
Puede suponer estrictas todas las comparaciones entre dos colores.
Fije dos ejes $i,j$ con $\delta_i>\delta_j$, y llame $k$ al otro.
Use de nuevo $p=(4,3,1)$ y $v=(3,4,1)$ en estos ejes.
La etiqueta $k$ queda excluida en ambos porque su paso entra en $C$.
En $p$ gana $i$ y la coherencia fuerza $i$ también en $v$.

Por la condición 3, $v$ pertenece a $J$.
De hecho, si fuese una imagen de (2), su color sería el del predecesor por coherencia y tendríamos $v-e_i=(2,4,1)\in F_7$, imposible.
El sucesor $v+e_i$ está en $K$ por (1) y $v+e_k$ es central.
La prueba 5 exige $v+e_j$ de color $i$.
Al bajar por $k$, la regla 4 da el mismo color a $(3,5,0)$.
Por (7) resulta $\delta_i-\delta_j>2$.

Ordene los tres ejes por constantes decrecientes como $A,B,H$.
Se tiene $\delta_A-\delta_B>2$ y $\delta_A-\delta_H>4$.
Entonces en $(1,2,5)$, escrito en esos ejes, gana $A$.
Ese paso entra en $C$, contradicción.
La separación se refiere al inflado de este criterio, sin excluir soluciones de peso uno mediante (7).

## 7. Control

El [programa](control_firmas_por_filas.py) produjo este [registro](firmas_por_filas.log).
La función (en notación de Python) buscar(top, centros, libre=True) recibe los máximos previos en exponentes y los centros elegidos.
Entrega dos diccionarios, con las etiquetas en la capa exterior y en los máximos resultantes.
Los índices de los ejes son cero, uno y dos.
Con libre=False comprueba solo el primer paso y del segundo diccionario se usan únicamente las claves.
Si no existe la firma pedida devuelve None.

En grados cero a dos recorrí todos los conjuntos no vacíos de máximos iniciales y todas las selecciones de centros compatibles con masas de rayos de suma $d+3$ en dos o más partes, sin exigir una geometría previa.
No conté órdenes de los centros.
Para cada salida positiva comprobé las reglas directamente y comparé la serie por divisibilidad para peso uno.
En la decisión con inflado verifiqué además pesos dos y cuatro.

| Grado | Consultas | Peso uno | Con inflado |
|---:|---:|---:|---:|
| 0 | 4 | 4 | 4 |
| 1 | 163 | 136 | 124 |
| 2 | 5037 | 3786 | 3351 |

En el §6 verifiqué tanto la solución indicada como la obtenida por el algoritmo.
Ensayé también las comparaciones de (7).
Se puede tomar la parte entera de las constantes y usar las partes fraccionarias para ordenar los desempates.
En la lista de partes enteras ordenadas se pueden acotar las diferencias consecutivas por nueve, pues las coordenadas en grado ocho difieren a lo sumo en ocho.
Recorrí los seis órdenes, dos diferencias entre cero y nueve y seis prioridades, con repeticiones.
De las 3600 pruebas, 684 evitaron la entrada al centro.
De esas, 54 dieron la cuenta de grado ocho y todas ellas tenían coherencia.
Ninguna admitió siquiera un sucesor individual del color pedido para cada punto de la prueba 5 bajo la regla 4.
Los ensayos no se usan en las demostraciones.
