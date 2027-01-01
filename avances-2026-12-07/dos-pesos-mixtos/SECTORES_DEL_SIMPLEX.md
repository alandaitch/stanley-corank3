# Sectores en un simplex finito y tres caminos independientes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Estructura candidata a mano

Escriba $\Delta_l$ para las ternas enteras no negativas de suma $l$ y $B_n$ para su unión hasta grado $n$.
Tome $n\ge0$.
Una firma en $B_n$ asigna un eje $s(v)$ a cada posición.
La etiqueta se conserva al subir por el propio eje o bajar por los otros, siempre dentro del dominio.
Use $\psi(v)=v+e_{s(v)}$, $Y=B_{n+1}\setminus\psi(B_n)$ y $Y_l=Y\cap\Delta_l$.

**Teorema.**
Toda firma de este tipo se obtiene por el procedimiento siguiente.

1. Tome una terna $b$ de suma $n+1$.
   En cada posición $v$ llame activos a los ejes $i$ con $v_i\ge b_i$.
   Hay a lo sumo dos.
2. En la caja sin ejes activos use cualquier intercalación de tres cadenas de [Tres cadenas](TRES_CADENAS.md), §2.
   Si alguna entrada de $b$ es cero, esta caja es vacía.
3. Si hay un único eje activo, úselo.
4. Para cada pareja de ejes activos $i,j$, elija un camino a pasos unitarios positivos en esos dos ejes, desde el origen y de longitud $b_k$ para el tercer índice $k$.
   Las tres elecciones son independientes.
   Para leer la etiqueta, escriba $x=v_i-b_i,y=v_j-b_j$.
   Gana $i$ si la coordenada $i$ del paso acumulado $x+y+1$ no supera $x$.
   En otro caso gana $j$.

El procedimiento siempre da una firma.
La descripción permite ciclos entre decisiones de pares que son imposibles en el ortante.
El [árbol de la recta](TRIPODE_DE_SECTORES.md) y su fórmula de corrección siguen valiendo para $Y_{n+1}$.
Además el [algoritmo de relleno](RELLENO_DEL_TRIPODE.md) funciona con sectores definidos solo hasta el grado requerido.

## 2. Existencia del punto $b$

El mapa $\psi$ es inyectivo incluso en el grado final.
Si $v+e_i=w+e_j$, con colores respectivos $i\ne j$, baje desde $v$ por $j$ y desde $w$ por $i$.
La misma posición tendría dos colores.
Así $|Y_l|=l+1$.

Si $u\in Y$ no hay entradas por $\psi$ en su cono desde fuera.
Una entrada por $i$ forzaría $s(u-e_i)=i$.
Como en el §2 del árbol de la recta, resulta
$$
        \#\{v\in Y_l:v\ge u\}=l-|u|+1\qquad(|u|\le l\le n+1).           \tag{1}
$$
En particular hay dos sucesores en $Y$ cuando $|u|\le n$.
Se puede mantener fija una coordenada al subir.
Por ello $Y_l$ corta cada plano coordenado, partiendo del origen.

Ponga $L=n+1$.
Cada $v\in Y_L$ tiene a lo sumo un predecesor existente fuera de $Y$.
En efecto, si $v-e_i$ tiene preimagen por $j$, se cumple $j\ne i$, pues subir de nuevo en el propio eje daría una preimagen de $v$.
Por monotonía y porque $v\in Y_L$,
$$
              s(v-e_i)=j,\qquad s(v-e_j)=i.                           \tag{2}
$$
Para la segunda igualdad, desde $v-e_i-e_j$ de color $j$ se sube por $i$.
Solo se puede cambiar al color $i$, pues cualquier tercer color se conservaría al volver a bajar por $i$.
El color $j$ está excluido por $v\in Y_L$.
Dos predecesores con preimagen exigirían dos parejas de flechas opuestas en (2).
Si las parejas son distintas, en tres ejes comparten un índice y exigen dos colores en la misma posición.
Si son la misma pareja, exigirían dos colores en $v-e_i-e_j$.

Sume ahora el número de predecesores existentes sobre $Y_L$.
Es a lo sumo $3(L+1)-3=3L$ porque se corta cada plano coordenado.
Los predecesores en $Y$ suman $2L$ por (1) en grado $L-1$.
Quedan a lo sumo $L$ incidencias con predecesores que no están en $Y$.
Como hay $L+1$ vértices, alguno tiene todos sus predecesores existentes en $Y$.
Elija ese vértice como $b$.
Para esta cuenta final no se necesita la unicidad probada en (2).

## 3. Regla de los ejes activos

Si $b_i>0$, para todo $j\ne i$ se cumple
$$
                        s((b_i-1)e_i+b_j e_j)\ne i.                    \tag{3}
$$
Escriba $k$ para el índice restante.
El color en $b-e_i$ no es $i$ porque $b\in Y$.
Si es $j$, baje por $k$.
Si es $k$ y $b_k=0$, vale ya (3).
Si es $k$ y $b_k>0$, en $b-e_i-e_k$ no puede ganar $i$ ni $k$, pues $b-e_k$ y $b-e_i$ están en $Y$.
Gana $j$ y se puede seguir bajando por $k$.

Si $v_i<b_i$ y $v_j\ge b_j$, un color $i$ en $v$ permitiría bajar las demás coordenadas hasta $b_j e_j$ en esos ejes y después subir por $i$ hasta la posición de (3).
Así cuando hay ejes activos solo puede ganar uno de ellos.
Cuando hay dos, bajar la coordenada inactiva a cero conserva la etiqueta.
Queda una firma en el triángulo $x+y\le b_k-1$ de los excesos.

Cada diagonal $x+y=h$ tiene una parte inicial de color $j$ y otra de color $i$, al aumentar $x$.
En efecto, desde un color $i$ se puede transferir una unidad de $j$ a $i$ bajando primero.
Llame $p_{h+1}$ a la cantidad de posiciones de color $j$.
Si no hay ninguna ponga cero.
Desde $p_0=0$ los incrementos son cero o uno, porque los puntos de color $j$ se conservan al subir por $j$ y los de color $i$ al subir por $i$.
Las parejas $(p_l,l-p_l)$ son el camino pedido.
Si $b_k=0$ no se usa esa pareja de ejes.

Recíprocamente, dos posiciones vecinas con el mismo conjunto de ejes activos cumplen la monotonía por las cadenas o el camino.
Al cambiar el conjunto, subir por el eje ganador solo puede activar el primer eje, que será el propio.
Al bajar por un eje ajeno que se desactiva queda el ganador como único activo.
Esto prueba la caracterización.

## 4. El árbol y el recuento

Para $L=n+1$, el centro es $b$.
El brazo $k$ tiene $b_k$ pasos.
Al avanzar $q$ pasos, reste $q$ de $b_k$ y añada el punto $q$ del camino de $i,j$ a las otras dos coordenadas.
Para $q>0$ no hay preimagen por $k$ porque ese eje es inactivo.
Si se resta una unidad en una coordenada con exceso cero, solo queda activa la otra y no hay preimagen por la coordenada que se restó.
Si el exceso es positivo, la regla del camino en la diagonal anterior excluye la preimagen por ese eje.
Lo mismo vale al bajar aún más la coordenada $k$.
Así estos puntos pertenecen a $Y_L$ y cubren la capa por el conteo $1+\sum b_i=L+1$.

Los mínimos de vecinos pertenecen a $Y_{L-1}$, incluido el primer paso por elección de $b$.
Se obtienen así las $L$ aristas.
Las posiciones de $Y$ que no son menores o iguales a $b$ solo pueden tener un eje por debajo de $b$.
En efecto, con dos ejes por debajo y uno estrictamente por encima, restar una unidad en este último mantiene su color y da preimagen.
Los argumentos por intervalos y por mínimos de [El árbol de la recta](TRIPODE_DE_SECTORES.md), §§2 y 3, se aplican sin cambios.

Para el §4 de esa referencia, si el mínimo $\alpha$ de la componente central no está en $Y$, hay un color $i$ en $\alpha-e_i$.
Las entradas desde fuera del cono de $\alpha$ pasan por puntos de coordenada $i$ igual a $\alpha_i-1<b_i$.
Por la regla de los activos, las otras coordenadas también deben ser estrictamente menores que las de $b$.
Por tanto las preimágenes se buscan dentro de la caja inicial, donde sí hay tres cadenas.
Las entradas vuelven a formar un rectángulo.
Se usan los mismos $m,n$ de la referencia contando en la palabra creciente de esa caja, con $b_j,b_k$ letras de los ejes correspondientes.
Así se mantiene la corrección de dos masas positivas y una negativa.

## 5. Colocación simultánea de centros

Para $A\subseteq B_{n+1}$, existe una firma con $A\subseteq Y$ exactamente si no hay tres centros $\alpha^1,\alpha^2,\alpha^3$ tales que
$$
       \alpha^i_i>q_i=\max_{j\ne i}\alpha^j_i\quad(i=1,2,3),
       \qquad \sum_i q_i\le n.                                      \tag{4}
$$
En particular las tres ventajas estrictas no bastan para bloquear el simplex cuando los segundos máximos suman demasiado.

De existir la terna, ningún color sería posible en $q$.
El color $i$ allí se conservaría al bajar las otras coordenadas y luego subir por $i$ hasta $\alpha^i-e_i$.
Para la recíproca, en cada $v\in B_n$ descarte el color $i$ si hay $\alpha\in A$ con $v_i<\alpha_i$ y $v_j\ge\alpha_j$ para $j\ne i$.
Las listas resultantes son hereditarias en sus conos de color.
Si se vaciara alguna, los tres centros responsables cumplirían (4) con $q\le v$.
Si ninguna se vacía, use el lema de [Levantamiento local](LEVANTAMIENTO_LOCAL.md), §2.
En el simplex use los conos
$$
       C_i(v)=\{u\in B_n:u_i\ge v_i,\ u_j\le v_j\ (j\ne i)\}.
$$
La prueba sigue vigente.
En efecto, si dos conos de colores distintos se cortan, uno contiene al centro del otro por comparación de la tercera coordenada.
La segunda parte de la prueba solo usa las comparaciones en los dos ejes restantes.
El resultado da una firma que respeta las listas, como se requería.

## 6. Inserción e inflado

Para el [relleno del árbol](RELLENO_DEL_TRIPODE.md), ponga $L=D-2$.
Para el paso de peso uno basta recibir la firma en $B_{L-1}$, sin exigir que se extienda a $B_L$.
Para usar el criterio de inflado reciba la firma en $B_L$.
Para las posiciones libres hasta grado $L$ use la restricción a $B_{L-1}$ y construya el árbol con esa restricción.
Las etiquetas de grado $L$ solo se usan para probar el inflado.
Las pruebas de cierre, pertenencia y componentes del relleno tienen lugar en $B_L$.
Solo hay que justificar el inflado sin invocar sectores en grados mayores.

Sea $J$ un ideal puro de grado $L$ que cumple (1) de la referencia de relleno.
Llame terminal a cada $u\in J$ con $\psi(u)\notin J$.
Son los elementos de $J\setminus G$ por la igualdad fuera de $Y$ e inyectividad.
Para $k\ge1$, al trasladar los máximos por $k$ unidades en su color, los únicos puntos que pueden añadirse son
$$
                       u+a e_{s(u)},\qquad
                 u\text{ terminal},\quad 1\le a\le k.                 \tag{5}
$$
Se usa el argumento de [Firmas por filas](FIRMAS_POR_FILAS.md), §4.
En efecto, un punto nuevo bajo $t+k e_i$, con $t$ maximal de color $i$, tiene coordenada $i$ mayor que $t_i$.
Baje en los otros ejes desde $t$ hasta las coordenadas del punto.
Avance ahora por $i$ hasta el último elemento de $J$ en esa línea.
Se llega a un terminal de color $i$ y la distancia restante es a lo sumo $k$.
Los puntos (5) son distintos.
En el mismo eje se usan líneas distintas, y en ejes distintos una coincidencia impondría dos colores al mínimo de los terminales.

Así la serie máxima alcanzable es
$$
           H_J+(t+\cdots+t^k)(H_J-H_G)=t^{k+1}H_G+[k+1]R .
$$
Se alcanza si cada terminal no maximal tiene algún sucesor en $J$ del mismo color.
Por iteración se llega a un maximal del mismo color y se cubren los $k$ desplazamientos.
Si un terminal $u$ de color $i$ no tiene tal sucesor, no se puede cubrir $u+k e_i$.
En efecto, una cobertura por un maximal $t$ trasladado en otro color daría dos representaciones en (5), al bajar desde $t$ y avanzar por su eje.
Si el color es $i$, la cobertura obliga a $t\ge u$ y $t_i=u_i$ por terminalidad.
El descenso en los otros ejes daría el sucesor pedido.
Este criterio es el mismo del relleno con etiqueta y no requiere valores de la firma fuera del simplex. $\square$

## 7. Recuento exacto de las firmas

**Proposición candidata a mano.**
Para $n\ge0$ hay exactamente
$$
                            \frac32(6^n+2^n)                            \tag{6}
$$
firmas en $B_n$.
Se cuentan funciones distintas, sin identificar permutaciones de ejes.
A diferencia del recuento por una sola capa, aquí se eligen etiquetas en todos los grados del dominio.

**Pares de firma y centro.**
Ponga de nuevo $L=n+1$.
Llamemos centro admisible a cualquier $b\in Y_L$ con todos sus predecesores existentes en $Y$.
El §3 recupera de cada par de firma y centro la firma de la caja y los tres caminos.
Recíprocamente, toda elección de esos datos da una firma con ese centro admisible.
En efecto, el §4 prueba $b\in Y_L$ por la regla de activos.
Para $b-e_i$ con $b_i>0$, si se resta otra vez en $i$ ese índice sigue inactivo.
Si se resta en otro índice $j$, el tercer índice queda como único activo.
No se obtiene preimagen en ninguno de los dos casos.
Por ello, fijado $b$, hay $2^L$ posibilidades de caminos, multiplicadas por la cantidad de firmas de la caja.

Hay $3L$ ternas $b$ con alguna entrada nula.
Su caja es vacía.
Para las demás, retire caras desde la esquina mayor de la caja como en Tres cadenas.
La secuencia de ejes hasta vaciarla se recupera de la firma y la determina.
Suponga que la última letra es $i$.
Antes de ella aparecen $b_i-1$ letras del eje $i$ y cantidades $u_j<b_j$, $u_k<b_k$ de los otros ejes.
Se admite cualquier orden de ese prefijo.
Después de la última letra quedan cantidades positivas de niveles en los otros dos ejes.
Por tanto, sumada sobre los $b$ de entradas positivas, la cantidad de firmas de la caja es
$$
         [x^L]\ \frac{3x^3}{(1-3x)(1-x)^2}.
$$
Se eligió el eje final, un prefijo arbitrario y dos cantidades positivas restantes.

**Duplicaciones.**
El grado de un vértice en el árbol de $Y_L$ es su número de predecesores en $Y$.
Por tanto es centro admisible exactamente si su grado en el árbol coincide con la cantidad de sus coordenadas positivas.
A partir de cualquier centro admisible, los demás forman con él un subárbol conexo.
En efecto, en cada brazo, después de dejar el centro y antes del extremo final, el grado es dos.
La coordenada que decrece sigue siendo positiva y alguna transversal es positiva por el primer paso.
Hay admisibilidad mientras la otra transversal valga cero.
Una vez positivas ambas, ya no se recupera la admisibilidad, ni siquiera en el extremo, cuyo grado es uno.
Si la otra transversal sigue nula hasta ese extremo, este es admisible también.
Esto incluye brazos de un solo paso.

Así, por cada firma basta restar una unidad por arista entre centros admisibles.
Estas aristas están en el borde del triángulo.
En efecto, una unión de centros vecinos mantiene nula una coordenada por el argumento anterior.
Para cada una de las $3L$ aristas de borde fije uno de sus extremos como centro.
Escriba el paso al otro como $-e_i+e_j$, con la coordenada restante nula.
Que exista dicha arista del árbol equivale a fijar como $j$ la primera letra del brazo $i$.
El otro extremo es entonces admisible por el mismo argumento.
Son $2^{L-1}$ elecciones por arista.

El total resulta
$$
        2^L\left(\frac{3L}{2}
              +[x^L]\frac{3x^3}{(1-3x)(1-x)^2}\right).
$$
Al sumar $3x/(2(1-x)^2)$ a la función racional se obtiene
$\tfrac34(x/(1-x)+x/(1-3x))$.
Extraer el coeficiente y usar $L=n+1$ da (6). $\square$

## 8. Control del autor

[Programa](control_sectores_del_simplex.py) y [registro](sectores_del_simplex.log).
Se enumeraron las firmas desde el origen por las reglas de monotonía, sin partir de la representación del §1.
Para $0\le n\le3$ se reconstruyeron todas las firmas desde cada centro admisible, los brazos y la caja.
También se verificaron los rectángulos de entrada y se muestreó un conjunto de máximos por firma para la cuenta de terminales con $k=1,3$, descartando las muestras vacías.
Para $0\le n\le2$ se cotejaron todas las ternas de centros con (4).
Para $0\le n\le6$ se comparó el recuento directo con (6).
Los controles son independientes de la deducción de las fórmulas.
