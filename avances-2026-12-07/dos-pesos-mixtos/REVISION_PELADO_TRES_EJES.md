# Revisión independiente del pelado en tres ejes

25 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Pelado en tres ejes](PELADO_TRES_EJES.md) y escribí mi control antes de leer el código del autor.
El resultado candidato y la cota del núcleo son a mano.

**Necesidad de la ventana.**
La regla [W1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md), §1, mantiene la franja de la contracción y traslada entero el ideal anterior.
Si se permutan los ejes del ideal anterior en algún paso, se leen todas las coordenadas después de componer esas permutaciones.
Entre usos sucesivos del mismo eje, toda traslación se hace en las otras coordenadas.
Por tanto las anchuras proyectadas de una esquina del segundo uso aumentan en $w(V),w(W)$.
La esquina proyectada debe pertenecer a la escalera del primer uso por cierre del ideal.
Comparar ambas anchuras con las de un mismo rectángulo de esa escalera da exactamente (1).
No es necesario exigir que cada paso intermedio por otro eje mantenga esas dos anchuras.

**Pesos.**
Las cantidades de cada capa son inferiores a la base y los indicadores valen cero o uno.
Para un centro $u\in L_j$, las listas extremas de la ventana difieren por agregar $u$.
Toda lista intermedia debe coincidir en cada posición anterior al dígito de cantidad de $L_j$.
En ese dígito solo puede tomar uno de los dos valores consecutivos.
Se usan indicadores separados para todos los puntos anteriores.
Sería insuficiente conservar solo el número de puntos de cada una de esas capas.

**Paso a una capa inferior.**
En cada recta transversal de $u$ se descuenta el propio centro y también hasta tres puntos ya quitados de su capa.
Partir de seis incidencias garantiza que queden al menos dos.
En particular el salto entre cortes consecutivos supera el ancho de la ventana.
Las $q$ ventanas exigen $q$ cortes distintos y en orden.
Con $q$ cortes como máximo antes, se deben usar todos.
Si el rayo de la dirección sin puntos de $L_j$ estuviera vacío, ya faltarían cortes.
Si estuviera ocupado por otras capas, la diferencia entre desfases sucesivos tendría que ser a lo sumo $-2$.
El mínimo posible es $-1$, también con los extremos $-v$ y $1+b$.
El caso $p=o$ está cubierto al elegir una recta de la primera familia.

**Parejas en la capa superior.**
Al cruzar dos rectas de la familia superior con las $q$ transversales del primer centro inferior se obtienen $q$ parejas sin puntos repetidos.
A lo sumo una pareja sigue junta en la partición del segundo centro.
Las pérdidas eliminan a lo sumo tres parejas adicionales.
Un prefijo de la segunda partición separa alguna pareja superviviente.
Como ambas entradas sobreviven, el traslado no altera su presencia en el prefijo.
La igualdad de indicadores obligaría a separar también esa pareja en la primera partición.
La contradicción no depende de los órdenes de los rayos.

## 2. Cota del núcleo y alcance

La primera lectura ya excluía un núcleo de tamaño menor que $2q-3$.
Propuse reforzar la conclusión suponiendo únicamente que se quitó un cuarto punto de $L_4$.
El §5 fuerza entonces los cuatro tiempos de cuarta eliminación en orden estricto.
Si dos de esos tiempos usan el mismo eje, la primera entrada posterior de ese eje a las capas del segundo tiempo tiene destino en una capa que aún no sobrepasó su cuarta eliminación.
El uso anterior estaba en una capa estrictamente superior.
Esto contradice el §4.
La versión final incorpora esta cuenta.

En particular, con $2,6,6,q-13$ rectas respectivas, deben permanecer al menos $q(q-13)-3$ puntos de la última capa.
La obstrucción concierne a estos pasos de W1 y no decide si existe un certificado puro por otra construcción.

## 3. Control independiente

Ejecute el [programa](revision_pelado_tres_ejes/revisar_pelado.py) con Python 3.10 o posterior y aserciones.
El [registro](revision_pelado_tres_ejes/revisar_pelado.log) contiene los resultados.

~~~sh
python3 -B revision_pelado_tres_ejes/revisar_pelado.py
~~~

Construí $\mathrm{PG}(2,19)$ con ternas módulo 19, normalizadas por la primera entrada no nula.
Las rectas son los ceros de las formas lineales correspondientes.
Verifiqué que cada pareja figure en una sola recta y que haya 20 direcciones por punto.
Las capas tienen tamaños $39,114,114,114$.
La base 382 y los 385 dígitos permiten verificar que el máximo total de contribuciones en las posiciones inferiores no alcanza una unidad de la posición siguiente.

Para la primera restricción, se verificaron por separado las cotas de salida y de llegada para los 52326 pares entre capas distintas en orden descendente.
El mínimo de puntos de la capa de llegada en cualquier rayo tras tres pérdidas es dos.
También comprobé por acumulación de conteos que las $2^{19}$ secuencias de desfases interiores solo dan incrementos positivos de los conteos del primer centro, incluidos los extremos más desfavorables.
Para la segunda restricción se recorrieron 181260 pares ordenados de centros inferiores contando la elección de capa superior.

El control final recorre un conjunto de estados finito.
Conserva los cuatro números de visitas por capa, truncados a cuatro, y la última capa de cada eje, salvo permutación de ejes.
Antes de cada visita descarta estas dos posibilidades.

- La llegada está entre las primeras cuatro de su capa y el uso anterior del eje pertenece a una capa superior.
- El uso anterior y el nuevo están ambos por debajo de alguna capa con menos de cuatro visitas.

La primera prohibición es el §4.
La segunda se obtiene del argumento de las parejas en el §5 aplicado directamente a dos usos consecutivos.
Las reglas dependen solo de los datos guardados.
El control permite repetir centros e ignora las demás exigencias geométricas.
De este modo cubre todos los pelados reales.
Se alcanzaron 656 estados y se probaron 3405 transiciones admisibles, contando las tres posiciones de los ejes por separado antes de identificar sus permutaciones.
Ningún estado llega a cuatro visitas de la última capa.

## 4. Segunda vuelta

Comprobé la cota reforzada del §6.
Leí el programa del autor y verifiqué sus planos de órdenes 19 y 23, la cuenta por capas y las comparaciones de rayos.
Reproduje los dos registros.
Los controles no intervienen en la demostración.
No encuentro observaciones pendientes.
