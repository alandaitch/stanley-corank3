# Un ciclo de cuatro enlaces para tres anchos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

## 1. Enunciado

Sean $c\ge2$, $p=c+1$, $x=c+2$ y $B=2c$.
Usamos [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE, §1.
Las edades cuentan las distancias mínimas a una marca, subiendo o avanzando a la derecha.
La separación $c$ exige triángulos de predecesoras internos y disjuntos hasta distancia $c-1$.
El histograma cuenta las celdas por edad.
Escribimos $[i]=1+z+\cdots+z^{i-1}$, con $[0]=0$.

**Teorema candidato CRTX1.** Para la sublista $x,p,p$ se cumple la hipótesis del cono de AETE1.
En particular, en la simplificación ponderada de un matroide sin lazos de rango tres,
fijemos una recta de centros con al menos seis exteriores.
Supongamos que tres pesos exteriores son $c+1,c+1,c+2$.
Entonces bastan suficientes centros de peso $c$ para realizar el vector $h$
de independencia del dual mediante un ideal de orden puro.
La cantidad suficiente depende solo de $c$ y de la masa exterior.
Los demás pesos exteriores son arbitrarios, incluso menores que $c$.
No se restringen las incidencias ni las caídas.

## 2. Un funcional sobre la tira

Sea $K=x+2p$ y $R=[c]([x]+2[p])$.
Tomemos la pila de capas de altura $c$ en el orden $x,p,p$.
Cada intervalo lleva una marca en su esquina superior derecha.
El histograma de cada capa es $R$.
Consideramos cambios interiores con separación $c$ y edad máxima $B$.
Dejamos tantas capas ordinarias intactas como se quiera en ambos extremos.
Por separación y área los cambios pertenecen al espacio
$$
         D=\{Q:\deg Q\le B,\ Q(1)=0,\ Q_j=(j+1)Q_0\ (0\le j<c)\}.
$$
Aquí $Q_j$ es el coeficiente de grado $j$.
Sea $w$ un funcional no positivo sobre los cambios.
Restamos un múltiplo del área para imponer $w(R)=0$.
Basta demostrar que $w$ se anula en $D$.
En efecto, de otro modo un cono propio admitiría un funcional separador no trivial en $D$.
También puede aplicarse separación a la clausura.
En dimensión finita un cono convexo denso es el espacio entero,
pues contiene los vértices de un símplex que rodea al origen.

Por [Reserva](RESERVA_CON_MUCHOS_EXTERIORES.md), RMEX, §2,
todo período vertical admisible da valor no positivo por período.
Se puede usar otro orden de los mismos anchos en el tramo periódico.
Entradas y salidas de altura acotada desaparecen al dividir por la cantidad de repeticiones.

### Ciclos de fases con suma inicial libre

Usamos los intercambios de [Fases por unidad](FASES_POR_UNIDAD.md), FPUX, §3,
y [Fases reversibles](FASES_REVERSIBLES.md), FRVX, §2.
Trabajamos directamente módulo $c$, sin exigir que todos los anchos sean unidades.
Para $r$ módulo $c$ sea $\bar r$ su representante entre cero y $c-1$.
Escribimos
$$
                      U_r=[\bar r]-\frac{\bar r}{c}[c].
$$
En una pareja $L,Y$ con fases $a,d$ elegimos $\tau=0$ para IAL o $\tau=Y$ para IFC.
Se transfiere $r=a-d-\tau$ y las fases quedan en $a-r,d+r$.
Con una columna siguiente $Z$ basta el contacto
$$
                           Z+h\ge Y+\overline{r-Y},                  \tag{1}
$$
donde $h$ es la primera ordenada ordinaria positiva respecto de la base derecha.
Sin columna siguiente no hay condición.
El error de histograma respecto de la referencia de FPUX es $([Y]-[L])U_r$.
La identidad de monto cero tiene error cero.

Consideremos una sucesión que recupera sus fases iniciales, aunque sean distintas entre sí.
El valor de la suma de los errores es no positivo.
Justificamos aquí la entrada a fases arbitrarias.

Elegimos cortes horizontales por columna, de alturas congruentes con las fases iniciales.
En cada paso elevamos las bases con rectángulos ordinarios hasta alcanzar la disposición de FPUX.
Separamos las operaciones como en esa nota.
Al terminar prolongamos las columnas por rectángulos ordinarios.
Así todas crecen en una misma altura $H$ múltiplo de $c$.
La referencia total es $(H/c)R$.
Repetimos estos tramos por traslaciones verticales de $H$.
Dejamos márgenes ordinarios largos a ambos lados de cada operación.

Las fórmulas locales de FPUX dan edad máxima a lo sumo $B$.
En efecto, cada sumando real es un producto $[Y][j]$ con $j\le c$,
o una parte de ese producto, para algún ancho $Y$ de la lista.
Cada error empieza después del grado $c$ porque $[Y]-[L]$ empieza ahí o se anula.
Así en un período se cumple $Q_j=(j+1)Q_0$ para $j<c$.
El conteo se hace por traslación vertical, tomando $H>2B$.
Cada marca aporta como máximo $j+1$ predecesoras a distancia $j$.
La igualdad exige que todas existan, sin pérdidas ni coincidencias entre destinos.
Esto prueba la separación dentro del tramo periódico.

Para cortarlo tomamos márgenes ordinarios en cada columna.
Cortamos allí al terminar rectángulos ordinarios de esa columna.
Ningún triángulo de esos márgenes cruza un corte, por los anchos y la altura $c$.
Completamos arriba y abajo hasta bordes horizontales comunes mediante el relleno de
[Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), TOCX, §2, de separación $c$.
Sus alturas por columna pueden ser cualesquiera suficientemente grandes.
Tienen edad máxima $2c-1$.
Con suficientes capas ordinarias por fuera se aplica la inserción de RMEX.
Los contactos extremos afectan una cantidad acotada de celdas.
Esto prueba la desigualdad para cualquier suma inicial de fases.

## 3. Un cuadrado de recorridos

Pongamos $f(r)=w(z^p U_r)$.
Primero probamos $f(-r)=-f(r)$.
En una pareja final $p,x$ imponemos diferencia de fases $r$.
Dos operaciones de alturas recuperan las fases y dan $f(r)+f(-r)\le0$.
En orden $x,p$ dan la desigualdad opuesta.

Ahora fijamos el orden $x,p,p$.
Las dos últimas columnas permiten cualquier ajuste de suma fija sin error,
pues $p\equiv1\pmod c$ y los anchos son iguales.
Fijemos una suma total $S$.
Para llevar la primera fase de $a$ a $b$ enviamos $r=a-b$.
Ajustamos la segunda fase a $b-\tau$ y la tercera compensa.
El error tiene valor $-f(r)$.

Afirmamos que el enlace es reversible si
$$
                      2a+b-S\in\{0,1,2,3\}\pmod c.
$$
Tomamos $\tau=0$ para los representantes indicados cero y uno.
Para dos y tres tomamos $\tau=p$.
Si hay ambigüedad sirve cualquiera de las elecciones correspondientes.
Sea $j\in\{0,1\}$ tal que $2a+b-S-2\tau\equiv j$.
Para $\bar r>0$, las alturas $h$ de ida y vuelta valen, por FRVX, §3,
$$
                     c-\overline{j-r},\qquad c-j.
$$
La primera es al menos $\bar r-1$ y la segunda al menos $c-\bar r-1$.
Esto verifica (1) en ambos sentidos porque $Y=Z=p$.
Para $r=0$ nada se requiere.

Para $a,b$ arbitrarios tomemos $S=2a+b$.
Las cuatro parejas
$$
                    (a,b),\ (a,b+1),\ (a+1,b),\ (a+1,b+1)
$$
dan respectivamente los residuos $0,1,2,3$.
Podemos por tanto seguir el circuito de primeras fases
$$
                     a,\ b,\ a+1,\ b+1,\ a .
$$
Antes de cada enlace ajustamos la pareja final y al terminar la restauramos.
El recorrido inverso también existe y tiene valor opuesto por la imparidad de $f$.
Como ambos valores son no positivos, para todo $r=a-b$ resulta
$$
                         2f(r)=f(r+1)+f(r-1).
$$
Las primeras diferencias son constantes y su suma cíclica es cero.
Luego $f$ es constante y $f(0)=0$.

## 4. Los dos coeficientes restantes

Los $U_r$ generan el espacio de polinomios de grado menor que $c$ y suma cero.
En efecto sus diferencias sucesivas son $z^j-[c]/c$ para $0\le j<c$.
Así $w$ tiene coeficientes iguales en los grados $p,\ldots,2c$.
Restamos nuevamente un múltiplo del área para anular esos coeficientes.
Esta vez conservamos las comparaciones para histogramas de igual área.
Sobre los histogramas con separación $c$ queda
$$
                           w(Q)=\alpha Q_0+\beta Q_c.
$$

Para demostrar que $\beta=0$ conviene controlar también la densidad de marcas.

Pongamos $M=\alpha+c\beta$.
Cada marca ordinaria aporta en promedio $M$ pues en cada rectángulo hay $c$ celdas de edad $c$.
En particular, $w(R)=3M$ tras la segunda normalización.
Por inserción ningún patrón admisible puede superar $3M/c$ por fila.

Primero usamos las capas de altura $c$ con anchos $c,c+2,c+2$.
Conservan la cantidad de marcas y dan $Q_c=3c-1$ por capa.
Tienen separación $c$ y edad a lo sumo $2c$.
Por tanto $\beta\ge0$.

Ahora sustituimos solo una columna en el extremo derecho.
Las demás mantienen sus capas ordinarias.
Las marcas nuevas distan al menos $c$ pasos horizontales desde el borde vecino.
Por eso ninguna celda ordinaria de la izquierda mejora su edad.
Cada patrón de esa columna debe tener valor por fila a lo sumo $M/c$.

* En ancho $p$ apilamos cuadrados de lado $p$ con marca en la esquina superior derecha.
  Tienen separación $p$ y edad máxima $2c$.
  Resulta $(M+\beta)/(c+1)\le M/c$, o sea $\beta\le M/c$.
* En ancho $p$ apilamos rectángulos de altura $2c-1$.
  Usamos las marcas $(c,c),(c+1,2c-1)$ con coordenadas desde uno.
  Es la pieza de [Dos marcas](DOS_MARCAS_POR_BLOQUE.md), DMB1, con separación $c$.
  Tiene edad máxima $2c-2$.
  En la edad $c$ la primera marca aporta $c-1$ celdas.
  La segunda aporta $c$, pues entre sus $c+1$ predecesoras se pierde la primera marca.
  Ninguna copia superior altera estas cuentas.
  En efecto, desde la fila superior se llega a la esquina en a lo sumo $c$ pasos.
  Para cruzar a la copia siguiente hacen falta al menos $c$ pasos verticales.
  Resulta $(2M-\beta)/(2c-1)\le M/c$, es decir $\beta\ge M/c$.
* En ancho $x$ usamos la misma pieza con parámetro $c+1$ en lugar de $c$.
  Tiene altura $2c+1$, dos marcas, separación $c+1$ y edad máxima $2c$.
  El contacto sigue siendo válido con $c+1$ pasos en el borde superior.
  Resulta $2(M+\beta)/(2c+1)\le M/c$, es decir $\beta\le M/(2c)$.

Así $0\le\beta=M/c\le M/(2c)$, luego $\alpha=\beta=0$.
Esto prueba la afirmación del cono.
AETE1 da la conclusión sobre el vector $h$. $\square$

## 5. Intercambiar las multiplicidades

**Teorema candidato CRTX2.** También se cumple la hipótesis del cono para $p,x,x$.
Por tanto en CRTX1 podemos sustituir $c+1,c+1,c+2$ por $c+1,c+2,c+2$.

Repetimos el §2 con $K=p+2x$ y $R=[c]([p]+2[x])$.
La función $f$ sigue siendo impar por los circuitos de la pareja terminal.
Para $c=2$ esto basta para anularla.
En los dos apartados siguientes suponemos $c\ge3$.

### Dos circuitos cortos

En orden $x,x,p$ partimos de fases nulas.
Los subíndices indican la primera posición de la pareja, numerando desde uno.
La tabla da las fases después de cada paso.
Los montos se leen módulo $c$.

| Paso | Monto | Fases |
|---|---|---|
| IFC$_2$ | $-1$ | $(0,1,-1)$ |
| IAL$_1$ | $-1$ | $(1,0,-1)$ |
| IFC$_1$ | $-1$ | $(2,-1,-1)$ |
| IFC$_2$ | $-1$ | $(2,0,-2)$ |
| IAL$_2$ | $2$ | $(2,-2,0)$ |
| IFC$_1$ | $2$ | $(0,0,0)$ |

En la primera pareja los tres valores de $h$ son $c-2,c-1,2$.
Los mínimos suficientes por (1) son $c-2,c-2,1$.
Los pasos en esa pareja no producen error.
El valor del circuito es $2f(1)-f(2)\le0$.

En orden $x,p,x$ partimos de $(2,1,0)$.
Aplicamos alturas en las posiciones $1,2,1,2,1,2$.
Las fases sucesivas son
$$
 (1,2,0),\ (1,0,2),\ (0,1,2),\ (0,2,1),\ (2,0,1),\ (2,1,0).
$$
Los montos son $1,2,1,-1,-2,-1$.
Los valores de $h$ en la primera pareja son $c-1,2,c-1$.
Bastan por (1), que pide respectivamente $-1,-1,c-4$ como cotas inferiores.
El valor es $2f(2)-4f(1)\le0$.
Así $f(2)=2f(1)$.

### Cuadrado de paso dos

En orden $p,x,x$ fijamos $2\le r\le c-2$ y $a-b=r$.
Tomamos $S=2a+b$.
Para $i,j\in\{0,1\}$ usamos el enlace
$$
                 a+2i\longrightarrow b+2j,\qquad \tau=2i.
$$
Su monto es $s=r+2i-2j$ entre cero y $c$.
Los extremos cero y $c$ representan pasos triviales.
En otro caso las alturas de contacto en ambos sentidos son
$$
                    c-\overline{2j-s},\qquad c-2j .
$$
Para $j=0$ tenemos $s\ge2$ y la primera altura vale $s$.
Para $j=1$ tenemos $s\le c-2$ y la segunda vale $c-2$.
La primera vale $c-1$ si $s=1$ y al menos $s-2$ si $s\ge2$.
En ambos casos se cumplen las cotas $\overline{s-2},\overline{-s-2}$ de (1).

En cada vértice las fases exigidas en la segunda columna difieren por múltiplos de dos.
En efecto, al salir por ese enlace la segunda fase es $b+2j-2i$.
Al llegar es $a$.
La última pareja traslada la segunda fase en pasos de $-2$ con suma fija.
Esto alcanza todas las diferencias necesarias, también con $c$ par.
El coste de tales ajustes es cero.

El recorrido $a,b,a+2,b+2,a$ y su inverso dan
$$
                       2f(r)=f(r-2)+f(r+2)\qquad(2\le r\le c-2).
$$
Los índices pares dan una progresión de diferencia $2f(1)$.
Si $c$ es impar llegamos a $f(c-1)=(c-1)f(1)=-f(1)$.
La imparidad determina los índices restantes.
Si $c$ es par llegamos a $f(c)=cf(1)=0$.
Los índices impares forman entonces una progresión con ambos extremos cero.
Por tanto $f$ se anula.

### Densidades

Primero aplicamos las tres sustituciones de una sola columna del §4.
Dan $\beta=M/c\le M/(2c)$, de donde $\alpha=0$ y $\beta\le0$.
Ahora basta producir menos de tres celdas de edad $c$ por fila en promedio.

En ancho $3c+5$ usamos columnas de anchos $c,c+2,c+3$.
En las primeras dos apilamos rectángulos ordinarios de altura $c$.
La primera da $1-1/c$ celdas de edad $c$ por fila y la segunda da una.
En la última apilamos rectángulos de altura $2c-1$ con marcas
$$
                   (c+2,c),\qquad(c+3,2c-1).
$$
La distancia entre marcas es $c$ y sus triángulos iniciales son internos y disjuntos.
El rectángulo inicial de ancho $c+2$ y alto $c$ tiene edad máxima $2c$.
En el resto se usa la segunda marca.
La franja superior tiene ancho $c+3$ y alto $c-1$.
La franja derecha tiene ancho uno y altura $2c-1$.
Ambas cumplen la cota de edad.
La primera marca de la copia siguiente retrocede una columna y sube $c$ filas.
Por tanto no mejora las distancias.
Tampoco cambian las edades de las columnas de la izquierda.

Cada marca aporta $c$ celdas de edad $c$.
La primera pierde una por el borde inferior.
La segunda pierde solamente la celda de la primera marca.
La frecuencia media total de la edad $c$ vale entonces
$$
                1-1/c+1+2c/(2c-1)=3-1/c+1/(2c-1)<3 .
$$
Esto fuerza $\beta\ge0$ y completa la prueba de CRTX2. $\square$
