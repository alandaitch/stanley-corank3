# Un ancho mínimo y un ancho final coprimo

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$, $p=c+1$ y dos enteros $b,t$ con
$$
               p<b\le2c,\qquad t\ge b,\qquad \gcd(t,c)=1.
$$
Escribamos $B=c+t-2$, $[d]=1+\cdots+z^{d-1}$, $[0]=0$ y $R_d=[c][d]$.

**Teorema candidato UMTX1.** La terna $p,b,t$ satisface la hipótesis del cono de
[Ampliar las edades en una tira](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima permitida es $B$.

Consideremos una recta de una simplificación ponderada de rango tres sin lazos.
Supongamos que hay al menos seis exteriores.
Elijamos tres exteriores de pesos $p,b,t$.
Bastan suficientes centros de peso $c$ para aplicar AETE1.
Así el vector $h$ de independencia del dual es una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y de la masa exterior.
Los demás pesos quedan libres.

## 2. Los intercambios tienen valor cero

Tomemos un funcional $w$ no positivo sobre los cambios de histograma.
Normalicemos primero por $w(R_p+R_b+R_t)=0$.
Usemos la inserción por ciclos de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2.
La referencia por columna de ancho $L$ y crecimiento $h$ es $(h/c)R_L$.
El error de un ciclo que recupera las fases tiene valor no positivo.
Se admite cualquier orden de anchos y cualquier suma inicial de fases.

Con representantes $\bar r$ entre cero y $c-1$, pongamos
$$
 U_r=[\bar r]-(\bar r/c)[c],\qquad
 F_{LY}(r)=w\bigl(([Y]-[L])U_r\bigr).
$$
Estas funciones son impares por los dos órdenes terminales de cada pareja.
Los intercambios de alturas y etiquetas se denotan por IAL e IFC.
Sus errores tienen valor $F_{LY}(r)$ para el monto $r$ enviado.
Usemos la condición (1) de DMPX para los contactos.

### Primero la pareja $p,t$

Generalicemos [Dos anchos consecutivos](DOS_ANCHOS_CONSECUTIVOS_DE_LA_RESERVA.md), CPTX, §3.
En orden $b,p,t$ elijamos $v$ con $vt\equiv1\pmod c$.
En la pareja terminal repitamos $v$ veces IFC seguida de IAL.
La segunda fase baja una unidad y la tercera sube una unidad.
El valor $K(d)$ del error depende solo de la diferencia terminal inicial $d$.

Para $a-u=r$ tomemos suma total de fases $S=2a+u-2$.
Llevemos la primera fase de $a$ a $u$ mediante un intercambio inicial.
Para IAL pongamos $\tau=0$ y para IFC pongamos $\tau=p$.
La segunda fase pasa de $u-\tau$ a $a-\tau$.
El monto es $r$ en ambos casos.

Para $\bar r>0$ ambos contactos sirven en ida y regreso.
En efecto, poniendo $k=\overline{2-2\tau}$, las alturas respectivas son
$c-\overline{k-r}$ y $c-k$.
Bastan las cotas inferiores $\bar r-2$ y $c-\bar r-2$ porque $t\ge c+2$.
Ambas se cumplen por $0\le k\le2$.

Con IAL la diferencia terminal pasa de $2-r$ a $2$.
Con IFC las segundas fases inicial y final bajan ambas una unidad.
Recorramos IAL, bajemos la segunda fase y volvamos por IFC.
Deshagamos la bajada correspondiente al inicio.
El circuito reversible vale $K(2)-K(2-r)$ porque los intercambios iniciales se compensan.
Así $K$ es constante.
Un ciclo reversible de $c$ bajadas da $K=0$.
Tras cualquier IAL terminal podemos volver mediante esas bajadas.
La reversibilidad da $F_{pt}=0$.

### Después las demás parejas

En orden $b,p,t$ la pareja final ya admite ajustes gratuitos de suma fija.
Repitamos el cuadrado de DMPX, §2.
Para suma $2a+u$ tomemos los cuatro enlaces
$a+i\to u+k$, con $i,k\in\{0,1\}$ y $\tau=ip$.
Las alturas de contacto son las de DMPX.
El ancho final $t\ge p$ conserva las dos desigualdades de contacto.
El ciclo reversible $a,u,a+1,u+1,a$ da
$$
                2F_{bp}(r)=F_{bp}(r-1)+F_{bp}(r+1).
$$
Luego $F_{bp}=0$ por periodicidad.
También $F_{bt}=F_{bp}+F_{pt}=0$.

## 3. Ajustes y sumas

En los órdenes $b,p,t$ y $p,b,t$ podemos ajustar cualquier terna conservando su suma.
La pareja terminal lo permite por $\gcd(t,c)=1$.
Para controlar la primera fase usemos IAL en la primera pareja.
Antes de cada paso ajustemos la segunda fase para imponer el monto deseado.

En orden $b,p,t$ el monto uno siempre sirve.
En orden $p,b,t$ sirve el monto $b\bmod c$.
Cuando $t>b$ también sirve $(b+1)\bmod c$.
En efecto, las cotas derechas de DMPX, (1), son $b$ y $b+1$ respectivamente.
Los montos nulos son identidades.
Dos residuos consecutivos generan todo el grupo.
Cuando $t=b$, basta el monto $b$ por coprimalidad.

En varios pasos necesitamos elegir la suma inicial.
Si podemos elegir tres fases consecutivas en una columna, sirve cualquier suma.
En efecto, trasladar verticalmente todo el paso añade un múltiplo de tres a la suma.
Las tres opciones cubren los residuos necesarios cuando $3\mid c$.
Cuando $3\nmid c$ basta una opción.

## 4. Restricciones sobre las edades hasta $2c-1$

Restemos temporalmente un múltiplo del área para tener $w(R_p)=0$.
Esto conserva los valores sobre errores y comparaciones de igual área.
Escribamos $s=b-p$, de modo que $1\le s\le c-1$.
Pongamos
$$
 g_i=w(z^{c+i}),\qquad
 G=\sum_{i=0}^{c-1}g_i,\qquad
 E_j=G+g_j,\qquad D_j=z^c([c]+z^j).
$$
Para $0\le j<c$ probaremos
$$
       E_j\ge0,\qquad E_0=0,\qquad E_j=0\ \text{si}\ s<j<c.       \tag{2}
$$

### Una fila menos

En orden $b,p,t$ usemos la operación $A_j$ de
[Tres iguales](TRES_IGUALES.md), TIG1, §3, en la primera pareja.
Solo cambia el ancho izquierdo, ahora $b$.
Para $r=j+1$ las bases son $(r,0)$ y las cimas $(c,c+r-1)$.
Las marcas nuevas son
$$
                      (b+r,c),\qquad (b+p,c+r-1).
$$
La variante sin rebajar la esquina derecha es IAL cuando $r<c$.
Su error tiene valor $F_{bp}(r)=0$.
Cuando $r=c$, la izquierda queda inmóvil.
La derecha sin rebajar aporta $2R_p$ por TIG1.
La pérdida al rebajar es $D_j$ y solo cambia la referencia de ancho $p$.
Por tanto el error tiene valor $-E_j$.
La pérdida es la misma porque el borde común solo se traslada horizontalmente.

Elijamos la primera altura positiva $h$ de la tercera columna con $h\ge c-2$.
Así $t+h\ge2c$, suficiente incluso antes de rebajar.
La continuación ordinaria conserva las edades.
La suma inicial puede elegirse libremente por el §3.
Repitamos $c$ veces el paso con los ajustes necesarios.
Como la suma baja una unidad cada vez, podemos cerrar el ciclo.
Así $E_j\ge0$.

### Una fila más, edad $c$

En orden $p,b,t$ usemos la primera columna de $B_0$ de TIG1.
Su base es cero, su cima $2c+1$ y sus marcas son
$(c,p)$ y $(p,2c+1)$.
En la segunda columna tomemos base $1-c$, cima $1+c$ y marcas
$$
                      (p+c,1),\qquad(p+b,1+c).
$$
Su histograma es
$$
                     [b][2c]+(1-z^b)[c]^2=2R_b.
$$
En efecto, solo cambia el rectángulo inicial de lado $c$
respecto del uso exclusivo de la esquina superior.
La marca inicial reduce sus edades en $b$.
No mejora las filas previas pues $p+c+1\ge p+b+1-c$ por $b\le2c$.
La edad máxima es $b+c-2$.
Se alcanza en las celdas locales $(c+1,1)$ y $(1,c+1)$ del bloque.
Desde la base de esta columna elijamos altura positiva $h\ge c-2$ para la tercera.
Así $t+h\ge2c$ y no hay recorte.
La marca ordinaria siguiente de la segunda columna tampoco mejora las edades.

Desde $(p,1)$ se llega a $(p+c,1)$ en $c$ pasos.
Los demás destinos externos alcanzables no mejoran la esquina propia de suma $3c+2$.
Así la primera columna aporta $2R_p+D_0$, como en TIG1.
El paso aumenta la suma en uno y tiene valor $E_0$.
Repitámoslo $c$ veces usando las opciones de altura y los ajustes.
Obtenemos $E_0\le0$, de donde $E_0=0$.

### Una fila más, edades mayores que $b-1$

Sigamos en orden $p,b,t$ con el mismo paso de primera columna.
Para $s<j<c$ queremos edad $c+j$ desde $(p,1)$.
Si $j=s+1$ usemos la segunda columna ordinaria de fase uno.
En otro caso pongamos $r=j-s-1$ y $m=\lceil(t-r)/c\rceil$.
Como en DMPX, §4, usemos IAL de monto $r$ en la pareja terminal.
Sus bases son $1-c+r,1-mc$ y sus cimas son $1,1+r$.
Las marcas son
$$
            (p+b+r+kc,1-kc)\quad(0\le k<m),\qquad (p+b+t,1+r).
$$
La primera marca diagonal da edad $b+r=c+j$ desde $(p,1)$.
Las demás marcas diagonales quedan debajo de la fila uno.
La esquina siguiente de la segunda columna queda en $(p+b,1+c)$.
Ningún otro destino externo mejora la esquina propia desde las filas superiores.
El error de la pareja final tiene valor cero por $F_{bt}=0$.

El paso suma una unidad y vale $E_j$.
Iniciemos el ciclo en sus fases prescritas.
Añadamos $c-1$ copias del paso anterior de valor $E_0=0$.
Los ajustes permiten cerrar el ciclo.
Así $E_j\le0$, lo que prueba (2).

## 5. Un reemplazo de ancho $p+b$

Por (2) tenemos $(c+1)G=\sum_{i=0}^{c-1}E_i\ge0$.
Pongamos $W_b=w(R_b)$.
La identidad $F_{pb}(1)=0$ y $w(R_p)=0$ dan
$$
    W_b=c\sum_{i=1}^{s}g_i=c(p-s)G.
$$
La segunda igualdad usa $g_0=-G$ y $g_i=-G$ para $s<i<c$.

En orden $t,p,b$ dejemos ordinaria la primera columna.
Sustituyamos las dos últimas por columnas de anchos $c,b+1$.
En la de ancho $c$ apilemos rectángulos de altura $b$ con marca de esquina.
En la otra repitamos bloques de altura $2c-1$ con marcas locales
$$
                     (b,c),\qquad (b+1,2c-1).
$$
La primera columna original conserva sus edades por la distancia horizontal mínima $c$.
La columna de ancho $c$ también las conserva por la distancia horizontal mínima $b$.
En la última columna, la primera marca siguiente retrocede una posición y sube $c$.
Así no mejora las edades del bloque.
La edad máxima es $b+c-2\le B$.
El histograma de un bloque es
$$
 Q=R_b+[b+1][c-1]+z^{c-1}[c]
   =2R_b+z^b[c-1]-z^{2c-1}[s+1].
$$
Los tres primeros sumandos corresponden al rectángulo inicial, la franja superior
y las $c$ celdas inferiores de la última abscisa.
La fórmula da los empates hasta edad $c-1$ y por tanto separación $c$.

Afirmamos que $w(Q)\ge3W_b/2$.
Si $s\le c-2$, la diferencia con $2W_b$ vale
$\sum_{i=s+1}^{c-2}g_i=-(c-2-s)G$.
Su magnitud es a lo sumo $cG\le W_b/2$.
Si $s=c-1$, la diferencia vale $-g_{c-1}$.
Por (2) tenemos $g_{c-1}=E_{c-1}-G\le cG=W_b/2$.

Tomemos altura común múltiplo de $c,b,2c-1$.
La inserción por períodos, comparando igual área, da
$$
                \frac{c}{b}W_b+\frac{c}{2c-1}w(Q)\le W_b .
$$
El primer término es al menos $W_b/2$.
El segundo es al menos $3cW_b/(4c-2)$.
Así $W_b=0$ y $G=0$.
Por (2) se anulan todos los $E_j$ y todos los $g_j$ para $0\le j<c$.
Junto con $w(R_p)=0$ esto anula el funcional en $E_{c,2c-1}$ de AETE.

## 6. Conclusión

Con la normalización inicial el funcional vale $\mu$ por celda en $E_{c,2c-1}$.
Además $w(R_p+R_b)=c(p+b)\mu$ por la anulación de $W_b$ anterior.
Apliquemos AETE, §2, con masa $p+b>2c$ y ancho total $S=p+b+t$.
El relleno da $\mu\le0$.
Para $c\le L<2c$ con $c\mid S-L$, la inserción da
$$
       (S-L)\frac{w(R_t)}{ct}+L\mu\le0,\qquad w(R_t)=-c(p+b)\mu.
$$
Resulta $\mu S(p+b-L)\ge0$.
Así $\mu=w(R_t)=0$.
AETE, §3, anula los grados restantes pues $S\ge t+2c+2$.
La separación de conos de [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md), §2,
concluye UMTX1. $\square$

## 7. Control auxiliar

El [programa](minimo_terminal.py) verifica las operaciones locales del argumento.
El [registro](minimo_terminal.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B minimo_terminal.py | diff - minimo_terminal.log
~~~
