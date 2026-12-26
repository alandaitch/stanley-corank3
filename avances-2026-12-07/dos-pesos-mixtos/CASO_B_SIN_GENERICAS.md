# La familia sin genéricas del caso B

*24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general. Tiene [revisión independiente](REVISION_CASO_B_SIN_GENERICAS.md) por IA. Sus hallazgos están aplicados.*

Modelo: orden por peso puro y pila de un lado. No trata pesos generales ni rectas largas.

Esta nota sigue a [El caso B del caso cruzado](CASO_CRUZADO_CASO_B.md), §5. La citamos como «el caso B». Citamos [El caso cruzado de la cima en tres ternas](CASO_CRUZADO_TRES_TERNAS.md) como «el caso cruzado». Citamos [El caso A del caso cruzado](CASO_CRUZADO_CASO_A.md) como «el caso A». Citamos [la revisión independiente de esta nota](REVISION_CASO_B_SIN_GENERICAS.md) como «la revisión».

## Alcance

- Trata la familia sin genéricas del caso B: $c$ es par y $W_{c-2}$ tiene $(c-4)/2$ parejas.
- Prueba la forma de toda cerrada de la familia, para todo $c\ge8$ par. Es el Lema de la forma. Su base recorre toda $C$ de todo par con $c=8$ y $c=10$.
- Prueba a mano el Lema de las letras vecinas. Da una simetría entre $w$ e $y$ cuando $x=c-6$.
- Baja el Lema de la pila del caso B un paso más. Es el Lema de la pila a cinco pasos.
- Recorre los 90 pares con lista de $c=12$. Los 30 pares con $x=8$ no tienen excepciones. Los otros 60 tienen excepciones. En total hay 17 106 atascadas. No hay atascadas de cinco pasos. El recorrido tiene dos supuestos sin prueba: toda palabra compatible y todo predecesor (§5.1).
- Con eso descarta la familia con $c=12$. Es la Consecuencia SG12′. Está asistida por cómputo y es candidata.
- No trata el caso B con $c=12$ y tres parejas: la clase $(12,3)$. No se corrió. Una estimación sin revisión le da unas 5,4 horas de procesador. Está en [CONTINUAR_22](CONTINUAR_22.md), subsección «Clase $(12,3)$ del caso B (exploración del 24)».
- Registra cuatro intentos fallidos, con contraejemplos.
- Toda cifra sale del [registro](sin_genericas.log), salvo las citadas de otras notas. Citamos el registro como «registro, parte $k$».
- El programa del registro es [control_sin_genericas.cpp](control_sin_genericas.cpp). Es determinista.
- *Antecedente.* [CONTINUAR_22](CONTINUAR_22.md) anunció estos resultados como exploración, sin control público. Están en su sección «Familia sin genéricas con $c=12$ (exploración del 24)». Llamó «a mano» a los tres lemas. El Lema de la forma tiene una base por cómputo. Acá figura como asistido por cómputo.
- *Lo nuevo.* Esta nota escribe las pruebas y da el control. Agrega la recíproca del Lema de la forma con $c=8$ y $c=10$. La revisión rehízo el recorrido con un programa propio.

## Resumen

Estados. «A mano» es una prueba escrita y candidata. Tiene revisión independiente por IA, no humana. «Asistido por cómputo» junta pruebas a mano con un recorrido de casos finitos. Lleva su alcance exacto y sus supuestos. «Dato» es una cuenta sin enunciado general.

| resultado | estado | control |
|---|---|---|
| Lema de la pareja de afuera (§2) | a mano; candidato | — |
| Lema de la forma (§2) | asistido por cómputo; candidato; todo $c\ge8$ par | registro, parte 2: base. Parte 3: control con $c=12$ |
| Corolario $p=m$ y Corolario de los pares (§2) | asistidos por cómputo; candidatos | registro, partes 3, 4 y 6 |
| Recíproca del Lema de la forma con $c=8$ y $c=10$ (§2) | asistida por cómputo, sin motor | registro, parte 2 |
| Lema de las letras vecinas (§3) | a mano; candidato | registro, parte 1: 1 000 000 pruebas al azar por punto |
| Corolario de la simetría (§3) | a mano, con una hipótesis. Con $c=10$ la hipótesis vale, asistida por cómputo | registro, partes 2, 4 y 6 |
| Lema de la pila a cinco pasos y Observación de los cinco pasos (§4) | a mano; candidatos | — |
| Recorrido con $c=12$ (§5) | asistido por cómputo; con los dos supuestos del §5.1 | registro, parte 6. La revisión lo rehízo con otro programa |
| Consecuencia SG12′ (§6) | asistida por cómputo; candidata; $c=12$; con los dos supuestos del §5.1 | usa el registro, partes 2 y 6. Parte 3: control redundante |
| Excepciones y atascadas con $c=10$ y $c=12$ (§5) | dato | registro, partes 4 y 6 |
| Cuatro intentos fallidos (§7) | contraejemplos por cómputo | registro, partes 4 a 6 |
| Caso B con $c=12$ y tres parejas | abierto | no se corrió |
| Familia sin genéricas con $c\ge14$ | abierta | — |

En pocas palabras:

- Sea $M$ un primer prefijo malo con cima 12. Supongamos que la cima está en exactamente tres ternas. Supongamos que 11 cierra exactamente una. Entonces $W_{10}$ no tiene cuatro parejas. Es la Consecuencia SG12′ (asistida por cómputo; candidata).
- La prueba usa el Lema de la forma. Usa también el Lema de la pila a cinco pasos. Usa un recorrido de los 90 pares con lista.
- El recorrido supone que el control recorre toda palabra compatible. Supone también que el enumerador da todo predecesor en $W_9$, $W_8$ y $W_7$.
- Con esos supuestos, el caso cruzado con $c=12$ queda reducido a la clase $(12,3)$. Esa reducción usa el caso A, el caso B y esta nota.
- El Lema de las letras vecinas no entra en la Consecuencia SG12′. Explica una simetría de los datos con $x=c-6$.

## 1. Marco

Los nombres de los enunciados nuevos valen dentro de esta nota. Escribimos $m=c-3$, $n=c-2$ y $g=c-1$, como el caso B. La ventana es $q=(p,w,x,y)$, de la familia 6. Entonces $W_{c-1}=\{p,n\}$ y $W_c=\{x,n\}\{y,g\}\{p,w\}$.

**Definiciones citadas.**

- *Sistema, palabra, pareja, suelta, bloque, disposición, prefijo, pila de un lado, primer prefijo malo.* [Diez puntos por capas](DIEZ_PUNTOS_POR_CAPAS.md), §1. $W_k$ tiene las letras $0,\dots,k-1$.
- *Orden de Gale, servir y transición.* [Tres pasos con dos parejas](TRES_PASOS_DOS_PAREJAS.md), §1. Contamos el prefijo vacío y el total.
- *Continuación, viva, muerta, letra genérica, compatibles, cerrada, abierta, familia 6, ventana, cadena de tres pasos, caso B.* El caso B, §1, con sus fuentes. En el caso B, $W_{c-2}$ tiene tres parejas o más.
- *Predecesor, excepción, cuaterna del caso B, par $(W_{c-2},q)$, clase $(c,t)$, $D'$ atascada, familia sin genéricas.* El caso B, §1. «Excepción» abrevia «excepción de tres pasos»: una $D$ viva sin cadena de tres pasos.

Con $c=8$, la familia sin genéricas tiene dos parejas. No es parte del caso B. Esta nota la usa como base.

**Servir, con umbrales.** Sea $N_X(t)$ la cantidad de letras de $X$ mayores o iguales que $t$. Sea $h$ la letra nueva. Un prefijo $Q$ sirve a un prefijo $P$ en dos casos.

- (i) $|Q|=|P|$ y $N_Q(t)\ge N_P(t)$ para todo $t$.
- (ii) $|Q|=|P|+1$ y $N_Q(t)\le N_P(t)+1$ para todo $t\le h$.

Es la definición de Tres pasos con dos parejas, §1, escrita con umbrales. Un servidor de $P$ tiene $|P|$ o $|P|+1$ letras.

**Definiciones de esta nota.**

- *Pareja de afuera.* Es una pareja de $W_{c-2}$ sin letras de la ventana.
- *Ventana alta.* Es una ventana con $p=c-3$ y $\{x,w,y\}=\{c-6,c-5,c-4\}$.
- *Lista predicha de un par.* Sea un par con ventana alta y con $\{w,y\}$ pareja de $W_{c-2}$. Sea $P_1,\dots,P_k$ un orden de sus parejas de afuera. La lista tiene $[w\,y]\,x\,P_1\cdots P_k\,p$ y $[w\,y]\,x\,P_1\cdots P_{k-1}\,p\,P_k$, para todo orden. Tiene también esas disposiciones al revés. En los demás pares, la lista predicha es vacía. Abreviamos «la lista».
- *Par con lista.* Es un par con lista no vacía. Tiene $k=(c-6)/2$ parejas de afuera. Su lista tiene $4\cdot k!$ disposiciones: 4, 8 y 24 con $c=8$, 10 y 12.
- *Cadena de cuatro pasos.* Es $D'\to D\to C\to B\to E$, con $D'$ de $W_{c-4}$.
- *Atascada de cinco pasos.* Sea $D''$ una disposición de $W_{c-5}$. Es atascada de cinco pasos si cumple dos cosas. Tiene una cadena $D''\to D'\to D\to C$, con $C$ de $W_{c-2}$. Ninguna continuación suya tiene cadena de cuatro pasos.
- *Salida de $D''$.* Es una continuación de $D''$ con cadena de cuatro pasos.
- *Pares compañeros.* Son $(W_{c-2},q)$ y $(W_{c-2},q_\sigma)$, con $q_\sigma=(p,y,x,w)$.

**Aviso de homónimos.**

- *Pareja libre.* CONTINUAR_22, en la sección citada, llama «pareja libre» a la pareja de afuera. Otras notas usan «pareja libre» con otro sentido. Un ejemplo: [Una pareja permanente en el lado impar y una pareja libre en el par](PERMANENTE_IMPAR.md). Por eso esta nota dice «pareja de afuera».
- *Letras vecinas.* [Paso por clases](PASO_POR_CLASES.md), §1, y otras notas dicen «unir dos letras vecinas» en una pareja. Ahí «vecinas» son letras en lugares contiguos. [Tipo L](PAREJAS_TIPO_L.md), §6, tiene un enunciado falso llamado «unir letras vecinas». Acá las letras vecinas tienen nombres consecutivos: $u$ y $u+1$. El Lema de las letras vecinas no une letras: las cambia de lugar.
- *Salida.* [Tres pasos en el tipo L](TRES_PASOS_TIPO_L.md), §2, también define *salida*. Ahí son cinco condiciones sobre el orden de los bloques de $C$. [Pares saturados por dobles](PARES_SATURADOS_POR_DOBLES.md) define el *ingreso* y la *salida* de un $i\in\mathrm{Sat}(A)$: son clases. Acá una salida es una continuación con cadena de cuatro pasos.
- *Lista.* [La cima en tres ternas](CIMA_TRES_TERNAS.md), §1, llama *lista* a una disposición sin parejas. El caso cruzado, §1, también. Acá «la lista» de un par es un conjunto de disposiciones con parejas. «La lista de Once puntos», en los §§6 y 8, es otra cosa. Es la lista de sistemas malos de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md), §3.
- *Cadena de cuatro pasos.* Tiene el mismo sentido en [La cima en tres ternas con tres parejas en el medio](TRES_TERNAS_TRES_EN_EL_MEDIO.md), §3.6.
- *Cinco pasos.* Otras notas dicen «los cinco pasos» de una prueba. Ahí no es un nombre.
- *SG12′.* La prima la distingue de una versión anterior sin publicar, que cubría menos pares. Esta nota no usa esa versión.
- *Atascada.* Seguimos al caso B, §1, «Aviso de homónimos».

**Resultados previos que usamos.**

- **Hecho (a)** (el caso A, §1; a mano, con revisión por IA). En la familia 6, con palabras compatibles, $p$ y $x$ son sueltas en $W_{c-2}$.
- **Herencia** (el caso cruzado, §1; a mano, con revisión por IA). Sea $C$ cerrada. Si partimos una pareja de $C$, queda una cerrada. Si quitamos una genérica, queda una cerrada. Las dos operaciones conservan la compatibilidad.
- **Lema de la pila y su Observación** (el caso B, §2; a mano, candidatos, con revisión por IA). Sea $M$ un primer prefijo malo con cima $c$. Sea $D_1\to\cdots\to D_{c-2}$ una pila del prefijo $0,\dots,c-2$. Entonces $D_{c-4}$ es atascada. Si $D'$ es atascada, con $D'\to D\to C$, entonces $D$ es excepción.
- **Consecuencia V, punto 1** (el caso cruzado, §5.2; a mano más cómputo, con revisión por IA). Sea $M$ un primer prefijo malo con cima $c$. Supongamos que la cima está en exactamente tres ternas. Supongamos que $c-1$ cierra exactamente una. Entonces la ventana es de la familia 6.
- **Consecuencia A4, punto 2** (el caso A, §3; asistida por cómputo, con revisión por IA). Con las hipótesis anteriores y $c\le12$, $c-2$ cierra tres ternas o más.
- **Observación de la familia sin genéricas** (el caso B, §5; a mano). En la familia, $W_{c-2}$ no tiene letras genéricas. Sus dos sueltas son $p$ y $x$.

## 2. El Lema de la forma

**Lema de la pareja de afuera (a mano; candidato).** Sea $(W_{c-2},q)$ un par de la familia sin genéricas, con $c\ge10$. Sea $\{z,z'\}$ una pareja de afuera. Sea $C$ cerrada. Quitamos el bloque $[z\,z']$ de $C$. Quitamos las letras $z$ y $z'$ de las palabras. Renumeramos sin cambiar el orden. Queda una cerrada, en un par de la familia sin genéricas con cima $c-2$.

*Prueba.*

- Partimos $[z\,z']$ en $C$. Queda una cerrada, por la herencia.
- Ahora $z$ y $z'$ son sueltas en $W_{c-2}$. No están en la ventana. Entonces son sueltas en $W_{c-1}$ y en $W_c$: son genéricas.
- Quitamos $z$. Queda una cerrada con cima $c-1$, por la herencia. Quitamos $z'$ igual.
- $W_{c-4}$ queda con $(c-6)/2$ parejas. La ventana conserva sus roles. Las palabras siguen compatibles. Es un par de la familia con cima $c-2$. $\square$

*Antecedente.* Es el argumento del punto 2 del Lema de generación del caso B, §3. Ahí vale para una pareja de afuera elegida. Acá vale para cada una.

**Lema de la forma (asistido por cómputo; candidato).** Sea $c\ge8$ par. Sea $(W_{c-2},q)$ un par de la familia sin genéricas. Sea $C$ cerrada. Entonces valen tres cosas.

1. $\{w,y\}$ es una pareja de $W_{c-2}$.
2. La ventana es alta.
3. $C$ está en la lista.

**Base (asistida por cómputo; registro, parte 2).** Con $c=8$ y $c=10$, el control recorre todo par de la familia. Decide con el motor toda $C$ de cada par. Toda respuesta «abierta» trae una cadena $C\to B\to E$. El control la verifica con la transición literal.

| $c$ | pares | pares con lista | $C$ decididas | $C$ fuera de la lista | abiertas entre ellas | $C$ de la lista |
|---|---|---|---|---|---|---|
| 8 | 360 | 6 | 8640 | 8616 | 8616 | 24 |
| 10 | 8400 | 18 | 1 008 000 | 1 007 856 | 1 007 856 | 144 |

Toda $C$ fuera de la lista es abierta, con cadena verificada. Ninguna cadena falla. Eso da tres hechos.

- (Base 8a) Con $c=8$, todo par con una cerrada tiene ventana alta y $\{w,y\}$ en pareja.
- (Base 8b) Con $c=8$, toda cerrada está en la lista. Hay una sola pareja de afuera, $P$. La lista es $[w\,y]\,x\,P\,p$, $[w\,y]\,x\,p\,P$ y esas dos al revés.
- (Base 10) Con $c=10$, $[w\,y]\,x\,p\,P\,P'$ es abierta, y también al revés. $P$ y $P'$ son las dos parejas de afuera, en cualquier orden.

Los tres hechos usan solo respuestas «abierta». No dependen de las respuestas «cerrada» del motor. Las cuentas coinciden con el caso B, §3: las clases $(8,2)$ y $(10,3)$.

**Prueba del lema.** Con $c=8$ es la Base 8a y la Base 8b. Sea $c\ge10$.

*Punto 1.* $W_{c-2}$ tiene $c-2$ letras y $(c-4)/2$ parejas. Entonces tiene dos sueltas. Por el hecho (a), son $p$ y $x$. Supongamos que $\{w,y\}$ no es pareja. Entonces hay parejas $\{w,a\}$ e $\{y,b\}$. Ni $a$ ni $b$ están en la ventana. Las demás parejas son de afuera. Las quitamos todas, con el Lema de la pareja de afuera. Queda una cerrada con $c=8$ y $\{w,y\}$ sin pareja. Contradice la Base 8a.

*Punto 2.* Sea $P$ una pareja de afuera. Quitamos las otras. Queda una cerrada con $c=8$. Por la Base 8a, su ventana es alta. Entonces las letras de $P$ son menores que $w$, $x$ e $y$. Además, $p$ es la mayor de todas. Quitar parejas no cambia el orden de las letras que quedan. Esto vale para toda pareja de afuera. Entonces las letras de afuera son $0,\dots,c-7$. La ventana ocupa $c-6,\dots,c-3$, con $p=c-3$.

*Punto 3.* Sea $P$ una pareja de afuera. Quitamos las otras. Queda $C_P$, cerrada con $c=8$. Por la Base 8b, $C_P$ es $[w\,y]\,x\,P\,p$, $[w\,y]\,x\,p\,P$ o una de esas dos al revés. El orden de $[w\,y]$, $x$ y $p$ en $C_P$ es el de $C$. Supongamos que $[w\,y]$ va antes que $x$ en $C$. El otro caso es igual, al revés. Entonces toda pareja de afuera va después de $x$ en $C$. Así, $C=[w\,y]\,x\,\Pi_1\,p\,\Pi_2$. $\Pi_1$ y $\Pi_2$ son sucesiones de parejas de afuera. Supongamos que $\Pi_2$ tiene dos parejas, $P$ y $P'$. Quitamos las otras parejas de afuera. Queda $[w\,y]\,x\,p\,P\,P'$, cerrada con $c=10$. Contradice la Base 10. Entonces $\Pi_2$ tiene una pareja a lo sumo. Así, $C$ está en la lista. $\square$

**Corolario $p=m$ (asistido por cómputo; candidato).** En la familia sin genéricas, toda excepción tiene $p=m$.

*Prueba.* Una excepción es viva: tiene una continuación $C$. La excepción no tiene cadena de tres pasos. Entonces $C$ es cerrada. Por el lema, la ventana es alta. Entonces $p=c-3=m$. $\square$

El caso B, §6, registra $p=m$ como dato. En esta familia queda explicado.

**Corolario de los pares (asistido por cómputo; candidato).** Sea un par de la familia sin genéricas sin lista. Entonces no tiene cerradas ni excepciones.

*Prueba.* Por el lema, una cerrada está en la lista. Una excepción tiene una continuación cerrada. $\square$

**Control con $c=12$ (registro, parte 3).** No es parte de la prueba del lema. La Consecuencia SG12′ lo usa como control redundante (§6).

- La familia con $c=12$ tiene 176 400 pares. Hay 90 pares con lista: 30 con cada valor de $x$, 6, 7 y 8.
- El control decide las 720 disposiciones $C$ de cada par con lista. Son 64 800.
- Las 62 640 $C$ fuera de la lista son abiertas. Cada una tiene cadena verificada.
- El motor no halla cadena para las 2160 $C$ de las listas. Coincide con la clase $(12,4)$ del caso B, §3: 2160 cerradas en 90 pares.
- *Muestra de pares sin lista.* El control toma uno de cada 100, en el orden de enumeración. Son 1764 de los 176 310 pares sin lista. Decide sus 1 270 080 disposiciones $C$. Todas son abiertas, con cadena verificada.

*La recíproca.* ¿Es cerrada toda $C$ de la lista?

**Recíproca con $c=8$ y $c=10$ (asistida por cómputo, sin motor; registro, parte 2).** Sea $c$ igual a 8 o a 10. Entonces toda $C$ de la lista de un par es cerrada.

*Control.*

- El control decide sin motor toda $C$ de las listas. Son 24 con $c=8$ y 144 con $c=10$.
- Recorre toda $B$ de $W_{c-1}$ y prueba $C\to B$ con la transición rápida. Hay 4896 transiciones $C\to B$ con $c=8$ y 1 007 136 con $c=10$.
- Para cada una de esas $B$, busca una continuación en $W_c$. Usa un recorrido exacto con poda, como en el §5.1.
- La poda descarta un prefijo del destino solo si un prefijo del origen queda sin servidor. Así no pierde continuaciones.
- La revisión leyó ese código. Su programa da lo mismo. Con $c=8$ usa fuerza bruta literal, sin poda.
- Ninguna $B$ tiene continuación. La revisión, m7, halló lo mismo con su programa.

*Con $c\ge12$.*

- Con $c=12$, las listas tienen 2160 $C$. El motor no halla cadena para ninguna. Esas respuestas «cerrada» no traen certificado.
- La parte 5 decide sin motor seis de ellas (§7). La revisión del caso B decidió sin motor las 24 de un par. Está en el caso B, §8.
- Con $c\ge14$ no sabemos.
- La Consecuencia SG12′ no usa la recíproca.

## 3. El Lema de las letras vecinas

**Lema de las letras vecinas (a mano; candidato).** Sea $D$ una disposición con letras $0,\dots,h-1$. Sea $C$ una disposición con letras $0,\dots,h$. La letra nueva es $h$. Sea $u+1<h$. Sea $\sigma$ el cambio de $u$ por $u+1$.

1. Sean $u$ y $u+1$ de un mismo bloque de $C$. Entonces $D\to C$ si y solo si $\sigma D\to C$.
2. Sean $u$ y $u+1$ de un mismo bloque de $D$. Entonces $D\to C$ si y solo si $D\to\sigma C$.

*Prueba del punto 1.* Sea $P$ un prefijo de $D$. Entonces $\sigma P$ es un prefijo de $\sigma D$. Todos los prefijos de $\sigma D$ salen así. Vale $N_{\sigma P}(t)=N_P(t)$ para todo $t\ne u+1$. Sea $Q$ un prefijo de $C$. $Q$ tiene a $u$ y a $u+1$, o a ninguna de las dos.

Basta probar esto: si $Q$ sirve a $P$, $Q$ sirve a $\sigma P$. La otra dirección es igual, porque $\sigma$ es su propia inversa. Si $P$ tiene las dos letras o ninguna, $\sigma P=P$. Supongamos que tiene una sola. Solo cambia el umbral $u+1$.

- Caso (i) con $u\in P$. Ahora $u+1\notin P$ y $N_{\sigma P}(u+1)=N_P(u+1)+1$. Por (i), basta descartar $N_Q(u+1)=N_P(u+1)$. Supongamos esa igualdad. Como $u\in P$, $N_P(u)=N_Q(u+1)+1$. Por (i), $N_Q(u)\ge N_Q(u+1)+1$. Entonces $u\in Q$, y también $u+1\in Q$. Así, $N_Q(u+2)=N_Q(u+1)-1$. Como $u+1\notin P$, eso es $N_P(u+2)-1$. Contradice (i).
- Caso (i) con $u+1\in P$. Ahora $N_{\sigma P}(u+1)=N_P(u+1)-1$. No hay nada que probar.
- Caso (ii) con $u+1\in P$. Ahora $u\notin P$ y $N_{\sigma P}(u+1)=N_P(u+1)-1$. Por (ii), basta descartar $N_Q(u+1)=N_P(u+1)+1$. Supongamos esa igualdad. Como $u\notin P$, $N_P(u)=N_P(u+1)$. Entonces $N_Q(u)\le N_P(u)+1=N_Q(u+1)$. Entonces $u\notin Q$, y tampoco $u+1$. Así, $N_Q(u+2)=N_Q(u+1)=N_P(u+1)+1$. Como $u+1\in P$, eso es $N_P(u+2)+2$. Contradice (ii), porque $u+2\le h$.
- Caso (ii) con $u\in P$. Ahora $N_{\sigma P}(u+1)=N_P(u+1)+1$. No hay nada que probar. $\square$

*Prueba del punto 2.* Cambian los papeles. Los prefijos de $\sigma C$ son los $\sigma Q$. $P$ tiene las dos letras o ninguna. Basta probar esto: si $Q$ sirve a $P$, $\sigma Q$ sirve a $P$. Hay dos casos con algo que probar.

- Caso (i) con $u+1\in Q$ y $u\notin Q$. Ahora $N_{\sigma Q}(u+1)=N_Q(u+1)-1$. Por (i), basta descartar $N_Q(u+1)=N_P(u+1)$. Supongamos esa igualdad. Entonces $N_P(u+2)\le N_Q(u+2)=N_P(u+1)-1$. Entonces $u+1\in P$, y también $u\in P$. Así, $N_Q(u)=N_Q(u+1)=N_P(u)-1$. Contradice (i).
- Caso (ii) con $u\in Q$ y $u+1\notin Q$. Ahora $N_{\sigma Q}(u+1)=N_Q(u+1)+1$. Por (ii), basta descartar $N_Q(u+1)=N_P(u+1)+1$. Supongamos esa igualdad. Entonces $N_P(u)+1\ge N_Q(u)=N_P(u+1)+2$. Entonces $u\in P$, y también $u+1\in P$. Así, $N_Q(u+2)=N_Q(u+1)=N_P(u+2)+2$. Contradice (ii), porque $u+2\le h$. $\square$

*Control (registro, parte 1).* El control sortea 1 000 000 pares de disposiciones para cada punto. $D$ tiene de 4 a 10 letras. Cada disposición tiene hasta dos parejas al azar, más el bloque de $u$ y $u+1$. Coinciden todos. Con el punto 1, 279 939 pares tienen transición. Con el punto 2, 500 045.

*Antecedentes.*

- El Lema del canje está en [Anclaje general](ANCLAJE_GENERAL.md), §3. Cambia los nombres $c-3$ y $c-2$ en el destino. Pide un origen sin parejas. Su prueba usa la misma idea: solo cambia un umbral.
- El Lema I está en [Dos pasos con la pareja pesada alta](DOS_PASOS_PAREJA_ALTA.md), §2. Cambia de lugar dos letras sueltas del destino. Pide condiciones de peso.
- Ninguno es el Lema de las letras vecinas. El canje mueve la letra nueva: es el caso $u+1=h$. Las letras vecinas piden $u+1<h$ y un bloque común.

**Corolario de la simetría (a mano, con una hipótesis).** Sea un par con lista y con $x=c-6$. Entonces $\{w,y\}=\{c-5,c-4\}$. Sea $\sigma$ el cambio de $c-5$ por $c-4$. Supongamos que los pares compañeros tienen las mismas cerradas. Sea $D$ una disposición de $W_{c-3}$. Entonces $D$ es excepción con $q$ si y solo si $\sigma D$ es excepción con $q_\sigma$. Acá $\sigma D$ es una disposición de $\sigma W_{c-3}$.

*Prueba.*

- $\sigma$ deja fija a $W_{c-2}$, porque $\{w,y\}$ es pareja. También deja fija a $W_{c-1}$.
- $\sigma$ lleva $W_c$ de $q$ a $W_c$ de $q_\sigma$. Renombrar letras conserva la compatibilidad.
- $[w\,y]$ es un bloque de toda disposición de $W_{c-2}$. La letra nueva de $W_{c-2}$ es $c-3$, y $c-4<c-3$.
- El punto 1 da: $D\to C$ si y solo si $\sigma D\to C$. Entonces $D$ y $\sigma D$ tienen las mismas continuaciones.
- Las cerradas de los dos pares coinciden, por la hipótesis. $\square$

*La hipótesis.* Las listas de los dos pares coinciden. Por el Lema de la forma, toda cerrada está en la lista. Entonces la hipótesis vale si toda $C$ de la lista es cerrada. Es la recíproca del §2. Con $c=8$ y $c=10$ vale (registro, parte 2). Así, con $c=10$ el corolario vale sin el motor, asistido por cómputo. Con $c=12$ la hipótesis depende de las respuestas «cerrada» del motor.

*Control (registro, partes 4 y 6).* El control cuenta las excepciones frente a la lista (§5.1). Ese conteo no usa la hipótesis.

- Con $c=10$, las 600 excepciones tienen $x=4=c-6$. Con $\sigma$, las 600 pasan a excepciones con $q_\sigma$.
- Con $c=12$ y $x=6$, pasan las 239 236 de 239 236.
- Los 15 pares compañeros con $x=6$ tienen el mismo número de excepciones.

## 4. El Lema de la pila a cinco pasos

**Lema de la pila a cinco pasos (a mano; candidato).** Sea $M$ un primer prefijo malo con cima $c\ge6$. Sea $D_1\to\cdots\to D_{c-2}$ una pila del prefijo $0,\dots,c-2$. Entonces $D_{c-5}$ es atascada de cinco pasos en las palabras de $M$.

*Prueba.* El prefijo $0,\dots,c-2$ es bueno, porque $M$ es un primer prefijo malo. Entonces la pila existe. $D_{c-5}\to D_{c-4}\to D_{c-3}\to D_{c-2}$ es una cadena. Supongamos que una continuación $\tilde D$ de $D_{c-5}$ tiene una cadena $\tilde D\to D\to C\to B\to E$. Entonces $D_1\to\cdots\to D_{c-5}\to\tilde D\to D\to C\to B\to E$ es una pila de $M$. Contradice que $M$ es malo. $\square$

Es la prueba del Lema de la pila del caso B, un paso más abajo.

**Observación de los cinco pasos (a mano).** Sea $D''$ atascada de cinco pasos, con la cadena $D''\to D'\to D\to C$. Entonces $D'$ es atascada y $D$ es excepción.

*Prueba.* $D'$ es continuación de $D''$. Entonces $D'$ no tiene cadena de cuatro pasos. Entonces ninguna continuación de $D'$ tiene cadena de tres pasos. Además, $D'\to D\to C$. Entonces $D'$ es atascada. La Observación del caso B, §2, da que $D$ es excepción. $\square$

El control usa la observación. Busca las $D''$ entre los predecesores de las $D'$ atascadas.

## 5. El recorrido con $c=12$

### 5.1. Qué hace el control

El registro, parte 6, hace esto con los 90 pares con lista. Toma la lista como lista de cerradas.

1. Recorre toda $W_{c-3}$ compatible con $W_{c-2}$, $W_{c-1}$ y $W_c$. Busca los predecesores de la lista.
2. Decide cada predecesor. Si alguna continuación está fuera de la lista, el predecesor no es excepción. Si no, es una *excepción de la lista*.
3. Recorre toda $W_{c-4}$ compatible con las otras cuatro palabras. Busca los predecesores $D'$ de las excepciones de la lista.
4. Para cada $D'$ busca una continuación $\tilde D$ con una continuación $\tilde C$ fuera de la lista. Si no la halla, $D'$ es una *atascada de la lista*.
5. Recorre toda $W_{c-5}$ compatible con las otras cinco palabras. Busca los predecesores $D''$ de las atascadas de la lista. Son las *$D''$ revisadas*.
6. Busca una salida de cada $D''$ revisada. Primero prueba las salidas simples del §7.4. Después prueba toda continuación.

La parte 4 hace lo mismo con los 18 pares con lista de $c=10$.

*Enumeradores.* Son copia del control del caso B (el caso B, §6.1).

- Los predecesores salen de la definición de transición, prefijo a prefijo. Cada prefijo nuevo del predecesor debe tener un servidor.
- Las continuaciones salen de un recorrido con poda. La poda aplica la misma definición.

*Verificación literal.* El control verifica con la transición literal:

- cada $D\to C$ de una excepción de la lista;
- el testigo $D\to C$ de cada predecesor que no es excepción;
- el testigo $D'\to\tilde D\to\tilde C$ de cada $D'$ que no es atascada;
- la salida $D''\to\tilde D'$ de cada $D''$ revisada, con su cadena $\tilde D'\to\tilde D\to\tilde C$.

En los testigos y en las salidas, $C$ y $\tilde C$ están fuera de la lista.

Usa la *transición rápida*: la literal, con los servidores buscados por tamaño. La parte 1 compara las dos en 1 869 353 pares. Coinciden todos.

*Qué pide del cómputo.*

- Toda $C$ fuera de la lista es abierta, por el Lema de la forma. Con $c=12$, la parte 3 lo controla con cadenas verificadas. Con $c=10$ es la base del lema, en la parte 2. Entonces la lista contiene toda cerrada.
- Con esa lista, toda excepción es excepción de la lista.
- El testigo de una $D'$ es $D'\to\tilde D\to\tilde C$, con $\tilde C$ fuera de la lista. Entonces $\tilde C$ es abierta. Entonces $\tilde D$ tiene cadena de tres pasos. Así, una $D'$ con testigo no es atascada. Toda $D'$ atascada es atascada de la lista.
- Una $C$ abierta de más en la lista solo agrega casos. No quita ninguno.
- Sea $D''$ atascada de cinco pasos. Por la Observación de los cinco pasos, $D''$ es predecesor de una atascada. El recorrido mira toda $D''$ así.
- Entonces «ninguna atascada de cinco pasos» no depende de las respuestas «cerrada» del motor.
- Una continuación perdida por el enumerador solo agrega casos. Un predecesor sin continuación hallada sería una inconsistencia: hay 0.
- El resultado sí depende de dos supuestos. El control recorre toda palabra compatible. El enumerador da todo predecesor. Ningún testigo los certifica: un testigo verifica lo hallado, no lo que falta.

*Los dos supuestos.* No tienen prueba. Hay un argumento sobre el código y hay controles.

- Las palabras salen de todos los emparejamientos de sus letras. El control descarta las que no son compatibles. La compatibilidad es la del caso B, §1.
- El enumerador de predecesores arma $D$ bloque a bloque. En cada lugar prueba todo bloque libre.
- Poda un prefijo solo si no tiene servidor entre los prefijos del destino.
- Todo prefijo de un predecesor tiene servidor. Entonces la poda no pierde predecesores.
- El argumento vale si el código hace eso. Un error de programa lo rompería.
- La revisión escribió otro programa, con otro enumerador. Sus cifras coinciden con el registro, par por par.
- Con $c=10$, su fuerza bruta literal da los mismos predecesores en $W_7$ y en $W_6$.
- Con $c=12$ da los mismos en toda $W_9$ de dos pares. Coincide también en una muestra: 81 pares $(U,V)$ y 83 ternas $(T,U,V)$.
- Eso no prueba los supuestos. Hace improbable un error de programa.

### 5.2. Cifras

Registro, partes 4 y 6:

| | $c=10$ | $c=12$, $x=6$ | $c=12$, $x=7$ | $c=12$, $x=8$ | $c=12$, total |
|---|---|---|---|---|---|
| pares con lista | 18 | 30 | 30 | 30 | 90 |
| predecesores revisados | 190 448 | 17 474 704 | 21 398 172 | 17 577 332 | 56 450 208 |
| excepciones | 600 | 239 236 | 4032 | 0 | 243 268 |
| cuaternas con excepción | 86 | 7930 | 843 | 0 | 8773 |
| cuaternas con excepción y con $W_{c-4}$ | 1128 | 811 844 | 95 746 | 0 | 907 590 |
| $D'$ revisadas | 115 502 | 699 406 078 | 30 058 532 | 0 | 729 464 610 |
| $D'$ atascadas | 0 | 15 920 | 1186 | 0 | 17 106 |
| cuaternas con $W_{c-4}$ y con atascada | 0 | 1037 | 77 | 0 | 1114 |
| las mismas, con $W_{c-5}$ | 0 | 75 997 | 3700 | 0 | 79 697 |
| $D''$ revisadas | 0 | 17 346 972 | 1 219 334 | 0 | 18 566 306 |
| atascadas de cinco pasos | 0 | 0 | 0 | 0 | 0 |

Verificaciones literales:

| | $c=10$ | $c=12$ |
|---|---|---|
| $D\to C$ de las excepciones de la lista | 1560 | 929 924 |
| testigos de predecesores que no son excepción | 189 848 | 56 206 940 |
| testigos $D'\to\tilde D$ | 115 502 | 729 447 504 |
| testigos $\tilde D\to\tilde C$ | 1759 | 1 656 048 |
| salidas de $D''$, con su cadena | 0 | 18 566 306 |
| fallidas | 0 | 0 |
| inconsistencias | 0 | 0 |

*Lectura.*

- Las $D'$ revisadas son las atascadas más los testigos. Las $D''$ revisadas tienen todas una salida verificada.
- El control decide cada $\tilde D$ una sola vez por cuaterna. Por eso hay menos testigos $\tilde D\to\tilde C$.
- Toda excepción tiene $p=m$: las 600 con $c=10$ y las 243 268 con $c=12$. Lo explica el Corolario $p=m$.
- Con $c=10$, las excepciones están en los pares con $x=c-6$. Con $c=12$, están en $x=c-6$ y en $x=c-5$. Los pares con $x=c-4$ no tienen excepciones, con $c=10$ ni con $c=12$.
- Las cifras con $c=10$ coinciden con el caso B, §6.2.
- El par del caso B, §8, es $W_{10}=\{0,5\}\{1,2\}\{3,4\}\{6,8\}$ con $q=(9,6,7,8)$. El registro da sus mismas cifras: 136 excepciones en 32 cuaternas, 1 025 254 $D'$ revisadas y 274 atascadas.
- CONTINUAR_22 anunció 17 106 atascadas en los 60 pares. El registro da la misma cifra.
- El motor halló 2 349 225 cadenas en el primer proceso y una en el segundo. Ninguna falló la verificación (registro, partes 6 y 7).

## 6. La Consecuencia SG12′

**Consecuencia SG12′ (asistida por cómputo; candidata).** Sea $M$ un primer prefijo malo con cima 12. Supongamos que la cima está en exactamente tres ternas. Supongamos que 11 cierra exactamente una. Entonces $W_{10}$ no tiene cuatro parejas.

*Supuestos.* El control recorre toda $W_9$, $W_8$ y $W_7$ compatibles. El enumerador da todo predecesor en ellas. Ver el §5.1.

*Prueba.* Supongamos que $W_{10}$ tiene cuatro parejas.

- Por la Consecuencia V, punto 1, la ventana es de la familia 6. $W_{10}$ tiene $(12-4)/2$ parejas. Es el caso B, en la familia sin genéricas.
- Las palabras de $M$ son compatibles, porque $M$ es un sistema de ternas.
- Sea $D_1\to\cdots\to D_{10}$ una pila del prefijo $0,\dots,10$. Por el Lema de la pila a cinco pasos, $D_7$ es atascada de cinco pasos.
- Por la Observación de los cinco pasos, $D_8$ es atascada y $D_9$ es excepción. Entonces $D_{10}$ es cerrada.
- Por el Lema de la forma, el par $(W_{10},q)$ tiene lista. Es uno de los 90 pares del recorrido.
- Por el §5.1, $D_9$ es excepción de la lista. Y $D_8$ es atascada de la lista.
- Por los supuestos, el recorrido halla $D_9$, $D_8$ y $D_7$. Entonces $D_7$ es una $D''$ revisada.
- El recorrido halla una salida verificada para toda $D''$ revisada. Contradice que $D_7$ es atascada de cinco pasos. $\square$

*Alcance del cómputo.*

- Recorre todo par con lista de $c=12$. El Lema de la forma descarta los otros pares.
- Supone que el control recorre toda $W_9$, $W_8$ y $W_7$ compatibles. Supone que el enumerador da todo predecesor en ellas (§5.1).
- La lista contiene toda cerrada, por el Lema de la forma. La parte 3 es un control redundante. Da una cadena verificada para cada $C$ fuera de la lista.
- La revisión rehízo el recorrido con un programa propio. Sus cifras por par coinciden con el registro.
- No usa las respuestas «cerrada» del motor (§5.1).
- No usa (F6), la Hipótesis U ni la lista de [Once puntos por capas](ONCE_PUNTOS_POR_CAPAS.md).

*Lo que falta para el caso B con $c=12$.*

- Por la Consecuencia A4, punto 2, $W_{10}$ tiene $t\ge3$ parejas. Por el hecho (a), $2t+2\le10$. Entonces $t$ es 3 o 4.
- Con $t=4$ vale la Consecuencia SG12′.
- Falta $t=3$: la clase $(12,3)$. No se corrió. Una estimación sin revisión le da unas 5,4 horas de procesador. Está en [CONTINUAR_22](CONTINUAR_22.md), subsección «Clase $(12,3)$ del caso B (exploración del 24)».
- Con $t=3$, $W_{10}$ tiene cuatro sueltas: $p$, $x$ y dos más. Pueden ser genéricas. Los Lemas BE y BA del caso B, §4, pueden bajar casos ahí. No bastan solos.
- El caso B, §7, deja dos casos abiertos. Son el caso B con $c\ge12$ y el caso A con $c\ge13$. Con esta nota y sus supuestos, el caso B con $c=12$ queda reducido a $t=3$.

## 7. Intentos fallidos

Los cuatro intentos buscan una prueba sin recorrido, o una reducción de la familia. Ninguno repite los cuatro intentos del caso B, §9.

### 7.1. Quitar el punto $c-1$

*La idea.* Sea $M$ un primer prefijo malo del caso B. Quitamos el punto $g$. Desaparecen sus ternas $\{p,n,g\}$ e $\{y,g,c\}$. Queda un sistema $M-g$, con la cima en dos ternas. Su palabra de arriba es $W'=\{x,n\}\{p,w\}$. La letra nueva del paso a $W'$ es $n$.

- Toda pila del prefijo $0,\dots,c-2$ termina en una cerrada. Si no, $M$ sería bueno.
- Si $M-g$ es bueno, su pila pasa por una cerrada $C$ con continuación en $W'$.
- La idea pide esto: ninguna cerrada tiene continuación en $W'$. Así, $M-g$ sería malo, con un punto menos.

*Falla (registro, parte 5).* Toda $C$ de la lista tiene continuación en $W'$. Son 144 de 144 con $c=10$, y 2160 de 2160 con $c=12$. Cada continuación se verifica con la transición literal.

*Contraejemplo con $c=10$.*

- $W_8=\{0,1\}\{2,3\}\{5,6\}$ y $q=(7,5,4,6)$.
- $C=[5\,6]\,4\,[0\,1]\,[2\,3]\,7$ está en la lista. Es cerrada. La parte 5 lo decide sin motor, por fuerza bruta. Hay 8064 disposiciones $B$ de $W_9$ con $C\to B$. Ninguna tiene continuación en $W_{10}$.
- $W'=\{4,8\}\{5,7\}$.
- $C\to[5\,7]\,6\,[4\,8]\,0\,1\,2\,3$, con la transición literal.

### 7.2. Bajar por una pareja de afuera

*La idea.* Quitar una pareja de afuera baja de $c$ a $c-2$ y conserva la familia. Quitamos sus dos letras de $D$ y de las palabras. Una inducción pediría esto: toda excepción baja a una excepción por alguna pareja de afuera. Lo mismo para las atascadas. El caso B, §9.2, mide otra cosa. Mide si la cadena sube al agregar la pareja.

*Falla con excepciones.*

- Con $c=10$ hay 1200 pares de excepción y pareja de afuera (registro, parte 4). Dan 208 muertas, ninguna excepción y 992 con cadena.
- Con $c=12$ hay 729 804 pares (registro, parte 6). Dan 150 304 muertas, 124 320 excepciones y 455 180 con cadena.
- Con $c=12$, 118 948 excepciones no bajan a ninguna excepción. Las otras 124 320 bajan por una sola pareja.
- Con $x=7$ no baja ninguna. Quitar una pareja de afuera da $x=5$ con cima 10. Con cima 10, esos pares no tienen excepciones.
- Cada cadena tiene su testigo verificado. Las muertas salen del enumerador de continuaciones, sin testigo.

*Contraejemplo con $c=12$ (registro, parte 5).*

- $W_9=\{0,4\}\{1,7\}$, $W_{10}=\{0,1\}\{2,3\}\{4,5\}\{6,8\}$ y $q=(9,6,7,8)$.
- $D=[0\,4]\,2\,[1\,7]\,6\,3\,8\,5$ tiene cuatro continuaciones, por fuerza bruta. Las cuatro son cerradas, decididas sin motor. Entonces $D$ es excepción.
- Sin $\{0,1\}$ queda $2\,0\,5\,4\,1\,6\,3$. Es muerta, por fuerza bruta.
- Sin $\{2,3\}$ queda $[0\,2]\,[1\,5]\,4\,6\,3$. Tiene la cadena $C=[2\,3]\,[4\,6]\,[0\,1]\,5\,7$, $B=2\,3\,4\,6\,[7\,8]\,0\,1\,5$, $E=2\,3\,[4\,7]\,0\,[6\,9]\,1\,[5\,8]$, verificada.
- Sin $\{4,5\}$ queda $0\,2\,[1\,5]\,4\,3\,6$. Tiene la cadena $C=[0\,1]\,5\,[2\,3]\,7\,[4\,6]$, $B=0\,1\,2\,3\,5\,[7\,8]\,4\,6$, $E=0\,1\,2\,3\,[4\,7]\,[5\,8]\,[6\,9]$, verificada.

*Falla con atascadas.*

- Con $c=10$ no hay atascadas (registro, parte 4).
- Con $c=12$ hay 51 318 pares de atascada y pareja de afuera (registro, parte 6). Ninguno da atascada. Dan 1948 sin cadena de dos pasos y 49 370 con cadena de cuatro pasos.
- En esas cadenas, el primer paso sale del enumerador de continuaciones. El resto se verifica.

*Contraejemplo (registro, parte 5).*

- $W_8$ sin parejas, $W_9=\{0,8\}\{2,5\}\{3,7\}$, $W_{10}=\{0,5\}\{1,2\}\{3,4\}\{6,8\}$ y $q=(9,6,7,8)$.
- $D'=2\,3\,4\,5\,1\,0\,6\,7$ es atascada. La parte 5 lo decide por fuerza bruta. Tiene tres continuaciones, y una sola es viva: $D=[2\,5]\,4\,[3\,7]\,6\,1\,[0\,8]$. Sus dos continuaciones son cerradas, decididas sin motor.
- Quitamos $\{0,5\}$. Queda $1\,2\,3\,0\,4\,5$, con $W_7=\{2,5\}$, $W_8=\{0,1\}\{2,3\}\{4,6\}$ y $q=(7,4,5,6)$.
- Tiene la continuación $0\,1\,3\,4\,[2\,5]\,6$. Esa continuación tiene la cadena $C=[0\,1]\,[2\,3]\,5\,[4\,6]\,7$, $B=0\,1\,2\,3\,5\,[7\,8]\,4\,6$, $E=0\,1\,2\,3\,[4\,7]\,[5\,8]\,[6\,9]$. Todo está verificado.

### 7.3. La simetría como reducción

*La idea.* Usar el cambio de $w$ por $y$ para juntar pares compañeros. Así bastaría recorrer la mitad de los pares.

*Falla (registro, parte 6).*

- Con $x=c-5$, $w$ e $y$ no son vecinas. Con $c=12$ y $x=7$, ninguna de las 4032 excepciones pasa a excepción con $q_\sigma$.
- Con $x=7$, las 1186 atascadas están en pares con $q=(9,6,7,8)$. Sus compañeros, con $q=(9,8,7,6)$, no tienen atascadas.
- Con $x=c-6$ vale para las excepciones (§3). No vale para las atascadas. En 13 de los 15 pares compañeros con $x=6$, las atascadas difieren. Ejemplo: con $W_{10}=\{0,2\}\{1,3\}\{4,5\}\{7,8\}$ hay 80 y 102.
- La causa: $\sigma$ mueve $c-4$, la letra nueva de $W_{c-3}$. No actúa sobre las disposiciones de $W_{c-4}$.

*Contraejemplo con $x=c-5$ (registro, parte 5).* Tomamos la excepción $D$ del §7.2, con $q=(9,6,7,8)$. Cambiamos 6 por 8. Queda $[0\,4]\,2\,[1\,7]\,8\,3\,6\,5$, con $q_\sigma=(9,8,7,6)$. Tiene esta cadena, verificada:

- $C=[6\,8]\,9\,[0\,1]\,[2\,3]\,[4\,5]\,7$;
- $B=0\,1\,2\,3\,4\,5\,6\,7\,[9\,10]\,8$;
- $E=0\,1\,2\,3\,4\,5\,[6\,11]\,[7\,10]\,[8\,9]$.

### 7.4. Una salida simple desde $W_{c-5}$

*La idea.* Explicar a mano la falta de atascadas de cinco pasos. Sea $D''\to D'$, con $D'$ atascada de la lista. Sea $c-5$ suelta en $W_{c-4}$. Es la letra nueva del paso $D''\to D'$. Una *salida simple* es una salida casi igual a $D'$. Solo cambia el lugar de $c-5$. Candidata: toda $D''$ revisada tiene una salida simple, para alguna de sus atascadas.

*Falla (registro, parte 6).*

- Con $c=12$ hay 18 566 306 $D''$ revisadas. En todas, $c-5$ es suelta en $W_{c-4}$.
- Tienen salida simple 15 338 264. Las otras 3 228 042 no la tienen. Tienen otra salida.
- Con $x=7$ son 420, todas en un solo par. Con $x=6$ son 3 227 622.
- Una $D''$ sin salida simple sale de los enumeradores, sin testigo. Su otra salida sí tiene testigo.

*Contraejemplo con $c=12$ (registro, parte 6, proceso 2).*

- $W_7$ y $W_8$ sin parejas, $W_9=\{1,3\}\{2,6\}\{5,8\}$, $W_{10}=\{0,1\}\{2,3\}\{4,5\}\{7,8\}$ y $q=(9,7,6,8)$.
- $D''=0\,3\,4\,1\,6\,2\,5$. Hay dos atascadas $D'$ con $D''\to D'$: $7\,1\,6\,2\,4\,0\,3\,5$ y $7\,1\,6\,2\,3\,0\,4\,5$. Mover 7 en ellas no da salida.
- Una salida es $\tilde D'=0\,1\,2\,3\,4\,5\,6\,7$. Su cadena es $D=0\,[1\,3]\,4\,[2\,6]\,7\,[5\,8]$, $C=[0\,1]\,[2\,3]\,6\,[4\,5]\,9\,[7\,8]$, $B=0\,1\,2\,3\,4\,5\,6\,[9\,10]\,7\,8$ y $E=0\,1\,2\,3\,4\,5\,[6\,10]\,[7\,9]\,[8\,11]$. Todo está verificado.

## 8. Qué no dice

- No prueba la conjetura de Stanley ni la Conjetura A.
- No hay prueba general. Con $c=12$, el descarte de la familia es asistido por cómputo y candidato.
- El descarte supone que el control recorre toda palabra compatible. Supone que el enumerador da todo predecesor en $W_9$, $W_8$ y $W_7$. No hay prueba de eso: hay un argumento y controles (§5.1).
- No trata la clase $(12,3)$. No se corrió. Una estimación sin revisión, en CONTINUAR_22, le da unas 5,4 horas de procesador.
- Con $c\ge14$ solo da los lemas y sus corolarios. No hay recorrido.
- No prueba la recíproca del Lema de la forma con $c\ge12$.
- No explica a mano la falta de atascadas de cinco pasos.
- No explica por qué $x=c-4$ no da excepciones.
- Las cifras de excepciones y atascadas son frente a la lista. Con $c=10$ son las verdaderas, por la recíproca. Con $c=12$ coinciden con las verdaderas si toda $C$ de la lista es cerrada.
- El recorrido tiene dos programas: el control y el de la revisión. Los dos son de IA. Ningún humano los revisó.
- No usa (F6), la Hipótesis U ni la lista de Once puntos.
- No prueba la cima llena, M0 ni T3-D.

## 9. Dependencias

| resultado | usa | estado de lo usado |
|---|---|---|
| Lema de la pareja de afuera | herencia (el caso cruzado, §1) | a mano, con revisión por IA |
| Lema de la forma | Lema de la pareja de afuera; hecho (a) (el caso A, §1); base (registro, parte 2) | candidato; a mano, con revisión por IA; cómputo con cadenas verificadas |
| Corolarios $p=m$ y de los pares | Lema de la forma | candidato |
| Recíproca con $c=8$ y $c=10$ | transición rápida; enumerador de continuaciones | cómputo sin motor; la revisión halló lo mismo |
| Lema de las letras vecinas | definición de servir | — |
| Corolario de la simetría | Lema de las letras vecinas; la recíproca del Lema de la forma, como hipótesis | candidato. Con $c=10$ la hipótesis vale sin motor (registro, parte 2). Con $c=12$ depende del motor |
| Lema de la pila a cinco pasos | primer prefijo malo y pila (Diez puntos, §1) | definición |
| Observación de los cinco pasos | Observación del caso B, §2 | a mano, con revisión por IA |
| Recorrido con $c=12$ | enumeradores del caso B (el caso B, §6.1); lista con toda cerrada (Lema de la forma; parte 3, control redundante) | completitud de los enumeradores sin prueba (§5.1); testigos verificados; rehecho por la revisión |
| Consecuencia SG12′ | Consecuencia V, punto 1 (el caso cruzado, §5.2); Lema de la forma; Lema de la pila a cinco pasos y su observación; recorrido | con revisión por IA; candidatos; cómputo con dos supuestos sin prueba (§5.1) |
| Datos e intentos fallidos | ningún enunciado los usa | cómputo |

**Dependencias abiertas.**

- Una prueba de los dos supuestos del §5.1. Uno es recorrer toda palabra compatible. El otro es hallar todo predecesor en $W_9$, $W_8$ y $W_7$.
- Una revisión humana.
- La clase $(12,3)$.
- La recíproca del Lema de la forma con $c\ge12$. SG12′ no la usa.

## 10. Programas

- [control_sin_genericas.cpp](control_sin_genericas.cpp). Da las cifras de esta nota. No da las citadas de otras notas.
- Compilar: `c++ -O2 -std=c++17 -o control_sin_genericas control_sin_genericas.cpp`.
- Correr todo: `./control_sin_genericas > sin_genericas.log`.
- [sin_genericas.log](sin_genericas.log). Es el registro de una corrida de todas las partes. Usó 1179,7 s de procesador, en dos procesos: 576,8 s y 602,9 s.
- Las cuentas no dependen de la corrida. Los tiempos sí.
- La parte 6 corre en dos procesos. El primero recorre 44 pares y el segundo 46. El primero imprime lo suyo y después lo del segundo.
- Argumentos de prueba: `corto` omite la parte 6. `lista` lista los 90 pares. `par i` recorre solo el par $i$. `sin6` corre la parte 6 sin los pares con $x=6$. `parte2` corre solo la parte 2.
- La revisión tiene su propio programa y su registro. Ver su sección «Archivos».

Partes del registro:

- *Parte 1.* Autopruebas: el Lema de las letras vecinas y la transición rápida (§§3 y 5.1).
- *Parte 2.* La base del Lema de la forma y la recíproca con $c=8$ y $c=10$ (§2).
- *Parte 3.* Los 90 pares con lista de $c=12$ y la muestra de pares sin lista (§2).
- *Parte 4.* El recorrido con $c=10$ y sus mediciones (§§3, 5 y 7).
- *Parte 5.* Los ejemplos de los intentos fallidos (§7).
- *Parte 6.* El recorrido con $c=12$ y sus mediciones (§§3, 5 y 7).
- *Parte 7.* Resumen de controles.

Notación del registro: T, U, V y W0 son $W_{c-5}$, $W_{c-4}$, $W_{c-3}$ y $W_{c-2}$. W1 y W2 son $W_{c-1}$ y $W_c$. Un par es $(W0,q)$. Una cuaterna es $(V,W0,q)$. «companeros» marca dos pares compañeros.

Las líneas 31 a 158 del programa copian sin cambios a [control_caso_b.cpp](control_caso_b.cpp). Son sus líneas 28 a 154 y 157. Contienen el orden de Gale, el motor de cadenas y la transición literal. Contienen también los enumeradores, la compatibilidad y la ventana.
