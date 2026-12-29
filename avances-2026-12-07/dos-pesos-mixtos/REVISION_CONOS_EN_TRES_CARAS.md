# Revisión de Conos en tres caras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. El resultado es para la subfamilia indicada. No hay prueba general.

## Una prueba del lema de orientación

Usamos la notación del texto y ponemos $S=\sum_v(t_v-1)_+$,
$\epsilon_i=\mathbf1_{F_i=2P_i>0}$ y $q_i=F_i-\epsilon_i$.
En particular, $0\le\epsilon_i\le P_i$.
En un lado activo, (4) equivale a $D_i\le q_i$, incluso si $D_i=0$.

Con tres activos, (2) da $2n-1\ge9+2R$, luego $n\ge R+5$. También da
$$
\sum_i q_i=3n-2\sum_v t_v-\sum_i(Z_i+\epsilon_i)
\ge n+1+2R-6\ge3R.
$$
Tomamos $A$ con $q_A\ge R$. Si $R=0$ esta etiqueta no afecta nada.
Con dos activos y $R>0$ elegimos $A$ inactivo. Ahora $2n-1\ge6+2R+2S$,
luego $R+S\le n-4$.

En un lado activo ponemos $z_i=Z_i+\epsilon_i+R\mathbf1_{i=A}$ y
$h_{iv}=t_v$. En un lado inactivo ponemos $z_A=R$ y $h_{Av}=(t_v-2)_+$.
La capacidad
$$
 c_i=n-z_i-\sum_{v\ne i}h_{iv}
$$
es no negativa por la elección anterior. Dibujamos un triángulo cuyos nodos son los
**lados** del texto. Recibir la arista $ij$ en $i$ cuesta $(g_j-h_{ik})_+$,
siendo $k$ el tercer índice. Esto significa que $i$ asume la separación en $k$.
La condición de que la carga total no exceda $c_i$ es (4) en los activos.
En el inactivo es (5), pues el margen final en $k$ pasa de
$h_{Ak}$ a $\max(h_{Ak},r_j)$ si $A$ recibe la arista.

En ambos casos se tiene
$$
 B=\sum_i(z_i+g_i)\le2n+2-2S,\qquad
 \sum_i g_i\le n-1,\qquad z_i+g_i\ge3,\qquad g_i\ge1.
$$
En efecto, para $a$ activos, (2) da
$\sum_{i\text{ activo}}(Z_i+\epsilon_i+r_i)\le2n-1+a-2R-2S$
y $2\sum_i r_i+a+2R+2S\le2n-1$.
Con tres activos $g_A-r_A\le R$, y con dos $g_A\le R+1$.

Si $i$ no puede recibir $ij$ ni por sí sola, entonces
$z_i+g_j+h_{ij}\ge n+1$, luego $z_i+g_j+t_j\ge n+1$.
Si $i$ puede recibir cada arista por separado pero no las dos juntas,
ambos costos son positivos y $z_i+g_j+g_k\ge n+1$.

- Ninguna arista carece de receptor. Si $ij$ lo hiciera, los dos rechazos darían
$2n+2\le B-z_k-g_k+t_i+t_j\le2n+1$.
- Si dos aristas están forzadas hacia $i$, caben allí. En caso contrario,
los rechazos de $j,k$ y el doble de $i$ darían
$3n+3\le B+g_i+2t_i\le3n+1$. La arista restante se asigna a cualquiera
de sus receptores admisibles.
- Si dos aristas están forzadas a salir de $i$ y $jk$ es libre, al menos
uno de $j,k$ puede recibir las dos. Si ambos rechazaran la doble carga,
esos rechazos y el de $ij$ por $i$ darían
$3n+3\le B+g_i+g_j+t_j\le3n+1$.

En los demás casos se completan las aristas forzadas a un ciclo.
Esto prueba el lema sin depender de un cálculo automático.

## Segunda lectura

La condición del §1 se obtiene al tomar la primera diferencia de la serie
con peso dos fuera de los centros. El término de cada punto empieza después
del grado considerado. La contribución de cada recta en la diferencia es
exactamente la parte positiva indicada. La clasificación de los haces del §2
respeta incluso las rectas por dos centros con cero o un punto ordinario.

La escalera del §3 excluye el cuadrante de cada bloque porque los cortes
admisibles para un exponente $(u_j,u_v)$ están entre $u_j+1$ y $n-u_v-1$.
Solo un bloque de longitud al menos tres puede excluir un exponente de grado
a lo sumo $n-3$. La exclusión con coordenada $i$ nula garantiza la inclusión
de la proyección completa. El argumento de separación por coordenadas del §4
es válido desde ambos extremos de cada regla. Si $A$ es activo, acomodar la
longitud $R$ en una punta deja del lado opuesto al menos $Z_A-2\ge1$
además del margen exigido. El redondeo de un extremo al entero par superior
cuesta a lo sumo una unidad. En el §6 mover un bloque unitario mantiene
la inclusión de la proyección de ese eje y la otra escalera conserva la igualdad.
En el caso extremo con una privada larga y libres largas, la cota $M\le R-2$
se deduce de intersección en a lo sumo un punto, y obliga a $R\ge3$.

En el §7 la igualdad para cada máximo de dos ternas se deduce de comparar
coordenadas y sumas totales. Una compartida solo podría alcanzar igualdad con
libres del mismo lado incidente. El caso de tres lados contradice el presupuesto
aun cobrando la penalización de una libre. Con dos lados, dos intervalos de
longitud positiva del mismo lado no pueden empezar ambos a la distancia
exacta requerida desde el mismo extremo. La dilatación del §8 lleva cada
máximo a la esquina superior de su caja y respeta todas las proyecciones.
En el lema del cubo se permiten exactamente estas inclusiones y basta una
igualdad para cada eje de longitud menor que $bn$.

## Controles

[Programa independiente](revision_conos_en_tres_caras/prueba.py) y
[registro](revision_conos_en_tres_caras/prueba.log). Se comprueban las cotas
agregadas y las equivalencias locales con enteros sin cota superior, sin usar
$\sum t_v\le n$ ni $Z_i\ge T_i+3$. Se controlan además los 125 patrones
de admisibilidad en el triángulo, con 64 orientables y 61 que contienen
alguna de las tres obstrucciones. El programa inicial del autor, leído
después, ensaya las orientaciones y la posición de $A$ directamente.

## Nueva versión del §5 y corolario del §9

La prueba por orden de $Y_i$ del texto es correcta y más corta que la del
triángulo. En tres activos, las reservas de uno y dos se obtienen con
$\max(r,t)\le r+(t-1)_+$ para $r\ge1$. Solo el primer lado recibe las libres
y nadie asume la separación frente a él, así que no se demanda el valor
agrandado de $g_1$. Con dos activos, la misma desigualdad y el entero
$R\ge1$ absorben la unidad perdida en el extremo del lado inactivo. Agregué
al control una comprobación de estas dos elecciones concretas.

Para el §9, al quitar los colazos el dual carece de lazos y conserva rango
tres. Con unitarios colineales se cumplen las hipótesis de la nota citada,
incluso para un solo doble. Con unitarios independientes y dobles de rango
dos se incorpora al núcleo cualquier unitario situado en su recta. Los que
quedan fuera forman un subconjunto independiente. Con un solo doble, la
recta fijada con un unitario tiene el mismo efecto, pues deja al menos un
unitario fuera. Son exactamente los casos del núcleo de rango dos del cubo.
Con tres unitarios y sin dobles el rango original es cero.
