# Nueve clases ponderadas con pocas triples internas

Sean A nueve clases de masa entera al menos dos y B un fondo unitario.
Toda recta incidente en A tiene a lo sumo tres clases.
Las rectas internas de B pueden ser arbitrariamente largas.

**Teorema computacional.** Si A contiene a lo sumo seis triples, existe un ideal puro dual.

## Un criterio suficiente por dos extremos

Consideremos un orden cualquiera para incorporar las clases de A.
Cada contracción divide los puntos previos en grupos verdaderos, sobre rayos del centro.
Ponemos el grupo de mayor masa primero, y el segundo mayor último.
Los grupos restantes pueden ordenarse libremente.

Sea u el peso recién instalado, correspondiente al punto p.
En la fila siguiente con centro q, cada grupo no unitario contiene un subconjunto H⊆A.
Este tiene una o dos clases previas.
Sea ε(H)=1 si H={v} y la pareja qv no está en ninguna triple interna.
En los demás casos ponemos ε(H)=0.
La masa del grupo está entre w(H) y w(H)+ε(H).
Los grupos solamente unitarios tienen masa a lo sumo dos.

Para una transición, descartamos grupos con w(H)+ε(H)≤u+1 uniformemente.
Supongamos que quedan a lo sumo dos grupos H.
Asignamos a cada uno un grupo antiguo distinto, con subconjunto G⊆A.
Exigimos w(H)+ε(H)≤u+w(G) para todas las ponderaciones ordenadas.

Entonces el mayor grupo nuevo mide a lo sumo u más el mayor antiguo.
El segundo mayor mide a lo sumo u más el segundo mayor antiguo.
En efecto, reordenar las cotas de una inyección preserva los máximos ordenados.
Los grupos descartados miden a lo sumo u+1, y cualquier grupo antiguo mide al menos uno.
Si hay un solo grupo antiguo, su fila carece de cortes propios.
El resto de los grupos nuevos tiene masa a lo sumo u+1.

Sea c un corte propio antiguo y sea W la masa previa.
Al ordenar los extremos, c pertenece al intervalo [M,W−S] de máximos antiguos M,S.
Las nuevas cotas implican primer corte ≤c+u y último corte ≥c.
Una brecha interior tiene a lo sumo u enteros estrictamente interiores.
La ventana [c,c+u] incluye u+1 enteros.
Así cada corte antiguo encuentra su sucesor.
En rango tres la nueva contracción tiene al menos dos grupos.
Si aún falta rango, se empieza con el ideal vacío.
Los primeros cortes sobre B son compatibles con el ideal simple por las brechas unitarias dobles.
El [lema de pila](OCHO_REGULARES_Y_FONDO.md) concluye la construcción.

## Cálculo exhaustivo

Etiquetamos A por pesos crecientes, conservando los empates.
Al escribir w_i=2+Σ_{j≤i}t_j, las comparaciones requieren coeficientes y constante no negativos.
La [enumeración](dos_extremos_exhaustivo_9.cpp) usa una máscara por grupo.
Para cada comparación contabiliza sus puntos en todos los sufijos de las etiquetas.
El estado (S,q) significa que S ya entró, y q es el centro siguiente.
Ensaya cada posible último punto p∈S y verifica la inyección correspondiente.
Después consulta el estado anterior (S∖{p},p).
Cada aceptación produce un orden concreto; la construcción sólo necesita un orden por sistema.

La enumeración recorre las 84 posibles triples en orden lexicográfico.
Agrega una triple si sus tres parejas siguen disponibles.
Así obtiene exactamente una vez cada sistema de triples con etiquetas de pesos.
Completar las parejas restantes con rectas ordinarias da auténticos espacios lineales.
La posición de las triples mixtas es arbitraria, pues ε ya incorpora sus posibilidades.
La búsqueda puede restringir el último centro a grados internos inferiores o iguales a dos.
Esta restricción afecta la suficiencia de la búsqueda, nunca sus éxitos.
Si todos los grados son ≤2, basta incorporar los pesos en orden creciente.
En ese caso las dos parejas genuinas por centro son los únicos candidatos posibles.
En la fila antigua los puntos de peso mayor al segundo máximo comparten un grupo.
Contiene a lo sumo dos clases; incorporando p quedan a lo sumo tres tales puntos.
Dos grupos nuevos superiores al segundo máximo más u necesitarían cuatro puntos distintos.
La cota para el máximo sigue de que cada grupo suma hasta dos clases previas de peso ≤u.

| Triples internas | Sistemas etiquetados | Sin certificado |
| ---: | ---: | ---: |
| 0 | 1 | 0 |
| 1 | 84 | 0 |
| 2 | 2.730 | 0 |
| 3 | 44.380 | 0 |
| 4 | 391.545 | 0 |
| 5 | 1.915.200 | 0 |
| 6 | 5.130.720 | 0 |

El total es 7.484.660 sistemas. [Registro íntegro](nueve_dispersos_seis.log).
Esto concluye el teorema. □

Compilar el enumerador con C++17 y llamarlo con argumento 6 reproduce la tabla.
Un [segundo ensayo](nueve_dispersos_incidencias.py) generó 150 espacios con fondo y triples mixtas.
Recalculó los coeficientes desde las incidencias y registró 14.322.466 monomios.
[Registro](nueve_dispersos_incidencias.log).

## Siete triples internas

**Extensión.** El teorema también vale con exactamente siete triples internas.

La misma enumeración, con argumento 7, visita 7.236.000 sistemas etiquetados.
Da certificados por dos extremos en 7.234.800 de ellos.
Los 1.200 pendientes aparecen en la [lista exhaustiva](nueve_siete_pendientes.txt).
Esta lista tiene dos tipos de incidencias, que pueden reconocerse directamente mediante sus grados.
En 1.080 sistemas hay dos puntos aislados.
Los otros siete cubren sus veintiuna parejas mediante siete triples.
Corresponde exactamente al [Fano con dos puntos adicionales](FANO_DOS_AISLADOS.md).

En los restantes 120, las etiquetas de pesos van de 0 a 8.
Las únicas clases con grado cuatro son 7 y 8.
Comparten la triple {6,7,8}.
Cada una participa además en tres triples con parejas de {0,…,5}.
Las parejas de cada centro forman un emparejamiento perfecto.
Los emparejamientos son disjuntos, y su unión es un hexágono.
El [enumerador de etiquetas](siete_modulos_liberados.cpp) lee las triples verdaderas de cada sistema.
Ambas incidencias de grado cuatro agotan las ocho parejas posibles en sus respectivos centros.
Por tanto, sus grupos excepcionales están libres de contaminación unitaria.

### Recuperar las unidades de la fila 6

Incorporamos 0,…,6 en orden.
En cada una de estas filas cada grupo excepcional contiene una única clase excepcional.
Puede sumar una unidad del fondo.
Cada salto es a lo sumo el anterior peso incorporado más uno.
Por tanto, cada ventana antigua encuentra corte en cualquier orden verdadero.
Para la primera fila vale el mismo argumento sobre el núcleo simple.
Así podemos prescribir libremente la fila del centro 6.

En aquella fila hay seis grupos excepcionales, cada uno con desplazamiento binario.
Sea D la máscara de los desplazamientos positivos y η su cardinal.
Escribamos |B|=η+α+2k con α∈{0,1}.
Los grupos exclusivamente unitarios tienen tamaños uno o dos.
Si α=1, reservamos un grupo de tamaño uno.
Ordenamos los restantes como k módulos de dos unidades.
Cada módulo contiene un grupo doble o dos individuales.
Los módulos ocuparán una cola final.

En las dos últimas filas, todos los grupos excepcionales están limpios.
Reservamos F=η+α unidades dentro de sus partes principales.
Las repartimos como ⌊F/2⌋ módulos dobles y una unidad opcional.
Los otros k módulos dobles forman sus colas.
Tales particiones siempre existen, porque las partes verdaderas pesan uno o dos.
El único ajuste impar exige un individual, presente por paridad.
Así obtenemos permutaciones independientes de los módulos centrales en ambas filas.
Un módulo doble puede dividirse internamente en dos cortes de unidad.
Cuando esa fila aparece arriba, el verificador incluye ese corte adicional.
Cuando aparece abajo, basta certificar sus bordes exteriores.
Esto cubre simultáneamente todas las particiones unitarias reales.

Para justificar las colas, sea P la longitud total de la antigua parte principal.
La siguiente parte principal suma P+u.
Un antiguo corte P+j, con j≥0, busca primero P+j+u.
Es corte si la cola siguiente corta j.
En caso contrario j es impar, y j−1 es frontera de módulo.
Entonces sirve P+j+u−1, porque u≥2.
La nueva costura cubre directamente j=0.
Los extremos globales no pertenecen a ninguna ventana antigua propia.
Cuando k=0 simplemente faltan las colas.
Por tanto, basta resolver un problema independiente de la cantidad de puntos del fondo.

### Cálculo de las tres últimas filas

El [programa](siete_modulos_liberados.cpp) ensaya ambos órdenes para los centros 7 y 8.
Fija una permutación de la fila central y construye las otras dos por subconjuntos.
Para la fila antigua, agregar una parte exige que el nuevo corte tenga sucesor.
Para la última, se excluye todo corte antiguo prohibido en la brecha recién creada.
Las comparaciones por coeficientes son las de la sección precedente.
En cada brecha (a,b) basta una entre c≤a, b≤c+u o b−a≤u+1.
Se incorporan también las brechas primera y última, con extremos globales.
Aquí los extremos nunca son testigos para un corte propio de la parte principal.
Los anchos y la masa total se comparan dentro de esas tres partes principales.

Obtuvimos una pila efectiva en las 120·64·2=15.360 firmas.
[Certificados](siete_modulos_liberados.cert) y [registro](siete_modulos_liberados.log).
Cada parte queda codificada como dieciséis veces su máscara, más su masa unitaria.
En cada línea figuran sistema, D, α, primer centro entre los dos mayores y tres palabras.
Esto cubre los últimos 120 sistemas y demuestra la extensión. □

Para reproducir, ejecutar el compilado de siete_modulos_liberados.cpp con la lista pendiente como entrada.
La lista se regenera pasando 7 al enumerador de dos extremos.
Su salida estándar mezcla las distintas cantidades de triples; conservar las filas que comienzan por NO 7.

Una [enumeración independiente](../local/rev_nueve_por_extremos.cpp) repitió todos los sistemas hasta siete triples.
Reobtuvo exactamente los mismos 1.200 residuos y comprobó sus incidencias. [Registro](../local/rev_nueve_por_extremos.log).
Un [lector independiente](../local/rev_hexagono_nueve.py) verificó 184.320 ventanas en las 15.360 firmas.
Incluyó las posibles subdivisiones de dobletes. [Registro](../local/rev_hexagono_nueve.log).
Los [ensayos geométricos](siete_modulos_incidencias.py) corroboraron 180 espacios y 21.241.659 monomios.
Incluyeron 419 contaminaciones, 155 dobletes refinados y sesenta colas largas.
[Registro](siete_modulos_incidencias.log).

## Intentos anteriores y límite actual

El criterio de dos extremos, aplicado solo, dejó los 1.200 residuos de siete triples.
En el hexágono fijamos inicialmente los tres últimos centros en orden creciente.
Pusimos todas las unidades al final.
Sólo 1.731 de 7.680 firmas tuvieron comparaciones suficientes. [Registro](siete_ultimas_dos.log).
Una zona única de unidades, ahora interior, cubrió 4.766 firmas. [Registro](siete_centro_doble.log).
Permitir también otro pivote dejó 57.442 firmas completas entre 3.932.160. [Registro](siete_pivote_libre.log).
Estos fracasos motivaron dividir las unidades en módulos reutilizables.
La prueba anterior ya cubre todos esos casos.

Con ocho triples quedan 137.952 etiquetas fuera del criterio de dos extremos.
Con nueve triples quedan 777.240, incluyendo los 73.920 sistemas regulares resueltos.
Estas cifras sólo miden los límites de ese criterio.
La clasificación de nueve excepcionales sobre un fondo arbitrario continúa abierta.
