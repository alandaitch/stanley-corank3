# Recortar la referencia después de fijar los extremos

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Volver a mayorar en el tramo central

Escriba $S_x(j)$ para la suma de las $j$ mayores entradas de $x$.
Si $b,x$ tienen igual tamaño e igual suma, use $b\preceq x$
cuando $S_b(j)\le S_x(j)$ para todo $j$.

**Lema candidato RRLX1.** Sea $b\preceq x$.
Sea $y$ la lista de las $p$ mayores y las $s$ menores entradas de $x$,
con $1\le p+s\le |x|$, sin repetir posiciones.
Sea $a$ cualquier sublista de $p+s$ posiciones de $b$.
Existe $z\preceq y$ con $z_i-a_i$ de un solo signo, permitiendo ceros.

Si las sumas coinciden basta tomar $z=a$.
Para el caso general, por negación suponga $\sum a_i\le\sum y_i$.
Elija un umbral $\lambda$ tal que
$$
            z_i=\max(a_i,\lambda),\qquad \sum z_i=\sum y_i .
$$
Existe por continuidad y crecimiento sin cota superior.

Para $j\ge p$, las $p+s-j$ menores entradas de $y$ son las menores de $x$.
La suma de cualesquiera $p+s-j$ entradas de $a$ las alcanza al menos,
por mayoración y paso a los complementos en las listas originales.
Lo mismo vale para $z$ porque $z_i\ge a_i$.
Restando del total común resulta $S_z(j)\le S_y(j)$.

Sea $h$ la cantidad de entradas de $a$ mayores que $\lambda$.
Para $j\le\min(h,p)$ se tiene
$$
                   S_z(j)=S_a(j)\le S_b(j)\le S_x(j)=S_y(j).
$$
Si $h<p$, el tramo restante desde $h$ hasta el total es lineal para $S_z$
y cóncavo para $S_y$.
Basta la comparación en sus extremos.
Esto prueba RRLX1. $\square$

## 2. El perfil central de una terna

**Teorema candidato RRLX2.** En [Aplanar perfiles](APLANAR_PERFILES.md), APLEX3,
puede exigirse
$$
                      |G-B|\le 3D/2
$$
y usarse $c=3D/2$ en las cotas de $F,H$.
Los tres perfiles quedan a distancia a lo sumo $4D$ de $B$ en cada índice.

Conservemos la notación del §3 de esa nota.
Las tres listas de longitud $m=2q$ mayoran una referencia común $b$.
Cada lista tiene amplitud a lo sumo $D$.
Se resta la media común y se eligen los puestos por
[Ternas de listas](TERNAS_Y_LINEAS.md), TELX2.
Sean $U$ el perfil superior del primer puesto, $V$ el inferior del último,
$x$ la lista del puesto central y $P$ su perfil superior.
Ponga $C=P_q$ y $W=U-V$.
La rotación desde la mitad del orden decreciente de $x$ tiene perfil $R$ entre $V$ y $U$.
El perfil $B$ de $b$ también está entre ambos.

Si $D=0$ no hay nada que probar.
Si $W_q<D$, use directamente $G=R$.
En efecto $B$ y $R$ están entre los perfiles extremos de $x$.
La diferencia entre estos en cada índice $j$ es
$$
                    P_j+P_{m-j}\le2P_q=2C\le W_q
$$
por concavidad y la elección del puesto central.

Suponga ahora $W_q\ge D$.
Los índices de anchura $W_j<D$ son dos intervalos
$0,\ldots,l$ y $m-r,\ldots,m$, con $l,r<q$.
Fije las primeras $l$ y las últimas $r$ entradas de la lista rotada.
El tramo libre consta precisamente de las $q-r$ mayores y las $q-l$ menores entradas de $x$.
Llámelo $y$.
En esos lugares la referencia es $a=(b_{l+1},\ldots,b_{m-r})$.

Use RRLX1 para elegir $z\preceq y$.
Si se intercala $z$ entre los dos extremos fijados,
el error respecto de $B$ recorre monótonamente el intervalo entre
$$
                       R_l-B_l,\qquad R_{m-r}-B_{m-r}.
$$
En efecto todas las diferencias $z_i-a_i$ tienen un mismo signo,
y la suma de $z$ conserva la masa del tramo.
Ambos errores tienen valor absoluto menor que $D$ por las anchuras elegidas.

Use ahora [Redondeo de permutaciones](REDONDEO_DE_PERMUTACIONES.md), §1,
con parámetro igual a la mitad de la amplitud de $y$.
Se puede reemplazar $z$ por una permutación de $y$ variando cada prefijo a lo sumo $D/2$.
Esto da una permutación completa de $x$ con perfil a distancia a lo sumo $3D/2$ de $B$.

Aplique la reparación de comparaciones de APLEX3.
Solo se modifica un índice por intercambio.
En una infracción superior se baja desde encima de $U_j\ge B_j$ en a lo sumo $D$.
En una inferior se sube desde debajo de $V_j\le B_j$ en a lo sumo $D$.
Así se conserva la nueva banda.
Como los índices modificados cumplen $W_j\ge D$, no se cruza la cota opuesta.
La misma disminución estricta de la suma de infracciones da la terminación.
Queda el perfil $G$ requerido entre $V$ y $U$.

Finalmente APLEX2 con $c=3D/2$ da $F\ge G\ge H$.
Las distancias de los extremos a $B$ no superan $2c+D=4D$.
Esto prueba RRLX2. $\square$

## 3. Aplicación a las cadenas de rectas

**Corolario candidato RRLX3.** En APLEX4 basta $M\ge18\Delta$.
En particular, se admite una razón entre pesos extremos a lo sumo $19/18$.
Para una sola capa sigue disponible la cota $M\ge10\Delta$ de APLEX4.

Se mantienen todas las hipótesis geométricas de TELX1.
Con $D=2\Delta$ y la referencia palindrómica de APLEX4,
use RRLX2 para las ternas y APLEX2 con $c=3D/2$ para los demás extremos.
La primera preparatoria permanece a distancia a lo sumo $3\Delta$ de $B$.
Todos los perfiles $X,Y$ quedan a distancia a lo sumo $4D$ de $B$.
Por tanto
$$
       |X_j-Y_j|\le8D,\qquad
       2M-8D\le X_{j+1}-Y_j\le2M+9D
$$
donde existan los índices.
Como $M\ge9D$, basta un peso para el primer avance.
La segunda diferencia está entre $M+\Delta$ y $3M$.

La inversión de palabras sigue conservando las bandas por la simetría de $b$.
Con $c\ge D$ se conservan los extremos de masa máxima.
En el regreso de una tercera fila, un corte modificado gana en la dirección favorable al menos $c$.
La diferencia de las dos sumas comparadas alcanza entonces $b_{j+1}+c$,
al menos la máxima masa de pareja.
Cuando ambas sumas se mantienen se aplica la concavidad original.
Estas son todas las verificaciones de APLEX4 que dependían de las constantes.
Las inclusiones, el balance de series y la pureza siguen de TELX1. $\square$

## 4. Controles

El [programa](recortar_la_referencia.py) usa Python 3.12 con aserciones activas.
Reutiliza las coberturas y el montaje de [APLEX](aplanar_perfiles.py)
y las comprobaciones geométricas de [TELX1](ternas_y_lineas.py).
Usa aritmética exacta para los umbrales y las fusiones del redondeo centrado.

El [registro](recortar_la_referencia.log) comprende las siguientes familias.

* En 1000 ejemplos de RRLX1 se comprobaron la mayoración tras el recorte
  y el error del redondeo sobre las entradas restantes.
* En 480 ternas de listas se comprobaron los perfiles ordenados y sus bandas.
  Hubo 18 usos directos de la rotación, 462 empalmes y 15 intercambios de reparación.
* Para RRLX3 se ensayaron 24 geometrías de dos o tres capas en $M=18\Delta$.
  Doce quedan fuera de la cota de TELX1.
  Se comprobaron 41 293 inclusiones, 41 992 maximales y los numeradores completos.
  Hubo 116 continuaciones de esquina y cuatro reflexiones.

Las pruebas candidatas a mano no requieren estos ensayos.

~~~sh
python3 -B recortar_la_referencia.py | diff - recortar_la_referencia.log
~~~
