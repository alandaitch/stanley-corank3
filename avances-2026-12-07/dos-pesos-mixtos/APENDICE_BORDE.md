# Apéndice al borde. Solapes y transporte hacia pesos mayores

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Planteo

Use la notación de [Transporte exacto](TRANSPORTE_EXACTO.md).
Sean $c\ge2$ el corrango y $T$ la masa exterior.
Ponga $D=T-c+1$ y $[a]=1+t+\cdots+t^{a-1}$, con $[0]=0$.
La serie objetivo para peso $f$ es
$$
 H_f=[f]R+t^f S,\qquad \deg R=D.
$$
Parta de un certificado para $H_f$.
Cada maximal tiene grado $f+D-1$.
Elija en cada maximal un eje cuyo exponente alcance $f-1$.
Llamaremos admisible a ese eje.
Exigimos que esta elección exista.

Para $a\ge0$, aumente en $a$ unidades cada exponente elegido.
Conserve todos los demás exponentes.
Escriba $J_a$ para la serie de la unión resultante de cajas.
La unión es pura, incluso si dos maximales pasan a coincidir.
Queremos decidir cuándo $J_a=H_{f+a}$.

**Resultados candidatos a mano.**

- En el borde $f=D+1$, todo transporte creciente tiene exceso coeficiente a coeficiente, posiblemente nulo.
  Calculamos el exceso completo.
  Un grafo decide si alguna elección transporta exactamente.
  Para $c=3$ y $f=T-1$, [Borde del transporte](BORDE_TRANSPORTE.md) garantiza ejes admisibles.
- Damos un criterio para transportar desde cualquier peso inicial hacia todos los mayores.
  Basta acertar en un solo peso mayor o igual que $D+2$.
  La elección inicial de ejes se mantiene fija.
- En corrango tres, para ejes máximos admisibles, basta acertar al alcanzar $D+1$.

## 2. Identidad para un peso inicial cualquiera

Para cada eje $i$, agrupe las cajas asignadas a ese eje.
Sea $U_i(a)$ su unión después del aumento y $E_i$ su proyección omitiendo $i$.
La proyección es independiente de $a$ y tiene grado hasta $D$.
El cilindro $C_i$ prolonga esa proyección indefinidamente sobre el eje $i$.
Ponga $C=\bigcup_i C_i$ y denote por $H_X$ la serie de cualquier conjunto $X$.

Defina los polinomios de solapes
$$
 K_a=\sum_i H_{U_i(a)}-J_a,\qquad
 K_\infty=\sum_i H_{C_i}-H_C,\qquad
 B=\sum_i H_{E_i}-R .
$$
Cada punto compartido por $k$ grupos aporta $k-1$ copias.
Los cruces de cilindros distintos son finitos.
En efecto, cada coordenada está acotada por $D$ en tal cruce.
Por inclusión,
$$
 0\le K_0\le K_a\le K_\infty
$$
coeficiente a coeficiente.
Cuando $f+a\ge D+1$, tenemos $K_a=K_\infty$.
Cada caja alcanza entonces el exponente $D$ en su eje elegido.
Por tanto conserva todo punto compartido del cilindro correspondiente que proyecta sobre esa caja.

En cada fibra de $U_i(0)$ la longitud aumenta en $a$.
Así
$$
 H_{U_i(a)}=t^aH_{U_i(0)}+[a]H_{E_i}.
$$
Sume sobre los ejes y use $H_{f+a}=t^aH_f+[a]R$.
Resulta
$$
 \boxed{J_a-H_{f+a}=t^aK_0-K_a+[a]B.}                               \tag{1}
$$
Esta identidad decide cualquier aumento particular, incluso antes de alcanzar $D+1$.

## 3. Fórmula del borde

Tome $f=D+1$.
Entonces $K_a=K_0=K_\infty$ para todo $a$.
Escriba $k_j=[t^j]K_\infty$.

**Monotonía.**
Para $j\ge D$, se cumple $k_j\ge k_{j+1}$.
Para probarlo, ordene los ejes.
Para cada punto $v$ de $C$, liste los índices $i$ con $v\in C_i$.
Etiquete las copias del solape con todos esos índices salvo el primero.
En grado $j+1$, cada etiqueta $i$ cumple $v_i\ge1$.
En efecto, la suma de las coordenadas restantes no supera $D$.
Envíe la copia $(v,i)$ a $(v-e_i,i)$.
El nuevo punto sigue en todos los cilindros previamente incidentes.
El índice omitido anteriormente sigue presente y precede a $i$.
Por tanto $i$ sigue siendo una etiqueta válida.
La aplicación es inyectiva.

La revisión independiente propuso la siguiente precisión.
Si $k_j>0$, elija una etiqueta $i$ presente en grado $j$.
Tome una copia $(v,i)$ de ese grado con $v_i$ máximo para la etiqueta elegida.
No puede tener preimagen.
Si $v_i=j$, el punto $v+e_i$ no pertenece a otro cilindro.
En otro caso, una preimagen permitiría restarle $e_\ell$ con $\ell\ne i$ y $v_\ell>0$.
La etiqueta $i$ seguiría siendo válida.
Obtendríamos otra copia de grado $j$ con mayor coordenada $i$.
Así $k_j>k_{j+1}$ siempre que $j\ge D$ y $k_j>0$.

**Cálculo del exceso.**
Hasta grado $D$, los cilindros y el certificado original coinciden.
Además, $(1-t)H_f$ coincide con $R$ hasta ese grado.
Luego $B-(1-t)K_\infty=(1-t)H_C-R$ se anula hasta grado $D$.
Como $\deg B\le D$, los coeficientes posteriores son diferencias de los $k_j$.
Por (1),
$$
 \boxed{J_a-H_{f+a}=t^{D+1}[a]\sum_{j\ge0}(k_{D+j}-k_{D+j+1})t^j.}    \tag{2}
$$
Todos los coeficientes son no negativos.
Para $a>0$, el exceso total es $a k_D$.
El transporte acierta para algún $a>0$ exactamente cuando acierta para todos.
La condición es $k_D=0$.

**Criterio por componentes.**
Tome los maximales originales como vértices.
Una dos vértices $u,v$ si
$$
 \sum_\ell\min(u_\ell,v_\ell)\ge D .
$$
Esto equivale a compartir algún divisor de grado $D$.
Por tanto $k_D=0$ exactamente cuando cada componente tiene un solo eje elegido.
Se puede lograr si y solo si cada componente admite un eje común.
Basta intersectar los conjuntos de ejes admisibles de sus vértices.

En el ejemplo sin empates del [borde](BORDE_TRANSPORTE.md), los maximales son
$$
 (2,1,1),\quad(0,1,3),\quad(0,0,4).
$$
Los dos primeros comparten el divisor $yz$ de grado $D=2$.
Sus únicos ejes admisibles son distintos.
El cruce de los dos cilindros tiene exponentes $(0,j,k)$ con $0\le j,k\le1$.
Así $k_2=1$ y $k_j=0$ para $j>2$.
Por (2), el exceso vale $t^3[a]$ para todo aumento $a$.

## 4. Extensión antes del borde

Vuelva a un peso inicial $f\ge1$ con ejes admisibles elegidos.
Las siguientes condiciones son equivalentes.

1. Para algún $a>0$ con $f+a\ge D+2$, la igualdad $J_a=H_{f+a}$ se cumple.
2. Para todo $a\ge0$, se cumple $J_a=H_{f+a}$.
3. Se cumplen a la vez
   $$
    (1-t)H_C=R,\qquad K_0=K_\infty.                                  \tag{3}
   $$

**Prueba.**
Suponga la primera condición.
El certificado trasladado coincide con los cilindros hasta grado $D+1$.
En efecto, cada exponente aumentado alcanza $f+a-1\ge D+1$.
Así $(1-t)H_C$ coincide con $R$ hasta grado $D+1$.
En ese último grado se obtiene $k_D-k_{D+1}=0$.
La monotonía estricta del §3 obliga $k_D=0$.
Por cierre bajo divisores ya no hay cruces a partir de ese grado.
Escriba
$$
 P=B-(1-t)K_\infty,\qquad Q=B-(1-t)K_0.
$$
Por (1), si $f+a\ge D+1$,
$$
 (1-t)(J_a-H_{f+a})=P-t^a Q.
$$
Ya vimos que $P$ se anula hasta grado $D+1$.
Los coeficientes posteriores también se anulan por ausencia de cruces.
Por tanto $P=t^aQ=0$, luego $P=Q=0$.
Esto equivale a (3), pues $(1-t)H_C=\sum_i H_{E_i}-(1-t)K_\infty$.

Recíprocamente, (3) implica $K_a=K_\infty$ para todo $a\ge0$ por inclusión.
Sustituya $B=(1-t)K_\infty$ en (1).
Se obtiene la segunda condición.
La segunda implica la primera. $\square$

Las dos comprobaciones de (3) son finitas.
Para la primera basta comparar hasta grado $D$ y descartar solapes en grado $D$.
En efecto, $(1-t)H_C=R$ obliga $k_j$ constante desde $j=D$.
Por finitud esa constante es cero.
Recíprocamente, sin cruces en grado $D$, tampoco puede haberlos después por cierre bajo divisores.
Entonces $(1-t)H_C$ termina en grado $D$.
Para la segunda basta verificar que cada punto compartido siga en cada grupo incidente.

**Ejemplo del límite para ejes admisibles.**
La revisión independiente aportó el siguiente ejemplo.
Tome $U_{3,4}$ con tres pesos exteriores unitarios, $D=1$ y $f=1$.
El certificado inicial tiene maximales $x,y,z$.
Elija los ejes siguientes en ciclo, todos admisibles.
Para $a=1$ resultan $xy,yz,zx$, con la serie correcta $1+3t+3t^2$.
Para $a=2$ resultan $xy^2,yz^2,zx^2$.
Su grado dos tiene seis monomios, frente a los tres pedidos.
En efecto, $R=1+2t$ y $S=1$.
Estos ejes elegidos no eran máximos.

## 5. Ejes máximos en corrango tres

Suponga $c=3$, $1\le f\le D$ y elija ejes admisibles de exponente máximo.
Tome $\delta=D+1-f$.
Si $J_\delta=H_{D+1}$, entonces $J_a=H_{f+a}$ para todo $a\ge0$.

**Prueba.**
Cada exponente transversal es menor que $D$.
En efecto, dos exponentes al menos $D$ excederían el grado $f+D-1$.

Use $P,Q$ del §4.
Tenemos $P=t^\delta Q$.
Los cilindros coinciden con el certificado trasladado hasta grado $D$.
Como al principio del §3,
$$
 P=t^{D+1}W,\qquad W=\sum_{j\ge0}(k_{D+j}-k_{D+j+1})t^j .
$$
Luego $Q=t^f W$ y
$$
 K_\infty-K_0=t^f[\delta]W.                                       \tag{4}
$$
Si $k_D=0$, tenemos $W=0$ y se cumple (3).
Suponga $k_D>0$.
Por la monotonía estricta, $W(0)>0$.
La comparación en grados $f$ y $D$ de (4) da
$$
 [t^f](K_\infty-K_0)>0,\qquad [t^D]K_0=k_{D+\delta}.              \tag{5}
$$

**Un eje con exponente fijo.**
La primera desigualdad indica un punto compartido de grado $f$ que perdió una copia.
Sea $i$ el grupo original que no lo contiene.
Como todos los exponentes elegidos alcanzan $f-1$, ese punto solo puede ser $fe_i$.
Así todos los exponentes elegidos del grupo $i$ valen $f-1$.
Los otros dos exponentes de cada maximal de ese grupo suman $D$.
Cada uno mide entre $\delta$ y $f-1$, pues el eje elegido es máximo.
En particular, $\delta\le f-1$.
Hay otro grupo $j$ con exponente transversal $i$ al menos $f$.
Llame $k$ al tercer eje.

**Comparación de los cruces.**
Cuente primero el cruce entre $j,k$.
Luego agregue el cruce de $i$ con la unión de ambos.
Así cada punto compartido por los tres aporta dos copias.
Compare los cilindros en grado $D+\delta$ con los grupos originales en grado $D$.

En el segundo cruce, reste $\delta e_i$.
La coordenada $i$ mide al menos $\delta$, por la cota transversal $D$.
Mide a lo sumo $D-1$, por ser transversal en el otro cilindro.
Al restar, mide hasta $f-2$.
Las otras dos coordenadas miden hasta $f-1$ por el grupo $i$.
Las proyecciones siguen cubiertas por cierre bajo divisores.
Cada exponente elegido mide hasta $f-1$ en la imagen.
Cualquier caja de ese grupo alcanza ese valor en su eje.
Así la imagen pertenece a ambos grupos originales.
Esta inyección omite el punto $(f-1,\delta,0)$ en el orden $i,j,k$.
Ese punto pertenece al grupo original $i$ por las cotas anteriores.
También pertenece al grupo original $j$ por la caja que cubre $fe_i$ transversalmente.

En el primer cruce fije el valor de la coordenada $i$.
Considere únicamente cortes no vacíos.
En $C_j$, sea $b$ el mayor valor posible de la coordenada $k$.
En $C_k$, sea $a$ el mayor valor posible de la coordenada $j$.
Si $a\ge b$, reste $\delta e_j$.
La coordenada $j$ mide inicialmente entre $\delta$ y $D-1$.
Al restar queda a lo sumo $f-2$.
La caja original de $j$ que alcanza $b$ contiene la imagen.
La caja original de $k$ que alcanza $a$ también la contiene.
En efecto, su exponente elegido en $k$ alcanza $a\ge b$ por maximalidad.
Si $b>a$, intercambie los papeles.
Esto da una inyección porque la elección depende solo del corte conservado.

En total obtenemos $[t^D]K_0>k_{D+\delta}$, contradiciendo (5).
Queda demostrado el resultado. $\square$

El criterio decide la elección dada.
Si falla, otro certificado o una elección distinta podrían servir.
No se afirma existencia en todos los pesos.

## 6. Cota del exponente elegido

**Corolario a mano para cualquier corrango $c\ge2$.**
Ponga $n=f+T$.
Sea $w_*$ la masa máxima de un hiperplano que evita el centro.
Suponga que cierta elección admisible transporta exactamente a un peso mayor $g\ge D+2$.
Entonces algún maximal original tiene exponente elegido de valor hasta $n-w_*-1$.
En particular, si
$$
 c\,w_*>(c-1)n,
$$
ningún certificado admite ese transporte eligiendo solo exponentes máximos.

En efecto, por el §4 se conservan las marcas y las proyecciones del transporte.
En peso $g$ cada eje elegido es el único de exponente mayor que $D$.
Por [Transporte exacto](TRANSPORTE_EXACTO.md), fórmula (5), alguna celda tiene distancia $w_*-c+1$.
La marca que realiza esa distancia tiene grado al menos $w_*-c+1$.
Proviene de un maximal original de grado $n-c$.
Su exponente elegido es a lo sumo
$$
 (n-c)-(w_*-c+1)=n-w_*-1.
$$
Con la desigualdad indicada, esto queda por debajo del promedio $(n-c)/c$.
Así ese exponente no puede ser máximo.

Por ejemplo, tome $m$ puntos unitarios colineales y dos puntos genéricos unitarios.
Elija como centro uno de los genéricos.
Es la configuración de [la obstrucción cuadrática](OBSTRUCCION_CILINDROS.md) con $f=1$.
Aquí $c=3$, $n=m+2$ y $w_*=m$.
El corolario se aplica para todo $m>4$, sin exigir divisibilidad.

Siempre existe algún centro que evita esta obstrucción numérica.
Todos los hiperplanos de masa mayor que $(c-1)n/c$ comparten un punto.
En efecto, suponga que su intersección es vacía.
Parta del conjunto completo.
En cada paso elija un hiperplano que reduzca estrictamente la intersección actual.
Como se intersectan cerrados, el rango disminuye estrictamente.
Bastan hasta $c$ pasos, pues la matroide no tiene lazos.
Pero cada complemento tiene menos de $n/c$ elementos.
Esos complementos no pueden cubrir los $n$ elementos.
Esta contradicción prueba la existencia del centro.
No garantiza certificados.

## 7. Control finito

Ejecuté el [programa](control_apendice_borde.py) con Python 3.10 o posterior y aserciones activas.
Véase el [registro](apendice_borde.log).

Tomé $2\le c\le4$, $0\le D\le3$ y $1\le f\le D+1$.
Recorrí uno o dos maximales distintos de grado $f+D-1$.
Para $c=3$ y $D\le2$ también tomé tres.
Probé todas las elecciones admisibles.
Calculé $R$ mediante las primeras diferencias de los cilindros hasta grado $D$.
Es necesario ese valor para acertar al alcanzar el borde o después.
Así se incluyen casos ajenos a matroides.

Probé todos los aumentos desde uno hasta $D+3-f$.
Comparé directamente con $t^aJ_0+[a]R$.
Hubo 20012 elecciones, incluidas 5754 en el borde.
En 919 casos anteriores al borde se cumplieron las hipótesis del §5.
También verifiqué los dos ejemplos.
El control no interviene en las pruebas.
