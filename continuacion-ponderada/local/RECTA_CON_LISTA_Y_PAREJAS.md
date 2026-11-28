# Incorporar centros con emparejamientos junto a una lista sobre la misma recta

Sea $A$ una recta. Los $k$ puntos exteriores $Q$ tienen peso común $b$.
Los puntos de $A$ tienen multiplicidades positivas independientes.
Dividamos los centros de $A$ en dos familias.

- En la primera, sus particiones exteriores forman una cadena bajo refinamiento.
- En la segunda, cada parte exterior tiene tamaño uno o dos.

Las partes aquí sólo registran cardinalidades. Centros distintos pueden ordenar sus grupos independientemente.

**Proposición.** Basta un certificado puro unitario de $Q$ contenido en la pared del primer centro.
Éste encabeza la cadena de la primera familia.
Si esa familia está vacía, basta cualquier certificado puro de $Q$.
Se admiten arbitrariamente muchos centros en las dos familias.

**Prueba.** Supongamos primero que $Q$ tiene rango tres.
Sea $(x,y,z)$ la terna de anchuras positivas de una caja maximal del certificado inicial.
Valen $x+y+z=k$. Ponemos en $XZ$ la pared exigida para la cadena.
En $YZ$ cualquier orden de cualquier emparejamiento contiene todas las cajas del grado requerido.
En efecto, el intervalo $[z,k-y]$ contiene $x+1\ge2$ enteros consecutivos.
Sus extremos pertenecen a $[1,k-1]$. Cada composición de unos y doses tiene un corte interior allí.
Este argumento funciona simultáneamente para todas las cajas maximales.

Ordenamos la segunda familia por cantidad decreciente de parejas.
Cada paso puede dividir algunas parejas entre dos grupos individuales.
La primera familia también admite composiciones anidadas, por su hipótesis de refinamientos.
Por dilatación de las cajas, ambas inclusiones valen después de multiplicar por $b$.
La [inducción de las dos listas](../raiz/DOS_LISTAS_EN_UNA_RECTA.md) permite insertar cada centro.
Si una familia está vacía, omitimos sus condiciones.
Cuando $Q$ tiene rango a lo sumo dos, el soporte está cubierto por dos rectas.
Se aplica el [teorema de las dos rectas](../raiz/DOS_RECTAS_COMPLETO.md). □

**Consecuencia.** Sea $p$ la cabeza elegida para la primera lista.
Si toda recta de $Q$ no incidente originalmente en $p$ tiene longitud hasta cuatro,
la [construcción por marcas](../hall/CUATRO_EXTERIORES.md) aporta la pared inicial.
En particular las rectas por $p$ pueden tener longitudes arbitrarias.
Pueden sustituirse esas hipótesis por cualquier otro criterio que construya tal pared.
La consecuencia de hasta cuatro sólo requiere controlar los tamaños exteriores de cada recta.
Las demás clases sobre $A$ nunca participan en ese control.

**Segundo criterio suficiente.** Supongamos que $Q$ tiene rectas de longitud hasta cuatro.
Supongamos que las particiones de los centros tienen partes de tamaño hasta tres.
Ahora basta que todos sus tipos se repartan entre dos cadenas de refinamientos.
Ambas cadenas pueden tener numerosas partes triples en sus cabeceras.

En efecto, usamos la [construcción para caras](../hall/CUBO_HASTA_CUATRO.md) en el propio $Q$.
En cada cabeza agrupamos primero las partes triples. Fijamos desplazamiento inicial cero.
Las posiciones faciales requeridas corresponden a rectas triples en $Q$.
Las dos cabezas pertenecen a centros distintos.
Por eso ningún triple del núcleo se asigna a más de una cabeza.
Se cumple la cota sobre la cantidad de exigencias faciales.
Las demás hipótesis de la construcción son exactamente las incidencias de $Q$.
Dicha construcción entrega un certificado de $Q$ incluido en ambas paredes.
La inducción por las listas vuelve a admitir multiplicidades independientes en toda $A$. □

El [constructor con coordenadas racionales](lista_y_parejas.py) comprobó las ventanas y los numeradores.
Reunió 90 restricciones de rejillas con hasta treinta exteriores. [Registro](lista_y_parejas.log)
