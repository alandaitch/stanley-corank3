# Revisión independiente de la recta con perfiles

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** No hallé errores matemáticos en [RECTA_PERFILES](RECTA_PERFILES.md).
Revisé las dos condiciones suficientes, la consecuencia hasta siete exteriores y la obstrucción de ocho.
La construcción da Stanley. La objeción de ocho concierne solo a la regla (1) con dos listas.

## 1. Listas y unidades

Un refinamiento solo puede conservar o partir cada bloque de llegada.
Cada tres de salida exige un tres de llegada.
Cada bloque de salida de tamaño al menos dos ocupa un bloque distinto de llegada de tamaño al menos dos.
Por tanto las dos coordenadas del perfil de salida son menores o iguales a las de llegada.
La receta de la §2 demuestra la suficiencia y permite fijar de antemano la composición final.
Si el peso de llegada es inferior a $w$, (1) obliga a conservar todos los cortes de llegada.
En efecto, en $j=l-1$ se tiene $l\le e_P(j)\le e_{P'}(j)=l$ para cualquier corte $l$ de llegada.

Cuando el peso de llegada es al menos $w$, basta que el extremo de salida supere al de llegada en a lo sumo uno.
En los treses comunes los extremos son iguales.
En el resto, salvo el prefijo opcional, la salida tiene bloques de largo a lo sumo dos.
También en el prefijo de suma dos la diferencia vale a lo sumo uno.
Sin livianos se usa la regla de los treses al principio en toda la lista 1.

Si ambas cadenas terminan en $\lfloor n/3\rfloor$ ternas, se puede mover el tramo de máximo de la segunda a la primera.
Al elegir la primera por el menor número inicial de pares en ese tramo, la fusión conserva el primer perfil del tramo.
Eso mantiene la comparación con el prefijo anterior.
Si una cadena es vacía se usa como segunda.
Siempre quedan las cotas sobre $q_1,q_2$.

Releí el [Lema 3 de TRES_MAS_UNO, §2.1](TRES_MAS_UNO.md).
Solo se invoca cuando $Q$ tiene rango tres y hay alguna terna terminal.
Entonces $n\ge4$.
Cada rayo de tres puntos es una recta de exactamente tres en la restricción.
Las ternas terminales son disjuntas dentro de una partición.
Las de puntos distintos de $T$ ni siquiera pueden compartir dos puntos.
Así $q_1+q_2\le L_3(Q)$.
El enunciado del lema no exige $q_1\ge q_2$.
Sus dos conjuntos de omisiones tienen exactamente las coordenadas requeridas.
En el caso de dos cadenas, si se requiere $\sigma=2$ basta colocar un dos o dos unos antes de los treses de la composición final de la segunda cadena.
El espacio sobrante es al menos tres.
En el caso de la cadena de livianos vale esa misma cota en cada punto de la segunda lista.

## 2. Pegado y serie

Usé la [definición por cortes y la fórmula de escaleras de D′, §§4, 6.1 y 6.2](../../continuacion-2026-11-27/informe.md).
También revisé [la clasificación por soportes](../h-salto/REVISION_SUBSISTEMA.md).
El argumento directo de RECTA_PERFILES incluye el caso en que $Q\cup\{p\}$ tiene rango menor que tres.
Entonces $p$ tiene un único rayo, su escalera es vacía y no hay generadores de soporte en $T$ exactamente $\{p\}$.

Los cuatro sectores se distinguen por las comparaciones $y<A_2$ y $z<A_1$.
En cada brazo el cambio de altura al pasar de $p$ al siguiente $p'$ es
$w(e_P(j)-e_{P'}(j))-a_{p'}$, no positivo por (1).
En el borde con $G_Q$, el máximo de la coordenada de altura de un bloque unitario dilatado es $w(y+1)-1$ antes de la traslación.
Como $y\le n-3-j$ y $e_P(j)\le j+3$, la única obstrucción es la unidad superior al inicio de un tres.
La omisión del Lema 3 resuelve exactamente esa obstrucción.
La segunda interfaz usa el mismo argumento con $y,z$ intercambiadas.
Si $A_2=0$ no existe descenso a la segunda interfaz.

En un brazo sin trasladar, un maximal debe estar al final de su bloque en $x$, al final del tramo en $z$ y a la altura menos uno en $y$.
Por ello su grado es $(W-1)+(s_i-1)+(D-s_i-1)=W+D-3$.
El intercambio de ejes conserva ese grado.
Las traslaciones, la dilatación de $Q$ y la esquina de la caja dan el mismo grado total $W+A-3$.
Si falta alguna pieza, el argumento de las restantes no usa que la pieza faltante sea no vacía.

En un tramo del brazo de masa $D$, separar el intervalo de altura $D-s_i$ del intervalo restante de altura $f_i(x)$ aporta respectivamente
$$
 [W]u^{s_{i-1}}[a_i][D-s_i],\qquad
 u^{D-a_i}[a_i]H_{E_i}.
$$
Su suma sobre todos los tramos da la fórmula del brazo.
En la concatenación de las listas, los tramos de la primera añaden una altura $A_2$.
Esto produce el rectángulo de serie $[A_1][A_2]$ y desplaza la escalera primera en $A_2$.
La segunda escalera se desplaza en $A_1$ sobre el eje de los tramos.
El intercambio posterior de los ejes en el segundo brazo preserva la serie graduada.
No se requiere una igualdad de escaleras orientadas.

En la clasificación por soportes, sin puntos de $T$ se obtiene $u^A H_Q$.
Con dos o más puntos de $T$, se exige solo una elección no vacía en $Q$ porque $T$ es una recta.
Esto da $[W]H_J$.
Con un único punto $p$, la elección no vacía entre sus copias da $u^{A-a_p}[a_p]$ y en $Q$ hay que tocar dos rayos distintos.
Esto da los términos restantes.
El razonamiento incluye $n=1$ y el caso colineal usando los conjuntos vacíos indicados en la prueba.

## 3. Umbral de las dos cadenas

Ordenemos por primera coordenada creciente y, en empates, por segunda creciente.
Una subsucesión estrictamente decreciente de tres segundas coordenadas fuerza tres primeras coordenadas estrictamente crecientes.
La última es al menos dos.
La última segunda coordenada también es al menos dos, luego la inicial es al menos cuatro.
Como $2(t+b)\le3t+2b\le n$, se requiere $n\ge8$.

En ausencia de tal subsucesión basta asignar a cada punto la longitud de la mayor subsucesión estrictamente decreciente de segundas coordenadas que termina allí.
Esa longitud es uno o dos.
Dos puntos de igual longitud en orden no pueden tener la segunda coordenada en descenso, pues se podría prolongar la primera subsucesión.
Esto produce las dos cadenas sin hipótesis adicionales.

Para $n=8$ revisé los rayos $14,25,36,78$ del primer punto, $157,24,38$ del segundo y $123,456$ del tercero.
Los quince pares empleados en $Q$ son distintos.
Con los rayos unitarios faltantes y la recta $T$, cada par mixto aparece una sola vez.
Se completan los pares restantes.
Los perfiles $(0,4),(1,3),(2,2)$ son incomparables dos a dos.
Con $w=4$ y pesos $1,2,3$ todos los puntos de $T$ son livianos.
Cada lista admite uno solo por (1).
También verifiqué las dos posiciones que impiden una única lista en el ejemplo de seis.

## 4. Comprobación independiente

El [programa de la revisión](segmentos/revision_recta_perfiles.py) construye directamente 22 ideales completos con $n=1,3,6,8,11$.
Incluye la segunda lista vacía, una escalera de un único rayo, dos listas de livianos con perfiles incomparables, ambos valores de $\sigma$ y una recta de cuatro puntos en $Q$.
En los ejemplos de ocho y once los pesos se eligen para admitir una cadena de livianos.
No se aplica el pegado al ejemplo obstruido de la §3.

Se verifica cada descenso y el grado de cada maximal.
Para la serie, se cuentan los complementos generadores a partir de la masa total, las masas de las rectas y los grados de los puntos.
Se descuenta cada conjunto de rango dos en su recta única.
Para cada conjunto de rango uno se corrigen los descuentos repetidos.
Luego se transforma el vector de independientes en $h$.
Todos los histogramas coincidieron.
La última parte del programa enumera las ternas incomparables de perfiles numéricos para $1\le n\le8$.

[Registro](segmentos/revision_recta_perfiles.log).
Desde esta carpeta se reproduce con `python3 segmentos/revision_recta_perfiles.py`.
Estos ejemplos controlan el pegado. No sustituyen la prueba del Lema 3 de TRES_MAS_UNO.
