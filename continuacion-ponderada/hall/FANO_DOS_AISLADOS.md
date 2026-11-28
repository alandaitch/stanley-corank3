# Un plano de Fano y dos clases adicionales sobre un fondo unitario

Sea A un Fano de siete clases ponderadas.
Añadimos dos clases ponderadas x,y y un conjunto arbitrario B de clases unitarias.
Las únicas triples dentro de A∪{x,y} son las siete del Fano.
Toda recta incidente en A∪{x,y} tiene a lo sumo tres clases.
Las rectas internas de B pueden tener cualquier longitud.
Todas las ponderaciones distinguidas son enteras y al menos dos.

**Teorema.** El h-vector dual de cada espacio anterior admite un ideal puro.

## Dos incorporaciones transversales

Escribimos n=|B| y usamos anchos positivos para representar cajas de monomios.
Los tres anchos suman la masa previa en cada caja maximal.
Al incorporar una clase, trasladamos el ideal viejo por su peso en el eje elegido.
En la franja restante entran las cajas de su escalera de contracción.
Vale el lema de [incorporación por una pared](OCHO_REGULARES_Y_FONDO.md).
Para cada maximal, sus anchos proyectados i,j requieren un corte c∈[i,W−j].
Aquí W es la masa previa.
La ventana mide al menos una unidad porque queda un tercer ancho positivo.
Los extremos globales 0,W nunca pertenecen a la ventana.

Tomamos para B el ideal simple de la Conjetura D, cuando tiene rango tres.
En rango menor usamos el ideal vacío hasta que aparezca una base.
Esto coincide con contar los soportes generadores de rango tres.
Agregamos x en el primer eje, llamado X.
Sus grupos de contracción tienen uno o dos puntos simples.
Cada ventana propia de dos enteros consecutivos contiene un corte de esa partición.
Después, los anchos Y,Z de cualquier caja son a lo sumo n−1.
En las cajas nuevas esto resulta de ambos lados positivos del corte.
En las viejas, ambos anchos ya eran menores que n.

Agregamos y en el eje Z.
Ordenamos primero el grupo de x, con masa entre w(x) y w(x)+1.
Los demás grupos tienen uno o dos puntos de B.
La cota Y≤n−1 da n+w(x)−Y≥w(x)+1.
Desde el primer corte, todas las brechas tienen longitud máxima dos.
Así cada ventana antigua intersecta la escalera.
Si la contracción sólo tiene un grupo, la restricción previa tiene rango menor que tres.
Entonces el ideal previo está vacío.
La misma observación vale al incorporar x.

Las cajas resultantes satisfacen X≤w(x)+n−1 y Z≤w(y)+n−1.
En las cajas nuevas, X es un corte propio de una composición de masa w(x)+n.
En las viejas, X ya cumplía esa cota después de incorporar x.
Para Z, las cajas antiguas usan la traslación del ancho previo.
Las nuevas tienen Z=w(y).
Si n=0 todavía no hay cajas, pues sólo hemos incorporado dos clases.

## Siete contracciones

Cada centro q del Fano se incorpora en el eje Y.
Su primer grupo contiene x y quizás una clase de B.
Su último grupo contiene y y quizás una clase de B.
Denotamos esos dos incrementos por ε_q y θ_q, ambos binarios.
Ningún grupo de x puede contener y por la hipótesis sobre las triples distinguidas.
Entre ambos extremos colocamos primero los grupos con clases del Fano previamente incorporadas.
Ninguno puede compartir su grupo con B.
En efecto, cada pareja de Fano pertenece a una triple saturada.
Después colocamos los grupos restantes, íntegramente unitarios, de tamaño uno o dos.

Para la primera fila, su primer corte vale w(x)+ε_q.
Su último corte vale n+w(x)−θ_q.
Las dos cotas anteriores aseguran que cada ventana alcanza dicho intervalo.
Los cortes interiores distan a lo sumo dos.
Como cada ventana contiene dos enteros, existe el corte requerido.

Consideremos ahora dos filas consecutivas con masa incorporada u≥2.
Cada corte antiguo c debe encontrar un corte nuevo en [c,c+u].
En la parte del Fano los cortes valen w(x)+w(S)+ε_q.
El conjunto S recorre los prefijos, incluyendo el vacío y el completo.
La búsqueda finita posterior comprueba cada uno.
Al incluir ambos extremos, también comprueba la costura con los grupos unitarios.

Queda examinar un corte antiguo situado estrictamente después de esa costura.
Reflejamos los cortes respecto de su masa total.
La ventana resultante sigue teniendo longitud u.
El corte reflejado r satisface

    w(y) ≤ r ≤ w(y)+n−ε_v−1,

con v el centro antiguo.
La parte reflejada nueva empieza en w(y)+θ_q y termina en w(y)+n−ε_q.
Su primer corte es ≤r+1 y el último es ≥r.
Sus brechas miden a lo sumo dos.
Por tanto, algún corte reflejado pertenece a [r,r+u].
Esto prueba la compatibilidad de las colas también para fondos de tamaño pequeño.

## Prueba finita del bloque central

Ordenamos los siete pesos del Fano en orden creciente.
La [clasificación por incidencias](rev_fano_fondo.py) enumera los treinta Fanos etiquetados.
Hay 128 posibilidades para los indicadores ε.
Para un indicador dado, cada fila elige un centro y ordena sus grupos verdaderos.
Su código guarda las máscaras de los prefijos, incluidos los extremos.
Después de cancelar w(x), quedan cortes w(S)+ε.

Escribimos w_i=2+Σ_{j≤i}t_j, con siete incrementos enteros no negativos.
Una comparación lineal vale en todo el cono cuando todos sus coeficientes son no negativos.
También comprobamos el término constante, evaluado en t=0.
Cuando ningún corte sirve uniformemente, consideramos dos cortes nuevos consecutivos a,b.
La condición c≤a, b≤c+u o b−a≤u+1 excluye el hueco correspondiente.
Además exigimos primer corte ≤c+u y último corte ≥c.
Este procedimiento certificó 3.788 de las 3.840 firmas.
[Vías directas](fano_dos_anclas.py) y [certificados](fano_dos_anclas.cert).

En las 52 firmas restantes usamos un conjunto finito de pilas por firma.
Para cada pila, su fallo significa que alguna ventana omite todos sus cortes nuevos.
La conjunción de esos fallos busca pesos donde fracasen todas las pilas.
El comprobador entero verificó insatisfacibilidad en las 52 firmas.
Se usaron 279 pilas entre todas ellas.
[Programa](fano_dos_anclas_parches.py) y [certificados](fano_dos_anclas_parches.cert).
Queda así cubierta toda ponderación; el pegado produce el ideal puro. □

Una [auditoría independiente](../local/rev_fano_dos_aislados.py) reconstruyó los siete grupos de filas.
Contrastó ambas partes mediante huecos consecutivos y nuevos sistemas enteros.
[Registro](../local/rev_fano_dos_aislados.log).

Los [ensayos sobre incidencias](fano_dos_anclas_incidencias.py) reconstruyeron todas las cajas finales.
Incluyeron 180 espacios genuinos y 25.555.960 monomios.
Noventa casos tuvieron entre cero y dos clases unitarias. [Registro](fano_dos_anclas_incidencias.log).
