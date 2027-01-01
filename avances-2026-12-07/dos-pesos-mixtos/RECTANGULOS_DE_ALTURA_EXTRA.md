# Rectángulos de altura extra sin coprimalidad

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Resultado

Fijemos $c\ge2$ y $p=c+1$.
Sean
$$
                    p<b\le2c,\qquad t\ge b.
$$
Escribamos $B=c+t-2$, $[n]=1+\cdots+z^{n-1}$, $[0]=0$ y $R_L=[c][L]$.

**Teorema candidato RAEX1.** La terna $p,b,t$ satisface la hipótesis del cono de
[Ampliar las edades en una tira](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima permitida es $B$.

Se elimina la coprimalidad exigida en
[Un mínimo y un terminal](UN_MINIMO_Y_UN_TERMINAL.md), UMTX1.
La demostración permite incluso $\gcd(b,t,c)>1$.

Junto con [Dos mínimos](DOS_MINIMOS.md), DMPX1, resulta la siguiente aplicación.
Consideremos una recta de una simplificación ponderada de rango tres sin lazos.
Supongamos que hay al menos seis exteriores.
Pidamos al menos tres pesos exteriores mayores que $c$.
Uno de ellos pesa $c+1$ y otro pesa a lo sumo $2c$.
Bastan suficientes centros de peso $c$ para aplicar AETE1.
Así el vector $h$ de independencia del dual es una O-sucesión pura.
La cantidad suficiente depende solo de $c$ y de la masa exterior.

## 2. Un signo y una periodicidad

Tomemos un funcional $w$ no positivo sobre los cambios de histograma.
Normalicemos inicialmente por $w(R_p+R_b+R_t)=0$.
Conservemos la notación de UMTX, §§2 y 4.
Los ciclos de fases admiten cualquier suma inicial, por DMPX, §2.
Un ciclo que restaura las fases tiene error de valor no positivo.
Por [Cociente de fases](COCIENTE_DE_FASES.md), CDFX1, todo intercambio permitido vale cero.
En el orden $b,p,t$ disponemos de todos los ajustes de suma fija.

Restemos temporalmente un múltiplo del área para tener $w(R_p)=0$.
Este cambio conserva el valor de los errores.
Pongamos $s=b-p$ y
$$
   g_i=w(z^{c+i})\quad (0\le i\le t-2),\qquad
   G=\sum_{i=0}^{c-1}g_i,\qquad E_j=G+g_j\quad(0\le j\le c).
$$
Aquí $t\ge c+2$, de modo que el índice $j=c$ está disponible.

Apliquemos los pasos de una fila menos de UMTX, §4, en orden $b,p,t$.
Para $0\le j<c$ el paso $A_j$ vale $-E_j$.
Podemos elegir la suma de fases mediante la tercera columna y traslaciones.
Los ajustes de CDFX1 permiten repetir el paso $c$ veces y cerrar el ciclo.
Así
$$
                             E_j\ge0\quad(0\le j<c).                  \tag{1}
$$

El intercambio entre anchos $p,b$ tiene valor $F_{pb}(r)=0$ para todo monto.
Para $1\le u\le c$ restemos los valores de montos $u$ y $u-1$.
El monto $c$ representa cero.
Como $[b]-[p]=z^p[s]$, resulta
$$
         \sum_{i=u}^{u+s-1}g_i=\frac{w(R_b)-w(R_p)}{c}.
$$
Restando sumas consecutivas obtenemos
$$
                      g_{i+s}=g_i\qquad(1\le i\le c-1).            \tag{2}
$$
Los índices no superan $c+s-1=b-2\le t-2$.
Como $1\le s\le c-1$, podemos usar $i=c-s$.
En consecuencia $E_c=E_{c-s}\ge0$.

## 3. Avanzar la primera fase sin coste

Cambiemos al orden $p,b,t$.
En la primera columna pongamos un rectángulo de altura $c+1$ con marca de esquina.
Las otras dos columnas siguen ordinarias con fases arbitrarias.
Desde el borde de la primera basta subir a lo sumo $c$ pasos.
Cruzar hasta una marca externa cuesta al menos $b$ pasos horizontales.
Ninguna celda anterior mejora su distancia porque su propia esquina queda debajo.
El rectángulo tiene edad máxima $2c\le B$.
Su triángulo inicial es interno y las columnas ordinarias conservan sus edades.

El histograma es $R_p+z^c[p]$.
El error respecto de la referencia es
$$
                         z^c[p]-R_p/c.
$$
Su valor es $G+g_c=E_c$.
La primera fase aumenta una unidad y las demás permanecen fijas.
Repitamos el rectángulo $c$ veces y completemos las alturas por columnas.
Se recuperan las fases, luego $E_c\le0$.
El §2 da la otra desigualdad.
Por tanto $E_c=0$.

Ya podemos deshacer cualquier cambio de la primera fase en este orden.
Solo necesitamos tramos ordinarios y rectángulos de altura $c+1$.
No hace falta cambiar las otras dos fases.

## 4. Obtener las igualdades de UMTX

Comencemos cada ciclo en las fases prescritas por el paso correspondiente.
Mantengamos el orden $p,b,t$.

Para $j=0$ usemos el paso de una fila más y edad $c$ de UMTX, §4.
La segunda columna tiene base $1-c$, cima $1+c$ y marcas
$(p+c,1),(p+b,1+c)$.
Elijamos la tercera columna ordinaria de fase uno.
Así su primera altura positiva respecto de la base segunda es $c$.
El contacto sirve y la segunda columna conserva su fase.
El paso completo tiene valor $E_0$.
Solo aumenta la primera fase, en una unidad.

Para $s<j<c$ usemos el paso de una fila más y edad $c+j$ de UMTX.
Cuando $j=s+1$, la pareja terminal queda ordinaria con fase uno en la segunda columna.
Cuando $j>s+1$, usa IAL de monto $j-s-1$.
Después del paso apliquemos IAL terminal otra vez en este último caso.
Separemos los dos pasos mediante tramos ordinarios suficientemente largos.
IAL es una involución sobre las fases terminales y vale cero en ambos sentidos.
Así las dos últimas fases recuperan sus valores iniciales.
Solo aumenta la primera fase, en una unidad.
El error total tiene valor $E_j$.

En todos estos casos cerremos el ciclo añadiendo $c-1$ rectángulos del §3.
Los valores $E_j$ correspondientes son no positivos.
Con (1) obtenemos
$$
     E_j\ge0\quad(0\le j<c),\qquad E_0=0,\qquad E_j=0\quad(s<j<c).
$$
Estas son exactamente las restricciones (2) de UMTX.

## 5. Conclusión

Apliquemos UMTX, §§5 y 6.
Allí se usan las restricciones anteriores y $F_{pb}(1)=0$.
El reemplazo de anchos $p,b$ por $c,b+1$ fuerza $w(R_b)=G=0$.
Luego se anulan las edades hasta $2c-1$ con la normalización temporal.
Al volver a la normalización inicial se aplica AETE, §§2 y 3.
Bastan la masa $p+b>2c$ y el ancho total $p+b+t\ge2c+2+t$.
La coprimalidad no interviene en estos pasos.
Esto demuestra RAEX1. $\square$

## 6. Control auxiliar

El [programa](altura_extra.py) verifica los ciclos del §4 con las tres columnas completas.
El [registro](altura_extra.log) se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B altura_extra.py | diff - altura_extra.log
~~~
