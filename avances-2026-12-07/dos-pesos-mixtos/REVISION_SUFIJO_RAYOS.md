# Revisión independiente de las dos listas con sufijo acotado

13 de diciembre de 2026. Otra instancia de Codex, de la misma familia que el autor. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé [SUFIJO_RAYOS](SUFIJO_RAYOS.md) contra [RECTA_PERFILES, §§2 y 3](RECTA_PERFILES.md) y [D′, §§3 y 4](../../continuacion-2026-11-27/informe.md). Valen el criterio de las dos listas y los dos casos del corolario. El tamaño máximo de un rayo es arbitrario. El criterio exige el salto en la orientación en que se construye el ideal.

## 1. La caja y los brazos

Escribo $W=nw$, $A=A_1+A_2$. Dentro de un brazo de masa $D$ sea $s_i$ la masa acumulada hasta el centro $i$, con $s_0=0$. En el tramo $s_{i-1}\le z<s_i$ la altura es
$$
 H_i(x)=w(n-e_{P_i}(\lfloor x/w\rfloor))+D-s_i.
$$
Es no creciente en $x$. Además,
$$
 H_i(x)-H_{i+1}(x)=a_{i+1}-w(e_{P_i}(j)-e_{P_{i+1}}(j)),
 \qquad j=\lfloor x/w\rfloor.
$$
Con los saltos del criterio hay cierre dentro del brazo. Todos los puntos satisfacen $x<W$, incluso si $H_i(0)>W$. Al bajar desde el primer brazo trasladado por $A_2e_y$ a través de $y=A_2$, se cae en la caja si $A_2>0$. Para el segundo brazo se intercambian $y,z$ y se traslada por $A_1e_z$. La otra frontera de la caja funciona igual. Con una sola lista faltan la caja y el segundo brazo.

En todo maximal del brazo sin trasladar, $z=s_i-1$ e $y=H_i(x)-1$. El índice $x$ tiene que ser el último de su parte dilatada. De lo contrario puede aumentarse $x$. Por tanto $x+w(n-e_{P_i}(j))=W-1$, incluso si la parte es la última y el segundo sumando es cero. Resulta el grado $W+D-3$ antes del traslado y $W+A-3$ después. La esquina de la caja, si existe, tiene ese mismo grado.

## 2. La pieza común de los exteriores

Si $Q$ tiene rango tres, la sección 4 de D′ apila $n-K$ pisos indexados desde cero. Elijo $x$ para apilar. Cada unidad $(j,y,z)$ cumple $j<n-K$ y $j+y+z\le n-3$. Si la longitud total del sufijo final de una lista es $L\le K$, entonces $j<n-K\le n-L$. La parte que contiene $j$ es corta y $e_P(j)\le j+2$.

En la cara $z=0$ esto da $y+1\le n-2-j\le n-e_P(j)$. La última coordenada vertical del bloque dilatado es a lo sumo $w(n-e_P(j))-1$. Cabe en el último tramo del primer brazo, donde $D-s_i=0$. En la cara $y=0$ se aplica la misma cuenta al otro brazo si existe. Es la misma pieza de $Q$ para ambos. Tras dilatar y trasladar, sus maximales tienen grado $w(n-3)+3(w-1)+A=W+A-3$. Si el rango de $Q$ es menor que tres, la pieza es vacía.

## 3. Serie

Escribo $[a]=1+u+\cdots+u^{a-1}$, $[0]=0$. La suma por altura usa $[f+g]=[g]+u^g[f]$, con $g=D-s_i$. La parte constante en $x$ aporta $[W]H_{J_i}$ por brazo, donde $J_i$ es la escalera de la lista $i$. La parte restante aporta por centro $p$ el término $u^{D-a_p}[a_p]H_{E_p}$, con $E_p$ la escalera de sus rayos dilatados. La contribución de la caja y los dos términos constantes trasladados da $[W]H_J$ por la identidad de las franjas para la lista concatenada. En total queda
$$
 [W]H_J+\sum_{p\in T}u^{A-a_p}[a_p]H_{E_p}+u^AH_Q.
$$
Un soporte que toca al menos dos centros necesita un exterior para generar. Uno con un solo centro necesita dos rayos distintos. Sin centros debe generar en $Q$. Cada condición es a su vez suficiente. Así se recupera la serie pedida sin restricción de tamaño y sin suponer que $E_p$ sea no vacía.

## 4. Cadenas y pesos

Con un solo rayo de tamaño $s\ge3$ por centro, o $s=0$ si falta, el bloque grande de salida debe caber en el de llegada. Luego quedan a lo sumo $b'+\lfloor(s'-s)/2\rfloor$ lugares para los pares. Se pueden ocupar exactamente $b$ cuando alcanza esa capacidad. Si $s'=0$ solo se usan los $b'$ pares disponibles. Se obtiene el orden coordenado en $(s,s+2b)$. Esta comparación usa solo tamaños y permite fijar la composición de llegada.

Por ello se construyen hacia atrás una o dos cadenas con la parte larga al final de cada composición terminal. Para conservarla al final en cada paso también se puede reservar el último tramo de longitud $s$ del bloque de tamaño $s'$. Cada rayo grande es una recta de la restricción a $Q$ si esta tiene rango tres. Mide a lo sumo $K$.

Si los livianos forman una cadena, se toma esa cadena y se ordenan los pesados por $s$ no decreciente en la otra lista. Entre pesados se pone la parte larga al final en ambas composiciones. En la parte larga de salida los dos extremos son $n$. En lo demás el salto es a lo sumo uno y $a_{p'}\ge w$. Si no hay livianos basta esta última lista. Si hay a lo sumo dos valores de $s$, se agrupa por $s$ y se ordena por número de pares en cada grupo.

## 5. Orientación y control finito

La trasposición de la escalera de rayos equivale a invertir la composición. La masa restante de cada tramo sigue sumada a la altura. Si se traspusiera también esa masa podría fallar el descenso a la caja cuando el nuevo $x$ alcance $W$. Invertir conserva los refinamientos. Para $P=(1,1,1,3,1)$ y $P'=(3,2,2)$ los máximos del salto son uno en el sentido dado y dos al invertir. El ejemplo es realizable con rayos no triviales $012$ por un centro y $034,15,26$ por el otro, completando los pares libres.

El [control](segmentos/control_sufijo_rayos.py) usa las rutinas de [control_rayos](segmentos/control_rayos.py) para construir las rectas, calcular la serie por clausuras de subconjuntos de copias y revisar cada divisor y cada maximal. Para estas muestras basta recortar el símplice por hasta tres cotas coordenadas y comprobar su serie en $Q$ antes de pegar. Este control no vuelve a demostrar D′.

| Caso | $n$ | $w$ | Monomios | Grado puro |
|---|---:|---:|---:|---:|
| Livianos en cadena y pesados con salto uno | 10 | 4 | 20200 | 53 |
| Solo pesados, una lista | 10 | 4 | 13536 | 47 |
| Dos cadenas de livianos | 10 | 5 | 23175 | 56 |
| Dos ternas en un sufijo de suma $K=6$ | 12 | 3 | 9621 | 40 |
| Exteriores colineales | 5 | 2 | 200 | 12 |
| Un único exterior | 1 | 3 | 12 | 5 |

Los seis casos pasaron el control de toda la serie, cierre y pureza. El [registro](segmentos/control_sufijo_rayos.log) muestra además las diferencias de extremos del ejemplo de inversión.
