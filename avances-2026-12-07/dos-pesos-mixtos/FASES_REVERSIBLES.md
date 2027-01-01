# Fases reversibles sin repetir anchos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Usamos el modelo de [Fases por unidad](FASES_POR_UNIDAD.md), FPUX, §§1–3.
El matroide $N$ tiene rango tres y no tiene lazos.
En su simplificación los pesos son las multiplicidades.
Los centros forman una recta $A$.
Los otros $e$ puntos son exteriores y sus pesos son los anchos.

**Teorema candidato FRVX1.** Sean $e\ge6$ y $c\ge2$.
Supongamos que todo ancho $X$ supera $c$ y que $\gcd(X,c)=D$ es constante.
Entonces bastan suficientes centros de peso $c$ para realizar el vector $h$
de independencia de $N^*$ mediante un ideal de orden puro.
La cantidad suficiente solo depende de $c$ y la lista de anchos.
Los demás centros, las incidencias y las caídas quedan libres.

En particular, para $c$ primo basta excluir los múltiplos de $c$ entre los anchos mayores.
Por ejemplo, se admiten los anchos $12,19,25,46,58,103$ con $c=11$.
Las columnas conservan identidades distintas incluso cuando tienen anchos iguales.

## 2. Fases y registros

Por FPUX las fases están en una clase común módulo $D$.
Restamos su representante y dividimos por $D$.
En adelante las fases y los montos se toman en $G=\mathbb Z/q$, con $q=c/D$.
El caso $q=1$ se sigue de [Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG2.
Suponemos $q\ge2$.
Los residuos numéricos se toman de cero a $q-1$.
Escribimos $[v]_q$ para ese representante.

En una pareja de anchos $X,Y$ sean $a,b$ las fases.
Escribimos $p=[Y/D]_q$, unidad de $G$.
Para $\tau=0$ usamos alturas, IAL, y para $\tau=p$ usamos etiquetas, IFC.
Ambas operaciones de FPUX, §3, toman la forma
$$
          r=a-b-\tau,\qquad (a,b)\longmapsto(a-r,b+r).
$$
Si $r=0$ basta la identidad.
El registro suma una entrada en $(Y,r)$ y resta otra en $(X,r)$ para $r\ne0$.
En esos índices las letras designan columnas con identidad.
Anular el registro basta por la fórmula (2) de FPUX, usando montos originales $D[r]_q$.

Para ambas operaciones basta que la columna siguiente de ancho $Z$ cumpla
$$
                  Z+h\ \ge\ Y+D[r-p]_q,                              \tag{1}
$$
donde $h$ es la primera altura ordinaria positiva sobre la base derecha.
Para IAL se vio en FPUX.
En IFC la cima derecha también es $Y+D[r-p]_q$.
La esquina derecha tiene suma máxima entre las marcas de la pieza.
En particular, supera la de la esquina izquierda porque $Y>c$.
El argumento de contacto de FPUX funciona entonces también para IFC.
Sin columna siguiente no hay condición.

Cada operación es una involución en las fases.
Al repetirla se transfiere $-r$.
La llamamos reversible si se cumple (1) en ambas direcciones.
La última pareja permite cualquier ajuste de suma fija con operaciones reversibles.
En efecto, IFC seguida de IAL resta $p$ a la primera fase.
Las fases representan alturas módulo $c$, así que siempre se avanza hacia arriba.

## 3. Tres columnas finales

**Lema candidato FRVX2.** Con tres columnas finales $X,Y,Z$ y $Y\le Z$,
las operaciones reversibles conectan todos los estados de cada suma fija.

Sea $a$ la fase primera y $S$ la suma de las tres.
Para aplicar un paso de monto $r$ imponemos $b=a-\tau-r$.
La última pareja permite esto sin tocar $a$.
La tercera fase es $S-a-b$.
Con $t=3a-S$ escribamos
$$
            x=[t-2\tau-2r]_q,\qquad y=[t-2\tau-r]_q .
$$
Antes y después del paso, las alturas $h$ de (1) son $D(q-x),D(q-y)$.
Por tanto basta que
$$
              q-x\ge[r-p]_q,\qquad q-y\ge[-r-p]_q.                  \tag{2}
$$
Un enlace de monto cero se admite siempre.
Podemos recorrer los enlaces en cualquier sentido por la reversibilidad.
Al llegar a la primera fase deseada ajustamos la última pareja.

### Si $2p<q$

Conectamos $a$ y $a-p$.
Para $t\in[p,3p]$ módulo $q$ sirve $r=p,\tau=0$.
La primera desigualdad es automática y $y\le2p$.
Para $t\in[3p,5p]$ sirve el mismo monto con $\tau=p$.

Si $4p\ge q$ ya se cubrieron todos los residuos.
Si $4p<q$ falta, a lo sumo, el intervalo $[4p,q+2p]$.
Tomemos en él un representante de $t$.
Como $[4p,q+2p]=[2p,3p]+[2p,q-p]$, escribamos
$$
               t=\alpha+r,\qquad 2p\le\alpha\le3p,\quad 2p\le r\le q-p.
$$
Desde $a$ usamos monto $r$ con $\tau=p$.
Desde $a-p$ usamos monto $r-p$ con $\tau=0$.
Ambos llegan a $a-r$.
En el segundo enlace $t$ cambia a $t-3p$.
En ambos $y=\alpha-2p\in[0,p]$.
Para cualquiera de esos montos $s\in[p,q-p]$, tenemos $x=[y-s]_q$.
Así $q-x\ge s-p$ y $q-y\ge q-p\ge[-s-p]_q$.
Esto verifica (2).

### Si $2p>q$

Conectamos $a$ y $a-1$.
Pongamos $\delta=q-p$.
Basta que $0\le x,y\le p$ y $|y-x|\le\delta$.
En efecto, el representante con signo $s=y-x$ cumple $-q\le s-p,-s-p<0$.
Las dos desigualdades de (2) se reducen a $y\le p$ y $x\le p$.

Para $t\in[2,p+1]$ usamos directamente $r=1,\tau=0$.
Para $p+2\le t\le q$ ponemos $r=t-p$.
Desde $a$ usamos monto $r$ y desde $a-1$ monto $r-1$, ambos con $\tau=0$.
Los dos llegan a $a-r$.
El primer enlace tiene $x=2p-t\ge1$, $y=p$ y $2\le r\le\delta$.
El segundo tiene valores $x-1,y-2$ y diferencia $r-1$.
Cumplen el criterio.

Falta $t=1$.
Si $\delta\ge2$, entonces $p\ge3$.
Los mismos dos enlaces con $r=-1$ dan $(x,y)=(3,2)$ y $(2,0)$.
Si $\delta=1$ tomamos $\tau=p$ y $r=1$.
Se reduce al caso directo porque $t-2p\equiv3\pmod q$.

Finalmente $2p=q$ implica $q=2,p=1$, donde $r=1$ cumple (2).
En todos los casos conectamos por un generador de $G$.
Esto demuestra FRVX2. $\square$

## 4. Circuitos con registro prescrito

Todos los circuitos de esta sección empiezan y terminan con las fases iniciales iguales.
Usamos RPDG3 con el ancho completo para elegir y restaurar el orden.
Igualar alturas de igual fase solo requiere rectángulos ordinarios.

Para una columna $X$ llamemos $e_{X,r}$ al vector unitario de su registro.
Abreviemos $T_{XY}(r)=e_{Y,r}-e_{X,r}$ y $T_{XY}(0)=0$.

### Registros simétricos

Se realizan con ambos signos las sumas $T_{XY}(r)+T_{XY}(-r)$.
En efecto, usemos $X,Y$ al final y repitamos IFC seguida de IAL $q$ veces.
Como en FPUX, §6, las cantidades son $-(2j+1)p,(2j+2)p$ para $0\le j<q$.
Cada monto no nulo aparece exactamente dos veces.
El mismo circuito en orden contrario de columnas anula este registro.
En el primero, justo antes de una operación de monto $r$, repitámosla dos veces adicionales.
Esto deja intactas las fases del plan y agrega la suma pedida.
Intercambiando las columnas obtenemos el otro signo.
Vale también cuando $r=-r$.

Calcularemos por tanto módulo el grupo generado por esas sumas.
Cualquier discrepancia en ese grupo se corrige al final con circuitos reales.

### Cinco columnas activas

Elijamos dos columnas distintas $X,X'$.
De las demás elijamos cuatro $Z,W,V,U$ de anchos en orden no decreciente.
Pongamos al final $X,Z,W,V,U$ y dejemos $X'$ antes de ellas.

En $W,V,U$ podemos ajustar arbitrariamente las fases con suma fija por FRVX2.
Estos ajustes se deshacen con registro opuesto módulo el grupo anterior.
En $Z,W,V,U$ también podemos ajustar todas las fases con suma fija.
Para transferir cualquier monto desde $Z$ a $W$, usamos IAL.
Antes ajustamos las tres últimas para imponer la fase requerida en $W$.
Igualamos la de $V$ con la de $W$ y $U$ absorbe el resto.
Así $h=c$ y (1) se cumple por $W\le V$.
Después del envío ajustamos las tres últimas.

Cada envío de $Z$ a $W$ también admite regreso con registro opuesto.
Antes del regreso ajustamos la pareja $V,U$ para igualar la fase de $V$ con la de $W$ actual.
Aplicamos IAL con el monto contrario, de nuevo con $h=c$.
Deshacemos el ajuste de $V,U$.
El desvío deja las dos últimas fases intactas y solo agrega registros simétricos.
Esto permite deshacer una sucesión completa en las cuatro últimas.

Del mismo modo podemos enviar desde $X$ a $Z$ cualquier monto.
Ajustamos las cuatro últimas para imponer la fase de $Z$ e igualarla con la de $W$.
Usamos IAL y (1) por $Z\le W$.
Para deshacer el envío ajustamos temporalmente $W,V,U$ mediante FRVX2.
Igualamos la fase de $W$ con la actual de $Z$, invertimos IAL y deshacemos el ajuste.
Así todo el procedimiento admite regreso módulo registros simétricos.

Sea $m_r$ un multiconjunto de montos no nulos con $\sum_r r m_r=0$ en $G$.
Enviémoslo desde $X$ a $Z$.
La fase de $X$ vuelve sola y podemos restaurar las cuatro últimas.
El registro obtenido es
$$
                     \sum_r m_r T_{XZ}(r)+L ,
$$
donde $L$ solo procede de las cuatro últimas.
El mismo recorrido con $X'$ en lugar de $X$ usa exactamente el mismo $L$.
En efecto, ni los ajustes ni el contacto (1) dependen del ancho emisor.
Realizamos el primer recorrido y el regreso del segundo, permutando entre ambos.
Corregimos después los registros simétricos.
El registro neto es
$$
                         \sum_r m_r T_{XX'}(r).                       \tag{3}
$$
Intercambiar $X,X'$ cambia el signo.

### Registros enteros

La fórmula (3) también vale para multiplicidades enteras de suma ponderada nula en $G$.
En efecto, sumamos múltiplos positivos de $q$ hasta eliminar las coordenadas negativas.
Tanto el vector resultante como el añadido son multiconjuntos de suma ponderada nula.
Restamos sus registros usando el otro signo.

Así podemos realizar todo registro $n$ con
$$
           \sum_X n_{X,r}=0,\qquad
           \sum_r r n_{X,r}=0\ \text{en }G\text{ para cada }X.       \tag{4}
$$
Fijamos una columna auxiliar.
Para cada otra columna $X$ usamos (3) desde la auxiliar hacia $X$ con fila $n_{X,*}$.
La primera identidad de (4) da la fila auxiliar correcta.

## 5. Orden y listas

Fijamos el orden final de anchos no decrecientes.
Sean $A_1,A_2$ las dos últimas columnas, de anchos $u\le v$.
Mientras estén al final en ese orden podemos permutar el prefijo libremente.
También podemos fijar cualesquiera fases con suma prescrita igual a la actual.

La inducción de FPUX, §4, funciona con estas dos columnas distintas.
La última pareja se ajusta por la unidad $[v/D]_q$.
Las tres últimas se ajustan por FRVX2.
Para al menos cuatro columnas ordenamos temporalmente el sufijo sin la primera.
Imponemos la segunda fase para enviar lo pedido por IAL desde la primera.
La tercera iguala la segunda y la cuarta compensa.
Se cumple (1) con $h=c$ porque los anchos segundo y tercero están ordenados.
La inducción restaura el orden y ajusta las fases restantes.
Para permutar, alineamos todas salvo la última.
Las rotaciones del prefijo tienen altura menor que $u+c$, pues sus anchos no superan $u$.
Las protege $A_1$ y podemos reajustar las fases después de permutar.

Usamos las listas de FPUX, §2, con incrementos $t_i$ calculados según el orden final.
Cada pareja de índices aparece junta en una sola lista.
Dos grupos de listas distintas se cortan en a lo sumo un índice.
Por tanto hay como máximo una lista con dos grupos o menos.
En efecto, las intersecciones entre dos tales particiones darían a lo sumo cuatro índices.
Si existe esa lista, la colocamos primero, con todas las bases alineadas.

En cada otra lista elegimos un grupo ajeno a $A_1,A_2$.
Existe porque hay tres grupos o más.
Retiramos su último índice, de incremento cero, para colocarlo en primera posición.
Igualamos todas las fases salvo la primera, que absorbe la suma.
Elevamos las bases restantes a una misma altura.
La primera base la supera en una cantidad entre cero y $c-1$.

Ordenamos los índices del prefijo aún disponibles como sigue.
Conservamos dentro de cada grupo el orden de índices.
Primero van los grupos sin $A_1,A_2$, dejando al final de ellos el grupo recortado, si existe.
Después van las partes del prefijo de los grupos que contienen $A_1,A_2$.
Si son distintos, primero viene el de $A_1$.
Omitimos partes vacías.

Si $A_1,A_2$ están juntas en un grupo, las dejamos en su orden final.
Sus incrementos son $v,0$.
Si están separadas, sus incrementos son cero.
Con las dos fases iguales permutamos la pareja a $A_2,A_1$ mediante RPDG3 en el extremo.
Hacemos la rotación antes de elevar las bases definitivas de la lista.
Dejamos entre ambas operaciones el tramo ordinario de separación.
Al terminar la lista sus fases seguirán iguales y podremos restaurar el orden.

Verifiquemos que cada bajada de incremento no supera el ancho de la columna siguiente.
Dentro de cada parte hay igualdad.
Los grupos completos sin las dos últimas columnas terminan en cero.
El grupo recortado termina, si queda algo, con el ancho retirado, a lo sumo $u$.
Cada parte posterior no vacía del prefijo comienza con incremento al menos $u$.
Con dos grupos distintos terminan respectivamente en $u$ y $v$.
La pareja final empieza entonces con ancho $v$ e incremento cero.
Con un mismo grupo la parte anterior a la pareja termina en $u+v$ si existe.
La pareja comienza con ancho $u$ e incremento $v$ y termina con ancho $v$.
Estas comparaciones también cubren partes vacías y la lista inicial sin recorte.

En la primera posición recortada el desnivel es menor que el ancho siguiente.
Por tanto nunca disminuyen las sumas de coordenadas de las esquinas superiores derechas.
Las bases no crecen hacia la derecha.
El argumento de FPUX, §5, realiza la lista incluso con alturas cero.
La rotación temporal de la pareja conserva la referencia por columna.

## 6. Terminación

Volvemos al orden final y ajustamos las fases a las alturas prescritas por FPUX, §2.
La suma es correcta porque cada pareja contribuye una sola vez.
Esto vale también para la contribución total de cada índice a su propia altura.
El registro del trabajo principal satisface (4), como en FPUX, §6.
Aquí mantenemos la identidad de cada índice en todos los cambios de orden.

Anteponemos los circuitos del §4 para el registro opuesto.
Su coste vertical queda acotado en función de los anchos y de $c$.
En efecto, hay un número acotado de listas y estados de fases.
Elegimos recorridos finitos fijos para cada ajuste.
Esto acota el registro principal y los multiconjuntos necesarios.
Como en FPUX, §6, las bases de las listas se suman uniformemente.
Con suficiente reserva completamos las alturas finales con rectángulos ordinarios.
La compensación anula el error de histograma exactamente.
El criterio de Marcas da FRVX1. $\square$

## 7. Tres columnas distinguidas

**Teorema candidato FRVX3.** Ordenemos los anchos de menor a mayor.
En FRVX1 basta exigir $\gcd(X,c)=D$ en las dos últimas columnas
y en una de las posiciones $3,\ldots,e-2$.
En todas las demás basta $D\mid X$.
Se mantiene $X>c$ en cada columna.

Así podemos tomar, por ejemplo, $c=12$ y anchos $14,18,25,30,48,49,55$.
Las tres posiciones elegidas son $3,6,7$.
Para $D=c$ se aplica nuevamente RPDG2.
En otro caso distinguimos las tres columnas indicadas.
Llamamos $P$ a la columna interior elegida y $V,U$ a las dos últimas, en ese orden.
Las fases y montos se normalizan igual que antes.
Las unidades solo se usan para ciertas columnas.
El §5 necesita las dos últimas, $V,U$.
En FRVX2 son suficientes las dos últimas de la terna.
La prueba del §2 sobre los contactos tampoco requiere unidades.

### Dar ambos signos a los registros simétricos

Para cada $r\ne0$ escribamos $B_{XY}(r)=T_{XY}(r)+T_{XY}(-r)$.
Entre distinguidas se realizan ambos signos por el comienzo del §4.
Sea $L$ cualquier columna no distinguida.

Usemos las cuatro columnas finales $X,Y,V,U$ en uno de estos dos órdenes iniciales
$$
                    (X,Y)=(L,P)\quad\text{o}\quad(P,L).
$$
Restamos la fase inicial común.
Por FRVX2 ajustamos $Y,V,U$ para alcanzar $(0,-r,-r,2r)$ en las cuatro.
Los ajustes de esa terna son reversibles.
Aplicamos IAL a $X,Y$ por monto $r$.
Queda $(-r,0,-r,2r)$.
Ajustamos $V,U$ para pasar a $(-r,0,0,r)$.
Aplicamos IAL por monto $-r$ y deshacemos el ajuste de $V,U$.
Así recuperamos $(0,-r,-r,2r)$.
Ambos contactos cumplen (1) porque $Y\le V$ y $h=c$.
Esta pareja de pasos puede repetirse tantas veces como se quiera.
Después deshacemos el ajuste inicial de la terna.

Por cada repetición se añade $B_{XY}(r)$ más registros simétricos entre $V,U$.
La preparación y su regreso cuestan sumas de $B_{YV}(s)$ y $B_{VU}(s)$.
Sus coeficientes son enteros no negativos independientes de las repeticiones.

Con $(L,P)$ todos los costes ajenos al par son entre distinguidas.
Por tanto realizamos $B_{LP}(r)$ exactamente.
Con $(P,L)$ los costes adicionales que afectan a $L$ son sumas de $B_{LV}(s)$.
Módulo registros simétricos entre distinguidas equivalen a sumas de $B_{LP}(s)$.
Elegimos un representante por órbita de $s\mapsto-s$ entre montos no nulos.
Preparamos un recorrido del segundo tipo para cada representante.
Por órbita contamos los sumandos $B_{LV}(s)$ de todas las preparaciones y sus regresos.
Cada sumando cuenta una vez, incluso cuando $s=-s$.
Hacemos en cada recorrido tantas repeticiones como la cantidad correspondiente.
Añadimos una repetición en la órbita deseada.
El registro neto es $B_{PL}(r)$ salvo registros simétricos entre distinguidas, ya corregibles.
Esto incluye las órbitas de un solo elemento.
Quedan disponibles ambos signos para todas las parejas, pasando por $P$.

### Aislar los registros

En las cinco columnas activas del §4 basta que las dos últimas sean distinguidas.
En efecto, cada ajuste reversible de tres columnas tiene esas dos últimas.
Todos los demás pasos son de alturas o regresos ya descritos.
Los registros simétricos de cualquier pareja ya pueden corregirse.

Para comparar dos columnas ajenas a $V,U$ usamos $V,U$ en las dos últimas posiciones.
Elegimos otras dos columnas en orden creciente para $Z,W$.
Existen por $e\ge6$ y sus anchos no exceden el de $V$.
Esto realiza (3) entre cualesquiera columnas ajenas a $V,U$.

Para comparar $V$ con una columna no distinguida, reservamos las dos primeras para $Z,W$.
Usamos $P,U$ al final y elegimos como segunda emisora una columna fuera de esas cinco.
Existe por $e\ge6$ y no es distinguida.
Los anchos de $Z,W$ no exceden el de $P$ porque su posición es al menos tres.
Para $U$ hacemos lo mismo terminando en $P,V$.
Por tanto las parejas disponibles conectan todas las columnas.
Sumando (3) a lo largo de un camino se obtiene (3) entre sus extremos.
El resto de los §§4–6 prueba FRVX3. $\square$
