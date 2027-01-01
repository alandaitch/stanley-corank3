# Tres cadenas para las proyecciones de una partición plana

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Qué se puede decidir

Usamos [Particiones planas](PARTICIONES_PLANAS.md), PPLX, y
[Hojas de Pasch](HOJAS_DE_PASCH.md), HDPX.
Trabajamos con los independientes del dual de una expansión de rango tres.
Los pesos individuales son enteros positivos arbitrarios.

La construcción de PPLX usa una caja de tres dimensiones.
Los sitios centrales provienen de una superficie escalonada.
Dejaremos variar esa superficie conservando ciertas ternas.
Daremos una prueba exacta para admitir tres listas de cortes adicionales.
Solo requiere controlar tres cadenas de la caja.

Después aplicaremos el criterio a una familia recursiva de ternas.
Crece sin cota el número mínimo de ternas por punto.
Ningún sistema de la familia admite la coloración de la raíz de PPLX2.

## 2. Datos y cadenas

Sea $(i,j,k)$ cualquier permutación cíclica de $(1,2,3)$.
Tomemos tres clases no vacías $Q_i$, con un orden $A_i$ en cada clase.
Pongamos $m_i=|Q_i|$ y escribamos $u_i(h)$ para la masa del prefijo de longitud $h$.
Así $u_i(0)=0$, $u_i(m_i)=W_i$, $n=W_1+W_2+W_3$.
Las posiciones de cada lista empiezan en uno.

Fijemos las hipótesis de HDPX1, con $A_i$ como lista enfrentada al centro.
Las ternas entre clases forman una anticadena $U$ en el producto de las listas.
Tomemos cualquier ideal inferior $D$ de celdas de ese producto.
Pidamos que cada elemento de $U$ sea maximal en $D$.
Pueden existir otros maximales.

La regla de PPLX, §3, sigue dando la partición central.
En cada columna tomamos la cara que sigue al prefijo ocupado.
Proyectamos mediante
$$
                         \pi(u)_i=W_j-u_j+u_k .
$$
Fusionamos únicamente las tres caras superiores de cada celda de $U$.
La prueba de partición solo usa la monotonía del indicador y la maximalidad de esas celdas.
El perfil y los cortes en los bordes no cambian.
Por HDPX1, agregamos los sitios de cada clase trasladados por $(n-W_i)e_i$.
En los argumentos siguientes suponemos rango tres para la unión.

Fijemos ahora conjuntos $S_i\subseteq\{0,\ldots,n\}$ que contengan $0,n$.
Un sitio positivo $v$ admite $S_i$ cuando
$$
                  [v_j,n-v_k]\cap S_i\ne\varnothing .                 \tag{1}
$$
En la cadena $i$ tomemos las celdas $B_i(l)$ con índices
$(l,m_j,1)$ en las direcciones $i,j,k$.
Pongamos
$$
 X_i(l)=1_{B_i(l)\in D}\quad(1\le l\le m_i),\qquad
 X_i(0)=1,\quad X_i(m_i+1)=0.
$$
Sean $L=u_k(1)$ y $R=W_j-u_j(m_j-1)$.
Para cada $0\le h\le m_i$ pongamos
$$
 \begin{aligned}
 t&=W_k+u_i(h),\\
 d_-&=t-\max(S_i\cap[0,t]),\\
 d_+&=\min(S_i\cap[t,n])-t .
 \end{aligned}
$$

**Teorema candidato PEEX1.**
Los sitios centrales admiten los tres conjuntos exactamente bajo estas condiciones para todo $i,h$.

* Si $d_+>R$, exija $X_i(h+1)=1$.
* Si $d_->L$, exija $X_i(h)=0$, salvo cuando $h\ge1$ y $B_i(h)\in U$.

Compruebe aparte (1) para los sitios trasladados de las tres clases.
Esas comprobaciones no dependen de $D$.

## 3. Verificación de las condiciones

Escribamos los vértices de la cuadrícula mediante los índices de sus cortes.
En este apartado siempre damos sus coordenadas en orden $i,j,k$.
Antes de las fusiones cuentan exactamente los vértices de las caras seleccionadas.
Por PPLX, §3, sus imágenes son distintas en esa superficie.
Cada fusión quita el vértice superior de su celda.
Ese vértice es interior al hexágono proyectado.
Los otros seis vértices de las tres caras siguen en el contorno del hexágono.
No hay otras pérdidas.

Considere un sitio central $v=\pi(u)$ con primer índice $h$ en el orden indicado.
Su intervalo de (1) es
$$
                   [t-u_k,\ t+W_j-u_j].                              \tag{2}
$$
Al menos uno de los dos márgenes es positivo porque suman $v_i$.
Los márgenes positivos alcanzan respectivamente $L$ y $R$.

### Primer requisito

Si $X_i(h+1)=0$, aparece antes de las fusiones el vértice
$$
                        (h,m_j-1,0).
$$
En efecto, si $X_i(h)=1$, hay una cara de corte $h$ normal a $i$.
Esto incluye el corte inicial.
Si $X_i(h)=0$, hay una cara normal a $k$ en su corte inicial.
Use en ella los intervalos $h,m_j$ de $i,j$.
El vértice no desaparece porque su índice en $k$ es cero.
Su imagen tiene coordenadas $R,t,n-t-R$.
Si $d_+>R$, la última es positiva porque $n\in S_i$.
Así falta el corte en (2), lo que prueba la necesidad.

Recíprocamente, con $X_i(h+1)=1$ no hay vértices de índice $h$ con $u_k=0$ y $u_j<W_j$.
Toda celda interior incidente estaría ocupada por monotonía.
Las caras de borde con esos vértices solo podrían estar en cortes iniciales.
En efecto, $h<m_i$ y los otros índices tampoco son finales.
No se escoge una cara inicial junto a una celda ocupada.
Por tanto todo sitio de ese índice tiene margen izquierdo positivo.

### Segundo requisito

Si $X_i(h)=1$, aparece antes de las fusiones el vértice
$$
                         (h,m_j,1).
$$
Si $X_i(h+1)=0$, use la cara normal a $i$ en el corte $h$.
Si $X_i(h+1)=1$, use la cara normal a $j$ en su corte final.
La única fusión que lo quita sería la de $B_i(h)$ con $h\ge1$.
Su imagen tiene coordenadas $L,t-L,n-t$.
Si $d_->L$, la segunda es positiva porque $0\in S_i$.
Cuando el vértice se conserva, falta el corte de (2).

Con $X_i(h)=0$ no hay vértices de índice $h$ con $u_j=W_j$ y $u_k>0$.
Aquí las celdas incidentes estarían vacías.
Los únicos bordes posibles son finales y no dan caras seleccionadas junto a celdas vacías.
Si $B_i(h)\in U$, la misma exclusión vale para índices en $k$ mayores que uno.
En efecto, las sucesoras estrictas están vacías.
Con índice uno en $k$ la fusión elimina precisamente el vértice indicado.
En ambos casos todo sitio de ese índice tiene margen derecho positivo.

### Suficiencia y decisión

Si $d_-\le L$ y $d_+\le R$, alcanza cualquier margen positivo.
Si $d_+>R$, tenemos margen izquierdo positivo por el primer requisito.
Entonces $X_i(h+1)=1$ impide tanto $X_i(h)=0$ como la maximalidad de $B_i(h)$.
Por el segundo requisito $d_-\le L$.
Si $d_->L$, el argumento del segundo requisito da margen derecho positivo.
El caso anterior descarta $d_+>R$.
Esto demuestra PEEX1.

Para elegir $D$, marque como obligatorias las celdas de $U$.
Prohíba sus sucesoras inmediatas.
Agregue las obligaciones y prohibiciones de PEEX1.
Rechace cualquier contradicción con los extremos fijos de las cadenas.
Basta tomar el cierre inferior de las obligatorias.
Hay solución exactamente cuando ese cierre evita todas las prohibidas.
En efecto, cualquier solución contiene ese cierre.
Además, evitar las sucesoras inmediatas garantiza la maximalidad pedida.

## 4. Fusionar dos parejas en cada lista

Supongamos ahora $m_i\ge2$ en todas las clases.
Cada clase $Q_l$ admite tres listas $O_i(Q_l)$ mediante el mismo certificado.
Use $A_i=O_i(Q_i)$.
En el lado $i$ formemos
$$
                    O_i(Q_k)\ O_i(Q_i)\ O_i(Q_j).                    \tag{3}
$$
Supongamos que el último punto del primer tramo es el primero de $A_k$.
Supongamos que el primero del último tramo es el último de $A_j$.
Pidamos además $X_i(1)=1$ y $X_i(m_i)=0$.

**Corolario candidato PEEX2.**
Se pueden fusionar las dos parejas que cruzan las uniones de (3).
Esto significa suprimir los cortes de ambas uniones al comprobar (1).
También podemos mantener fusiones interiores previas de los dos tramos laterales.
Se pide que cada lista lateral con esas fusiones sea admisible en su clase.
Los primeros y últimos puntos deben quedar individuales en las listas laterales.
La conclusión vale simultáneamente para los lados que cumplan las hipótesis.

En efecto los cortes centrales interiores se conservan.
En $h=0$ se tiene $d_-=L$ y $X_i(1)=1$.
En $h=m_i$ se tiene $d_+=R$ y $X_i(m_i)=0$.
Así se cumplen los dos requisitos de PEEX1.
Los sitios trasladados de las clases laterales usan sus propios cortes interiores en (3).
Para la clase central use sus cortes interiores desplazados en $W_k$.
En cada caso se cumple (1) por la cuenta de HDPX1, §2.
Esto prueba la afirmación.

## 5. Tres puntos nuevos

Supongamos que se dispone de tres listas admisibles en los tres lados.
En cada lista puede haber parejas fusionadas y letras individuales.
Cada punto aparece una sola vez por lista.
Las parejas fusionadas son ordinarias en la geometría actual.
Ninguna se repite en dos listas.

Añadamos tres puntos $p_i$ de pesos positivos arbitrarios.
Por cada pareja fusionada del lado $i$ hagamos una terna con $p_i$.
Las demás parejas nuevas son ordinarias.

**Regla.** La geometría ampliada admite un certificado.

Inserte cada $p_i$ por su eje.
Para su lista de rayos use las parejas fusionadas y las letras individuales.
Si $p_j$ ya se agregó, póngalo al principio.
Si $p_k$ ya se agregó, póngalo al final.

Recordemos la inserción axial.
Para peso nuevo $a$, desplace los sitios antiguos en $a e_i$.
Agregue un sitio $(a,t,M-t)$ en orden $i,j,k$ por corte interior de rayos.
Aquí $M$ es la masa anterior.
La proyección admisible da cierre por divisores.
En efecto, los exponentes menores que $a$ en el eje $i$ dan una losa completa.
Su sección es la escalera de rayos.
La pureza sigue de la suma común.
Sea $H(z)$ la serie anterior y $E(z)$ la serie de la escalera.
La nueva serie es
$$
                  z^a H(z)+(1+\cdots+z^{a-1})E(z).
$$
Es la identidad de borrado y contracción, como en
[Cuatro centros ponderados](CUATRO_CENTROS_PONDERADOS.md), §3.

Las proyecciones para las inserciones restantes se mantienen.
Si se agregó $p_j$ con peso $a$, en el lado $i$ los cortes anteriores aumentan en $a$.
Los sitios antiguos aumentaron en $a$ su coordenada $j$.
Los nuevos tienen esa coordenada igual a $a$ y su coordenada $k$ no supera $M$.
Sirve el primer corte $a$.
Si se agregó $p_k$, se conservan los cortes anteriores.
Los sitios nuevos usan el corte $M$.
Esto justifica los tres pasos.

## 6. Familia densa sin coloración de raíz

**Teorema candidato PEEX3.**
Para cada $d\ge1$ existe un sistema de
$$
                  4\cdot3^d+3\ \text{puntos},\qquad
                  2(9^d-3^d)+6(2^d-1)\ \text{ternas}
$$
con las siguientes propiedades.

1. Las ternas son las únicas rectas largas.
   Cada punto pertenece al menos a $2(2^d-1)$ ternas.
2. El vector $h$ del dual es una O-sucesión pura para todos los pesos positivos enteros.
3. Toda asignación de valores en $\mathbb F_3$ que sume cero en cada terna es constante.
   No existe árbol de PPLX2, aun admitiendo hojas colineales.

### Construcción de las listas

Use un árbol ternario completo de profundidad $d$.
Cada hoja tiene cuatro puntos uniformes.
En cada nodo usaremos tres listas con la regla
$$
              \text{último de }O_i=\text{primero de }O_k              \tag{4}
$$
para todo $(i,j,k)$ cíclico.

En una hoja separe los puntos en tres clases no vacías de tamaños $2,1,1$.
No use ternas.
En la clase doble elija los órdenes necesarios para (4).
En efecto, en (3) el último de $O_i$ y el primero de $O_k$
pertenecen ambos al hijo $j$.
Cada hijo recibe una sola exigencia de igualdad entre dos extremos.
Las clases tienen rango menor que tres, así que admiten todos los órdenes.
HDPX1 da el certificado de la hoja con esas tres listas.

En un nodo interno cada hijo tiene $m$ puntos.
Usemos las listas de los hijos y formemos (3) en cada lado.
La regla (4) se hereda porque ambos extremos se leen en el mismo hijo.
La regla en los hijos da también las dos coincidencias pedidas por PEEX2.

Agreguemos entre hijos todas las ternas cuyas posiciones en $A_1,A_2,A_3$ cumplan
$$
                       a+b+c=s,\qquad s=3m/2+1 .
$$
Aquí $m$ es par y al menos cuatro.
La capa es una anticadena.
Use como $D$ todas las celdas de suma a lo sumo $s$.
En toda cadena tenemos $X_i(1)=1$ y $X_i(m)=0$ pues $m+3\le s\le2m$.
En particular ninguna pareja de las uniones de (3) está en una terna previa.
En la primera unión los dos índices son uno y uno.
La suma alcanzaría a lo sumo $m+2$.
En la segunda unión los índices son $m,m$.
La suma sería al menos $2m+1$.

Conserve las listas completas y, además, listas con fusiones por PEEX2.
En cada lado fusione ambas uniones y conserve las fusiones de ambos tramos laterales.
Deje sin fusiones internas el tramo central.
Las listas de hojas no tienen fusiones.
Los extremos de cada lista siguen individuales porque los tramos laterales tienen al menos cuatro puntos.
Las fusiones son disjuntas dentro de cada lista y no repiten pareja entre lados.
En efecto, una pareja nueva une dos hijos distintos.
Las seis parejas nuevas son distintas porque los extremos de cada $A_i$ son distintos.
Las anteriores están dentro de un solo hijo y se aplica inducción.
Todas siguen siendo ordinarias hasta el paso del §5.

En la raíz aplique el §5 con las tres listas fusionadas.
Ningún par se repite en las ternas obtenidas.
Declarar ordinarios los pares restantes da una geometría simple de rango tres.
La existencia del certificado ya quedó probada.

### Cuentas

En altura $l$ sobre las hojas cada lista fusiona $b_l=2+2b_{l-1}$ parejas, con $b_0=0$.
Por tanto $b_l=2(2^l-1)$.
Cada punto nuevo está en $b_d$ ternas.
Un punto de una clase raíz está en al menos $m/2$ ternas de su capa.
En efecto, para $a$ fijo, las posiciones $b,c$ suman entre $m/2+1$ y $3m/2$.
Hay al menos $m/2$ posibilidades.
Aquí $m/2=2\cdot3^{d-1}\ge b_d$ por inducción desde $d=1$.

En cada nodo hay $3m^2/4$ ternas de la capa por PPLX, §5.
En el nivel $l$ desde la raíz hay $3^l$ nodos con $m=4\cdot3^{d-1-l}$.
Sumando para $0\le l<d$ obtenemos $2(9^d-3^d)$ ternas.
El §5 añade $3b_d$ más.

### Colores

En la raíz escribamos $f_i(a)$ para el valor en la posición $a$ de $A_i$.
Si las sumas en cada terna son cero, todas las diferencias consecutivas son iguales.
En efecto, para $1\le a<m$ tome $b=s-m-1=m/2$ y $c=m-a$.
Las posiciones $(a+1,b,c)$ y $(a,b+1,c)$ pertenecen a la capa.
Al restar resulta
$$
               f_i(a+1)-f_i(a)=f_j(b+1)-f_j(b).
$$
Por los tres giros hay un único valor $t$.
Escriba $f_i(a)=c_i+at$.
La capa exige $\sum_i c_i+st=0$.

Las dos ternas por $p_i$ de las uniones de la raíz usan las parejas
$(A_k(1),A_i(1))$ y $(A_i(m),A_j(m))$, donde $A_l(h)$ indica el punto correspondiente.
Luego $c_k-c_j=2(m-1)t$ para todo giro.
Tres elementos con esas diferencias cíclicas iguales suman cero en $\mathbb F_3$.
Así $st=0$ y $t=0$ porque $s\equiv1\pmod3$.
Se igualan los $c_i$ y también los valores de los tres puntos nuevos.
Un árbol de PPLX2 tendría raíz interna porque la geometría tiene rango tres.
Asigne colores distintos a sus hijos.
Cada terna tendría un solo color o tres colores, incluso con hojas colineales.
Así se obtendría una coloración no constante con las sumas requeridas.
Es el argumento de [Ciclo de ternas](CICLO_DE_TERNAS.md), §2.
Esto termina la prueba.

La obstrucción se refiere al sistema prescrito.
No impide otro sistema con el mismo perfil numérico.

## 7. Control auxiliar

El [programa](proyecciones_en_la_caja.py) prueba PEEX1 por comparación directa con las superficies.
Se toman todas las partes inferiores de seis cajas hasta $3\times3\times3$.
Para cada una se prueban todos los subconjuntos de sus celdas maximales.
Se usan tres asignaciones de pesos por ensayo.
Para cada lado se comparan los intervalos mínimos por inclusión.
Se omiten los que tocan cero o $n$.
Con la superficie se toman los intervalos de (1).
Con PEEX1 se toman $[t,t+R]$ si $X_i(h+1)=0$.
También se toman $[t-L,t]$ si $X_i(h)=1$ sin la excepción de la fusión.
En 44 382 ensayos se compararon 985 782 sitios centrales.

El programa reconstruye PEEX3 para $d=1,2,3,4$ con dos asignaciones de pesos.
Comprueba la dimensión uno del sistema de colores por eliminación en $\mathbb F_3$.
También verifica la serie completa por intervalos.
Los ocho ejemplos suman 90 176 sitios.
El mayor tiene 327 puntos y 13 050 ternas.
Véase el [registro](proyecciones_en_la_caja.log).
Los controles no intervienen en las pruebas.

Reproduzca con Python 3.10 o posterior, con las aserciones activas.

~~~sh
python3 -B proyecciones_en_la_caja.py | diff - proyecciones_en_la_caja.log
~~~
