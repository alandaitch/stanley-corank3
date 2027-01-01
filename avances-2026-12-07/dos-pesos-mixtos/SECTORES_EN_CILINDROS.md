# Sectores en una unión de tres cilindros

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Sectores sobre la unión

En $\mathbb N^3$ tome tres cilindros $U_x,U_y,U_z$.
Cada $U_i$ es libre en el eje $i$.
En las otras dos coordenadas use un ideal de orden finito, posiblemente vacío.
Ponga $C=U_x\cup U_y\cup U_z$.

Llame cono de $i$ desde $u$ a los puntos $v$ con
$$
                 v_i\ge u_i,\qquad v_j\le u_j\quad(j\ne i).
$$
Si $u\in U_i$, todo ese cono está en $U_i$.
Un sector de color $i$ debe contener esos conos desde todos sus puntos.

**Lema candidato SCINX1.**
Existe una partición de $C$ en sectores $D_i\subseteq U_i$.
Puede fijarse cualquiera de los tres ejes para la construcción siguiente.
No se pide colorear el resto del ortante.

**Prueba.**
Distinga el eje $z$.
Escriba
$$
 U_x=\{(x,y,z):z<P(y)\},\quad
 U_y=\{(x,y,z):z<Q(x)\},\quad
 U_z=\{(x,y,z):(x,y)\in E\}.
$$
Aquí $P,Q$ son funciones enteras no negativas no crecientes.
El conjunto $E$ es un ideal de orden.

Para $(x,y)\notin E$, coloree la columna de $C$ por $x$ si $P(y)>Q(x)$.
En otro caso use $y$.
Toda posición coloreada pertenece al cilindro de su color.
Tome $D_x,D_y$ como uniones de los conos respectivos desde las posiciones coloreadas.
Quedan en sus cilindros.

Son disjuntos.
Si un cono de $x$ desde $u$ corta otro de $y$ desde $v$, se tiene
$u_x\le v_x$ y $u_y\ge v_y$.
Pero entonces
$$
                    P(u_y)>Q(u_x)\ge Q(v_x)\ge P(v_y)\ge P(u_y).
$$

Tome $D_z=C\setminus(D_x\cup D_y)$.
Está en $U_z$ porque ya se colorearon las columnas exteriores a $E$.
Sea $w\in D_z$ y tome $v$ en su cono de $z$.
Se tiene $v\in U_z$.
Suponga que $v$ pertenece al cono de $x$ desde una posición coloreada $u$.
Resulta
$$
                   u_x\le v_x\le w_x,\qquad u_z\ge v_z\ge w_z .
$$
Como $(u_x,u_y)\notin E$ y $(w_x,w_y)\in E$, necesariamente $u_y>w_y$.
Entonces $w$ pertenece al mismo cono de $x$, contradicción.
El argumento para $y$ intercambia las dos coordenadas.
Así $v\in D_z$ y concluye la prueba. $\square$

La asignación inicial en las columnas exteriores puede cambiarse.
Basta exigir un color común por columna no vacía, pertenencia al cilindro elegido
y ausencia de parejas de colores $x,y$ con $u_x\le v_x$, $u_y\ge v_y$.
Son condiciones necesarias porque dos conos de esos colores se cortarían.
La constancia en la columna se obtiene bajando hasta $z=0$.
Con esos datos, el sector $D_z$ construido es máximo por inclusión.
En efecto los otros dos sectores deben contener los conos usados.

## 2. Una sola partición para todos los pesos

Escriba $H_B=\sum_{u\in B}t^{|u|}$.
Sea $\Gamma\subseteq C$ un ideal de orden finito que contiene todos los cruces
$U_i\cap U_j$ para $i\ne j$.
Para cada entero $f\ge0$ tome $\Gamma_f$ como en
[Inserción por sicigias](INSERCION_POR_SICIGIAS.md), §1.
Agregue a $\Gamma$ los primeros $f$ ausentes de cada rayo de cada cilindro.
En particular $\Gamma_0=\Gamma$.

**Lema candidato SCINX2.**
Tome cualquier partición de SCINX1.
Use $s(u)=i$ en $D_i$ y defina
$$
                 \psi(u)=u+e_{s(u)},\qquad A=C\setminus\psi(C).
$$
La aplicación $\psi$ es inyectiva.
Se tiene
$$
             H_A=(1-t)H_C,\qquad
             \Gamma_{f+1}=\psi(\Gamma_f)\sqcup A
             \quad\text{para todo }f\ge0.                             \tag{1}
$$
En particular $A$ es finito.
Para el orden inducido en $A$, cada elemento tiene su grado usual.
No exigimos que $A$ sea puro.

**Prueba.**
La imagen de cada punto tiene su mismo color.
Esto da inyectividad porque en cada color hay una traslación fija.
Sigue la primera identidad de (1).

Cada $v\in C\setminus\Gamma$ pertenece a un solo cilindro $U_i$.
Ese es su color.
Si ocupa el lugar $k\ge2$ entre los ausentes de su rayo,
entonces $v-e_i$ ocupa el lugar anterior y tiene el mismo color.
Por tanto $v\in\psi(C)$.
Esto prueba $A\subseteq\Gamma_1$.
El conjunto $\Gamma_1$ es finito porque solo hay finitos rayos.

Para $v=\psi(u)\notin\Gamma$ la dirección usada es la de su único cilindro.
Si $v$ es el primer ausente de ese rayo, $u\in\Gamma$.
En otro caso los índices de ambos ausentes difieren en uno.
Así $v\in\Gamma_{f+1}$ equivale a $u\in\Gamma_f$.
Cuando $v\in\Gamma$ ambos pertenecen ya a $\Gamma$.
Se obtiene (1). $\square$

## 3. Aplicación a las pilas

Considere una traslación simultánea válida de
[Cilindros de inserción](CILINDROS_DE_INSERCION.md), §2, en corrango tres.
Se agrega una clase paralela completa que antes estaba ausente.
Por [Árbol de solapes](ARBOL_DE_SOLAPES.md), §3, los ideales obtenidos son los $\Gamma_f$ anteriores.
Los cruces están en $\Gamma$.
Si $d$ es el grado maximal inicial, $\Gamma_f$ es puro de grado $d+f$.
Además $H_A$ es la serie de la contracción, de grado $d+1$.

Resulta una sucesión de pasos de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.
En cada maximal use el color de SCINX1.
La monotonía en la capa se sigue de la propiedad de los conos.
Por (1) los maximales se mueven a maximales.
Los adicionales solo aparecen en el primer paso y pertenecen a $A$.
Si un adicional $v$ violara la regla de la recta con un maximal de color $i$,
entonces $v-e_i$ pertenecería al cono de ese maximal.
Así $v=\psi(v-e_i)$, imposible.
El color se conserva al repetir el punto porque $\psi$ conserva los sectores.
Se cumplen las reglas tipadas en todo el bloque.
Los datos guardados de otros puntos se trasladan con cada maximal movido.

Esta conclusión permite concatenar inserciones válidas por clases completas.
No garantiza la existencia de los cilindros en cada paso.

## 4. El dominio importa

Tome
$$
 U_x=\{y\le1,z=0\},\qquad U_y=\{z\le1,x=0\},\qquad
 U_z=\{x\le1,y=0\}.
$$
En $(1,1,0),(0,1,1),(1,0,1)$ los colores obligados son $x,y,z$ respectivamente.
No se pueden extender al ortante.
En $(1,1,1)$ cualquier color contradice uno de ellos al bajar otra coordenada.
Esto excluye solo las extensiones de sectores subordinados a estos cilindros.
[Separación del ortante](SEPARACION_DEL_ORTANTE.md) estudia el problema de las firmas sobre maximales.

Los cilindros de este ejemplo dan una inserción.
Tome $\Gamma$ con todos los monomios hasta grado uno.
Corresponde al uniforme de rango tres sobre cuatro puntos de peso uno.
La unión de los cruces es $\Gamma$.
Al insertar un quinto punto genérico de peso uno, $\Gamma_1$ llega a todo el grado dos.
Para $f\ge1$ los maximales son las tres permutaciones cíclicas de cada terna
$(f+1,0,0)$ y $(f,1,0)$.
En efecto cada rayo de $U_x$ tiene $y=0$ o $1$ y $z=0$.
Sus últimos puntos son los indicados y los demás cilindros dan las permutaciones.
Así se obtiene pureza y por (1) la serie requerida con
$H_A=1+2t+3t^2$, correspondiente a cuatro rayos de masa uno.

## 5. Controles

El [programa](sectores_en_cilindros.py) produce el [registro](sectores_en_cilindros.log).
Las pruebas son a mano.

Se usaron las 8 000 ternas de bases contenidas en el cuadrado $\{0,1,2\}^2$.
Incluyen las vacías.
Se comprobó la monotonía en los 607 500 puntos coloreados dentro de $\{0,\ldots,6\}^3$.
Para cada terna se ensayaron dos ideales iniciales, admitiendo coincidencias.
El primero es la unión de los cruces.
El segundo es la parte de $C$ en $\{0,1,2\}^3$.
Se verificó la recurrencia (1) hasta peso tres en ambos casos.
En el ejemplo del §4 se comprobaron los maximales hasta peso diez.

~~~sh
python3 -B sectores_en_cilindros.py | diff - sectores_en_cilindros.log
~~~
