# Revisión del arco de livianos

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé los argumentos de [Arco de livianos](ARCO_DE_LIVIANOS.md).
Preparé un control independiente antes de consultar el control del autor.

Señalé dos correcciones.

- En el §6 use $t-3$ livianos como mínimo por rayo.
  Pueden faltar $u$, $p$ y un liviano borrado antes de $p$.
  En el §7 basta $t-2$ por las hipótesis adicionales.
- En el control distinga la cota del cuarto momento de su valor exacto.
  Al extender la suma aparece el término $(q-2)^2$.
  La desigualdad del texto ya era suficiente.

## 2. Geometría y conectividad

La forma $Q$ carece de ceros fuera del origen.
Para una recta exterior al origen, la parte aditiva tiene dos preimágenes por valor alcanzado.
Su imagen tiene índice dos.
El término constante pertenece a la otra clase.
El subgrupo $D$ queda dentro de la imagen o se reparte igualmente.
Así las intersecciones tienen tamaños cero y $t$.
La cuenta de los haces exteriores da $q+1-|S|/t=k$ rectas vacías.

Fije un origen liviano para las coordenadas auxiliares.
Las condiciones de fila son núcleos de aplicaciones aditivas a $F/D$.
Tienen tamaño $t$, luego las aplicaciones son sobreyectivas.
Cada carácter no trivial del cociente induce un carácter no trivial de $F$.
Los caracteres de la forma $\psi(c\,\cdot)$ son distintos.
Se justifica entonces la expansión del §3.

El cambio de variable elimina exactamente $0$ y $1$.
Con ambos numeradores no nulos, quedan dos coeficientes no nulos.
Tras escalar, se omite un término de una suma de Kloosterman.
Con un único numerador no nulo, la suma omite dos valores del cuerpo.

Se obtiene incluso la identidad
$$
 \sum_{c\in F}T(c)^4=q\big((q-1)^2+2q(q-2)-(q-2)^2\big)
                  =q(2q^2-2q-3).
$$
En efecto el término de $b=0$ aporta $(q-1)^2$ dentro del paréntesis.
Para $b\ne0$ use $z$ y $z+1$ como en el §3.
La aplicación $z\mapsto1/(z(z+1))$ tiene fibras de tamaño dos.
Su dominio excluye $0$ y $1$.
La extensión del parámetro $b^{-1}$ a todo $F$ aporta $2q(q-2)$.
Reste el término de parámetro cero, igual a $(q-2)^2$.
Se confirma la cota estricta $3q^3$.
El término omitido cabe en el margen de $2q^{3/4}$.

Las filas que pierden hasta $q/(4k^2)$ mantienen vecinos comunes dos a dos.
Las demás son a lo sumo $6k$.
Cada columna densa con pérdida hasta $t/2$ conserva más de $6k$ vecinos.
Al menos uno pertenece a la clase anterior de filas con vecinos comunes.
A lo sumo dos columnas pierden más de $t/2$ aristas.
Cada fila con pérdida hasta $t/2$ conserva más de dos vecinos.
Así se obtienen ambas excepciones de tamaño dos.

## 3. Elección de pesados

En cada fila hay $q-t$ celdas candidatas.
Los conjuntos candidatos de dos filas comparten al menos $q-2t$ columnas.
Fije cada columna común antes del muestreo.
Las celdas de pares distintos son disjuntas.
Repetir una columna no altera la independencia entre pares.
Revelar la suma por par fija las frecuencias en columnas.
Condicionada la suma a uno, ambas orientaciones siguen equiprobables.

La varianza basta para la cota inferior del máximo binomial.
El cociente consecutivo usa el denominador $(s-1)(x+1)>s^2/2$.
En la ventana indicada, el numerador de su desviación absoluta es menor que $3s^{3/2}$.
Hasta $\lfloor\sqrt{s}/40\rfloor$ pasos conservan una proporción de al menos $1-6/40$.
Los 64 valores quedan incluidos.
Se obtienen las dos cotas de (2).

Para cada marca la media mínima es
$$
 \frac{q}{2}\frac1s\frac1{16\sqrt s}\frac12=\frac{\sqrt s}{64}.
$$
La cota exponencial usa $1/2-e^{-1}>1/8$.
No hace falta independencia entre los 64 conteos de marcas.
Tras fijar las marcas, las orientaciones pendientes sí son independientes.
Cada par marcado afecta a una sola frecuencia de la lista.
La masa máxima por frecuencia es a lo sumo $16/s^{1/4}$.
Los 39 resultados admisibles cuestan un factor $624/s^{1/4}$.
Basta reemplazar 624 por 1024.
La unión sobre parejas aporta el término $2^{640}/s^8$ y dos términos exponenciales.
Los tres suman menos de uno desde el primer tamaño.

## 4. Núcleo y emparejamientos

Al eliminar coincidencias de extremos se conserva el balance de huecos y edades.
Cada intervalo eliminado queda dominado en las coordenadas de esquinas.
En una lista estricta, ambas coordenadas interiores son positivas.
Por ello los auxiliares no satisfacen sus ventanas.
Si desaparece el antecedente de una herencia superviviente, examine su dominante superviviente.
La ventana de este dominante impone dominación en la fila siguiente.
La dominación estricta contradice la lista estricta.
Una copia idéntica basta para conservar la herencia.

En cada tramo, los huecos se suman sin restar edades interiores.
Hay a lo sumo $m$ huecos por tramo.
La ausencia de relaciones hasta $A$ justifica la igualdad de multiplicidades.
El centro anterior pertenece a la diferencia entre los extremos del tramo.
Por tanto solo una etiqueta puede contenerlo.
Esto da el límite de un hueco de edad.

En tres filas, los sufijos de edades terminan en tres posiciones consecutivas.
Sus longitudes quedan acotadas por $t+7q^{3/4}+1$.
La unión y los cuatro posibles livianos ausentes cuestan menos de $3t/2$ borrados.
Cada proyección sobre $S_0$ elimina todas las edades.
Los dos extremos de cada intervalo dan el mismo prefijo proyectado.
En una herencia, ese prefijo coincide en ambas filas.
En el grafo de incidencias es una unión de componentes.
La recta común queda aparte en cada comparación.

De $q+1$ rayos, descarte tres por comparación.
Quedan al menos $q-5$ en ambas componentes.
Entre el primero y el último quedan $q-6$ cortes como mínimo.
Ninguno es heredado ni se hereda.
Toda herencia en $P$ procede de fuera del bloque.
Si procede de la izquierda, su extremo izquierdo es demasiado pequeño.
Todos los puntuales anteriores tienen abscisa aún menor.
La derecha usa los extremos derechos.
Así las ventanas solo reciben puntuales de un mismo tramo.

Quite un corte cuando un hueco de edad impida separar dos ventanas.
Los huecos reales restantes superan el ancho de la ventana.
La elección conserva al menos $q-7$ cortes distintos.
Quedan a lo sumo siete puntuales sin elegir en $P$.
De las $q-8$ parejas sucesivas descarte una, siete y dos, respectivamente.
El mínimo restante es $q-18$.
La discrepancia de cada masa real no supera $a_u$.
Al pasar a referencias, la discrepancia entera es menor que dos.

## 5. Alcance

Si se borran dos livianos primero, las cuentas de pesados coinciden por pareja.
Quedan a lo sumo diecinueve rayos sin pareja por lado.
La diferencia de frecuencias tampoco supera diecinueve.
Esto contradice la elección de pesados.

En el otro caso considere el primer liviano borrado tras algún pesado.
Su predecesor inmediato es pesado.
El número de livianos ya borrados es a lo sumo uno.
En $U$ quedan residuos dos o tres módulo siete.
En $P$ faltan al menos 32 rectas con livianos.
Quedan menos de $q-18$ rayos utilizables.
Se excluyen todos los órdenes.

[Descenso por fracciones](DESCENSO_POR_FRACCIONES.md) excluye menos de $m-K$ alturas bajo la hipótesis indicada.
La igualdad recuperaría precisamente filas prohibidas.
El razonamiento se aplica eje por eje.
La elección entera del §8 excluye relaciones cortas por reducción sucesiva módulo $B$.
Cada coeficiente no negativo de una representación del total es a lo sumo $n_0$.
Las cifras quedan determinadas sin acarreo.
Se cumplen las hipótesis de [Secciones impuras](SECCIONES_IMPURAS.md), §§4–6, si todos los espesores son representables.
Por tanto esa representabilidad es imposible en cualquier eje.

Los pesos de referencia exactos quedan fuera del argumento.
La obstrucción se refiere al modelo de filas.
No excluye otras soluciones de Stanley.

## 6. Control independiente

Ejecute `python3 revision_arco_de_livianos/prueba.py` con las aserciones habilitadas.
Vea [el registro](revision_arco_de_livianos/prueba.log).

- Se verifica el cuarto momento exacto en seis cuerpos.
- Se usan subgrupos definidos anulando las cifras binarias inferiores.
- Se revisan todas las rectas de varios arcos pequeños.
- Se comparan dos haces con segundo centro interior o exterior.
- Se prueban 200 borrados dirigidos y aleatorios.
- Se enumeran las dieciséis orientaciones ocultas de cuatro pares sintéticos.
- Se controlan desigualdades enteras y un ejemplo de representación única.

Los tamaños pequeños no cumplen todas las hipótesis del teorema.
El control ilustra las identidades y no interviene en la demostración.

## 7. Segunda vuelta

El autor corrigió el mínimo del §6 a $t-3$.
El §7 conserva $t-2$ donde corresponde.
El control del autor y el §9 usan el cuarto momento exacto.
Repetí ambos controles y obtuve ambos registros sin diferencias.
No encontré otras objeciones.
La revisión es de IA y el teorema sigue siendo candidato.
