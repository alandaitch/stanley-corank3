# Pilas de dos colores con todas las triples interiores

Sean $B,C$ dos colores de pesos $\beta\ge\gamma$.
Permitimos cualquier triple dentro de estos dos colores.
Las parejas de puntos pertenecen a una única recta.

**Teorema.** Existe una pila de contracciones por un solo eje, eliminando primero $B$.
Esa pila también admite un color previo $H$, de peso $\alpha\ge\beta$, bajo estas condiciones.

1. Las rectas largas son triples. Ninguna contiene exactamente dos $H$.
2. Para cada $h$, sea $t_h$ su número de triples arcoíris.
   Para cada $b$, sea $t_b$ su número de triples con otro $B$ y un $C$.
3. Algún $h$ de $t_h$ mínimo carece de triples con dos $B$, o $\min_h t_h\ge\max_b t_b$.

El vector $h$ del dual es entonces una O-sucesión pura.
En particular, pueden prohibirse únicamente $HHB,HHC,HBB$.
Los siete tipos restantes admiten cualquier cantidad.
Si todas las triples incidentes en $H$ son monocromáticas o arcoíris, $\alpha$ es arbitrario.
Cuando $H$ contiene un solo punto, también admitimos cualquier $\alpha$ bajo las tres condiciones.
En ese caso no ocurre ninguna transición entre dos centros de $H$.

## Filas

Después de retirar un centro, escribamos $k,m$ para los puntos restantes de $B,C$.
En su partición observamos $t$ parejas mixtas, $s_B$ parejas $BB$ y $s_C$ parejas $CC$.
Las demás partes son individuales.
Con $M=\beta+\gamma$ definimos
$$r=\max(0,2\lfloor(\min(k,m)-1)/2\rfloor),\qquad e=\min(r,2\lfloor t/2\rfloor).$$
La sección inicial tiene $r$ unidades de cada color.
Empieza con $e$ parejas mixtas verdaderas.
Por cada dos, llamamos regular a ese módulo $(M,M)$.
Quedan $(r-e)/2$ módulos de otro tipo.
Cada uno usa dos unidades de $C$, luego dos de $B$.
Para cada color usamos primero sus parejas verdaderas, luego dos individuos.
Puede hacerse porque el número de unidades requerido es par.
Los cortes de ese módulo están en $\gamma,2\gamma,2\gamma+\beta,2M$.
El corte $2\gamma$ siempre aparece.

Sea $f=t-e$. Restan $K=k-r$ y $Z=m-r$ unidades, incluyendo $f$ parejas mixtas.
Tenemos $0\le f\le2$, y $\min(K,Z)\le2$.
Comenzamos la cola con hasta $2-f$ unidades libres de $C$.
Usamos primero una pareja si caben dos, luego individuos.
Si aún falta alguna unidad y queda una pareja, usamos esa pareja completa.
Siguen las $f$ partes mixtas, todas las partes libres de $B$, y las demás de $C$.
Dentro del segmento de $B$ van primero las parejas.
Dentro del segmento final de $C$ van primero los individuos.

## Ventanas

Los centros de $B$ se eliminan por máximo número actual de triples $BBC$ incidentes.
Después de borrar un $B$, ninguno de esos números puede aumentar.
Por eso dos filas sucesivas satisfacen $t'\le t$ y sus poblaciones son $(k,m),(k-1,m)$.

Los centros $H$ se eliminan antes, por $t_h$ decreciente.
En su fila, tras el segmento $B,C$ descrito, agregamos los grupos exclusivamente $H$.
La prohibición de triples con exactamente dos $H$ justifica esta partición.
En la sección $H$ los cortes son múltiplos de $\alpha$ respecto de una base fija.
Como las brechas miden $\alpha$ o $2\alpha$, alcanzan ventanas de anchura $\alpha$.
En la sección anterior, las poblaciones permanecen $(k,m)$ y $t'\le t$.
El extremo de dicha sección también sirve como corte inferior, porque queda el próximo $H$.

Al pasar del último $H$ al primer $B$ las poblaciones son $(k,m),(k-1,m)$.
Podemos poner último el $h$ mínimo indicado en el enunciado.
Entonces $t'\le t$ o la fila inferior no contiene parejas $BB$.
Los casos anteriores se reducen así a tres verificaciones.

- **A.** Poblaciones $(k,m),(k-1,m)$ con $t'\le t$.
- **B.** La misma población dos veces, con $t'\le t$, permitiendo el extremo inferior.
- **C.** Como A, sin restricción sobre $t,t'$, cuando abajo no hay parejas $BB$.

En todos los casos alcanza una ventana de ancho $\beta$.
Por tanto, las comparaciones dentro de $H$ valen si $\alpha\ge\beta$.
Si $H$ sólo participa en triples monocromáticas y arcoíris, usamos su fila original.
La [construcción previa](TRIPLES_HOMOGENEAS_O_ARCOIRIS.md) cubre cada transición $H\to H$ para todo $\alpha$.
Para su transición final comprobamos también un cuarto caso.

- **D.** La fila inferior tiene $\min(k+1,m)$ grupos $M$, seguidos por los individuos sobrantes.
  Su población es $(k+1,m)$ y la superior tiene $(k,m)$.

La última fila de $B$ deja solamente grupos de uno o dos $C$.
Las ventanas de ancho $\gamma$ alcanzan cortes entre esos grupos.
Esto vale para la primera fila de $C$ y todas las posteriores.

## Reducción finita de A–D

Dos módulos iniciales alineados tienen masa $2M$.
Si ambos son regulares coinciden sus cortes.
Desde un regular inferior, los cortes superiores posibles son $\gamma,2\gamma,2\gamma+\beta,2M$.
El primer corte inferior $M$ cubre los primeros dos; el último $2M$ cubre los demás.
Si ambos módulos contienen primero $C,C$, sus cortes en $2\gamma,2M$ coinciden.
Las posibles subdivisiones $\gamma,2\gamma+\beta$ quedan dentro de la ventana.
Con $t'\le t$, nunca se enfrenta un regular superior con un módulo inferior subdividido.
En C puede ocurrir. Entonces abajo están separados los dos $B$.
El corte $2\gamma+\beta=M+\gamma$ cubre el corte superior $M$.

Si $\min(k,m)>6$, existen al menos dos módulos iniciales alineados en ambas filas.
Podemos quitar uno, restando dos unidades de ambos colores a las dos poblaciones.
Si ambos son regulares, $t$ y $t'$ bajan dos.
Si ambos son del otro tipo, ninguno cambia.
Si sólo el inferior es regular, quitarlo conserva $t'\le t$ salvo una situación.
En efecto, tomando el primer módulo, arriba $t'\le1$, y abajo $t\ge2$.
Sólo podrían quedar $t=2,t'=1$ antes del borrado.
Entonces quitamos el segundo módulo, del otro tipo en ambas filas.
En C y D no necesitamos preservar $t'\le t$, y quitamos cualquier primer módulo.
En D consideramos como módulo inferior dos grupos $M$ consecutivos.

La extracción también quita las parejas o los individuos usados realmente por ese módulo.
Las partes dobles siguen precediendo a las subdivididas en cada color de los módulos restantes.
Los parámetros $r$ disminuyen dos y las colas quedan intactas.
Las comparaciones posteriores sólo se trasladan $2M$.
Todo corte de los módulos iniciales ya fue comprobado.
Por tanto, basta suponer $\min(k,m)\le6$.

Si la otra cantidad supera dieciséis, el tramo final es monocromático en ambas filas.
Para ver esto, si sobran muchos $B$, se tiene $Z\le2$.
La construcción agota todos los $C$ antes del segmento de $B$.
Si sobran muchos $C$, $K\le2$ y éstos constituyen el tramo final.
Las unidades del color abundante usadas antes del tramo final son como máximo nueve.
En efecto, $r\le6$ y la cola inicial usa hasta tres $C$ incluyendo las parejas mixtas.
Cuando abundan $B$, sus primeras unidades usadas en las parejas mixtas son a lo sumo dos.
En la fila inferior especial de D el mismo límite vale directamente.

Todo corte superior tardío, con diez o más unidades del color abundante, tiene testigo.
Si abundan $B$, ambos tramos finales están en la retícula $m\gamma+\beta\mathbb Z$.
Las brechas inferiores miden hasta $2\beta$.
Luego encontramos un corte inferior en su misma posición o una unidad $\beta$ después.
Si abundan $C$, escribamos un corte superior como $k'\beta+c\gamma$.
En A,C,D la fila inferior contiene un $B$ adicional.
Entre los índices $c-1,c$ hay un corte inferior del tramo final.
Su desplazamiento vale $\beta-\gamma$ o $\beta$.
En B los totales coinciden; usamos los índices $c,c+1$.
El extremo inferior se acepta precisamente en B.
En A,C,D nunca puede ser el testigo de un corte superior propio.
En efecto, el total superior más $\beta$ es el total inferior.

Eliminemos dos unidades tardías del color abundante de cada fila.
En una cola de $C$ quitamos la última pareja, o dos individuos finales.
En una de $B$ quitamos dos individuos finales, o la última pareja disponible.
En este último caso puede quedar un solo individuo detrás de la pareja quitada.
Mientras la cantidad supera dieciséis, esos borrados quedan después de doce unidades abundantes.
La fila superior podría tener una unidad menos, lo cual conserva ese margen.
Las elecciones iniciales y los parámetros $t,t'$ quedan intactos.
Cada corte superior temprano, con hasta nueve unidades abundantes, permanece en su posición.
Al borrar un sufijo de $C$ no aparece ningún corte nuevo.
En una cola de $B$, sólo puede aparecer el nuevo extremo total.
Su coordenada tiene todos los $C$ y al menos doce unidades $B$.
Excede así cualquier corte superior temprano en más de $\beta$.
Concluimos que cada fallo temprano subsistiría en el problema reducido.
Esto permite restringirse a $0\le k,m\le16$.

## Verificación aritmética

En ese dominio cada corte es $i\beta+j\gamma$, con coeficientes enteros entre cero y diecisiete.
La pertenencia a una ventana sólo puede cambiar cuando dos de esas expresiones se igualan.
En el extremo derecho se suma una unidad $\beta$ al corte superior.
En B esto permite hasta diecisiete unidades por color; en A,C,D también alcanza diecisiete.
Por tanto, comprobamos todas las razones reducidas $1\le a/b$ con $a,b\le17$.
Entre razones adyacentes comprobamos su mediante.
Por encima de diecisiete comprobamos dieciocho.
Estas pruebas cubren todas las cámaras abiertas y todas sus fronteras.

[Verificador exhaustivo de las cuatro transiciones](modulos_dos_colores.cpp) · [Registro](modulos_dos_colores.log)

Los controles son finitos porque el argumento previo reduce cualquier posible fallo al dominio comprobado.
El criterio de ventanas construye entonces el ideal puro mediante eliminación y contracción. ∎

[Reconstrucción de 180 espacios efectivos](incidencias_modulos.py) · [Registro](incidencias_modulos.log).
El constructor de filas utilizado por esta prueba figura en [el ensayo de módulos](sonda_modulos_pares.py).

[Revisión independiente de las transiciones](../local/rev_modulos_dos_colores.cpp) · [Registro](../local/rev_modulos_dos_colores.log).
