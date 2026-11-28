# Una pared con saltos controlados en tres emparejamientos

Sean tres centros independientes y un conjunto exterior en posición general.
Cada recta larga contiene un centro y dos exteriores.
Los pesos centrales son positivos y libres.
Las tres clases exteriores mayores serán $M,N,f$, en orden decreciente.
Usaremos sus nombres para sus pesos.
Sea $d$ el máximo común divisor de los pesos exteriores salvo $M$.

**Teorema.** En uno de los emparejamientos, cada grupo que evita $M$ pesa hasta $M+d$.
Entonces el dual admite un ideal puro, sin límite de puntos.
En particular, basta $M+d\ge N+f$.

**Reducción.** Llamemos $C$ al emparejamiento indicado.
Al menos uno de los otros emparejamientos, llamado $A$, separa $M,N$.
En efecto, su pareja sólo puede ser verdadera para un centro.
Llamemos $B$ al tercero, con margen $N$. El margen de $C$ será $M$.

Completemos cada emparejamiento agregando parejas con clases auxiliares nulas.
Por ejemplo, agreguemos tantas clases nulas como exteriores originales.
En cada pared, emparejemos los individuales con auxiliares distintos.
Siempre sobra una cantidad par de auxiliares, que podemos agrupar por parejas.
Así mantenemos las parejas reales y los grupos de $A$ siguen separando $M,N$.
Los grupos de $C$ de peso positivo conservan sus masas.
Al final omitimos cajas vacías y pesos nulos.
La identidad por soportes sigue valiendo por especialización.
Los cortes coincidentes se identifican. [Especialización de cajas](EXTENDER_TRES_RECTAS.md)

Ordenemos los grupos de $C$ dejando el grupo de $M$ al final.
Su compañero pesa a lo sumo $N$.
El mayor corte propio alcanza $W-M-N$, donde $W$ es el peso exterior total.
Ningún prefijo eliminado $P$ supera ese valor porque reservamos $M,N$.
Para $P>0$ tomemos el primer corte que llega a $P$.
Si lo sobrepasa, el corte anterior, admitiendo cero, vale a lo sumo $P-d$.
Ambos son múltiplos de $d$ porque ninguno incluye a $M$.
Por la cota de saltos, el elegido no supera $P+M$.
Aquí $P>0$ siempre, pues empezaremos en la clase positiva $f$.

**Construcción para $B$.** Nos basta ordenar los puntos bajos y los grupos de $B$.
Cada dos puntos bajos usarán un solo corte de grupos.
Éste debe dominar su prefijo par y superar el prefijo impar anterior como máximo en $N$.
Todos los puntos bajos pesan a lo sumo $f\le N$.
Llamemos ordinarias a las parejas sin guardas.

Si $M,N$ están juntos en $B$, recorramos las parejas ordinarias empezando por la de $f$.
Dentro de cada pareja va primero el mayor. Dejemos la pareja de guardas al final.
Cada corte de parejas ordinarias coincide con su prefijo par.
Su diferencia con el impar anterior es a lo sumo $N$.

En otro caso, escribamos las parejas de guardas como $(M,x),(N,y)$.

- Si $f$ es ordinario, recorramos primero las parejas ordinarias como arriba.
  Terminemos los puntos bajos con $x,y$ en orden decreciente.
  Añadamos a la pared $(N,y)$ y finalmente $(M,x)$.
  Su último corte propio añade $N+y$, que alcanza $x+y$.
  Respecto del prefijo impar excede a lo sumo en $N$, pues $y\le\max(x,y)$.
- Si $f=x$, comencemos los puntos bajos con $f,y$.
  Siguen todas las parejas ordinarias, con su mayor primero.
  La pared empieza con $(N,y)$, continúa con las ordinarias y termina con $(M,x)$.
  Cada corte supera su prefijo par exactamente en $N-f$.
  El último punto incorporado pesa hasta $f$.
  Por eso el corte supera al impar anterior a lo sumo en $N$.
- Si $f=y$, comencemos los puntos bajos con $f$.
  Siguen todas las parejas ordinarias, en su orden interno, y finalmente $x$.
  Ordenemos los grupos como $(N,y)$, las parejas ordinarias y $(M,x)$.
  Cada prefijo impar contiene $f$ y cierto número de parejas completas.
  Su corte suma exactamente $N$. El siguiente punto pesa hasta $N$.

Estos cortes son propios. Tras especializar, se omiten los rectángulos de anchura cero.
La [construcción horizontal](PILA_DE_TRES_PAREDES.md) admite cualquier orden bajo que empiece por $f$.
La [unión de las tres paredes](PAREDES_PONDERADAS.md) realiza entonces el vector buscado.
Hasta dos exteriores se cubren por el caso finito. $\square$

[Control de coeficientes en espacios genuinos](mayor_y_parejas.py) · [Registro](mayor_y_parejas.log)
· [Reconstrucción independiente](../local/rev_pared_holgada.py) · [Registro independiente](../local/rev_pared_holgada.log)
