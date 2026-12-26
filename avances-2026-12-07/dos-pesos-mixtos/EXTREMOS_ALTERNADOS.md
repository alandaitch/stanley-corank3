# Extremos alternados y sustitución de rayos entre bloques

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Un criterio con soportes variables

Use las filas $1,\ldots,m-1$ de [Puente con herencia](PUENTE_CON_HERENCIA.md), §§1–2.
Los pesos son enteros $0<a_0\le\cdots\le a_{m-1}$.
En la fila $i$ un rayo de los puntos anteriores es ligero si su masa es a lo sumo $a_{i-1}+1$.
Los demás son pesados.

Parta las filas en bloques consecutivos no vacíos.
En cada bloque $[r,s]$ elija un conjunto $C\subseteq[0,s)$ de puntos, llamado soporte.
En todas sus filas pida que cada rayo esté contenido en $C$ o sea disjunto de $C$ y ligero.
A los rayos disjuntos los llamamos exteriores.
Para las listas interiores, sobre los puntos de $C$ anteriores a cada centro, use una de las siguientes reglas.

- Una fila admite cualquier orden de los rayos interiores, incluso largos.
- Dos filas con rayos interiores de uno o dos puntos admiten órdenes compatibles.
- En más filas pida $[r,s)\subseteq C$, $|C|\le8$ y rayos interiores de uno o dos puntos.
  Se admite una esquina heredada por bloque.

En efecto son los tres casos de [Rachas intercaladas](RACHAS_INTERCALADAS.md), §3, tomando una sola parte y sin usar allí la preparación de entrada.
En todos los casos la primera lista interior es puntual.
El soporte y la lista se pueden elegir de nuevo en cada bloque.
Escriba el interior al principio de las filas de los bloques impares y al final en los pares.
En el segundo caso refleje las filas locales completas, intercambiando las coordenadas transversales.
Las listas exteriores serán puntuales.

**Teorema candidato.**
Hay certificado de Stanley para el dual de la expansión si se cumple la prueba de transición siguiente en cada cambio de bloque.
La construcción respeta el orden de peso.
El argumento es a mano salvo el uso del resultado asistido de Puente para bloques de más de dos filas.

Mida la transición desde el extremo en que comienza el interior entrante, reflejando globalmente ambas filas del paso si hace falta.
Con masa $M$ la reflexión envía $[x,q]$ a $[M-q,M-x]$ e invierte el orden de la lista.
Ponga $b=a_{r-1}$ para el primer centro $r$ del nuevo bloque.
Para cada hueco de masa $H>b+1$ en su primera lista interior, de inicio $s_H$ en esta orientación, marque
$$
                   (s_H,s_H+H-b).                                    \tag{1}
$$
Las ocurrencias de una misma masa se distinguen por su posición.
El exterior de la última fila vieja empieza en cero y tiene masa $Z$.
Se piden dos cosas.

1. Sus huecos se pueden ordenar con todas las sumas parciales, incluido $Z$, fuera de los intervalos abiertos (1).
2. Ninguna ventana $[x,q+b]$ del interior viejo, ya desplazado por $Z$, está contenida en el interior de un hueco nuevo pesado.

Basta para ambas que cada intervalo (1) esté contenido en un solo hueco cerrado del exterior viejo.
En particular, en ese caso no hace falta consultar las listas interiores de la fila saliente.
No se exige ninguna relación de inclusión entre los puntos de los dos soportes.

## 2. Demostración

Dentro de cada bloque las ventanas del interior y la procedencia de las herencias se conservan por la construcción local.
El exterior recibe únicamente rayos ligeros, por lo que basta el §2 de Rachas, cualquiera que sea su orden.
Es válido incluso en filas de masa local cero.
El corte de unión avanza en cero o en el peso del centro insertado.
La reflexión respeta las ventanas porque la masa global aumenta en ese peso.
También respeta la herencia, pues al enviar $[x,q]$ a $[x,q+b]$ y aumentar la masa en $b$, la coordenada reflejada de la izquierda no cambia y la de la derecha aumenta en $b$.

En un cambio de bloque cada ventana antigua debe contener algún corte nuevo.
Los extremos globales no sirven a una ventana antigua interior.
Una ventana sin corte quedaría estrictamente entre dos cortes consecutivos.
Por integralidad el hueco correspondiente tendría masa al menos $b+2$, luego es interior al soporte nuevo.
Para un corte puntual $x$ la falla equivale exactamente a $x$ en (1).
Esto explica los dos pedidos y también su necesidad para las listas interiores fijadas.
Si cada intervalo (1) está en un hueco exterior viejo, ninguna suma parcial está en él y su extremo derecho es a lo sumo $Z$.
Toda ventana interior vieja empieza a partir de $Z$ y tiene longitud al menos $b$, de modo que tampoco falla.

El orden exterior viejo puede elegirse libremente para el paso, sin afectar la llegada a esa fila ni la otra transición del mismo bloque.
La primera fila del bloque no requiere herencia.
Esto verifica todas las condiciones de Puente. $\square$

**Decisión de la transición.**
Con $l$ huecos exteriores viejos etiquetados se usan a lo sumo $2^l$ estados.
Se parte del vacío y se agrega una sola etiqueta no usada si la suma nueva evita (1).
El conjunto completo se alcanza si y solo si se cumple el primer pedido, por lectura de las etiquetas en el orden de agregado.
El segundo se comprueba una sola vez.
Para listas interiores elegidas de catálogos finitos basta unir por aristas las elecciones consecutivas compatibles y buscar un camino por todos los bloques.

## 3. Dos formas de preparar el exterior

**Despliegue.**
Si los rayos interiores entrantes tienen uno o dos puntos y sus letras salvo la nueva están sueltas en el exterior saliente, use esas letras en el orden entrante, desplegando las parejas y omitiendo la nueva.
Una pareja de masa $H$ ocupa dos letras de pesos $u,v\le b$.
Si la letra nueva no apareció antes ni está en la pareja, el hueco de la primera letra cubre (1) porque $H-b\le u$.
Si apareció antes, el hueco de la segunda letra termina en $s_H+H-b$ y empieza en $s_H+u-b\le s_H$.
Si la letra nueva está en la pareja, la otra cubre exactamente la longitud pedida.
Esto permite soportes disjuntos entre bloques vecinos, con sueltas preparatorias, aunque se repitan puntos en bloques más lejanos.

**Sustitución.**
Suponga que los rayos interiores de la primera lista entrante son todos pesados, de masas $H_1,\ldots,H_k$, en el orden de lectura.
Para $k=0$ no hay nada que preparar.
Ponga $d_i=H_i-b$ y tome un entero $D\ge0$.
Reserve en el exterior saliente un hueco de masa $r_i\ge d_i+D$ por cada $i$.
Para $i<k$ reserve además dos opciones de relleno, cada una formada por una sublista de otros huecos exteriores, de masas totales $u_i,v_i$ con
$$
                 u_i\le H_i-r_i\le v_i,\qquad v_i-u_i\le D+1.           \tag{2}
$$
Se admite la lista vacía.
Los huecos reservados son todos distintos, salvo que las dos opciones de una misma etapa pueden compartir huecos.

Sea $e$ el inicio del próximo rayo entrante menos la masa exterior ya escrita.
Mantenga $0\le e\le D$, empezando en cero.
El siguiente hueco de masa $r_i$ contiene el intervalo (1) pues empieza $e$ antes y $r_i-e\ge d_i$.
Si $i<k$, ponga $w=e+H_i-r_i$.
Escriba la opción $v_i$ si $w\ge v_i$ y la opción $u_i$ en caso contrario.
El nuevo valor de $e$ es la diferencia de $w$ y la opción usada.
En el primer caso está entre cero y $D$ por (2).
En el segundo está entre cero y $v_i-1-u_i\le D$.
Al terminar agregue todos los huecos no usados en cualquier orden.
Quedan cubiertos todos los intervalos (1).

Por ejemplo, si $H_i\le R$, bastan $k$ huecos de masas al menos $R-b+D$ y otros $k-1$ de masas entre $b-D$ y $D+1$.
Tome como opciones el vacío y uno de estos últimos huecos.
Se tiene $0<H_i-r_i\le b-D$ porque $r_i\le b+1<H_i$.
No se usó que los rayos entrantes fueran parejas.

## 4. Dos familias sin cota de tamaño

**Parejas que cambian libremente en una base.**
Sea $c\ge1$ entero.
En un conjunto inicial $Q$ de puntos de pesos positivos a lo sumo $c$ no hay ternas.
Después se insertan centros de pesos al menos $3c/2$.
Toda recta de al menos tres puntos es una terna de un centro y dos puntos de $Q$.
Las parejas de cada centro se pueden elegir arbitrariamente, con las restricciones de la geometría y las condiciones numéricas siguientes.
La primera fila de centros es libre.
Desde la segunda, si hay $k>0$ parejas pesadas en la fila nueva, pida lo siguiente.

- Hay al menos $k$ centros estrictamente anteriores al centro de la fila vieja.
- En la fila vieja hay $k-1$ grupos disjuntos de sueltas de $Q$ de masas entre $c/2$ y $c+1$.

Basta para el segundo requisito tener $k-1$ sueltas de pesos al menos $c/2$.
También basta que la masa total de las sueltas alcance $(k-1)c$.
En efecto, forme primero grupos individuales con las sueltas de peso al menos $c/2$.
Con las menores complete grupos hasta alcanzar $c/2$, cada uno de masa menor que $c$.
Si no hubiera suficientes grupos, la masa total sería menor que la pedida.

Tome un bloque por fila, con soporte formado por los extremos de las parejas pesadas.
Los demás rayos son ligeros.
Para el primer centro use el despliegue en la última fila de $Q$, que solo tiene sueltas.
Si no hay fila previa, no hay entrada que comprobar.
Para cada paso siguiente con $k>0$, los $k$ centros disponibles dan huecos distintos de masas $r_i\ge3c/2$.
Tome $D=c$.
Como $d_i\le2c-b\le c/2$, estos huecos sirven.
Se cumple $0<H_i-r_i\le c/2$, así que sirven las opciones vacía y de uno de los grupos pedidos.
Esto prueba el criterio a mano incluso con repeticiones de los mismos puntos en filas consecutivas.

Si todos los pesos de $Q$ están en $[c/2,c]$, hay una versión solo con cantidades.
Para el centro de índice $j$ contando desde uno, sea $t_j$ el número total de parejas.
Para $j\ge2$ con $t_j>0$ basta
$$
                        t_j\le j-2,\qquad 2t_{j-1}+t_j\le |Q|+1.       \tag{3}
$$
En efecto hay $j-2$ centros anteriores al viejo y $|Q|-2t_{j-1}$ sueltas.

**Un ciclo sin partición fija adecuada.**
Sea $N\ge14$ par y primo con tres.
Use primero $N$ puntos indexados módulo $N$ y después $N/2$ centros.
Tome $E_i=\{3i,3i+1\}$ módulo $N$.
En el centro $j$, con $0\le j<N/2$, cierre las dos parejas $E_{2j},E_{2j+1}$.
Las únicas ternas son las así indicadas.
Las parejas son distintas, y cuatro sucesivas son disjuntas porque $3,6,9$ no son $\pm1$ módulo $N$.
Se obtiene una geometría de rango tres.
Cualquier elección de pesos positivos en este orden sirve por despliegue, con una fila por bloque y todas las parejas en su soporte.
En efecto, en la fila anterior sus letras están sueltas fuera del soporte anterior.

Para ver la diferencia con Rachas use pesos $2N+1+i$ en el orden global, numerando desde cero.
Todas las parejas son pesadas.
Las $E_i$ forman un ciclo en los $N$ puntos iniciales, de modo que una partición fija que contenga cada rayo en una parte debe incluirlos a todos en la misma parte.
Las filas de todos los centros deben entonces estar en una sola racha de esa parte.
Su soporte tendría que contener los $N$ puntos, contra la cota de ocho.
El ejemplo se debe a la revisión independiente.

## 5. Controles auxiliares

El [control](control_extremos_alternados.py) y su [registro](extremos_alternados.log) son comprobaciones de ejemplos con Python 3.12 y aserciones habilitadas.
En 31.441 transiciones puntuales formales se comparó la decisión por subconjuntos con el recorrido de todas las permutaciones hasta el primer éxito.
Los dos métodos aceptaron las mismas 19.029.
No se exige que esos datos procedan de una geometría.

Se probaron además 841 sistemas de seis puntos iniciales de pesos entre ocho y diez y cinco centros de peso quince, con $2,0,1,2,3$ parejas respectivamente.
El programa forma cada lista, comprueba las ventanas y cuenta los sitios.
Hubo 2500 opciones vacías y 23 no vacías.
En los primeros cuarenta casos se sumó la serie directamente por columnas de divisores y se comparó su numerador con el de las rectas.
