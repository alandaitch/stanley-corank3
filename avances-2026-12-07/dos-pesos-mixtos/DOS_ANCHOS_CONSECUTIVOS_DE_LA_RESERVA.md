# Los dos pesos siguientes al peso de los centros

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato CPTX1.** Sean $c\ge2$, $p=c+1$, $x=c+2$.
Para todo entero $t>c$ la terna de anchos $p,x,t$ tiene el cono completo
de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE1, con separación $c$.

**Corolario candidato CPTX2.** Sea $c\ge2$. En la simplificación ponderada de un matroide sin lazos
de rango tres fijemos una recta con exteriores de pesos $c+1$ y $c+2$.
Se admiten cualesquiera otros pesos exteriores.
Bastan suficientes centros de peso $c$ sobre la recta para que el vector $h$
de independencia del dual sea una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y la masa exterior.
No se limitan los demás centros, las incidencias ni las caídas.

En efecto, para hasta cinco exteriores usamos
[Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si solo dos puntos exteriores tienen peso mayor que $c$, se aplica
[Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
Solo una lista puede juntar los dos puntos correspondientes.
Con seis exteriores o más y algún tercer peso $t>c$ aplicamos CPTX1 y AETE1.

También podemos aplicar [Dilatar sublistas](DILATAR_SUBLISTAS.md), DILS1.
Si $D\mid c$ y $c/D\ge2$, sirven tres exteriores de pesos $c+D,c+2D,t$
con $D\mid t$ y $t\ge2c$.
En efecto al dividir la terna se aplica CPTX1 a escala $c/D$.
Para menos de seis exteriores usamos de nuevo Cinco exteriores.

## 2. Funciones de las parejas

Si $t=p$ o $t=x$ usamos [Un ciclo de cuatro enlaces](CONO_DE_TRES_ANCHOS.md),
CRTX1 o CRTX2, respectivamente.
Supongamos $t\ge c+3$.
Seguimos CRTX, §2, con ancho total $S_0=p+x+t$ y edad máxima $B=c+t-2$.
Escribimos $[d]=1+\cdots+z^{d-1}$, $R_d=[c][d]$.
Tomamos un funcional $w$ no positivo sobre los cambios de histograma.
Lo normalizamos para que $w(R_p+R_x+R_t)=0$.

El argumento de inserción de CRTX vale para estos anchos.
Los productos locales tienen edad a lo sumo $B$.
Los errores empiezan en grado al menos $c+1$ y sirven los mismos rellenos.
En consecuencia, en cualquier orden podemos usar todo circuito de fases con cualquier suma inicial.
El valor total de los errores es no positivo.

Las fases y los montos se leen módulo $c$.
Denotamos por $\bar r$ el representante entre cero y $c-1$.
El valor de enviar $r$ entre anchos consecutivos $L,Y$ es
$$
         F_{LY}(r)=w\left(([Y]-[L])\left([\bar r]-\frac{\bar r}{c}[c]\right)\right).
$$
Todas estas funciones son impares por los dos órdenes de la pareja terminal, como en CRTX.
Para cada paso reversible, el regreso tiene valor opuesto.
Un circuito reversible tiene valor cero.
Pongamos
$$
                       f=F_{px},\qquad g=F_{tp}.
$$
Entonces $F_{tx}=g+f$.
Probaremos $f=0$.

### Notación para un enlace

Fijemos la suma de fases $S$.
Para un enlace de primera fase $a\to b$ entre las dos primeras columnas,
elijamos $\tau=0$ para alturas, IAL, o $\tau=Y$ para etiquetas, IFC.
La segunda fase pasa de $b-\tau$ a $a-\tau$.
El monto es $s=a-b$.
Pongamos $j=\overline{2a+b-S-2\tau}$.
La tercera fase es la que completa la suma.
Antes y después del enlace, las primeras alturas positivas de la columna tercera son
$$
                        h=c-\overline{j-s},\qquad h'=c-j .
$$
Si su ancho es $Z$, las condiciones suficientes de ida y vuelta son, por CRTX, (1),
$$
              Z+h\ge Y+\overline{s-Y},\qquad Z+h'\ge Y+\overline{-s-Y}.      \tag{1}
$$
Los enlaces de monto cero son identidades.

## 3. Módulo impar

Usemos el orden $t,p,x$.
En la última pareja IFC seguida de IAL baja la segunda fase en dos.
Repitamos $(c+1)/2$ veces para bajarla en uno.
El valor $K(d)$ del ajuste solo depende de la diferencia inicial $d$
entre las dos últimas fases, pues cada paso se determina por diferencias.

Para $a-b=r$ tomemos $S=2a+b-2$.
El enlace $a\to b$ sirve con $\tau=0$ y con $\tau=p$.
En efecto $j=2$ o $0$.
Para $1\le\bar r<c$, las cotas de (1) son $\bar r-2$ y $c-\bar r-2$.
La primera vale porque $h=c-\overline{j-r}$ y $j\le2$.
La segunda vale porque $h'\ge c-2$.

Con $\tau=0$ la diferencia terminal pasa de $2-r$ a $2$.
Con $\tau=p$ las segundas fases inicial y final bajan ambas en uno.
Podemos entonces recorrer el primer enlace, bajar en uno la segunda fase,
volver por el segundo enlace y deshacer la bajada inicial correspondiente.
El circuito es reversible.
Los valores de los dos enlaces se cancelan, luego $K(2)=K(2-r)$.

Por tanto $K$ es constante.
Un ciclo de $c$ bajadas tiene valor cero y da $K=0$.
Después de cualquier IAL terminal podemos volver mediante esas bajadas sin coste.
El circuito reversible muestra que $f(r)=0$ para toda diferencia inicial $r$.

## 4. Módulo par

Para $c=2$ basta la imparidad.
Sea $c\ge4$ par y escribamos $\Delta g(r)=g(r)-g(r-1)$.

### Un rectángulo de fases

Usamos el orden $t,x,p$.
Fijamos $a-b=r$, $S=2a+b$ y los cuatro enlaces
$$
             a+2i\ \longrightarrow\ b+j,\qquad \tau=2i,\qquad i,j\in\{0,1\}.
$$
En la notación de (1) el residuo es precisamente $j$.
El monto es $s=r+2i-j$.
Por (1) las cotas inferiores de $h,h'$ son $1+\overline{s-2},1+\overline{-s-2}$.
En $j=0$ se cumplen ambas salvo la ida con $s=1$.
En $j=1$ se cumplen ambas salvo el regreso con $s=-1$.
En efecto, con $j=0$ y $s\ne0$ las alturas son $\bar s,c$.
Con $j=1$ son $c,c-1$ si $\bar s=1$, y $\bar s-1,c-1$ si $\bar s>1$.

Consideremos la vuelta
$$
                      a,\ b,\ a+2,\ b+1,\ a .
$$
Los enlaces usan los índices $00,10,11,01$, invirtiendo el segundo y el cuarto.
En $b,b+1$ la segunda fase ya es $a$ en ambos enlaces correspondientes.
En $a+2$ hay que pasar de segunda fase $b-2$ a $b-1$.
Usamos IAL seguida de IFC en la pareja final.
Si $F=F_{xp}$ y la diferencia terminal es $d$, el coste es $F(d)-F(d+1)$.
Aquí $d=-r-2$, luego el coste es $-\Delta F(r+2)$.
Al cerrar en $a$ deshacemos el ajuste que hubiera llevado $b$ a $b+1$.
Esto da $\Delta F(r)$.
Sumando los cuatro enlaces y usando $F_{tx}+F=g$, obtenemos
$$
                          \Delta g(r)-\Delta g(r+2).
$$

Para $2\le r\le c-3$ todos los enlaces son reversibles y la expresión es cero.
Para $r=1$ el recorrido inverso sí está permitido.
En efecto, solo falla la ida del enlace $00$.
Por tanto $\Delta g(1)\ge\Delta g(3)$.
La imparidad da $\Delta g(r)=\Delta g(1-r)$.
Esta reflexión une las dos paridades de las diferencias ya igualadas.
Así
$$
          M=\Delta g(1)=\Delta g(0)\ \ge\
          A=\Delta g(2)=\Delta g(3)=\cdots=\Delta g(c-1).           \tag{2}
$$

### Dos trenzas de alturas

Definamos $D_{r,s}(u)=u(r)+u(s)-u(r+s)$.
En orden $L,Y,t$ partimos de $(r+s,s,0)$.
Usamos IAL alternadamente en la primera y segunda parejas, tres veces cada una.
Como IAL intercambia las fases, volvemos al estado inicial.
Los montos son $r,r+s,s,-r,-r-s,-s$.
Así el valor es $D_{r,s}(F_{LY}-F_{Yt})$.

Para $c\ge6$ tomamos $r,s\ge2$ con $r+s\le c-2$, y además la pareja $(1,2)$.
Para $c=4$ tomamos $(1,1)$.
Los contactos sirven en los órdenes $x,p,t$ y $p,x,t$.
En efecto, en la primera pareja los tres valores de $h$ son $c-s,r+s,c-r$.
Los montos allí son $r,s,c-r-s$.
Para un monto $m\ge2$ de los usados basta $h\ge m-3$,
pues la cima derecha es $c+m$ y $t\ge c+3$.
Los tres valores lo cumplen.
Para $m=1$ basta $h\ge c-2$, que se cumple en sus apariciones.

Obtenemos en consecuencia
$$
              D_{r,s}(g-f)\le0,\qquad D_{r,s}(g+2f)\le0 .
$$
Dos veces la primera desigualdad más la segunda da $D_{r,s}(g)\le0$.
Si $c\ge6$, por (2) tenemos $D_{2,2}(g)=M-A$.
Si $c=4$, usamos $D_{1,1}(g)=M-A$.
Por tanto todas las diferencias de $g$ coinciden.
Su suma cíclica es cero, luego $g=0$.

Ahora $D_{r,s}(f)=0$ en las dos desigualdades.
Para $c=4$ esto da $2f(1)=f(2)=0$.
Para $c\ge6$, tomamos $s=2$ con $2\le r\le c-4$.
Desde $2$ hasta $c-2$ los índices pares dan $f(2j)=jf(2)$.
Como $f(c-2)=-f(2)$, resulta $f(2)=0$.
Los índices impares entre $3$ y $c-3$ dan un mismo valor, nulo por imparidad.
Finalmente $f(1)+f(2)=f(3)$ da $f(1)=0$.
Esto completa la anulación.

## 5. Del par al cono de la terna

Como en CRTX, §4, la igualdad $f=0$ identifica los coeficientes de $w$
desde el grado $c+1$ hasta $2c$.
Tras restar temporalmente un múltiplo del área, en el espacio $E_{c,2c}$ queda
$$
                   w(Q)=\alpha Q_0+\beta Q_c .
$$
Solo usaremos este ajuste en comparaciones de igual área del par $p,x$.
La columna $t$ queda ordinaria a la izquierda.
Sus edades no cambian porque las marcas del par distan horizontalmente al menos $c$ pasos.
Podemos permutar antes la pareja por inserción.
Si solo variamos la última columna, la anterior también conserva sus edades.

Los tres reemplazos de una sola columna de CRTX, §4, dan $\alpha=0$ y $\beta\le0$.
En ancho $p+x=2c+3$ usamos ahora las columnas de anchos $c,c+3$.
En la primera apilamos cuadrados de lado $c$.
En la segunda usamos la pieza final de CRTX, §5, de altura $2c-1$.
La frecuencia de edad $c$ por fila es
$$
                     1-1/c+2c/(2c-1)<2.
$$
Como la pareja ordinaria da dos, resulta $\beta\ge0$.
Así el funcional original vale $\mu$ por celda en $E_{c,2c}$.

Volvemos a la normalización inicial $w(R_p+R_x+R_t)=0$.
Aplicamos AETE, §2, en ancho $S_0$ y con masa elegida $P=p+x$.
Allí solo se requiere en este paso la igualdad con el área ya obtenida.
En detalle, el relleno de separación $c$ y edad máxima $2c-1$ da $\mu\le0$.
Sea $c\le L<2c$ con $c\mid S_0-L$.
Usamos el relleno en el ancho izquierdo $L$ y rectángulos de ancho $c$
y altura $t$ en el resto.
El relleno mantiene la separación y la cota de edad.
La inserción da
$$
           (S_0-L)\frac{w(R_t)}{ct}+L\mu\le0,\qquad w(R_t)=-cP\mu.
$$
Por tanto $\mu S_0(P-L)\ge0$.
Como $P>L$, se anulan $\mu$ y $w(R_t)$.
El argumento de AETE, §3, anula los grados restantes.
Se dispone de $S_0\ge t+2c+2$ y del valor cero en $E_{c,2c-1}$.
Esto prueba CPTX1 por separación. $\square$
