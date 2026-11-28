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

*Prueba.* Insertamos $p^*$ primero, con $G_1=\ell^*\cap U$.
En el instante uno sólo hay unidades. Por hipótesis, (a) vale.
Después seguimos con los dobles de $\ell^*$ y luego con el orden de U.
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
- **Conjetura P (pilas mixtas).** Toda geometría con pesos uno y dos admite una pila mixta.
  Tiene recta terminal máxima y pisos de espesor uno o dos.
  Evidencia: los casos pequeños resueltos por `pilas_milp.py`. No hay demostración.

**Mejor idea siguiente.** Generalizar D′ a pisos de espesor dos.
La conservación del área toma la forma de la consecuencia del lema 7.1.
Un piso grueso con $r$ partes no unitarias aporta $r-1$ unidades de presupuesto.
Falta una versión del lema 2 del informe que acote el desperdicio con espesores mixtos.
