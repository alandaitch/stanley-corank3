# Criterios exactos de uno y dos pasos del caso B

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

En el [caso B](CASO_CRUZADO_CASO_B.md), toda cerrada tiene $p=m$.
Usamos aquí la [proyección cruzada](PROYECCION_CRUZADA.md), §3, solo para motivar esa hipótesis.
La prueba siguiente es a mano y no usa U.

Fijemos $m=c-3$, $n=c-2$ y $g=c-1$.
Sea $B=L\,[m\,n]\,R$ una disposición de $W_{c-1}$.
Las listas $L,R$ reparten las letras de $0$ a $m-1$.
En $W_c$ están las parejas $\{m,w\}$, $\{n,x\}$ y $\{g,y\}$.
Las demás letras son sueltas.
Sean $t<s<h$ las tres marcas $w,x,y$ en orden creciente.
Escribamos $[u]$ para la pareja de la marca $u$.
Su compañera es una de las tres letras pesadas $m,n,g$.

Usamos los prefijos y el servicio del [puente](DOMINANCIA_DE_UN_LADO.md), §3.
Un prefijo $P$ necesita un prefijo $V$ del destino.

- (i) $|V|=|P|$ y $P\preceq V$.
- (ii) $|V|=|P|+1$ y $V\preceq P\cup\{g\}$.

Comparamos letras ordenadas, posición a posición.
Invertir ambas disposiciones intercambia las dos reglas.

**Criterio de los tres rayos, candidato a mano.**
Orientemos $B$ de modo que $t$ esté en $R$.
Entonces existe $B\to E$ si y solo si se cumple una de estas condiciones.

1. $L$ tiene una letra mayor o igual que $s$.
2. $L$ tiene una letra mayor o igual que $t$ y en $R$ hay una letra $j\ge s$ después de $t$.

El orden de recorrido de $R$ empieza junto al bloque $[m\,n]$.
El criterio solo requiere una lectura de $B$.

## 2. Necesidad

Un hueco es un tamaño de prefijo ausente de $E$.
Cada pareja produce un hueco y dos huecos no son consecutivos.
Pongamos $l=|L|$ y $r=|R|$.

**Ubicación.** En los tamaños de 1 a $l$ cabe un hueco a lo sumo.
En efecto, sea $i$ un hueco en esa zona.
El prefijo $B_i$ solo admite (ii).
Así $E_{i+1}$ tiene a lo sumo una pesada.
Un segundo hueco daría dos pesadas.
Por inversión, entre los primeros $r$ tamaños desde la derecha cabe también uno a lo sumo.
Los dos tamaños restantes son $l+1,l+2$.
Son consecutivos, luego admiten un único hueco como máximo.
Hay tres huecos, por tanto hay uno en cada zona.

**Anclaje.** Sea $i$ el hueco izquierdo, debido a $[u]$.
Los prefijos de tamaños $i-1$ e $i$ de $B$ existen.
El primero exige (i) y el segundo exige (ii).
Escribamos $v$ para la letra de $B$ en la posición $i$.
Sea $N_d$ la cantidad de letras mayores o iguales que $d$ en un conjunto.
Para cada $d\le u$ tenemos
$$
 N_d(B_{i-1})\le N_d(E_{i-1}),
 \qquad
 N_d(E_{i-1})+2\le N_d(B_{i-1})+[v\ge d]+1.
$$
Así $v\ge u$ y las cuentas coinciden para cada $d\le u$.
Restando cuentas consecutivas se recuperan las mismas letras menores que $u$.
Es el argumento del [anclaje general](ANCLAJE_GENERAL.md) aplicado a esos dos prefijos.
Desde la derecha vale lo mismo.

Si $L$ no contiene ninguna letra de peso al menos $s$, el hueco izquierdo usa $[t]$.
Además $v\ge t$.
El hueco derecho usa otra marca, de peso al menos $s$.
Su letra correspondiente en $R$ pesa al menos $s$.
Al recorrer desde la derecha, $t$ no puede precederla.
De otro modo $t$ estaría en el prefijo derecho anterior al hueco de $E$.
Pero $t$ ya pertenece a la pareja del hueco izquierdo.
Así vale la condición 2.

## 3. Suficiencia

Supongamos que se cumple alguna condición del criterio.
Con las tres marcas en $R$, esto garantiza que $L$ no queda vacía.

Quitaremos sueltas fuera de las marcas.
El [Lema H](TRES_PASOS_DOS_PAREJAS.md), aplicado una vez por letra, permite reinsertarlas.
Basta construir en cada reducción.
Comprobaremos los prefijos hasta la pareja central desde ambos extremos.
Estos cubren todos los cortes de $B$ por inversión.

**Marcas repartidas.** Invirtiendo si hace falta, dejemos una marca a la izquierda.
Quitemos todas las sueltas ajenas a las marcas.
Usemos
$$
 B=a\,[m\,n]\,b\,d,\qquad E=[a]\,[b]\,[d].
$$
El primer corte de cada extremo usa (ii).
El segundo desde la derecha usa (i), porque la compañera de $d$ supera a $b$.

**Marcas juntas.** Orientemos con las tres en $R$.
Elijamos $z$ máxima de $L$.
Escribamos las marcas de $R$ en orden de aparición como $a,b,d$.
Sean $u=\min(a,b)$ y $v=\max(a,b)$.

Si $z\ge u$, usemos
$$
 B=z\,[m\,n]\,a\,b\,d,\qquad E=[u]\,[v]\,z\,[d].
$$
El primer corte de cada extremo usa (ii).
Desde la derecha, los tamaños dos y tres usan (i).
La compañera de $d$ supera a $a,b$, y $z\ge u$.

Si $z<u$, entonces $d=t$, $\{a,b\}=\{s,h\}$ y $t<z<s$.
La condición 2 proporciona una suelta $j\ge s$ después de $t$.
Conservémosla.
Usemos
$$
 B=z\,[m\,n]\,a\,b\,t\,j,\qquad E=[t]\,[h]\,z\,j\,[s].
$$
El primer corte de cada extremo usa (ii).
Desde la derecha usemos (i) en tamaños dos, tres y cuatro.
Sea $v'$ la compañera de $s$.
Bastan las comparaciones
$$
 \{t,j\}\preceq\{s,v'\},\qquad
 \{b,t,j\}\preceq\{j,s,v'\},\qquad
 \{a,b,t,j\}\preceq\{z,j,s,v'\}.
$$
Valen por $t<z<s$, $j<v'$ y $h<v'$.
Esto termina la prueba. $\square$

## 4. Dos pasos, con cualquier cantidad de parejas

Sea $C$ una disposición de $W_{c-2}$, con letras $0,\dots,m$.
Pedimos que $m$ esté suelta.
Esto vale por compatibilidad con la terna $\{m,n,g\}$.
No exigimos más compatibilidades en esta sección.
Una letra es *grande* si pertenece a $[t,m-1]$.
En particular, $m$ no cuenta como grande.
Llamamos abierta a $C$ si existe $C\to B\to E$.
En otro caso es cerrada.

**Criterio de dos pasos para los tres rayos, candidato a mano.**
La disposición $C$ es abierta exactamente cuando cumple al menos una condición.

- (a) Hay una grande a cada lado de $m$.
- (b) En alguna orientación, $C=X\,m\,Z\,Q\,Y$, con $Q$ una pareja.
  El tramo $Y$ no está vacío.
  Alguna letra de $X,Z,Q$ es grande.

Los tramos son listas de bloques.
La condición (b) permite parejas en cualquiera de los tramos.
Las dos condiciones se deciden en tiempo lineal contando grandes y bloques desde cada extremo.

### Necesidad

Tomemos una cadena y escribamos $B=L\,[m\,n]\,R$.
Por el §1, ambos lados contienen una grande.
Sea $i=|L|+1$ el hueco de $B$.

Si $C$ tiene cortes en $i-1$ e $i$, el argumento de anclaje del §2 aplica.
La letra en $i$ debe ser al menos $m$.
Luego es $m$.
Todas las letras menores anteriores coinciden con las de $L$.
Así los dos lados de $m$ tienen los mismos conjuntos que $L,R$.
Vale (a).

En otro caso falta uno de esos cortes.
Por inversión podemos suponer que falta $i-1$.
En efecto, en la orientación inversa el hueco de $B$ es $|C|+1-i$.
La pareja $Q$ de $C$ ocupa los lugares $i-1,i$.
El prefijo $C_i$ exige (ii), pues $B_i$ no existe.
Por tanto
$$
 L\cup\{m,n\}\preceq C_i\cup\{n\}.
$$
El umbral $m$ obliga a que $C_i$ contenga a $m$.
Está antes de $Q$, por ser suelta.
Así $C=X\,m\,Z\,Q\,Y$.
Cancelar $m,n$ da $L\preceq X\cup Z\cup Q$, identificando tramos con conjuntos.
Como $L$ contiene una grande, también la contiene esa unión.
Además $|Y|=|R|>0$.
Vale (b).

### Suficiencia

**Caso (a).** Conservemos los conjuntos a cada lado de $m$.
En $B$ pongamos $[m\,n]$ en lugar de $m$.
Ordenemos ambos lados de mayor a menor, desde cada extremo hacia el centro.
Cada prefijo lateral de $C$ se sirve por (i) desde su extremo.
En efecto, el nuevo prefijo toma las mayores letras de ese lado.
Esto cubre todos los cortes.
Orientemos con $t$ a la derecha.
Si la izquierda no alcanza $s$, la derecha contiene $s,h$.
Su última letra supera entonces a $t$ y alcanza $s$.
En ambos casos el §1 da $B\to E$.

**Caso (b).** Escribamos $Q=\{u,v\}$.
Partamos los demás bloques dobles en cualquier orden.
Seguimos llamando $X,Z,Y$ a las listas resultantes.
Construyamos provisionalmente
$$
 L=u\,X\,v\,Z,\qquad R=Y.
$$
Si $R$ no alcanza $s$, intercambiemos una letra cualquiera de $R$ por una de $L$ de peso $\ge s$.
Existe porque $s,h$ están entonces en $L$.
Queda al menos una grande en $L$.
En el lado izquierdo el intercambio solo reduce una letra.
Ordenemos $R$ de menor a mayor.
Tomemos $B=L\,[m\,n]\,R$ con esas listas definitivas.

Verifiquemos $C\to B$.

- Hasta terminar $X$, usemos (ii).
  El prefijo de $B$ incorpora $u$ adicional en vez de $n$.
  Puede además disminuir alguna letra por el intercambio.
- Desde $m$ hasta terminar $Z$, usemos (ii).
  Las letras $u,v$ sustituyen a $n,m$, con la misma disminución posible.
- Para los cortes restantes leamos desde la derecha.
  Los prefijos hasta terminar $Y$ se sirven por (i).
  El intercambio solo aumenta una letra en ese lado.
  La lectura desde la derecha toma las mayores primero.

Volver a unir parejas partidas conserva la transición.
Si $t$ está en $L$, al invertir tenemos el primer caso del §1.
Si está en $R$, la última letra de $R$ alcanza $s$ y está después de $t$.
Luego tenemos $B\to E$. $\square$

## 5. Forma exacta de las cerradas

**Corolario, a mano.** Se puede reconocer una cerrada por estas tres condiciones simultáneas, salvo inversión.

1. $m$ precede a todas las grandes.
2. Antes de $m$, solo el primer bloque de $C$ puede ser una pareja.
3. Desde el primer bloque con una grande, solo el último bloque puede ser una pareja.

En efecto, el fallo de (a) permite elegir la orientación del punto 1.
Una pareja anterior a $m$ que no sea inicial da (b) al invertir.
Una pareja posterior a $m$ da (b) si ya apareció una grande y queda algún bloque.
Aquí cuenta también una grande en la propia pareja.
Esto prueba las dos direcciones.

**Consecuencia.** En una cerrada, todas las grandes emparejadas pertenecen a una misma pareja.
En particular, si $w,y$ tienen pareja en $C$, están juntas.
Con $p=m$, esta forma exacta permite eliminar la búsqueda de $B,E$ al recorrer predecesores.
La equivalencia no decide qué disposiciones $C$ son alcanzables desde abajo.

**Sin genéricas.** En una cerrada donde solo $m,x$ son sueltas, $w,y$ están juntas.
Las tres marcas son las únicas grandes.
En efecto, hay una sola suelta distinta de $m$ y caben dos grandes emparejadas.
En la orientación del corolario, $[w\,y]$ es el último bloque.
La letra $x$ lo precede inmediatamente.
Las demás parejas van entre $m$ y $x$, con una posible pareja inicial antes de $m$.
Recíprocamente, si las únicas grandes son las tres marcas, esas disposiciones son cerradas.
Esto extiende la recíproca de la [familia sin genéricas](CASO_B_SIN_GENERICAS.md), §2, a todo tamaño.
Usamos aquí $p=m$, condición ya necesaria en el caso B por la proyección cruzada.

## 6. Control y límite

**Intento fallido.** Para un solo paso no basta pedir una grande a cada lado.
Tomemos $c=7$, $(w,x,y)=(0,2,3)$ y $B=1\,[4\,5]\,2\,3\,0$.
La izquierda no alcanza $s=2$ y no hay letra después de $t=0$.
El criterio del §1 descarta la transición.

[Programa](control_tres_rayos.cpp), [registro](tres_rayos.log) y [revisión independiente](REVISION_CRITERIO_TRES_RAYOS.md).
Desde la carpeta de esta nota, se puede compilar con C++17.

~~~sh
clang++ -std=c++17 -O3 control_tres_rayos.cpp -o tres_rayos
./tres_rayos
~~~

Recorrimos todas las asignaciones ordenadas de las marcas.
Para $6\le c\le10$ comparamos el §1 con el buscador de destinos.
En cada caso positivo comprobamos también el destino reducido del §3.
Para $6\le c\le9$ recorrimos todas las disposiciones $C$ con $m$ suelta.
Permitimos incluso parejas de $x$ en abstracto.
Comparamos el §4 con el buscador de cadenas y comprobamos cada $B$ construido.
Los controles dieron estas cantidades, sin discrepancias.

| $c$ | Disposiciones $B$ | Con destino | Disposiciones $C$ | Abiertas |
|---|---|---|---|---|
| 6 | 144 | 72 | 252 | 144 |
| 7 | 2 880 | 1 632 | 6 768 | 4 932 |
| 8 | 43 200 | 26 688 | 136 800 | 112 608 |
| 9 | 604 800 | 398 064 | 2 592 000 | 2 288 412 |
| 10 | 8 467 200 | 5 849 952 | Sin recorrer | Sin recorrer |

El control no interviene en las pruebas.
Sigue pendiente decidir si un predecesor admisible puede tener únicamente destinos cerrados.
