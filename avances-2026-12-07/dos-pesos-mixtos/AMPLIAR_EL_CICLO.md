# Todos los ciclos de ternas y sus recubrimientos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas con un control finito. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Para $n\ge 7$ consideremos los puntos de $\mathbb Z/n$ y las ternas
$$
                 E_i=\{i,i+1,i+3\}.
$$
El número $n$ cuenta puntos de la base, sin sus multiplicidades.
Las seis diferencias dirigidas de cada terna son distintas.
Las parejas restantes dan rectas ordinarias.

**Teorema candidato CTRX1.** Si $n\ge10$, cada punto puede sustituirse por una fibra no vacía.
En cada $E_i$ podemos elegir cualquier familia de ternas transversales disjuntas entre sí.
Esta condición se verifica por separado para cada $i$.
En particular se admiten recubrimientos con emparejamientos perfectos arbitrarios en cada terna.
Cada fibra puede ser uniforme sin rectas largas o una recta entera.
No hay otras rectas largas.
Con pesos individuales enteros positivos arbitrarios vale Stanley para el dual de la expansión.

**Corolario candidato CTRX2.** El sistema original satisface Stanley con cualquier peso para todo $n\ge7$.
Para $n\ge10$ usemos fibras individuales.
Para $7\le n\le9$ invocamos el [Teorema 2](../../RESULTADO.md), asistido por cómputo.
Este último paso solo trata el sistema original.

En [Ciclo de ternas](CICLO_DE_TERNAS.md), CITX1 exige $8\mid n$ y $n\ge16$
para los árboles de PPLX2 con hojas individuales.
Cambiaremos la forma de unir las piezas.

## 2. Ordenar dos lados por fibra

Usamos la construcción de [Asignar tres rayos](ASIGNAR_TRES_RAYOS.md), ATRX1, §§1–5.
Supongamos dados centros $(x_p,y_p)$, con $z_p=x_p-y_p$.
Cada lista de números $x,y,z$ carece de repeticiones.
Cada terna requerida se escribe en un orden $(c,a,b)$ que cumple
$$
            x_c<x_a<x_b,\qquad y_c<y_b<y_a,\qquad x_a-y_b=z_c .       \tag{1}
$$
Llamemos papeles a $(c,z),(a,x),(b,y)$.
Son las listas de dirección 3, 2 y 1, respectivamente.
Elijamos solo las ternas requeridas, aunque haya otros cruces.

Permitimos un refinamiento en la regla 1 de ATRX1.
Una fibra uniforme sin rectas largas admite cualesquiera dos órdenes de lado.
En efecto, usemos en su triángulo la construcción inicial de ATRX1 con puntos individuales.
En los cruces no seleccionemos ternas.
El perfil es el uniforme por la misma cuenta de parejas.
En el lado 1 las lecturas en dirección $e_2-e_3$ siguen los $y$ crecientes.
Quedan los vértices 2 y 3 de cada sumando levantado.
Al aumentar $Y$, el máximo pasa del tercero al segundo justo en $Y=y$.
En el lado 2, de 1 hacia 3, se leen los $x$ decrecientes.
En el lado 3, de 2 hacia 1, se leen los $z$ crecientes.
Aquí el cambio ocurre en $X-Y=z$.
Cualquier par de las formas $x,y,x-y$ es linealmente independiente.
Podemos ordenar esas dos formas arbitrariamente y evitar empates de la tercera por perturbación.
Así se obtienen las dos listas pedidas y una tercera.
Los contactos en el borde usan exactamente esos cortes.
La prueba del §4 de ATRX1 sigue válida.
Una fibra colineal admite cualquier orden porque no tiene vértices propios interiores al lado.

Supongamos ahora dos condiciones sobre los papeles.

* Cada punto usa a lo sumo dos papeles distintos.
* Podemos retirar todas las ternas de la base.
  En cada retiro se exige un papel usado solo en esa terna entre las restantes.

En orden inverso al retiro, al llegar a una terna su papel reservado aún está libre.
Fijemos arbitrariamente los órdenes aún indeterminados de los otros dos papeles.
Ordenemos la lista reservada en sentido inverso al primer orden sobre las ternas elegidas.
Esto es posible porque son disjuntas dentro de esa terna de la base.
Las entradas sobrantes se pueden intercalar libremente.
Queda una anticadena.
Más generalmente, basta que el papel reservado no repita ningún punto de su fibra
y que las parejas de los otros dos papeles sean distintas.
En ese caso invirtamos un orden lineal que extienda su orden producto.

Los órdenes de cada dirección se extienden por concatenación entre las fibras.
Cada cruce tiene a lo sumo una clase por dirección.
Aplicando ATRX1 con el refinamiento anterior obtenemos la conclusión de CTRX1.
En particular, estas dos condiciones dan un criterio para otras configuraciones de ternas.

## 3. Bloques de centros

La tabla que sigue forma parte del certificado.
Cada longitud $r$ entre 10 y 19 da una palabra y cuatro filas $X,Y,U,V$ de $r$ enteros.
Para el índice $i$ del bloque, desde cero, la letra indica la permutación
de $(i,i+1,i+3)$ que da $(c,a,b)$.
Usamos las seis permutaciones de las posiciones $0,1,2$ en orden lexicográfico,
numeradas de cero a cinco.
La letra 1, por ejemplo, da $(i,i+3,i+1)$.

~~~text
10 1154300452
X 0 13 21 9 19 2 5 11 18 15
Y 0 9 15 18 17 8 13 21 11 19
U 0 0 0 0 0 0 -1 1 -1 1
V 0 0 0 -2 1 0 0 -1 -1 2
11 11302153452
X 0 13 21 9 19 10 38 37 11 24 15
Y 0 9 15 14 38 23 24 32 28 11 33
U 0 0 0 0 0 -3 -1 3 1 -1 1
V 0 0 0 3 -1 -1 3 2 2 -1 -1
12 113154300452
X 0 13 21 9 19 10 12 3 4 11 16 15
Y 0 9 15 14 17 21 18 10 12 20 11 19
U 0 0 0 0 0 2 3 3 0 1 -2 1
V 0 0 0 -2 1 2 0 2 -2 -3 -1 -1
13 1154251300452
X 0 13 21 9 19 -15 -23 32 -24 -3 11 33 15
Y 0 9 15 38 37 -9 5 25 -10 28 48 11 42
U 0 0 0 0 0 2 3 -1 2 0 1 -1 1
V 0 0 0 1 0 2 3 0 1 -1 0 -1 0
14 11313054320452
X 0 13 21 9 19 10 18 12 20 -6 -7 11 22 15
Y 0 9 15 14 23 21 30 31 29 12 10 32 11 28
U 0 0 0 0 0 2 3 1 2 -3 1 1 -1 1
V 0 0 0 -2 1 2 3 2 3 -1 3 3 -1 3
15 115433154300452
X 0 13 21 9 19 8 -1 16 1 14 -16 -15 11 22 15
Y 0 9 15 40 22 14 12 27 39 37 10 21 48 11 47
U 0 0 0 0 0 -2 3 0 -2 -3 -2 0 1 -3 1
V 0 0 0 3 0 -2 3 -3 2 0 -3 2 2 -1 3
16 1150213044543452
X 0 13 21 9 19 2 42 27 28 36 37 25 26 11 20 15
Y 0 9 15 24 36 8 34 25 44 41 26 38 16 12 11 33
U 0 0 0 0 0 -2 -1 -1 2 1 3 1 1 1 -3 1
V 0 0 0 2 0 -2 2 0 -3 0 3 -1 3 3 -1 -1
17 11315020453103452
X 0 13 21 9 19 12 14 1 22 48 38 10 27 30 11 39 15
Y 0 9 15 12 17 35 38 6 37 19 27 7 8 29 25 11 31
U 0 0 0 0 0 -1 -1 -1 -2 -3 -2 1 1 -3 1 3 1
V 0 0 0 1 0 -1 -3 0 -1 0 -1 3 3 2 2 -1 -1
18 113054520435020452
X 0 13 21 9 19 12 20 -5 -24 -20 14 -16 -22 -1 -23 11 22 15
Y 0 9 15 12 45 46 22 28 -14 7 5 -10 3 44 -11 24 11 23
U 0 0 0 0 0 -1 1 0 -3 0 -1 -3 0 -3 -1 1 -1 1
V 0 0 0 1 -3 -3 1 -2 -1 1 2 2 2 -1 1 -1 -1 3
19 1131502040215543452
X 0 13 21 9 19 10 12 1 29 40 44 23 48 46 33 39 11 28 15
Y 0 9 15 14 17 35 48 8 37 19 36 13 23 34 42 16 12 11 18
U 0 0 0 0 0 -2 -3 -3 0 0 3 -1 0 3 3 1 1 3 1
V 0 0 0 2 -1 -1 -3 -2 -2 -2 1 -3 1 1 2 -1 -1 -1 -1
~~~

Para dar los centros del bloque usemos un parámetro de entrada $s$ y uno de salida $t$.
En cada posición ponemos
$$
       x=X+s+U(t-s),\qquad y=Y-s+V(t-s).                         \tag{2}
$$
Prolonguemos las filas con tres entradas a la derecha.
Para $X,Y$ copiamos las tres primeras, siempre $(0,13,21)$ y $(0,9,15)$.
Para $U,V$ ponemos tres unos y tres menos unos respectivamente.
Como las tres entradas iniciales de $U,V$ son nulas, la prolongación coincide
con el comienzo de cualquier bloque siguiente con entrada $t$.

Estas son las comprobaciones finitas sobre la tabla.

1. En cada bloque sin prolongación, $X,Y,X-Y$ no repiten valores dentro de su fila.
2. En cada posición, usando la prolongación, vale (1) para $X,Y$.
   Se cumple también $U_a-V_b=U_c-V_c$.
3. Consideremos un bloque de diez y uno cualquiera de la tabla, incluso otro de diez.
   Comparemos posiciones sin prolongación, una por bloque.
   Para cada fila $F=X,Y,X-Y$ tomemos $(D,g)$ igual a
   $(U,1),(V,-1),(U-V,2)$ respectivamente.
   Si los dos valores de $F$ coinciden, la suma de los dos valores de $D$ difiere de $g$.

El [control exacto](ampliar_el_ciclo.py) verifica los tres puntos.
En el segundo se recorren las 145 posiciones.
En el tercero se hacen $3\cdot10\cdot145$ comparaciones.

## 4. Unión circular

Escribamos $n=r+10q$ con $10\le r\le19$ y $q\ge0$.
Pongamos en círculo el bloque $r$ y luego $q$ bloques de diez.
Demos a cada unión un parámetro real.
En (2) usemos los parámetros de las uniones anterior y posterior.
Si hay un solo bloque sus parámetros coinciden.

Cada terna cumple la igualdad de (1) por el segundo control.
Las desigualdades estrictas valen para parámetros suficientemente próximos a cero.
Por el primer control, dentro de cada bloque no hay colisiones en ninguna de las tres filas.
En bloques distintos solo hay que mirar las parejas con el mismo término constante.
La expresión de una entrada es
$$
                        F+(g-D)s+Dt .
$$
Dos expresiones de bloques no vecinos dependen de parámetros disjuntos.
Ninguna es constante, pues $g\ne0$.
Para dos bloques vecinos leamos el primero con parámetros $s,t$ y el segundo con $t,u$.
Incluso si $s=u$, la diferencia tiene coeficiente de $t$ igual a $D_1+D_2-g$.
Es no nulo por el tercer control, pues uno de los dos bloques es de diez.
Las igualdades prohibidas están en una unión finita de hiperplanos propios.
Podemos evitarla en el entorno elegido.
Así se obtienen centros admisibles para todo $n\ge10$.

También podemos tomar parámetros explícitos.
Sea $h=q+1$ y asignemos $64^{i-h}$ a la entrada del bloque $i$, desde cero.
En la tabla $|U|,|V|\le3$.
Por tanto $|D|\le6$ y $|g-D|\le8$.
Al comparar posiciones, los coeficientes de cada parámetro tienen magnitud a lo sumo dieciséis.
Si ambos parámetros coinciden dentro del mismo bloque se agrupan en $g$.
El primer coeficiente no nulo, empezando por el término constante, tiene magnitud al menos uno.
La cola tiene magnitud relativa a esa potencia de 64 menor que $16/63$.
Así se preservan las desigualdades y se evitan todas las colisiones.
Multiplicar los centros por $64^h$ da coordenadas enteras.

## 5. Retiro de las ternas

Tomemos la palabra circular del §4.
Cada posición define los tres papeles indicados en el §2 para su terna.
En una ronda retiramos simultáneamente toda terna con algún papel de frecuencia uno.
Se mide la frecuencia entre las ternas que siguen presentes.
Se puede ejecutar la ronda en cualquier orden porque dicho papel continúa siendo único.

El control comprueba las dos condiciones del §2 para $10\le r\le19$ y $0\le q\le5$.
Hay a lo sumo dos papeles por punto y bastan cinco rondas.

Para llevarlo a todas las longitudes, la decisión sobre la terna $i$
tras $d$ rondas depende solo de las letras desde $i-3d$ hasta $i+3d$.
En efecto las ternas que pueden compartir un papel empiezan a distancia a lo sumo tres.
Esto da la afirmación por inducción.
Los papeles de un punto se leen en las posiciones $i,i-1,i-3$.
La ventana de letras desde $i-15$ hasta $i+15$ solo usa puntos de $i-15$ a $i+18$.
Cuando $q\ge5$ no hay identificaciones de índices en esos vecindarios.
Toda ventana de 31 letras que toca el bloque distinguido
puede copiarse, con el mismo desplazamiento, para $q=5$.
Las otras ventanas están dentro de repeticiones del bloque de diez.
Cincuenta letras incluyen esas ventanas en las diez fases posibles.
Esto prueba ambas condiciones para todo $q$ y concluye CTRX1. $\square$

## 6. Alcance y reproducción

El argumento de unión circular es a mano.
El certificado de bloques y las cinco rondas se comprueban con cálculo entero finito.
El descubrimiento de los bloques usó restricciones lineales y disyunciones.
La comprobación no necesita un solucionador.
El corolario para menos de diez puntos usa además el Teorema 2 referido arriba.

Reproducí el [registro](ampliar_el_ciclo.log) junto a esta nota con Python 3.12 y aserciones activas.

~~~sh
python3 -B ampliar_el_ciclo.py | diff - ampliar_el_ciclo.log
~~~

La opción `--finito` solo requiere esta nota y la biblioteca estándar.
Para los ejemplos y `--entrada` se necesita también [el constructor de ATRX](asignar_tres_rayos.py).
Se comprobaron los centros desde diez hasta doscientos puntos.
Se obtuvieron 58 426 maximales en 63 ensayos de la serie completa.
En esos ensayos las fibras tienen uno, dos o tres puntos.
Un primer ensayo de dos puntos por fibra falló en la implementación.
Al completar el tercer orden, se debe usar también en los cruces sin ternas elegidas.
El programa corregido calcula ese orden antes de recorrer los cruces.

La entrada JSON tiene una lista de pesos por fibra en `pesos`.
En `filas` se da una lista por terna $E_i$.
Cada entrada de esa lista indica tres índices locales desde cero
en las fibras $i,i+1,i+3$, en ese orden.
Si se omite `filas`, se toma solo la terna de primeros puntos en cada $E_i$.
En `colineales` se indican las fibras que deben formar rectas.
Se omite si todas son uniformes sin rectas largas.
El resultado contiene los exponentes efectivos de los máximos.
La verificación recorre una cuadrícula de lado igual a la suma de los pesos.
Usá pesos moderados para ese control.

~~~sh
echo '{"pesos":[[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]]}' | python3 -B ampliar_el_ciclo.py --entrada
~~~
