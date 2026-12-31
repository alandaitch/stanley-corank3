# Cruce de tres columnas con un solo peso siguiente

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano de CTRCX1.
El corolario usa Cinco exteriores, asistido por cómputo.
Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$, $p=c+1$ y $p\le b\le t$.
Escribamos $B=c+t-2$, $[d]=1+z+\cdots+z^{d-1}$, $[0]=0$ y $R_L=[L][c]$.

**Teorema candidato CTRCX1.** La terna $p,b,t$ satisface la hipótesis del cono
de [Ampliar las edades en una tira](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima permitida es $B$.

**Corolario candidato CTRCX2.** Consideremos una recta de una simplificación ponderada
de rango tres sin lazos. Supongamos que un exterior pesa $c+1$.
Bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
del dual como una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y de la masa exterior $K$.
Los demás pesos son libres.

En efecto, con seis exteriores o más y tres de peso mayor que $c$,
apliquemos CTRCX1 y AETE1.
Para hasta cinco exteriores usemos [el resultado anterior](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Supongamos ahora que hay seis exteriores o más y a lo sumo dos grandes.
Una pareja de grandes puede compartir grupo en una sola lista como máximo.
En efecto, la pareja determina una única recta.
Así sirve [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.

Para CTRCX1 basta tratar $2c+1\le b\le t$.
Los casos restantes corresponden a [Dos mínimos](DOS_MINIMOS.md), DMPX1,
y [Rectángulos de altura extra](RECTANGULOS_DE_ALTURA_EXTRA.md), RAEX1.

## 2. Signos y fases

Tomemos un funcional $w$ no positivo en los cambios.
Normalicemos primero por área para tener $w(R_b+R_p+R_t)=0$.
Usamos la inserción periódica de DMPX, §2.
Se admite cualquier orden de los anchos y cualquier suma inicial de fases.
Un paso de crecimiento $h$ en ancho $L$ tiene referencia $(h/c)R_L$.
El error es el histograma menos la suma de las referencias.
Todo ciclo que recupera las fases tiene error de valor no positivo.

Para $0\le r<c$ pongamos
$$
   U_r=[r]-(r/c)[c],\qquad F_{LY}(r)=w\bigl(([Y]-[L])U_r\bigr).
$$
Por [Cociente de fases](COCIENTE_DE_FASES.md), CDFX1,
todos los $F_{LY}$ son nulos.
En orden $b,p,t$ disponemos de todos los ajustes de suma fija sin coste.

Restemos temporalmente un múltiplo del área para imponer $w(R_p)=0$.
Esto conserva los valores de los errores y de los $F_{LY}$.
Definamos
$$
   g_i=w(z^{c+i})\quad(0\le i\le t-2),\qquad G=\sum_{i=0}^{c-1}g_i,
   \qquad D_r=z^c([c]+z^r),\qquad E_r=G+g_r.
$$
Los pasos de una fila menos de [Un mínimo y un terminal](UN_MINIMO_Y_UN_TERMINAL.md),
UMTX, §4, valen $-E_r$ para $0\le r<c$.
Solo se usa el orden $b,p,t$ y el contacto $t+h\ge 2c$.
Aquí basta cualquier altura positiva $h$ de la tercera columna.
Podemos elegir la suma inicial mediante esa fase libre.
Repitiendo cada paso $c$ veces con los ajustes se obtiene
$$
                         E_r\ge0\qquad(0\le r<c).                 \tag{1}
$$

## 3. Una fila más para cualquier índice

En orden $b,p,t$ usemos abscisas $1-b,\ldots,0$ en la primera columna,
$1,\ldots,p$ en la segunda y $p+1,\ldots,p+t$ en la tercera.
Fijemos $0\le r<c$ y $m=\lceil t/c\rceil-1$.
Las bases y cimas respectivas son
$$
        (r,0,c-mc),\qquad (c,2c+r+1,2c).
$$
Cada columna crece desde la fila siguiente a su base hasta su cima inclusive.
Pongamos las marcas
$$
   (r,c),\quad(c,c+r+1),\quad(p,2c+r+1),\quad
   (p+c+jc,c-jc)\ (0\le j<m),\quad(p+t,2c).
$$
Para $r=0$ la primera marca pertenece a la columna izquierda.
Antes y después del paso continuamos con tramos ordinarios suficientemente largos.

### Asignaciones y contactos

La última columna es la rotación de un solo ancho $t$ con $m+1$ alturas $c$.
Por [Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3,
aporta $(m+1)R_t$ con los contactos ordinarios.
La primera marca de la diagonal está en $(p+c,c)$.
Las restantes quedan a altura no positiva.

Las celdas nuevas de la izquierda usan $(r,c)$.
Su suma de destino es $c+r$, menor que $2c$ de la esquina ordinaria siguiente.
Las filas inferiores mantienen su esquina de base o alguna anterior.
Las superiores empiezan en $c+1$.
Desde su borde derecho cruzar a otra marca exige al menos $c$ pasos horizontales.

En el centro, las primeras $r$ abscisas hasta altura $c$ usan $(r,c)$.
En las primeras $c$ abscisas, el resto hasta altura $c+r+1$
usa $(c,c+r+1)$.
En efecto su suma $2c+r+1$ es menor que $p+2c$ de la diagonal.
En la abscisa $p$ las filas uno a $c$ usan $(p+c,c)$.
La suma $p+2c$ es menor que $p+2c+r+1$ de la propia esquina.
Todas las celdas centrales restantes usan esa esquina.
La esquina derecha tiene suma $p+t+2c$ y no mejora ninguna asignación.

Las filas centrales de altura no positiva conservan sus edades.
La esquina de base tiene suma $p\le c+r$ cuando $r>0$.
Para $r=0$ la marca de abscisa cero es inaccesible desde el centro.
Las marcas derechas distan horizontalmente al menos $c$ desde el borde central.
Esto protege también las filas ordinarias superiores.
Las esquinas ordinarias posteriores del centro están encima de su propia esquina.

### Cuenta del centro

Las celdas de las primeras $c$ abscisas hasta altura $c+r+1$ aportan
$$
 [r][c]+[c][r+1]+z^{r+1}[c-r][c]=[r][c]+R_p .
$$
Las últimas $c$ filas completas aportan $R_p$.
En la abscisa $p$ quedan las filas uno a $c$ y las $r+1$ siguientes.
Sus edades aportan $z^c[c]+z^c[r+1]$.
Por tanto el centro aporta
$$
             2R_p+[r][c]+z^c([c]+[r+1])=2R_p+[r][p]+D_r.
$$
La izquierda aporta $z^r[b][c-r]$.
Su edad máxima es $b+c-2$ y las del centro no superan $2c-1$.
El histograma total del paso es
$$
       R_b+2R_p+(m+1)R_t+([p]-[b])[r]+D_r.
$$
Los dos últimos sumandos empiezan en grado al menos $c$.
Por los empates iniciales de AETE, §1, hay separación $c$.
Los crecimientos son $c-r,2c+r+1,(m+1)c$.
Así el error es
$$
                 ([p]-[b])U_r + D_r - R_p/c.
$$
Su valor es $E_r$. La suma de fases sube una unidad.

### Cerrar el ciclo

Las fases pasan de $(r,0,0)$ a $(0,r+1,0)$ módulo $c$.
Intercambiemos las dos primeras por IAL.
Para $r<c-1$ el monto es $v=c-r-1$ y la altura de contacto es $v$.
Basta $t+v\ge c+v$, por DMPX, (1).
Para $r=c-1$ usamos la identidad.
Así obtenemos las bases del paso siguiente con coste cero.
Recorramos una vez $r=0,1,\ldots,c-1$.
El ciclo se cierra y da $\sum_r E_r\le0$.
Por (1) hay igualdad para cada $r$.
Como $\sum_{r=0}^{c-1}E_r=(c+1)G$, obtenemos
$$
                    G=0,\qquad g_i=0\quad(0\le i<c).
$$
Con $w(R_p)=0$ esto anula el funcional en $E_{c,2c-1}$ de AETE.

## 4. El valor de los anchos restantes

Tomemos $L=b$ o $L=t$. Pongamos $s=L-p\ge c$ y $W_L=w(R_L)$.
Por $F_{pL}(1)=0$ resulta
$$
                        W_L=c\sum_{i=1}^{s}g_i.                      \tag{2}
$$
En un orden que termina en $p,L$ dejemos ordinaria la primera columna.
Reemplacemos solo la última por el relleno de AETE, §2, a separación $c$.
Su edad máxima es $2c-1$ y su valor cero.
No altera las otras columnas por distancia horizontal al menos $c$.
La inserción a igual altura, múltiplo suficientemente grande de $c$, da $W_L\ge0$.

En el mismo orden usemos el reemplazo de UMTX, §5, para $p,L$.
Repetimos la cuenta pues ahora $L>2c$.
En ancho $c$ apilemos rectángulos de altura $L$ con marca de esquina.
En ancho $L+1$ repitamos bloques de altura $2c-1$ con marcas locales
$$
                          (L,c),\qquad (L+1,2c-1).
$$
Desde el borde del ancho $c$ hacen falta al menos $L$ pasos horizontales para cruzar.
Desde la primera columna se necesitan al menos $c$.
El bloque siguiente empieza con una marca que retrocede una posición y sube $c$.
La edad máxima es $L+c-2\le B$.
El histograma de un bloque derecho es
$$
 Q=R_L+[L+1][c-1]+z^{c-1}[c]
   =2R_L+z^L[c-1]-z^{2c-1}[s+1].
$$
La primera expresión cuenta el rectángulo inicial, la franja superior y la última abscisa inferior.
La segunda da los empates de separación.
En los dos últimos términos se cancelan los índices desde $s+1$ hasta $s+c-1$ de $g$.
Por (2) y la anulación inicial obtenemos
$$
               w(Q)=2W_L-\sum_{i=c-1}^{s}g_i=(2-1/c)W_L.
$$
A altura común múltiplo de $c,L,2c-1$, la inserción da
$$
              \frac cL W_L+\frac c{2c-1}w(Q)\le W_L.
$$
El segundo término es $W_L$. Por tanto $W_L\le0$ y vale la igualdad.

Ya tenemos $w(R_b+R_p+R_t)=0$ en la normalización temporal.
Así coincide con la inicial.
Para las edades altas se aplica AETE, §3, con ancho total $b+p+t\ge t+2c+2$.
Su argumento usa la anulación inicial y los valores cero de los tres rectángulos.
La separación de conos de [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md), §2,
concluye CTRCX1. $\square$

## 5. Control auxiliar

El [programa](cruce_tres.py) comprueba por distancias los pasos del §3
y los bloques del §4.
El [registro](cruce_tres.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B cruce_tres.py | diff - cruce_tres.log
~~~
