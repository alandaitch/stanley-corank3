# Descenso modular de vértices enteros

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Objetivo

Fije una simplificación de rango tres con $s$ puntos y pesos enteros positivos $a=(a_0,\ldots,a_{s-1})$.
Sea $n$ su suma y $h$ la cantidad requerida de maximales.
Un sitio indica tres exponentes maximales aumentados en uno.
Cada sitio tiene coordenadas positivas y suma $n$.

Usamos [Isometría de las masas](ISOMETRIA_MASAS.md), §§3–5.
Fije órdenes estrictos realizables de los $h$ sitios y permita su clausura.
Elija una asignación de masas de rectas y de duraciones individuales.
Empareje las masas y duraciones restantes.
Conservamos todas las filas matroidales, sin cancelaciones previas entre rectas y puntos.
Llamaremos sistema a estas elecciones y a las condiciones lineales que imponen sobre las coordenadas.
El conjunto de soluciones será $P(a)$.
Permitimos provisionalmente sitios con coordenadas nulas.

**Teorema candidato a mano.**
Hay pesos enteros positivos explícitos $a'$ con estas propiedades simultáneas para todos los sistemas.

1. Los pesos $a'$ separan masas de subconjuntos distintos.
   En particular todo certificado levantado pertenece a algún sistema.
2. Si $P(a')$ no es vacío, tampoco lo es $P(a)$.
   Cada vértice de $P(a')$ determina un vértice de $P(a)$.
   Las partes fraccionarias de las coordenadas se conservan.
3. Si algún sistema tiene un vértice entero para $a'$, hay certificado para $a$.
   Esto incluye el caso de un certificado levantado con emparejamiento rígido.
4. Cualquier solución entera levantada da una solución entera de las **igualdades** originales.
   Se pueden incluir todas las desigualdades activas en esa solución levantada.
   Esta conclusión por sí sola no asegura las demás desigualdades.

Los pesos perturbados pueden ser enormes.
La construcción está destinada a la prueba.
El §5 da un sistema donde la solución entera levantada no garantiza otra entera dentro del mismo sistema.
La geometría sí admite certificados con otros órdenes.

## 2. Un sistema de tamaño controlado

Trabajamos con las $k=3h$ coordenadas de sitios $X$, sin eliminar la tercera.
El total $n$ es una forma en los pesos.
Las igualdades y desigualdades tienen los siguientes orígenes.

- Cada sitio suma $n$.
- Las coordenadas son no negativas y respetan débilmente los órdenes elegidos.
- Cada forma de masa $m_i$ es $n$ menos una suma de hasta tres coordenadas.
  Cada duración $d_j$ es una coordenada o diferencia de dos.
  Se usan las formas de la cámara estricta, aun en la frontera.
- Se exige $m_i=w_L$ para una recta, $d_j=a_p$ para un punto o $m_i=d_j$ para una pareja.
  Aquí $w_L$ suma los pesos de la recta.
  Las etiquetas individuales de $p$ se usan tantas veces como rectas por $p$ menos una.

Escriba cada fila como $uX=v a$ o $uX\le v a$.
Los coeficientes son enteros.
La suma de los valores absolutos en $u$ no supera cinco.
Cada entrada de $v$ tiene valor absoluto a lo sumo uno.
Por tanto, al agregar a la matriz de incógnitas una columna cualquiera de pesos, cada fila tiene norma hasta seis.

El conjunto $P(a)$ es compacto por no negatividad y suma fija.
En todo punto suyo se cumple la identidad completa de numeradores por clausura.
No pueden anularse coordenadas ni coincidir sitios.
En efecto, descarte cajas vacías y repetidas en inclusión y exclusión.
Cada sitio positivo distinto aporta uno al coeficiente de grado $n$ del polinomio $G$ de Isometría.
La intersección de cajas distintas tiene suma de anchos menor.
El coeficiente exigido es $h$, así que deben conservarse todos.
Esto vale también para coordenadas reales, interpretando las potencias como funciones de una variable positiva.
Los puntos enteros de $P(a)$ dan certificados.

## 3. Perturbación y bases

Tome
$$
 M=6^{k+1},\qquad P=\operatorname{mcm}(1,2,\ldots,M),\qquad B=2M+1,
$$
$$
 r=(1,B,\ldots,B^{s-1}),\quad D=1+P B^s,\quad a'=Da+P r.               \tag{1}
$$
Usamos $P$ sin argumento para el módulo y $P(a)$ para el politopo.

Sea $c$ una fila entera no nula con $|c_i|\le M$.
Entonces $c r\ne0$ porque la última potencia presente domina la suma de las anteriores.
Además $|c r|\le M(B^s-1)/(B-1)<B^s$.
Así $c a'\ne0$.
Si $c a\ne0$, conserva su signo.
En particular todas las sumas de subconjuntos levantadas son distintas.
Se recuperan los signos débiles al descender.
Asimismo $a'\equiv a\pmod P$ componente a componente.

En un vértice levantado elija $k$ filas activas con matriz invertible $E$.
Tales filas existen porque, de otro modo, quedaría una dirección local en ambos sentidos.
Llame $F$ a sus coeficientes en los pesos.
Las fórmulas candidatas arriba y abajo son
$$
 X'=E^{-1}Fa',\qquad X=E^{-1}Fa.
$$
Los determinantes de orden $k$ de la matriz de incógnitas tienen valor absoluto hasta $6^k$ por Hadamard.
En particular $|\det E|$ divide $P$.
Por la fórmula de la adjunta y la congruencia se tiene $X'-X\in\mathbb Z^k$.

Considere cualquier otra fila $uX=v a$ o $uX\le v a$.
Multiplique $v-uE^{-1}F$ por $\det E$.
La componente $i$ resulta ser
$$
 \det\begin{pmatrix} E&F_{\cdot i}\\ u&v_i\end{pmatrix}.
$$
Su valor absoluto no supera $6^{k+1}=M$.
Una igualdad válida arriba es entonces identidad lineal tras sustituir la base.
Para cada desigualdad válida arriba, la expresión correspondiente conserva el signo débil abajo.
El signo de $\det E$ es el mismo en ambas comparaciones.
Se concluye que $X\in P(a)$.
Las filas de la base siguen activas y son independientes.
Por tanto $X$ es vértice.
Si hubiera dos bases para el vértice de partida, todas sus igualdades valdrían en ambas imágenes.
La unicidad para una base prueba que determinan el mismo vértice.

Un politopo compacto no vacío tiene algún vértice.
Así queda probado el descenso de factibilidad.
Si el vértice levantado es entero, su imagen también lo es.
Cuando el emparejamiento es rígido, $\ker(1-C)=0$ en Isometría, §4.
La única solución, si existe, es un vértice.
La prueba no supone que todo emparejamiento sea rígido. $\square$

## 4. Soluciones interiores y una equivalencia

Sea $Y'$ una solución entera levantada.
Considere todas sus filas activas, incluidas las igualdades originales.
Elija una base de sus filas independientes en las incógnitas, de tamaño $l\le k$.
Complete esa base con filas coordenadas hasta tener una matriz cuadrada invertible $E$.
Asigne cero al segundo miembro de cada fila añadida.

Esto da un sistema $EX=Fa$.
No se pide que $Y'$ satisfaga las filas añadidas.
Para cada fila activa, $v-uE^{-1}F$ se anula sobre $a'$.
En efecto, su parte $u$ es combinación de las $l$ primeras filas y $Y'$ satisface esas filas.
El mismo argumento de determinantes del §3 anula idénticamente esa diferencia.

Ponga
$$
 Y=Y'-E^{-1}F(a'-a).
$$
El segundo término es entero porque $|\det E|$ divide el módulo.
Para cada fila activa se tiene $uY=v a$.
No se asegura el signo de las filas inactivas. $\square$

Para una simplificación fija son equivalentes las siguientes condiciones.

- Para todo peso entero positivo, algún sistema tiene un vértice entero.
- Lo mismo vale restringiendo los pesos a los de (1).

La segunda implica la primera por el §3.
La recíproca usa que los pesos de (1) son enteros positivos.
Esta equivalencia se refiere a la propiedad adicional de tener un vértice entero.
No se la identifica con la mera existencia de certificados.

## 5. Una cámara que pierde los puntos enteros

Use [Coordenada libre](COORDENADA_LIBRE.md), §§2–3.
Hay seis puntos, ternas $045,135,234$ y siete sitios.
Parta de seis pesos originales iguales a uno y aplique (1).
En este apartado $n$ denota el total levantado.
Escriba $v_i=a'_i$, $w_i=a'_{i+3}$ y $z_i=v_{i+1}+w_i$.
Use índices módulo tres, con $j=i+1,k=i+2$.
Elija un entero $c$ con
$$
 n+w_0<2c<n+w_1.                                                      \tag{2}
$$
Existe porque $w_1-w_0=P(B^4-B^3)>2$.

En la notación de esa nota,
$$
 C=(z_0,z_1,z_2),\qquad
 Q_i=(A_i,c-z_i,n-c-v_k),\qquad P_i=(v_j,n-c-v_j+w_j,c-w_j),
$$
donde las últimas dos ternas siguen el orden de ejes $(i,j,k)$ y $A_i=z_i+v_k$.
En cada eje, las entradas se ordenan por grupos estrictamente separados.
Primero viene el mínimo de $P$, luego las otras dos de $Q$, el centro, las otras dos de $P$ y el máximo de $Q$.
Aquí $P$ dentro de una terna designa la familia de sitios.
En efecto, cada peso está entre $D$ y $(1+1/B)D$.
Por (2), $c$ está entre $3.5D$ y $3.5(1+1/B)D$.
Así las cinco escalas respectivas son $1,1.5,2,2.5,3$ veces $D$, con error menor que $10D/B$.

Tampoco hay empates internos.
Para las dos entradas de $Q$ en el eje $l$, la igualdad exigiría $2c=n+w_{l-1}$.
Para las dos de $P$ exigiría $2c=n-v_l+w_l+w_{l-1}$.
Como $w_0>v_l$ y una de las dos $w$ alcanza $w_1$, este último valor supera $n+w_1$.

Denote por $x_{il},y_{il}$ las entradas de $Q_i,P_i$ respectivamente para $l\ne i$.
Los órdenes dan directamente las duraciones
$$
 d_i(C)=w_i,\quad d_i(Q_i)=v_k,\quad d_i(P_i)=v_j,
 \quad d_j(P_i)=w_j,\quad d_k(P_i)=v_k.
$$
En efecto, los máximos de comparación correspondientes son $P_i,C,0,Q_k,Q_j$ respectivamente.
Los seis $d_l(Q_i)$ para $l\ne i$ valen $x_{il}$ porque $Q_i$ tiene el máximo del eje $i$.

Las primeras quince duraciones son exactamente las entradas individuales requeridas.
Por la identidad de numeradores de la nota citada, hay un emparejamiento que cancela las seis restantes.
Fije uno de ellos y el orden estricto obtenido.
El sistema tiene una solución entera levantada.

Abajo, toda solución de ese sistema debe conservar las primeras quince ecuaciones con pesos unitarios.
Determinan las coordenadas de $C$, los mínimos de $P_i$, los máximos de $Q_i$ y
$$
 y_{ij}=1+x_{kj},\qquad y_{ik}=1+x_{jk}.
$$
Las sumas de los sitios dan
$$
 x_{ij}+x_{ik}=3,\qquad x_{kj}+x_{jk}=3.
$$
Por tanto todos los $x_{i,i+1}$ tienen un mismo valor $u$ y todos los $x_{i,i+2}$ valen $3-u$.
En el eje uno, (2) pone $x_{01}$ por encima de $x_{21}$.
En el eje dos pone $x_{12}$ por debajo de $x_{02}$.
En la clausura se necesitan $u\ge3-u$ y $u\le3-u$.
Así $u=3/2$.
No hay solución entera para ese sistema.
Por el §3 el politopo original tiene una solución real.
El mismo argumento excluye vértices enteros arriba en ese sistema.

La geometría original sí admite íntegramente los sitios de Coordenada libre con $c=3$ o $c=4$.
Hay que permitir cambios en el orden o el emparejamiento.
El ejemplo muestra el alcance exacto del descenso de vértices.

## 6. Control

El [programa](control_descenso_rigido.py) usa Python 3.10 o posterior y SymPy 1.14.
El [registro](descenso_rigido.log) recoge 24 300 pruebas de signo y congruencia en sistemas auxiliares de tres incógnitas.
Las 25 bases elegidas dan módulo efectivo seis.
Se comprobó además el intervalo de la cámara del §5 sustituyendo el módulo por $4,24,240$.
En los tres casos se obtuvo el único valor descendido $c=7/2$.
La prueba a mano mantiene el módulo de (1) y no depende del control finito.
