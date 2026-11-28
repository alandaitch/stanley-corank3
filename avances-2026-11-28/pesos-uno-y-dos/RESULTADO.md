# Pesos uno y dos: inserción con coordenada corta

Fecha: 28 de noviembre de 2026.
Carpeta de trabajo: `avances-2026-11-28/pesos-uno-y-dos/`.

## 0. Resumen

$N$ es una matroide de rango tres sin lazos. Sus clases paralelas son puntos con peso.
Escribimos $|X|$ para el peso total de un conjunto de clases $X$.
El objetivo es un ideal puro de monomios en tres variables que realice $H_N$.

No resolvimos el caso general de pesos uno y dos.
Probamos estos resultados nuevos, con demostración completa:

- **Teorema I.** Una regla de inserción sucesiva con pesos arbitrarios.
  Usa una base certificada con una coordenada acotada.
- **Teorema U.** Pesos uno y dos.
  Cada unidad está en a lo sumo una recta de masa al menos cuatro.
  Los dobles forman cualquier geometría, en cualquier cantidad.
- **Teorema D.** Pesos uno y dos.
  Cada doble está en a lo sumo una recta de masa al menos cinco.
  Las unidades forman cualquier geometría. Exigimos rango tres o tres unidades colineales.
- **Teorema D6.** Variante de D con rectas de masa hasta cinco, $U$ de rango tres y una condición de arranque.

U y D interpolan desde los dos extremos conocidos.
U parte de la dilatación. D parte del Teorema A.
Ninguno tiene umbral numérico. Ninguno limita la cantidad de dobles.

También dejamos herramientas experimentales y una conjetura con datos (sección 7).

## 1. Herramientas del informe

Usamos `continuacion-2026-11-27/informe.md`. Citamos sus números.

- **(14) y (15), sección 6.2.** Sea $p$ una clase de peso $a$ y $Q=N-p$ de rango tres.
  Sea $P$ la contracción en $p$. Sus grupos son las rectas por $p$, sin $p$, con peso en $Q$.
  Sea $E$ la escalera de una composición de esos pesos, en cualquier orden. Su total es $W=|Q|$.
  Si $I$ realiza $H_Q$ con maximales de grado $W-3$ y su sección $z=0$ cabe en $E$,
  entonces $(E\times[0,a))\cup(I+(0,0,a))$ realiza $H_N$ y es puro.
  Si $Q$ tiene rango dos, basta $E\times[0,a)$.
- **Escalera.** Para una composición de total $W$ con cortes internos $l$,
  $E=\bigcup_l[0,W-l)\times[0,l)$. Una celda $(x,y)$ está en $E$
  si y sólo si $[y+1,W-x-1]$ contiene un corte interno (regla de la sección 6.2).
- **Teorema A y sección 4.** Para $Q$ simple, D′ da $\Gamma=\bigcup_{s=1}^{k}E_s\times\{s-1\}$.
  Aquí $k=|Q|-K_Q$ y $K_Q$ es la mayor masa de recta.
- **Proposición 5.** La dilatación $I[b]$ realiza $H_{Q[b]}$ y es pura.

Las permutaciones de coordenadas preservan pureza y función de Hilbert.
Por eso podemos elegir qué coordenada hace de $z$ en (15).

## 2. Dos lemas sobre escaleras

**Lema 2.1 (grupo designado al final).** Sea una composición de total $W$.
Su última parte pesa $g\ge1$. Las demás pesan a lo sumo $s\ge1$. Sea $E$ su escalera.
Entonces $E$ contiene todas las celdas $(x,y)$ con
$$y\le W-g-1,\qquad x+y\le W-1-s .$$

*Prueba.* Sean $0=c_0<c_1<\dots<c_r=W-g$ los cortes internos y el cero.
Dos cortes consecutivos difieren a lo sumo $s$.
Fijemos una celda del enunciado. Vale $y+1\le c_r$.
Sea $c_i$ el menor corte con $c_i\ge y+1$. Entonces $i\ge1$ y $c_{i-1}\le y$.
Así $c_i\le y+s$. La segunda desigualdad da $W-x-1\ge y+s$.
Luego $c_i\in[y+1,W-x-1]$. Por la regla, la celda está en $E$. $\square$

**Lema 2.2 (base con coordenada corta).** Llamamos *base* a un par $(N_0,I_0)$ con estas condiciones.
$N_0$ tiene rango tres. $I_0$ realiza $H_{N_0}$ y es puro de grado $|N_0|-3$.
Alguna coordenada cumple $c\le\sigma_0$ en todo $I_0$.
Llamamos *holgura* al número $\kappa_0=|N_0|-1-\sigma_0$. Son bases:

1. $N_0$ simple con $\Gamma$ de D′. La coordenada de piso vale a lo sumo $k-1$. Holgura $K_{N_0}$.
2. $N_0=S[b]$ con $S$ simple, e $I_0=\Gamma[b]$. La coordenada dilatada vale a lo sumo $bk_S-1$.
   Holgura $bK_S=K_{N_0}$.
3. $N_0=m\cup\{x\}$, con $m$ un conjunto de al menos dos clases colineales y $x$ fuera de su recta.
   $I_0=E_m\times[0,a_x)$, donde $E_m$ es la escalera de los pesos de $m$. Holgura $|m|$.
4. $N_0$ con pesos uno y dos que cumple el criterio C6 del informe. D′ da otra vez pisos $s\le k$. Holgura $K_{N_0}$.

*Prueba.* En 1 y 4, $\Gamma\subseteq\{z\le k-1\}$ por construcción y $k-1=|N_0|-K_{N_0}-1$.
En 2, $z=bz'+v$ con $z'\le k_S-1$ y $v\le b-1$. Además $|N_0|=b|S|$ y $K_{N_0}=bK_S$.
En 3, la contracción en $x$ tiene un grupo por cada clase de $m$.
En efecto, en $N_0$ cada recta por $x$ contiene una sola clase de $m$.
$N_0-x$ tiene rango dos. Por (15), $E_m\times[0,a_x)$ realiza $H_{N_0}$.
Su tercera coordenada vale hasta $a_x-1$. Entonces la holgura es $|N_0|-a_x=|m|$. $\square$

## 3. Teorema I

Sea $(N_0,I_0)$ una base con holgura $\kappa_0$.
Agregamos clases $p_1,\dots,p_r$ con pesos $a_1,\dots,a_r$ arbitrarios.
Escribimos $N_j=N_0\cup\{p_1,\dots,p_j\}$. Suponemos que $N=N_r$ es una restricción coherente:
las rectas de $N_j$ son las trazas de las rectas de $N$.
Para cada $j$, sea $\mathcal G_j$ la familia de grupos de la contracción de $N_j$ en $p_j$.
Los pesos se miden en $N_{j-1}$. Elegimos un grupo designado $G_j$, de peso $g_j$.

**Teorema I.** Supongamos:

- (a) los grupos no designados de $p_1$ pesan a lo sumo $2$;
- (b) para $j\ge2$, los grupos no designados de $p_j$ pesan a lo sumo $a_{j-1}+1$;
- (c) $g_1\le\kappa_0$ y $g_j\le g_{j-1}+a_{j-1}$ para $j\ge2$.

Entonces $H_N$ es una O-sucesión pura. Para $j\ge2$ alcanza con tomar como designado al grupo más pesado.

*Prueba.* Ordenamos cada contracción con los grupos no designados primero y $G_j$ al final.
Sea $E_j$ su escalera. Su total es $W_j=|N_{j-1}|$. Sus cortes no superan $W_j-g_j$.
Toda celda de $E_j$ cumple $y\le W_j-g_j-1$ y $x+y\le W_j-2$.
Construimos ideales $I_j$ que realizan $H_{N_j}$ y son puros. Usamos coordenadas $(x,y,\zeta)$.
Cada $I_j$ con $j\ge1$ tiene sección $\zeta=0$ igual a $E_j$.

*Paso 1.* Sea $c$ la coordenada corta de $I_0$. Elegimos otra coordenada $\zeta$ y llamamos $x$ a la tercera.
Ponemos $y=c$. La sección $\zeta=0$ de $I_0$ cumple $y\le\sigma_0$ y $x+y\le|N_0|-3$.
Por (c), $\sigma_0=|N_0|-1-\kappa_0\le W_1-g_1-1$.
Por (a) y el lema 2.1 con $s=2$, esa sección cabe en $E_1$.
$N_0$ tiene rango tres. La fórmula (15) da $I_1=(E_1\times[0,a_1))\cup(I_0+a_1e_\zeta)$.

*Paso $j\ge2$.* La sección $\zeta=0$ de $I_{j-1}$ es $E_{j-1}$.
Sus celdas cumplen $y\le W_{j-1}-g_{j-1}-1$. Por (c) esto es a lo sumo $W_j-g_j-1$,
pues $W_j=W_{j-1}+a_{j-1}$.
También cumplen $x+y\le W_{j-1}-2=W_j-1-(a_{j-1}+1)$.
Por (b) y el lema 2.1 con $s=a_{j-1}+1$, la sección cabe en $E_j$.
$N_{j-1}$ contiene a $N_0$ y tiene rango tres. La fórmula (15) da $I_j$.
Su sección $\zeta=0$ es $E_j$, porque $I_{j-1}$ se trasladó en $\zeta$.

Así $I_r$ realiza $H_N$ y es puro. $\square$

**Observación.** La condición $g_1\le\kappa_0$ es automática en las bases 1, 2 y 4.
Un grupo con dos o más clases está en una recta de $N_0$ y pesa a lo sumo $K_{N_0}$.
Un grupo de una clase $y$ pesa menos que $K_{N_0}$, porque toda recta por $y$ tiene otra clase.
En la base 3 hay que verificarla, pues la holgura es $|m|$.

## 4. Teorema U: unidades casi genéricas sobre dobles arbitrarios

Llamamos *doble* a un punto de peso dos y *unidad* a uno de peso uno.

**Teorema U.** Sea $N$ con pesos en $\{1,2\}$. Supongamos que cada unidad está
en a lo sumo una recta de masa mayor o igual que cuatro.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura.
No hay restricción sobre los dobles ni sobre su cantidad.

Las rectas de masa hasta tres por una unidad son $\{u,u'\}$, $\{u,d\}$ y $\{u,u',u''\}$.
Así las unidades pueden formar cualquier sistema de ternas.
Cada unidad puede además estar en una recta arbitraria, su *recta pesada*.

*Prueba.* Sea $D$ el conjunto de dobles y $t=|D|$ como cantidad de clases.

*Casos conocidos.* Si $t=0$ vale el Teorema A. Si $t=1$ vale `continuacion-ponderada/raiz/UNA_CLASE_DOBLE.md`.

*Base.* Si $D$ tiene rango tres, tomamos $N_0=D$ con la base 2 y $b=2$.
Si $t\ge2$ y $D$ es colineal, elegimos una unidad $x$ fuera de esa recta.
Existe, pues $N$ tiene rango tres. Tomamos la base 3 con $m=D$. Su holgura es $2t\ge4$.

*Orden.* Sea $\mathcal H$ el conjunto de rectas de masa al menos cuatro con alguna unidad por insertar.
Cada unidad pertenece a lo sumo a una recta de $\mathcal H$.
Ordenamos $\mathcal H$ por masa no creciente: $\ell^1,\ell^2,\dots$
Insertamos primero las unidades de $\ell^1$, luego las de $\ell^2$, y así sucesivamente.
Al final insertamos las unidades sin recta pesada. Designamos siempre el grupo más pesado.

*Condiciones (a) y (b).* Todos los pesos de inserción valen uno. Entonces (b) pide grupos no designados de peso a lo sumo dos.
Sea $L$ una recta por la unidad $p_j$ distinta de su recta pesada.
Su masa en $N$ es a lo sumo tres. Entonces $L-p_j$ pesa a lo sumo dos en $N_{j-1}$.
Sólo el grupo de la recta pesada puede pesar más. Si pesa más que dos, es el más pesado.
Esto prueba (a) y (b).

*Condición (c).* Para $j=1$: en la base 2 es automática.
En la base 3, un grupo está contenido en $D$, o contiene a $x$ y a lo sumo un doble.
Su peso es a lo sumo $2t$, o a lo sumo $3\le2t$.
Para $j\ge2$ necesitamos $g_j\le g_{j-1}+1$. Todo grupo tiene peso al menos uno.
- Dentro de una misma $\ell^b$: el grupo de $\ell^b$ crece exactamente uno entre inserciones consecutivas.
  Los demás grupos pesan a lo sumo dos. Así $g_j\le\max(g_{j-1}+1,2)\le g_{j-1}+1$.
- Al pasar de $\ell^a$ a $\ell^b$: la última unidad de $\ell^a$ ve completa la recta $\ell^a$.
  Las otras clases de $\ell^a$ son dobles de la base, la unidad $x$ o unidades ya insertadas.
  Entonces $g_{j-1}\ge|\ell^a|-1\ge3$.
  La primera unidad de $\ell^b$ tiene $g_j\le\max(|\ell^b|-1,2)\le|\ell^a|-1\le g_{j-1}$.
- Al pasar a las unidades sin recta pesada: $g_j\le2\le g_{j-1}+1$.

El Teorema I da la conclusión. $\square$

## 5. Teorema D: dobles casi genéricos sobre unidades arbitrarias

**Teorema D.** Sea $N$ con pesos en $\{1,2\}$. Sea $U$ el conjunto de unidades.
Supongamos que $U$ tiene rango tres, o que contiene al menos tres unidades colineales.
Supongamos que cada doble está en a lo sumo una recta de masa mayor o igual que cinco.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura.

*Prueba.* Si $U$ tiene rango tres, la base es $N_0=U$ con la base 1.
Si no, $U$ está en una recta $m$ y tiene al menos tres clases.
Elegimos un doble $x$ fuera de $m$. Usamos la base 3 con holgura $|U|\ge3$.
En la base 3, un grupo de $p_1$ está contenido en $U$, o contiene a $x$ y a lo sumo una unidad.
Su peso es a lo sumo $|U|$, o a lo sumo $3\le|U|$. Esto da $g_1\le\kappa_0$.

El orden es el de la prueba de U, con rectas de masa al menos cinco con algún doble por insertar.
Toda recta no pesada por un doble pesa a lo sumo cuatro.
Sin el doble, pesa a lo sumo dos. Esto prueba (a). También prueba (b), pues $a_{j-1}+1=3$.
Dentro de una recta pesada, el grupo crece exactamente dos. Los demás grupos pesan a lo sumo dos.
Entonces $g_j\le g_{j-1}+2$.
Al cambiar de $\ell^a$ a $\ell^b$, vale $g_{j-1}\ge|\ell^a|-2\ge3$.
También $g_j\le\max(|\ell^b|-2,2)\le g_{j-1}$.
Los dobles sin recta pesada tienen $g_j\le2$. $\square$

**Teorema D6.** Mantengamos las hipótesis sobre $U$.
Supongamos que cada doble está en a lo sumo una recta de masa al menos seis.
Supongamos además que existe un doble inicial $p^*$ con estas condiciones.
Si existen rectas de masa al menos seis con dobles, $p^*$ está en una de masa máxima, $\ell^*$.
Si no existen, $\ell^*$ es una recta por $p^*$ con la mayor cantidad de unidades.
Toda otra recta por $p^*$ contiene a lo sumo dos unidades.
Exigimos aquí que $U$ tenga rango tres; usamos la base 1.
Con la base 3, la recta $\{p^*,x,u\}$ daría un grupo de peso tres en el instante uno.

*Prueba.* Insertamos $p^*$ primero. Si $\ell^*\cap U\ne\emptyset$, designamos $G_1=\ell^*\cap U$.
Si $\ell^*\cap U=\emptyset$, designamos el grupo más pesado. Todos sus grupos pesan entonces a lo sumo dos.
En ese caso $g_1\ge1$ y el grupo de $\ell^*$ del segundo doble pesa dos. Así $g_2\le g_1+2$.
En el instante uno sólo hay unidades. Por hipótesis, (a) vale.
Después seguimos con los dobles de $\ell^*$.
Luego seguimos con las demás rectas de masa al menos seis con dobles, por masa no creciente.
Al final van los dobles sin recta pesada.
(Corrección de la revisión independiente: antes decía «el orden de U» y no trataba $G_1$ vacío.)
Para $j\ge2$ el doble anterior pesa dos. Entonces (b) admite grupos de peso tres.
Una recta no pesada por un doble pesa a lo sumo cinco. Sin el doble pesa a lo sumo tres.
La cadena (c) se verifica como en D, cambiando cuatro por cinco.
Si $p^*$ no tiene recta pesada y existen rectas pesadas, la definición de $\ell^*$ lo excluye. $\square$

## 6. Controles

El verificador propio está en `nucleo.py`.
Calcula $H_N$ por la fórmula de soportes generadores, con división exacta por $(1-y)^3$.
También lo calcula por enumeración de subconjuntos, para pocas clases.
Comprueba cierre por divisores, pureza (cada monomio no maximal tiene un múltiplo en el ideal)
y la función de Hilbert grado por grado.

| Control | Archivo | Resultado |
|---|---|---|
| Fórmula, definición e histograma coinciden | `prueba_nucleo.py` | 60 geometrías, cero diferencias |
| D′ propio en espacios simples | `prueba_nucleo.py` | 200 ideales correctos |
| Teorema U, base dilatada | `control_teoremas_UD.py U` | 300 ideales, cero fallas |
| Teorema D, base D′ | `control_teoremas_UD.py D` | 300 ideales, cero fallas |
| Teorema D6 | `control_D6.py` | 200 ideales, cero fallas; 183 con una recta {doble, tres unidades} |
| Bases degeneradas (base 3) | `control_degenerados.py` | 31 casos U y 25 casos D, cero fallas |

Las geometrías son subconjuntos aleatorios de $\mathrm{PG}(2,q)$, con $q\in\{3,5,7\}$.
La clase minoritaria se agrega punto por punto, preservando la hipótesis del teorema.
En una muestra de 60 casos de U, todos quedaron fuera de C6. En 58, $b'<0$.
Así U contiene muchos casos donde el tablero firmado no puede funcionar.
Un primer intento de base degenerada para D usó $m$ con dos unidades. Falló en tres casos.
La causa fue la holgura: vale $|m|$, no $K_{N_0}$. Por eso D exige tres unidades colineales.

## 7. Experimentos sobre pilas de escaleras

**Modelo.** Una *pila* es una sucesión de pisos de espesor uno o dos.
Cada piso es la escalera de una composición. Su total es $n$ menos la altura alcanzada.
El anidamiento equivale a esta regla de cortes:
cada corte del piso superior tiene un corte inferior en $[l,l+a]$, con $a$ el espesor superior.
D′ produce pilas finas. La dilatación produce pilas gruesas.

**Lema 7.1 (cobertura de masas).** Con pesos uno y dos, $H_N$ depende sólo de $n$ y de las masas de recta mayores o iguales que tres.
Una pila con recta terminal de masa $K$ realiza $H_N$ si y sólo si,
para cada $c\ge2$, vale $x_c+y_c+y_{c-1}=\Lambda_{c+1}$.
Aquí $x_c,y_c$ cuentan partes de tamaño $c$ en pisos finos y gruesos.
$\Lambda_l$ cuenta las rectas no terminales de masa al menos $l$.

*Prueba.* Los términos de puntos y de rectas de masa dos empiezan en grado $n-2$.
El polinomio $H_N$ tiene grado a lo sumo $n-3$. Esto prueba la primera afirmación.
Para la pila, la suma por franjas de la sección 4 da
$(1-y)^3P=1-y^{h}-\sum(y^{n-a-c}-y^{n-c})+O(y^{n-2})$.
La suma recorre las partes de tamaño $c$ en pisos de espesor $a$.
Comparar los coeficientes de $y^{n-l}$, $l\ge3$, y sumar desde $l$ da la regla. $\square$

**Consecuencia.** En una pila fina vale $x_1=b'$. En una mixta,
$$x_1=b'+\sum_{\text{pisos gruesos}}(\text{partes de tamaño}\ge2-1).$$
Así $b'\ge0$ es necesario para una pila fina. Los pisos gruesos aumentan la holgura.
Este cálculo explica por qué el tablero firmado falla cuando $b'<0$.

**Sondeos.**
- `sondeo_dprima.py`: 3.000 geometrías con pesos aleatorios. D′ voraz falló en todos los casos con $b'<0$ (1.785).
  Con $b'\ge0$ funcionó en 936 de 1.215, incluidos 305 fuera de C6.
- `pilas_milp.py`: programación entera exacta de pilas mixtas, con `scipy.optimize.milp`.
  Halló pilas verificadas para Fano doble, Fano con seis dobles y PG(2,3) con una recta doble.
  Con seis dobles en Fano no existe pila fina, como predice $b'=-6$.
- `sondeo_pilas.py` (semilla 1, `sondeo_pilas_1.log`): 40 perfiles con al menos cuatro dobles y $n\le22$.
  De 29 con $b'<0$, 24 recibieron pila mixta verificada. En 5 se agotaron los 90 s.
  De 4 con $b'\ge0$ y D′ fallido, los 4 recibieron pila fina verificada.
  Ninguna búsqueda resultó infactible. Las semillas 2 y 3 se cancelaron por la cola.

## 8. Qué queda abierto

- El caso general de pesos uno y dos sigue abierto.
- Ejemplo natural no cubierto: $\mathrm{PG}(2,q)$, $q\ge5$, con todos los puntos de una recta dobles.
  Cada doble está en $q$ rectas de masa $q+2$. Cada unidad está en $q+1$ rectas de masa al menos $q+1$.
  Tampoco aplica C6: $b'=0$, por debajo de su umbral.
  Para $q=3$ la búsqueda exacta halló una pila mixta verificada. Ese caso ya estaba cubierto por cuatro dobles.
- La limitación de U y D está en los grupos no designados.
  El lema 2.1 sólo tolera grupos de peso $a_{j-1}+1$, porque la sección tiene celdas de grado máximo.
- **Conjetura P12 (pilas mixtas; distinta de la Conjetura P de `../estrategia`).** Toda geometría con pesos uno y dos admite una pila mixta.
  Tiene recta terminal máxima y pisos de espesor uno o dos.
  Evidencia: los casos pequeños resueltos por `pilas_milp.py`. No hay demostración.

**Mejor idea siguiente.** Generalizar D′ a pisos de espesor dos.
La conservación del área toma la forma de la consecuencia del lema 7.1.
Un piso grueso con $r$ partes no unitarias aporta $r-1$ unidades de presupuesto.
Falta una versión del lema 2 del informe que acote el desperdicio con espesores mixtos.

## 9. Segunda ronda: pisos de espesor uno y dos

Estado de lo anterior según la revisión independiente: I, U, D y el lema 7.1 quedaron probados.
D6 quedó probado salvo un detalle, ya corregido en la sección 5 ($G_1$ vacío).

Escribimos $t$ para la cantidad de dobles y $u_L$ para la cantidad de unidades de la recta $L$.
Una *PVE* es una pila de escaleras con espesores libres (notación de `../estrategia/PROPUESTA.md`).

### 9.1. Control de los hechos del coordinador

1. Los espesores son libres. **Probado:** el lema 7.1 no usa los pesos para los espesores.
2. Con pisos finos, $x_\mu=\Lambda_{\mu+1}\ge0$ para $\mu\ge2$ y $x_1=b'$. **Probado** (lema 7.1 y $b'=\#\text{rectas}-1-\sum(d_p-1)$).
   La afirmación sobre un piso grueso necesita un ajuste.
   Un piso grueso aporta $+(r^{\ge2}-1)$ a $x_1$, con $r^{\ge2}$ la cantidad de partes de tamaño al menos dos.
   Sus partes de tamaño uno no aportan: cubren el nivel tres.
   Contar todas sus partes, como dice el hecho 2, sobreestima el aporte cuando hay partes de tamaño uno.
3. El ancho de la ventana es el espesor del piso superior. **Probado** (regla de cortes, sección 7).
4. Un bloque inferior de masa a lo sumo $\tau+1$ no prohíbe cortes. **Probado:** es el argumento del lema 2.1.

### 9.2. Presupuesto de una pila toda gruesa

**Proposición 9.1.** Sea $H=n-K$ par y sea $h=H/2$. Definimos
$$\sigma=t+\sum_L\lfloor u_L/2\rfloor-\lfloor K/2\rfloor-h,$$
con la suma sobre todas las rectas. Existe una PVE con $h$ pisos gruesos y recta terminal de masa $K$
sólo si $\sigma=0$.

*Prueba.* Sin pisos finos, el lema 7.1 da $y_c+y_{c-1}=\Lambda_{c+1}$ para $c\ge2$.
Las partes de tamaño mayor que la masa máxima no existen. Por inducción descendente,
$$y_c=\#\{L\ne L_0:\ w(L)\ge c+2,\ w(L)\equiv c \pmod 2\},\qquad c\ge1.$$
Entonces las partes suman $\sum_{L\ne L_0}\tau(w(L))$, con $\tau(2m)=m(m-1)$ y $\tau(2m+1)=m^2$.
No hay partes libres. Por lo tanto esa suma es igual al área $\sum_{j=1}^h(n-2j)$.
Ahora contamos pares de elementos.
Un par de clases distintas está en una sola recta. El par interno de un doble $p$ está en $d_p$ rectas.
Así $\sum_L\binom{w(L)}2=\binom n2+\sum_{\text{dobles}}(d_p-1)$.
Vale $\binom w2=2\tau(w)+\lfloor w/2\rfloor$, y $\lfloor w(L)/2\rfloor$ es la cantidad de dobles de $L$ más $\lfloor u_L/2\rfloor$.
Además $2\sum_{j=1}^h(n-2j)=\binom n2-\binom K2-h$.
Restando,
$$2\Big(\sum_{j}(n-2j)-\sum_{L\ne L_0}\tau(w(L))\Big)=\sigma.$$
La igualdad exige $\sigma=0$. $\square$

**Consecuencia.** La regla «todo grueso» falla cuando $\sigma\ne0$. La regla «todo fino» falla cuando $b'<0$.
Ambas reglas son geométricas: $\sigma$ y $b'$ dependen de la incidencia, no sólo del histograma.
$b'$ y $\sigma$ son las versiones ponderadas de la desigualdad (2) del lema 1 del informe para estos dos extremos.
La versión de (1), la vida de los niveles, sigue valiendo: $R_i-k\le2\binom s2-(i-1)s$ (prueba de C6).
`contraejemplos_reglas.log` guarda dos geometrías de $\mathrm{PG}(2,3)$ con $n=12$.
En la primera $b'=-1$: no hay pila fina y sí hay pila mixta. En la segunda $H$ es par y $\sigma=2$:
no hay pila toda gruesa y sí hay pila mixta. Las tres afirmaciones salen del MILP. Las pilas mixtas se verificaron contra $h$.

### 9.3. Construcción G: pisos gruesos cortos más D′

Al fondo ponemos $m$ pisos gruesos con partes de tamaño uno y dos.
Una parte de tamaño dos paga una recta secundaria de masa cuatro entera. Una parte de tamaño uno paga una de masa tres.
Arriba corremos D′ fino sobre el perfil residual $(n-2m,K,\text{masas restantes})$.

**Proposición 9.2.** Supongamos que el perfil residual cumple las hipótesis numéricas de C6.
Son éstas: $J'<k'$, $K\ge J'+2$, el presupuesto de C6 y la vida $R'_i-k'<\beta'_i+(i+1)\binom{\beta'_i}2$ cuando $R'_i>k'$.
Entonces la pila G realiza $H_N$. **Probado salvo detalles.**

*Prueba.* El anidamiento es automático por el hecho 4.
Cortes del piso grueso superior: el inferior tiene bloques de masa a lo sumo dos y el espesor es dos.
Paso del último piso grueso al primero fino: los bloques de masa a lo sumo dos no prohíben nada con espesor uno.
La cobertura de cada recta de masa tres o cuatro pagada es exacta. El resto lo cubre D′.
El presupuesto residual es $b'+\sum_j(v_j-1)$, donde $v_j$ cuenta las partes de tamaño dos del piso $j$.
El lema D′ de C6 sólo usa esas hipótesis numéricas y la identidad de área.
El detalle pendiente es éste: la prueba de C6 deduce la vida de la geometría.
Aquí la tomamos como hipótesis. No volví a escribir esa prueba línea por línea. $\square$

**Alcance medido** (`sondeo_G.py`, `sondeo_G.log`, 400 geometrías al azar con semilla 2).
De 262 perfiles con $b'<0$, G construyó un ideal verificado en 8.
Sólo 2 cumplían las hipótesis de la proposición. **Conclusión:** G es débil.
Las rectas cortas no alcanzan. Hacen falta partes gruesas grandes, como en la dilatación.

### 9.4. Libertad real de los espesores

`libertad_espesores.py` fija $m_2$ pisos gruesos, al fondo o arriba. Para cada $m_2$, el MILP decide.
Muestra: 40 perfiles con $b'<0$ y $n\le20$, de subconjuntos de PG(2,2), PG(2,3) y PG(2,5) (`libertad_1.log`). Es **evidencia**.

- En los 40 hubo algún $m_2$ factible con los gruesos al fondo. También con los gruesos arriba.
- El máximo $m_2=\lfloor H/2\rfloor$ fue factible en 28 de 40. Cuando $H$ es par, la proposición 9.1 explica parte de las fallas.
- Los $m_2$ factibles forman intervalos que terminan en el máximo o cerca de él. Con $b'$ muy negativo sólo sirven los valores altos.
- La búsqueda con espesores libres halló pila en 38 de 40. En los otros 2 se agotó el tiempo.
- Hubo 5 perfiles con algún patrón sin decidir por tiempo. Ninguna pila hallada falló el control contra $h$.

**Regla propuesta (sin prueba).** Usar la mayor cantidad de pisos gruesos compatible con $\sigma$ y $b'$, empezando desde el fondo.
Los pisos gruesos de abajo tienen las partes más grandes. Allí pagan las rectas pesadas en pasos de dos, como en la dilatación.

### 9.5. Ampliación del Teorema U: varias rectas de masa cuatro por unidad

**Teorema U4.** Sea $N$ con pesos en $\{1,2\}$ y al menos dos dobles.
Supongamos que toda recta por una unidad pesa a lo sumo cuatro.
Supongamos que existe un orden $u_1,\dots,u_r$ de las unidades con esta propiedad:
para cada $j$, a lo sumo una recta por $u_j$ pesa tres en $D\cup\{u_1,\dots,u_{j-1}\}$.
Si $D$ es colineal, pedimos además que $u_1$ esté fuera de la recta de $D$.
Entonces el vector $h$ de $N^*$ es una O-sucesión pura. **Probado.**

**Corolario U4-bosque.** Las rectas por unidades pesan a lo sumo cuatro y ninguna tiene cuatro unidades.
Sea $\Gamma$ el grafo sobre las unidades con una arista $uu'$ cuando $\{d,u,u'\}$ es recta para algún doble $d$.
Si $\Gamma$ es un bosque, vale la conclusión. En el caso colineal elegimos como raíz del primer árbol una unidad fuera de la recta de $D$.
En efecto, un recorrido en anchura de cada árbol da a cada vértice a lo sumo un vecino anterior.
Una recta por $u_j$ de peso anterior tres es $\{u_j,d,u'\}$ con $u'$ anterior o $\{u_j,u',u'',u'''\}$.
La segunda no existe. La primera corresponde a una arista hacia un vecino anterior.
Dos aristas distintas dan rectas distintas, porque $u_j$ y $u'$ determinan una sola recta.

U4 no contiene a U ni está contenido en él.
U admite una recta pesada de masa arbitraria por unidad. U4 admite varias rectas $\{d,u,u'\}$ por unidad.

*Prueba de U4.* Si $D$ tiene rango tres, la base es la dilatación (base 2).
Si $D$ es colineal, la base es la base 3 con $m=D$ y ápice $u_1$. Su holgura es $2t\ge4$.
Insertamos las unidades en el orden dado (desde $u_2$ en el caso colineal), con el grupo más pesado como designado.
Un grupo de $u_j$ pesa a lo sumo $w(L)-1\le3$.
Por hipótesis, a lo sumo uno pesa tres. Los demás pesan a lo sumo dos. Esto da (a) y (b).
Para (c): $g_1\le3<4\le\kappa_0$.
Para $j\ge2$, la unidad anterior está en alguna recta con un doble.
Ese grupo pesa al menos dos. Así $g_{j-1}\ge2$ y $g_j\le3\le g_{j-1}+1$.
El Teorema I da la conclusión. $\square$

Control: `control_U4.py`, `control_U4.log`. 300 ideales verificados contra $h$, cero fallas. 103 de esos casos quedan fuera de U.

### 9.6. Qué queda abierto en esta ronda

- No hay teorema general para pesos uno y dos.
- Falta un D′ grueso: una regla que reparta partes grandes en pisos gruesos con un control de desperdicio.
  La proposición 9.1 da su identidad de área. El lema 2 del informe debería extenderse con ventanas de ancho dos.
- La vida de los niveles en un perfil residual no sale de la geometría cuando hay muchos pisos gruesos (ver INTENTOS).

## 10. Tercera ronda: primer ladrillo, presupuesto grueso y la regla de máximo grosor

Las secciones 1 a 9 no cambian. Lo nuevo está aquí.

### 10.1. Meta mínima: una unidad entre dobles

**Lema 10.0 (primer ladrillo).** Sea $Q$ simple de rango tres, con los datos $K,k,J,R_i$ de D′.
Sea $q_1=\#\{1\le i\le J:\ R_i\ge k\}$. Ordenamos el primer piso con el ladrillo de la primera cadena al principio.
Entonces la sección $\Gamma\cap\{y=0\}$ cumple $x+z\le|Q|-3-q_1$. **Probado.**

*Prueba.* En la primera ronda $f_p=k$, porque hay $K\ge J+2$ filas de longitud $k$.
Todas las ofertas valen $k$. Las necesidades decrecen, así que el prefijo pagado es $1,\dots,q_1$.
La primera cadena contiene $q_1$ etiquetas iguales a $k$.
Su ladrillo en el piso $s\le k$ mide $1+\#\{\text{etiquetas}\ge s\}\ge1+q_1$.
La sección 4 del informe conserva el orden de los ladrillos. Un ladrillo de tamaño al menos dos nunca pasa a unidad.
Así la primera parte $f_s$ de cada piso cumple $f_s\ge1+q_1$.
Una celda $(x,0)$ está en $E_s$ si y sólo si $x\le W_s-f_s-1$, con $W_s=|Q|-s$.
La celda $(x,0,z)$ usa el piso $s=z+1$. Resulta $x+z\le|Q|-3-q_1$. $\square$

**Teorema 10.1.** Sea $S$ simple de rango tres y $x\in S$ con $S'=S-x$ de rango tres.
Sean $q_1$ y $K'$ los del lema 10.0 para $S'$.
Supongamos que todas las rectas por $x$, salvo a lo sumo una, tienen a lo sumo $q_1+3$ puntos.
Sean $a,b\ge1$ enteros. Pongamos peso $b$ en cada punto de $S'$ y peso $a$ en $x$.
Entonces el vector $h$ del dual es una O-sucesión pura. **Probado.**
Con pesos en $\{1,2\}$: $b=2$, $a=1$ da *todos los puntos dobles salvo una unidad*.

*Prueba.* La base es $(S'[b],\Gamma[b])$ (base 2). Insertamos $x$ apilando en la coordenada $y$ de $\Gamma$.
La sección de $\Gamma[b]$ en $y=0$ es la dilatación de la sección de $\Gamma$ en $y=0$.
Los grupos de $x$ pesan $b$ veces sus tamaños en $S'$. Su escalera es la dilatación de la escalera simple.
La dilatación conserva y refleja la inclusión de conjuntos planos. Basta entonces el nivel simple.
Ponemos al final una recta por $x$ de tamaño máximo. Su grupo pesa a lo sumo $K'$.
La sección cumple $z\le k'-1\le|S'|-g-1$ y $x+z\le|S'|-1-(q_1+2)$, por el lema 10.0.
Los demás grupos pesan a lo sumo $q_1+2$. El lema 2.1 con $s=q_1+2$ da la inclusión.
La fórmula (15) del informe termina la prueba. $\square$

**Corolario 10.2 (sistemas de Steiner).** Sea $S$ un sistema de Steiner $S(2,\kappa,v)$ con al menos dos bloques.
Por ejemplo, un plano proyectivo o afín de cualquier orden, sea o no desarguesiano.
Todos los puntos pesan $b$ salvo uno, que pesa $a$. Entonces vale Stanley. **Probado.**

*Prueba.* Sea $r=(v-1)/(\kappa-1)$ la cantidad de bloques por punto y $\beta=vr/\kappa$ la de bloques.
En $S'$ las rectas por $x$ tienen $\kappa-1$ puntos. Las demás tienen $\kappa$.
Entonces $K'=\kappa$, $J'=\kappa-2$ y $k'=v-1-\kappa$.
Hay $\beta-r-1$ secundarias de tamaño $\kappa$. Así, para $i\le J'$, $R_i\ge\beta-r-1$.
Vale $\beta-r=r(v-\kappa)/\kappa\ge v-\kappa$, porque $r\ge\kappa$ (desigualdad de Fisher, $\beta\ge v$).
Luego $R_i\ge k'$ para todo $i\le J'$, y $q_1=\kappa-2$.
Las rectas por $x$ tienen $\kappa\le q_1+3$ puntos. Se aplica el teorema 10.1. $\square$

**Novedad.** Con $\kappa\ge4$, el punto $x$ está en $r\ge\kappa\ge4$ rectas de al menos cuatro puntos.
Entonces no aplica C3 del informe (pide a lo sumo dos). Tampoco aplica C4 (pide rectas de hasta tres puntos en $S'$).
Tampoco aplican U, U4, D ni D6: hay una sola unidad y está en rectas de masa $2\kappa-1\ge7$.
No aplican los resultados de hasta tres o cuatro dobles, ni los de diez puntos.
En `continuacion-ponderada/` sólo encontré este caso como ejemplo en `local/RECORTE.md`. La búsqueda fue por texto.

**Controles** (`ladrillo.py`, `control_ladrillo.py`, `control_ladrillo.log`).
Verificamos contra $h$: $\mathrm{PG}(2,q)$ con $q=3,5,7$ ($n$ hasta 113) y $\mathrm{AG}(2,q)$ con $q=3,5,7$.
En 60 subconjuntos aleatorios de $\mathrm{PG}(2,q)$, con 10 a 30 puntos, la condición valió en 56. Hubo 56 ideales correctos.
De esos 56 casos, 40 quedan fuera de C3.
En el catálogo completo de 7 a 9 puntos, la condición vale en 3.411 de 3.447 instancias con una sola unidad.
Pero allí C3 ya cubre todos los casos: la familia nueva necesita geometrías más grandes.

### 10.2. Presupuesto grueso: $\sigma$ nunca es negativo

**Proposición 10.3.** Para pesos en $\{1,2\}$ vale $\sigma\ge0$. **Probado.**

*Prueba.* Sea $L_0$ de masa $K$, con $a_0$ dobles y $u_0$ unidades. Sea $U_e$ la cantidad de unidades fuera de $L_0$.
Entonces $\lfloor K/2\rfloor=a_0+\lfloor u_0/2\rfloor$ y $\lfloor k/2\rfloor=(t-a_0)+\lfloor U_e/2\rfloor$.
El término $\lfloor u_0/2\rfloor$ de $L_0$ se cancela. Basta $\sum_{L\ne L_0}\lfloor u_L/2\rfloor\ge\lfloor U_e/2\rfloor$.
Si $U_e\le1$ es trivial. Si no, sea $x$ una unidad fuera de $L_0$.
Cada recta $L$ por $x$ tiene $e_L$ otras unidades exteriores, y $\lfloor u_L/2\rfloor\ge\lceil e_L/2\rceil$.
Las rectas por $x$ son distintas de $L_0$ y particionan las otras $U_e-1$ unidades exteriores.
Así la suma es al menos $\lceil(U_e-1)/2\rceil=\lfloor U_e/2\rfloor$. $\square$

Medida en el catálogo (`catalogo_medidas.py`, `catalogo_medidas.log`): $\sigma<0$ en 0 de 216.448 instancias, de 7 a 9 puntos con todos los pesos 1 y 2.

### 10.3. Lectura del MILP: la regla de máximo grosor

**Regla M.** Con $H=n-K$, ponemos $g=\lfloor H/2\rfloor$ pisos gruesos al fondo.
Si $H$ es par y $\sigma>0$, ponemos $g=H/2-1$. La proposición 9.1 obliga ese ajuste.
Los pisos finos van arriba. Sus composiciones las elige el MILP.

- En los 40 perfiles de la sección 9.4, los $g$ factibles con gruesos al fondo forman siempre un intervalo.
  El extremo superior coincide en los 40 con el $g$ de la regla M. **Evidencia.**
- `regla_M.py` sobre 120 perfiles nuevos (`regla_M_1.log`, `regla_M_2.log`):
  con $b'<0$, la regla M dio pila verificada en **75 de 75**. **Evidencia.**
  Con $b'\ge0$ y pesos mixtos, en 13 de 14. Con todos los pesos uno, sólo en 5 de 31.
- **Falso** como regla universal. Los 27 fracasos tienen $\sigma$ grande (hasta 20). Sobran unidades y faltan pisos finos.
  Las geometrías de esos fracasos quedan en los registros.

**Conjetura 10.4 (regla M para $b'<0$).** Si $b'<0$, existe una PVE con $g$ pisos gruesos al fondo, $g$ como en la regla M.
Esto interpola los extremos: con todos los pesos dos, $b'<0$ y $\sigma=0$ dan la dilatación ($g=H/2$).
Con pesos uno, $b'\ge0$ siempre y rige D′.

### 10.4. El análogo del lema 2: lo que falta

No obtuve un D′ grueso con prueba de terminación. Dejo el estado preciso.

- La identidad de área de la proposición 9.1 cumple el papel de la identidad (3) del informe.
  Para pisos gruesos, el área libre menos la demanda vale $\sigma/2$. La proposición 10.3 da $\sigma\ge0$.
- Falta la cota de desperdicio. En el lema 2, cada ronda desperdicia $(u_0-u_1)+\sum(f_i-u_i)$, con ofertas de paso uno.
  Con ventanas de ancho dos, las ofertas de un piso grueso pueden bajar dos unidades por nivel.
  Las partes impares y pares se pagan en cadenas separadas (sección 9.2: $y_c$ cuenta rectas de la misma paridad que $c$).
  Con $\sigma=0$ no hay ninguna unidad libre que absorba desperdicio. La cota tendría que ser exacta.
  No encontré esa contabilidad.
- La vida de los niveles sigue sin salir de la geometría para perfiles residuales (sección 9.3 e INTENTOS).
  Hipótesis mínima aislada: la de la proposición 9.2.
  En el catálogo de 9 puntos vale con algún $m$ en 65.459 de 196.096 instancias.
  Entre las 93.785 con $b'<0$ vale sólo en 2.270 (2,4 %).

### 10.5. Resumen de la tercera ronda

- **Probado:** lema 10.0, teorema 10.1, corolario 10.2 (familia infinita nueva) y proposición 10.3.
- **Evidencia:** regla M en el régimen $b'<0$ (75 de 75 y 40 de 40).
- **Falso:** la regla M sin restricción (27 fracasos con $\sigma$ grande).
- **Abierto:** el D′ grueso con prueba de terminación y el caso general.
