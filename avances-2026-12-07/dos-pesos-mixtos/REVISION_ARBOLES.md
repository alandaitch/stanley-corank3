# Revisión independiente del pegado en árboles

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable** para [Árboles de pares](ARBOLES_PARES.md) y [Árboles sin punto privado](ARBOLES_SIN_PRIVADO.md). Revisión a mano, sin consultar códigos del autor.

## Primera ronda. Punto privado

Revisé las dependencias. [Bolsas sin cota, §2](BOLSAS_SIN_COTA.md) da las ventanas de las dos caras con espesores en $y$ incluso en el tramo monocromo dilatado. [Tres pesos, §2](TRES_PESOS_TODAS_LAS_TERNAS.md) coloca las clases en orden de pesos no decreciente. Una bolsa colineal da el ideal vacío. No se presupone que la lista de cada cara sea un orden de inserción de la bolsa.

En la primera nota la hipótesis implica $M\le K$ y $2(M-m)\le m$. Con desplazamiento $d=r-\tau\le0$ y dos letras retenidas, al faltar miembros del par se los reemplaza por las más ligeras posibles entre las ya vistas. Una letra descartada anteriormente nunca será necesaria para completar las dos más ligeras porque el número de lugares disponibles para no miembros solo decrece. De ahí $2m\le b\le r$, suficiente para el déficit. Si $d>0$ comprobé ambos lados de $v=u+d$. Cuando $v>u+d$ hay dos letras distintas que retener, y $u+v-K-d>2u-K\ge0$. Al final queda $\tau-K\in[0,m]$ en todos los casos.

En el pegado la intersección con una rama no puede ser mayor que el par porque todo camino de bolsas que contienen un mismo punto debe contenerlo en cada nodo. En la zona central el salto al primer corte admisible, incluido el caso del cero, deja el corte desplazado a lo sumo en $x+K$. La primera letra de la otra cara proporciona esa holgura. En la pieza del hijo el desplazamiento debe usar el mismo $\tau$ en las dos palabras, como en el texto. La pieza restante admite los cortes de la primera lista. No se requiere disjunción entre pares pendientes ni igualdad de sus masas.

Para la variante sin orden, la diferencia $b-K-d$ se acota abajo por $4m-2M-K$ y arriba por $4M-2m-K$. Las cotas declaradas son suficientes.

## Segunda ronda. Máximos compartidos

En la segunda nota toda letra compartida pesa a lo sumo $H$. Si un máximo pertenece a una intersección, pesa exactamente $H$ y su compañero pesa $m$. Si todos los máximos estuvieran en el par y hubiera dos, tendríamos $H=m$ y entonces toda la bolsa sería mínima, imposible con al menos cuatro puntos y sin máximo fuera. Por tanto la división de §3 es exhaustiva. En la sustitución especial que deja todas las pequeñas al principio, los déficits son $m$ y $m+H-K=\sigma-K$ como se afirma.

La holgura de la pieza de $A$ vale al menos $b+2$ respecto de $x$ por $x+y+z\le d_A-3$. El argumento usa además $x<a$, consecuencia de la cara para $S$ con intersección de rango menor que tres. En la pieza de $B$ se conserva el corte trasladado correspondiente a cada prefijo positivo de la segunda lista incluso al adelantar su primera letra. El corte cero se pierde solo con $s<\tau$ y entonces nunca puede servir. En el centro se necesita controlar el error con la **primera** letra del otro lado.

## Tercera ronda. Ramas sin letra alta exterior

Revisé la etapa de §5 con $S=R$, con pares de los mismos pesos, con un único miembro común y con pares disjuntos. El inventario es numérico y permite intercambiar etiquetas del mismo peso. Si $R$ tiene pesos $l,h<H$, quitar una $m$ del inicio de la lista ordenada deja la $h$ a reemplazar incluso en el caso $l=h=m$, pues había dos. Con $l>m$ se encuentran ambas posiciones en el orden necesario.

Con $r\ge\tau$ y sustituciones en orden inverso, el error intermedio es $H+h-\tau$, positivo por $H\ge l$ y menor que $H-m$ por la elección de la rama. Con $r<\tau$ la rotación hasta la posición de $h$ da error a lo sumo $H-m$ y al menos $l+h-\tau+H-h-(l-m)=\sigma-\tau$. El control del primer peso de la palabra desplazada se usa solo si $r<\tau$. En ese caso la letra alta de $S$ sigue disponible fuera de $R$.

Al adelantar una letra alta de la lista del padre para la otra cara, comparé el corte $K'+t_0$ con el corte siguiente $t$ del hijo. La diferencia está entre cero y $m$ porque la letra del hijo está entre $m$ y $H$ y no alcanza $H$. La pieza de $B$ tiene $z<b$ y gana $a$ de margen. En la de $A$ el prefijo positivo original se conserva tras la lista completa del hijo. No queda una zona sin cubrir.

## Cuarta ronda. Ramas con letra alta exterior

Cada sustitución cambia el error por la diferencia de los dos pesos intercambiados. Aun con pares cruzados el error es la masa de dos letras de pesos en $[m,H]$ menos $\tau$. Puede ser mayor que $m$, pero nunca supera $H$ ya que $H\le2m$.

Para una racha negativa de índices $j,\ldots,k$ se mueven letras solo en las posiciones $j+1,\ldots,k+1$. En cada índice de la racha el prefijo de una letra más que el original contiene exactamente el prefijo original y la adelantada. El índice $k+1$ puede usar ese mismo corte. Si hay otra racha, su primer índice es al menos $k+2$, de modo que los movimientos no interfieren. En una racha final la letra adelantada se toma del hijo y se usa la hipótesis inductiva sobre su primer peso porque $s<\tau$. Si la racha empieza en cero queda a la vista la primera letra requerida para la próxima inducción. Esto cierra el caso extremo y la revisión.

## Quinta ronda. Bolsas pequeñas con giro

También revisé [Giro en un árbol](ARBOLES_GIRO.md). El orden de los ejes de la pila de la restricción puede cambiar porque en cada maximal de esa pila cada anchura es una suma de pesos y las tres partes son disjuntas. El traslado añade el centro privado solo en el eje de espesores de la losa final. En esa losa las otras dos anchuras usan partes complementarias. En ambos casos se cumple $t\le n-2$.

Al sumar la masa del par al corte de $t$ letras se recompone un conjunto sin repeticiones. Tras cancelar quedan $j$ letras del maximal frente a $j+1$ de esa suma aparte del centro privado. El máximo de $\min(t,n-t-2)$ es tres para $n=9$, por lo que las desviaciones desfavorables son $5\delta$ hacia abajo y $4\delta$ hacia arriba al incluir la masa auxiliar. La holgura viene de la tercera anchura positiva y no se necesita una letra extra. La rama sin letra alta exterior nunca interviene. Esta conclusión usa la prueba asistida de [Giro hasta nueve](GIRO_LARGAS.md).
