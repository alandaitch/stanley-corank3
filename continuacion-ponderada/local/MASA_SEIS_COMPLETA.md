# Todas las geometrías con peso total por recta hasta seis

Trabajamos con una simplificación de rango tres y pesos enteros positivos.
Estos pesos son las multiplicidades de las clases paralelas.
El peso de una recta suma las multiplicidades de sus puntos.

**Teorema.** Si cada recta pesa hasta seis, el vector dual es una O-sucesión pura.

Damos una versión que permite otros pesos y rectas mayores.

**Teorema con fondo homogéneo.** Descompongamos los puntos en un fondo y clases excepcionales.
Todos los puntos del fondo tienen la misma multiplicidad positiva.
Sea $a$ la menor multiplicidad excepcional.
Cada recta de la restricción al fondo contiene hasta seis clases.
Cada recta que toca alguna clase excepcional pesa hasta $2a+2$.
Entonces el vector dual es una O-sucesión pura.

La primera afirmación resulta tomando como fondo todas las clases unitarias.
Si faltan excepciones, aplicamos el resultado para simplificaciones simples.
Si faltan puntos del fondo, sirve cualquier fondo vacío.

## Ventanas de pegado

Representamos un ideal mediante cajas con anchuras positivas $(x,y,z)$.
Cada caja aporta todos los monomios con exponentes menores que sus anchuras.
Las cajas maximales suman el peso previo $W$, por pureza.
Añadamos una clase de multiplicidad $u$ en la coordenada $z$.
Los grupos de su contracción son las rectas incidentes, suprimiendo la nueva clase.
Ordenemos los grupos y tomemos las sumas parciales propias de sus pesos.

Una caja previa queda cubierta si su ventana $[x,W-y]$ contiene algún corte.
Tiene longitud $z$ entre extremos. Ambos extremos son enteros.
Si esto vale para todas las cajas, aumentamos $z$ en $u$.
Agregamos además las cajas $(c,W-c,u)$ para cada corte propio $c$.
El ideal resultante es puro y realiza el polinomio correcto.
Esto sigue del [criterio de pegado](../raiz/MARCAS.md) por eliminación y contracción.

## Orden de las clases de peso mínimo

Inicialmente consideramos sólo el fondo y los excepcionales de peso $a$.
Fijemos $D=a+2$. En el sistema restante llamemos $t_q$ al número de grupos de peso $D$ por $q$.
Todos los otros grupos por $q$ pesan hasta $a+1$.
Eliminemos un punto excepcional $q$ que minimice $t_q$ entre los restantes.
Repitamos hasta agotar esos puntos. Para las incorporaciones usamos el orden inverso.

Supongamos que $p$ fue eliminado inmediatamente después de $q$.
Denotemos por $t$ el valor registrado en $q$.
Sea $t'$ el valor registrado en $p$, después de quitar $q$.
Antes de quitar $q$, el valor de $p$ era al menos $t$.
Sólo la recta $pq$ puede perder su peso máximo.
Por tanto $t'\ge t-1$.
Si $t'=t-1$, esa recta contenía masa $2a+2$.
Después de suprimir $p,q$ quedan dos unidades de masa.
Constituyen una parte genuina de peso dos en la fila de $p$.

En cada composición ponemos primero las partes de peso $D$.
Después colocamos las partes de peso dos, luego las restantes en cualquier orden.
Si $D=3$, esta regla sigue distinguiendo ambas partes.

## Arranque

Si el fondo tiene rango tres, la primera clase admite la escalera así ordenada.
En efecto, las rectas del fondo que evitan esa clase contienen hasta seis clases.
El [teorema de las exteriores hasta seis](../geometry/SEIS_EXTERIORES.md) permite cualquier orden.
Las marcas construyen una base con proyección contenida en esa escalera.
La dilatación permite cualquier peso común del fondo y cualquier peso inicial $a$.
Todas las cajas del primer pegado tienen ancho normal al menos $a$.
Aquellas provenientes del fondo tienen ancho normal al menos $a+1$.

Si el fondo tiene rango menor, esperemos hasta la primera etapa de rango tres.
Las clases previas forman entonces una matroide de rango dos.
La nueva clase está fuera de su clausura.
El certificado es el producto de su escalera por un intervalo de anchura $a$.
La escalera puede usar el orden prescrito de sus grupos.
Si el rango tres llega recién con una clase mayor, aplicamos ese mismo producto.

## Comparación entre filas consecutivas

Al pasar de $p$ a $q$, la composición antigua suma $W$.
La nueva composición suma $W+a$.
Cada antiguo corte propio $s$ debe encontrar un nuevo corte en $[s,s+a]$.
La esquina antigua tiene anchuras $(s,W-s)$.
Un nuevo corte compatible produce anchuras $(c,W+a-c)$ que dominan esa esquina.
Por tanto basta verificar todos los cortes antiguos.
Así toda la escalera antigua queda dentro de la nueva.
Desde el arranque todas las cajas proyectadas pertenecen a la escalera actual.
El pegado conserva este invariante.

Para un antiguo corte $s\le D\min(t,t')$, el mismo $s$ es corte nuevo.
En efecto, ambos prefijos iniciales sólo contienen grupos de peso $D$.
El punto $s$ es propio en la fila nueva porque $s<W<W+a$.
Si $t'=t-1$, todavía queda un grupo máximo nuevo.
Su primer entero peligroso sería $Dt'+1$.
Pero la antigua parte siguiente pesa dos, por la observación sobre $pq$.
Cualquier corte antiguo entre $Dt'$ y $Dt$ alcanza $Dt$ adelantándose en hasta $a$.

Superado el nuevo prefijo de partes máximas, los saltos miden hasta $a+1$.
Si quedan tales grupos, el último corte nuevo vale al menos $W-1$.
Por tanto todo corte antiguo posterior alcanza uno nuevo, avanzando hasta $a$.
Si no quedan grupos, el nuevo total es $Dt=W+a$.
Entonces $t'\ge t$ es imposible pues la fila antigua sólo suma $W$.
Con $t'=t-1$, el total antiguo es $D(t-1)+2$.
Por tanto su parte dos final termina la composición.
Ningún corte propio necesita en este caso el extremo nuevo $Dt$.
Esto completa las incorporaciones de clases de peso $a$.

## Incorporación de pesos mayores

Terminemos añadiendo las clases excepcionales de peso $u>a$, en cualquier orden.
Cada grupo de su contracción pesa hasta $2a+2-u\le a+1$.
Toda caja proviene de la fase previa con anchura normal al menos $a$.
Su ventana contiene entonces al menos $a+1$ enteros propios consecutivos.
Encuentra un corte independientemente del orden elegido.
El pegado conserva la anchura mínima $a$. Esto concluye la demostración. □

## Un único tamaño excepcional de parte

Puede debilitarse la hipótesis sobre rectas incidentes a clases de peso mínimo.
En el sistema formado por el fondo y las clases de peso $a$, supongamos esto.

* Cada recta que toca una clase de peso $a$ pesa hasta $2a+1$, o exactamente $T$.
* El valor común $T$ verifica $2a+2\le T\le3a+1$.
* Cada recta por una clase de peso $u>a$ pesa hasta $u+a+1$ en el sistema completo.

Conservamos la hipótesis del fondo, o directamente la existencia de su primera pared prescrita.
Entonces también existe el certificado puro.

Tomemos $D=T-a$ y contemos las partes de tamaño $D$.
Cuando se suprime un excepcional, el remanente de cualquier recta excepcional pesa hasta $2a+1$.
Por tanto los rayos siempre miden $D$ o hasta $a+1$.
Al perder un rayo máximo, el grupo anterior conserva masa $D-a$.
Situemos esa masa inmediatamente después de los $D$.
Salta todos los índices peligrosos $Dt'+1,\ldots,Dt'+D-a-1$.
En la transición donde crece $t$, el último prefijo máximo cubre sus otros cortes.
Si toda la nueva composición tiene partes máximas, la última parte antigua pesa exactamente $D-a$.

Como antes, la comparación incluye toda la escalera anterior.
Esto cubre también las cajas provenientes del fondo original.
Las clases mayores vuelven a tener rayos de peso a lo sumo $a+1$. □

## Controles

El [programa](masa_seis_completa.py) verifica incidencias, ventanas y cada coeficiente.
Usa la [rutina de paredes](rev_pegado_masa_cinco.py) y el numerador por rectas.
El [registro](masa_seis_completa.log) incluye núcleos de los cuatro rangos posibles.
También incluye sistemas de Steiner de órdenes siete y quince.

El [control independiente](../geometry/rev_ponderada_masa_seis.py) comprobó otros 420 espacios. [Registro](../geometry/rev_ponderada_masa_seis.log)
