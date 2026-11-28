# Qué sabemos sobre el corrango tres

[Resumen en español con los principales resultados y sus límites](raiz/RESUMEN_DE_LA_CONTINUACION.md)

La conjetura pide reproducir una lista de cantidades mediante un conjunto de monomios.
Los monomios deben contener todos sus divisores.
Todos los monomios maximales deben tener el mismo grado.

**Dual simple.** En este caso, cada punto del dibujo representa un único elemento.
Existe una construcción con demostración escrita para todos esos dibujos.
Otro argumento verifica que termina el algoritmo original.
Esta segunda demostración incluye dos controles enteros independientes. [Demostraciones](../continuacion-2026-11-27/informe.md)

**Cualquier geometría con hasta nueve clases.**
Cada clase puede contener tantas copias paralelas como se quiera.
Quedó cubierto el caso pendiente de cuatro puntos colineales y cinco exteriores.
Los controles independientes reconstruyeron las incidencias y verificaron 26.208 certificados.
Se cubrieron todos los pesos enteros positivos mediante desigualdades exactas.
[Demostración y archivos reproducibles](local/NUEVE_CON_CUATRO_COLINEALES.md)

**Diez clases con una recta de cinco o más.**
Quedaron cubiertos todos los pesos, también sobre los cinco puntos exteriores.
El certificado general permite puntos adicionales sobre esa recta.
Hasta cinco deben pertenecer a secantes entre puntos exteriores.
El segundo programa verificó 190.602.720 combinaciones de incidencias y órdenes de pesos.
[Demostración y certificado](local/CINCO_ANCLAS_EFECTIVAS.md)

**Diez clases con todas las multiplicidades uno o dos.**
Se permiten todas las incidencias y cualquier cantidad de clases dobles.
Se construyeron 8.032 ideales explícitos para las configuraciones restantes.
Dos verificadores independientes comprobaron los coeficientes grado por grado.
[Demostración y registros](raiz/DIEZ_PESOS_UNO_Y_DOS.md)

**Nuevos puntos genéricos de igual peso.**
El peso común puede ser arbitrario.
El núcleo puede tener hasta tres clases independientes con pesos excepcionales.
Los demás pesos deben ser múltiplos del peso común.
La prueba funciona desde una cantidad suficiente de nuevos puntos genéricos.
[Demostración y registros](hall/PAREDES_PARA_RESIDUOS.md)

**Cuando también crece la cantidad de clases múltiples.**
Sea $K$ la mayor masa de una recta, contando todas las copias.
Una cota explícita garantiza que suficientes puntos unitarios alcanzan, cualquiera sea su incidencia.
Si $K$ permanece acotada, pueden crecer incluso las clases múltiples.
Alcanza que crezcan más lentamente que la raíz cuadrada de la cantidad de unitarios.
[Teorema y controles](raiz/UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md)

**Cualquier geometría inicial con pesos.**
Ahora se pueden elegir todos sus pesos libremente, aunque falten tamaños intermedios.
Después agregamos unidades fuera de todas las rectas existentes, una por una.
A partir de una cantidad explícita, toda ampliación así obtenida cumple Stanley.
La prueba construye monomios prohibidos con hexágonos y verifica cada grado.
Un programa independiente comprobó las cuentas y la pureza en dieciséis núcleos racionales.
La geometría inicial puede seguir sin certificado.
[Demostración, umbral y controles](hall/PANALES_GENERICOS.md)

**Tres clases dobles en cualquier geometría.**
Si tres puntos representan dos copias cada uno, todos los demás pueden ser unitarios.
Quedaron cubiertas todas las incidencias y cualquier cantidad de puntos.
Para la última pareja de tamaños se comprobaron 1.686 y 390 dominios numéricos.
Otro programa verificó individualmente las 201.532 asignaciones de filas de los adelantos.
[Demostración completa y controles](raiz/TRES_DOBLES_MASAS_INTERMEDIAS.md)

**Cuatro clases dobles.**
La segunda masa puede ser hasta cinco o desde 24.
También alcanza cualquier masa si hay 397 puntos unitarios.
Los casos restantes tienen tamaño acotado.
[Masas pequeñas](raiz/CUATRO_DOBLES_MASAS_CORTAS.md) · [Masas grandes](raiz/CUATRO_DOBLES_Y_RECTAS_PURAS.md)

**Agregar puntos a una geometría dada.**
Tomemos una geometría cualquiera con pesos enteros positivos.
Supongamos que aparecen todos los pesos desde dos hasta el mayor.
Agreguemos puntos unitarios fuera de las rectas existentes, uno por uno.
A partir de un umbral calculable, todas esas ampliaciones satisfacen la conjetura.
También se admiten algunos saltos entre los pesos presentes.
[Demostración y revisión independiente](raiz/UNIDADES_EN_POSICION_GENERAL.md)

**Diseños con grupos y perforaciones.**
Algunos diseños tienen varios grupos de igual tamaño.
Se puede quitar un punto elegido libremente de cada grupo.
El centro admite cualquier peso. Todos los demás puntos comparten otro peso.
La prueba cubre todas las supresiones permitidas y cualquier orden admisible.
[Enunciado exacto y controles](geometry/PERFORACION_TOTAL_TRANSVERSAL.md)

**Varios pesos que pueden cambiar por separado.**
En una construcción por pisos, marcamos un camino por cada punto elegido.
Los tamaños recorridos y los cortes entre pisos permiten controlar cada peso.
Dos equipos escribieron programas distintos y reconstruyeron los monomios por grado.
Con varias marcas, encontraron 134 certificados en 170 configuraciones y 162 en otras 220.
La demostración cubre todos los pesos permitidos por cada certificado.
[Prueba y registros](raiz/COSTURAS_EN_UNA_RECTA.md)

**Cómo compartir las cantidades entre varios caminos.**
Cuando dos puntos pesan lo mismo, podemos sumar sus necesidades.
En seis puntos racionales esta suma consigue un certificado que falla contando cada punto individualmente.
Diez puntos dan otro ejemplo con tres pesos diferentes relacionados por una suma.
[Demostraciones y controles](local/COSTURAS_POR_PARTES.md)

**Rayos con un divisor común.**
El centro puede tener cualquier multiplicidad. Los demás puntos comparten otra multiplicidad.
Dividimos cada rayo en grupos de tamaño $d$, una potencia de dos.
Alcanza que cada recta exterior tenga hasta $d+1$ puntos.
Esto vale además cuando el mayor divisor impar de $d$ es hasta quince.
[Construcción](geometry/FRANJAS_POR_MITADES.md) · [Revisión de los anchos impares](hall/FRANJAS_IMPARES_HASTA_QUINCE.md)

**Dónde puede quedar un solo punto de peso distinto.**
Llamemos $W$ a la cantidad de puntos restantes. El tercer rayo es el tercero más largo.
Un posible caso pendiente exige tres rayos con longitudes comparables a la raíz cuadrada de $W$.
La recta más larga que evita el centro también debe tener longitud comparable.
Además, muchas parejas tienen que pertenecer a rectas de esa escala.
La demostración indica cómo calcular las constantes.
[Reducción matemática y ensayos en grillas racionales](geometry/ESCALA_CRITICA.md)

**Rectas largas formadas por puntos de peso uno.**
Pueden tener cualquier longitud si las rectas que tocan puntos múltiples pesan hasta seis.
También se permiten algunas rectas de masa siete.
[Prueba para seis](geometry/FONDO_LIBRE_Y_MASA_SEIS.md) · [Condiciones para siete](hall/UNA_SEPTUPLE_POR_DOBLE.md)

**Todas las rectas de masa hasta seis.**
El peso de una recta cuenta todos sus elementos, incluidas las copias paralelas.
Si ninguna recta supera seis, ya hay una demostración para todas las geometrías.
Pueden crecer tanto la cantidad de puntos como la cantidad de clases dobles.
Dos programas independientes reconstruyeron los ideales y comprobaron sus coeficientes.
[Prueba completa](local/MASA_SEIS_COMPLETA.md)

**Varias rectas pesadas por un punto.**
Cualquier núcleo con masa lineal hasta cinco admite un punto adicional de peso arbitrario.
La construcción también permite muchas rectas pesadas pasando por ese punto.
Cada recta restante debe cumplir las condiciones de la prueba.
[Enunciado y dos controles](raiz/UN_LAPIZ_DE_RECTAS_PESADAS.md)

**Varias multiplicidades en diseños y sus subconjuntos.**
En estos diseños, dos puntos determinan una recta y todas contienen igual cantidad de puntos.
Podemos elegir numerosos puntos con pesos distintos, incluso todos los de una misma recta.
La demostración limita cuántos se ponderan y el exceso acumulado sobre cada recta.
También funciona después de quitar puntos arbitrarios, conservando suficientes puntos del diseño original.
Algunas restricciones verificadas tenían 89 tamaños diferentes de recta.
[Condiciones exactas, prueba y controles](raiz/DISENOS_Y_RESTRICCIONES_FIRMADAS.md)

**Un punto de peso libre con muchos vecinos sobre una recta.**
Si una recta que lo contiene reúne tres séptimos de los demás puntos, alcanza.
Los demás puntos pueden tener cualquier peso común.
Hay ejemplos donde el presupuesto utilizado falla apenas debajo de esa fracción.
La pregunta de Stanley sigue abierta fuera de las familias demostradas.
[Prueba, ejemplos y segunda verificación](geometry/RAYO_DE_TRES_SEPTIMOS.md)

Si sólo dos rectas por ese punto superan cierto tamaño, también hay una cota.
Alcanza una cantidad de puntos proporcional al cuadrado del tamaño restante admitido.
[Demostración y alcance](geometry/TERCER_RAYO_FIJO.md)

**Más casos con un solo punto de peso distinto.**
Llamemos rayo a una recta por ese punto. Ordenemos los rayos por longitud decreciente.
Si el tercero contiene hasta cinco puntos exteriores, cualquier peso del centro funciona.
Dos programas verificaron los tamaños pequeños que quedaban fuera del argumento general.
[Demostración, tablas y controles](geometry/TERCER_RAYO_CINCO.md)

**Una recta con pesos libres y hasta ocho puntos exteriores.**
Cada punto sobre la recta puede tener su propio peso. Los exteriores comparten cualquier peso.
Se admiten todas sus incidencias. Dos programas comprobaron los 817 certificados.
La auditoría reconstruyó todas las posibilidades que la demostración necesitaba cubrir.
[Prueba completa de ocho exteriores](local/OCHO_EXTERIORES_COMUNES.md)

**Cuadrados latinos con muchos pesos distintos.**
En un cuadrado de orden $n$ podemos elegir independientemente $2n+1$ pesos positivos.
Son los de dos familias de puntos y el centro. La tercera familia pesa uno.
La prueba acepta cualquier cuadrado latino, con cualquier cantidad de filas y columnas.
[Demostración y dos controles](local/REDES_LATINAS_PONDERADAS.md)

**Un rayo con cualquier cantidad de puntos nuevos.**
Las rectas nuevas pueden contener hasta cuatro puntos exteriores al rayo.
Dos programas verificaron los 648 perfiles del caso crítico de altura doce.
También se probaron placas completas sobre 85 geometrías concretas.
[Resultado y registros](local/PLACAS_DE_CUATRO_LONGITUDES.md)

**Reemplazos por espacios simples.**
Algunas geometrías con puntos repetidos comparten todos sus conteos con otra geometría sin repeticiones.
Hay un criterio numérico que construye esa segunda geometría.
La auditoría incluyó puntos racionales y rectas de masa doce.
[Prueba y controles](raiz/LEVANTAR_A_UN_ESPACIO_SIMPLE.md)

**Etapa previa de tres puntos dobles.** La primera reducción alcanzó 91 unitarios.
También alcanza que la segunda recta más pesada sume hasta ocho, o desde trece.
Quedan casos con hasta noventa puntos unitarios y segundas masas de nueve a doce.
Los programas reconstruyeron los 96 ideales finales y contaron sus monomios por grado.
Dos algoritmos controlaron las 166 historias de rondas del extremo superior.
[Ideales y registros](raiz/HISTOGRAMAS_DE_TRES_DOBLES.md) · [Prueba para rectas grandes](raiz/CRONOLOGIA_DE_TRES_DOBLES.md)

**Pesos distintos sobre una recta.** Se permiten arbitrariamente muchos pesos independientes en ella.
Para cinco puntos exteriores del mismo peso, bastan siete puntos de ese peso sobre la recta.
La fórmula general vale para cualquier cantidad de exteriores e incidencias entre ellos.
[Demostración y ejemplo de frontera](local/UMBRAL_EN_LA_RECTA.md)

**Ampliaciones certificadas.** Dada cualquier geometría ponderada, podemos agregarle puntos hasta obtener otra con demostración.
Las incidencias y pesos originales se conservan dentro de la ampliación.
Falta recuperar un certificado después de quitar los puntos nuevos.
[Construcción y revisiones](raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md)

**Un punto de peso libre.** Puede tener dos rectas incidentes arbitrariamente grandes.
Las otras rectas incidentes pueden llevar hasta cuatro puntos adicionales.
También alcanza que sólo siete rectas largas eviten el punto.
[Prueba del tercer rayo](geometry/TERCER_RAYO_CUATRO.md) · [Prueba de siete rectas](local/TABLERO_RAYOS_DOS_RONDAS.md)

**Dos puntos dobles.** Cualquier par de puntos puede duplicarse, sobre cualquier geometría.
Todos los restantes conservan peso uno.
La prueba combina conteos sin límite de tamaño con una enumeración finita.
El verificador principal construyó cadenas para los 25.826 perfiles finales.
Una implementación independiente confirmó el resultado con otra enumeración.
[Demostración](local/DOS_CLASES_DOBLES.md) · [Revisión](geometry/REVISION_DOS_DOBLES.md)

**Una decisión para infinitas configuraciones.** Fijamos cuánta masa hay fuera de una recta.
También fijamos el máximo peso individual admitido sobre ella.
Un autómata permite decidir toda esa familia, con cualquier cantidad de puntos en la recta.
La respuesta universal de ese algoritmo sigue pendiente.
[Prueba y controles de sus transiciones](raiz/DECIDIR_CON_MASA_EXTERIOR_FIJA.md)

**Tres o cuatro puntos dobles.** Ahora queda una búsqueda finita para cada cantidad.
La prueba cubre directamente todas las geometrías suficientemente grandes.
Las cotas explícitas permiten identificar los casos residuales.
[Demostración y programas](raiz/REGIMENES_PARA_CLASES_DOBLES.md)

**Cualquier incidencia entre nueve puntos con pesos propios.**
Sus pesos pueden crecer independientemente. Los demás puntos tienen peso uno.
Cada recta que toque alguno de los nueve debe contener hasta tres puntos.
Las rectas que sólo contienen puntos unitarios pueden tener cualquier longitud.
Quedaba el caso de ocho triples entre los nueve. Ya tiene demostración.
Una segunda implementación verificó más de quinientos millones de decoraciones de ese caso.
[Demostración y condiciones](hall/NUEVE_OCHO_TRIPLES_Y_FONDO.md) · [Reproducción](REPRODUCIR_NUEVE_INTERMEDIAS.md)

**Nueve puntos ponderados con nueve triples internas.**
Se permiten pesos independientes sobre los nueve puntos. Los demás tienen peso uno.
Cada recta que toque alguno de los nueve contiene hasta tres puntos.
La demostración cubre todos los patrones de nueve triples entre los puntos ponderados.
Un segundo programa verificó más de mil millones de desigualdades locales.
[Demostración y registros](hall/NUEVE_TRIPLES_NO_REGULARES.md)

**Otras configuraciones de nueve puntos ponderados.** Quedaron probados todos los sistemas con hasta siete triples internas.
También todos los sistemas donde cada uno pertenece a tres triples internas.
Cada recta incidente en alguno de ellos puede contener hasta tres puntos.
La auditoría de los sistemas regulares comprobó 37.847.040 decoraciones.
[Familias dispersas](hall/NUEVE_CON_POCAS_TRIPLES.md) · [Familias regulares](hall/NUEVE_REGULARES_Y_FONDO.md)

**Nueve multiplicidades independientes.** La prueba cubre nueve puntos con diez o más triples internas.
Ninguna recta por ellos puede contener más de tres puntos.
Las demás clases son unitarias.
El cálculo independiente verificó 9.354.240 decoraciones para diez triples internas.
También revisó todas las configuraciones con once y doce.
[Prueba, certificados y controles](hall/NUEVE_CON_DIEZ_TRIPLES.md)

**Bloques repetibles.** Varias configuraciones ponderadas pueden compartir todos sus puntos unitarios.
Los puntos ponderados de diferentes bloques deben unirse por rectas ordinarias.
La construcción permite cualquier cantidad de bloques compatibles.
[Hipótesis y prueba](raiz/COMPONENTES_CON_FONDO_COMUN.md)

**Quintuplicar un punto cualquiera.** Vale para cualquier geometría, con los demás puntos unitarios.
La prueba escrita redujo el problema a dos histogramas.
Un verificador independiente recorrió 1.275.949 particiones con aritmética entera.
Ambos resultados finales admiten las cadenas requeridas.
Uno de ellos también se construyó explícitamente con 45 puntos exteriores.
[Demostración, realización y registros](geometry/UNA_CLASE_QUINTUPLE.md)

**Ocho puntos repetidos de manera independiente.** Los demás puntos tienen peso uno.
  Cada recta que toca alguno de los ocho tiene hasta tres puntos.
  Podemos elegir libremente las ocho cantidades, aunque sus valores sean muy distintos.
  El caso más difícil exigió 13.440 certificados. Dos programas independientes comprobaron todos.
  [Demostración y registros](raiz/OCHO_PESOS_Y_FONDO.md)

**Todos los pesos libres en una familia ilimitada.** Cada recta tiene hasta tres puntos.
Cada punto puede aparecer en dos rectas de tres puntos.
Entonces podemos repetir cada punto tantas veces como queramos, independientemente.
La demostración compara dos agrupamientos sucesivos de los mismos puntos.
Dos implementaciones reconstruyeron 4.789 inserciones o filas en 450 espacios.
[Prueba y registros](raiz/DOS_GRUPOS_EXTREMOS.md)

**Cuadruplicar un punto cualquiera.** Elegimos cualquier dibujo y repetimos cuatro veces un punto.
Los demás pueden compartir cualquier peso si multiplicamos todos los pesos por igual.
Dos búsquedas distintas comprobaron los 18 perfiles que quedaron tras las desigualdades.
Otra prueba cubre cualquier cantidad fija de repeticiones con suficientes puntos exteriores.
Para diez repeticiones, por ejemplo, esa prueba alcanza con 25.600 puntos exteriores unitarios.
[Prueba para cuatro](geometry/UNA_CLASE_CUADRUPLE.md) · [Cota general](geometry/UN_PESO_Y_MUCHOS_PUNTOS.md)

**Hasta siete puntos por recta exterior.** Un punto elegido puede representar cualquier cantidad de elementos.
Las rectas que pasan por ese punto pueden ser arbitrariamente grandes.
Dos programas distintos verificaron todos los perfiles necesarios.
El segundo ejecutó el algoritmo en 9.553.394 perfiles después de los filtros.
[Prueba y registros](hall/SIETE_EXTERIORES.md)

**Varios pesos sobre una recta.** Los puntos exteriores pueden tener peso uno.
Desde cada punto con peso libre puede salir una secante con muchos exteriores.
Las demás secantes por ese punto pueden llevar hasta dos exteriores.
La prueba también precisa cuándo se permiten otros pesos de fondo.
[Prueba y reconstrucción de los ideales](raiz/PESOS_EN_RECTA_CON_SECANTES.md)

**Repetir un punto cualquier cantidad de veces.** Elegimos un punto y miramos las rectas exteriores.
Son las rectas que evitan ese punto. Contamos aquellas que contienen al menos tres puntos.
Si cubren hasta 21 puntos en total, la construcción funciona.
También funciona con hasta cinco rectas así, de cualquier tamaño.
Podemos agregar otros puntos que sólo pertenezcan a rectas exteriores de dos puntos.
Dos programas independientes agotaron los perfiles necesarios en ambos casos.
[Demostraciones y registros](raiz/TABLERO_DE_RAYOS.md) · [Prueba para cinco rectas](local/TABLERO_RAYOS_DOS_RONDAS.md)

El límite de 21 puntos también funciona contando únicamente rectas exteriores con cuatro puntos o más.
Las triples restantes se recuperan durante la construcción.
[Demostración de la reinserción](geometry/RESTAURAR_SECANTES.md)

**Triplicar un punto cualquiera.** También vale para cualquier dibujo, sin limitar las rectas.
La prueba controla el nivel donde podía agotarse el algoritmo.
Se reconstruyeron 382 pilas. Otra implementación examinó 120 espacios.
[Prueba y registros](geometry/UNA_CLASE_TRIPLE.md)

**Duplicar un punto cualquiera.** Podemos elegir cualquier dibujo y duplicar uno de sus puntos.
La conjetura sigue valiendo, sin condiciones sobre cuántas rectas haya ni cómo se crucen.
También podemos multiplicar todos los pesos por un mismo número.
La demostración es analítica. Un programa independiente reconstruyó el resultado en 414 ejemplos.
[Demostración y registros](raiz/UNA_CLASE_DOBLE.md)

**Puntos repetidos.** El peso de un punto indica cuántos elementos representa.
Varias familias permiten pesos arbitrariamente grandes.
Por ejemplo, una recta puede contener todos salvo cuatro puntos.
En esa familia todos los pesos pueden elegirse independientemente.
[Demostración y controles](local/CUATRO_EXTERIORES.md)

También se admiten dos pesos cualesquiera cuando las rectas mixtas contienen hasta tres puntos.
La cantidad total de puntos puede ser arbitraria. [Demostración por cajas](hall/DOS_PESOS_MIXTAS.md)

Un plano concreto tiene trece puntos. Ocho ya admiten pesos independientes.
Los otros cinco comparten un peso arbitrario.
Dos programas verificaron la cobertura de las 83.160 posibilidades esenciales.
[Prueba y archivos de control](geometry/PG3_EXCEPCIONALES.md)

También podemos cambiar libremente el peso de un punto elegido.
Alcanza que cada recta que lo evita contenga hasta seis puntos.
Las rectas que lo atraviesan pueden tener cualquier longitud.
Dos métodos de cálculo verificaron todos los tamaños necesarios.
[Prueba para seis y controles independientes](geometry/SEIS_EXTERIORES.md)

También puede haber una recta exterior arbitrariamente larga entre las restantes de hasta cinco.
Se controlaron 22.145 combinaciones de tamaños y 45 configuraciones geométricas.
[Prueba y verificador independiente](raiz/EXCEPCION_CINCO.md)

Otra familia admite pesos independientes en todos sus puntos.
Cada triple exterior pasa por uno de dos centros. Su recta común puede crecer.
Los nuevos puntos sobre esa recta sólo generan pares ordinarios con los exteriores.
El grafo resultante puede tener muchos caminos y ciclos.
[Prueba constructiva](local/CICLOS_DE_DOS_CENTROS.md)

Hay otra familia donde cada punto puede representar cualquier cantidad de elementos.
Alcanza que sólo cinco rectas, como máximo, contengan tres puntos o más.
Cada una puede contener tantos puntos como se quiera.
La prueba contempla rectas concurrentes e intersecciones ausentes.
Dos programas independientes calcularon los conjuntos de monomios. [Demostración para cinco](raiz/HASTA_CINCO_RECTAS.md)

Otra prueba admite cualquier número de rectas largas que pasen por un punto.
También admite una recta larga adicional que cruce ese grupo.
Cada punto puede tener un peso distinto. [Prueba del lápiz y la transversal](raiz/LAPIZ_TRANSVERSAL.md)

También se admiten todos los pesos cuando dos rectas contienen todos los puntos salvo uno.
La nueva construcción incorpora simultáneamente los puntos unidos por cada recta que atraviesa ese exterior.
[Demostración y controles independientes](raiz/DOS_RECTAS_COMPLETO.md)

Cuando cada recta contiene hasta tres puntos, cuatro clases pueden tener pesos arbitrarios.
Las demás comparten un peso. Puede haber cualquier cantidad de puntos.
Dos programas independientes verificaron los 177.000 perfiles de la demostración.
Un tercer control reconstruyó más de seis millones de monomios. [Prueba completa](raiz/CUATRO_EXCEPCIONES.md)

También se admiten arbitrariamente muchas excepciones, si ninguna triple contiene tres excepciones.
Para cada excepción alcanzan seis puntos del peso común, más seis puntos adicionales en total.
La demostración permite pesos excepcionales tanto mayores como menores. [Construcción](raiz/FONDO_ABUNDANTE.md)

También quedó resuelta una familia sin límites sobre puntos ni pesos.
Elegí tres centros que no estén en una misma recta.
Cada recta con tres puntos debe contener un centro y dos exteriores.
Las demás rectas deben tener sólo dos puntos.
Cada punto admite cualquier multiplicidad, independiente de las demás.
La demostración ordena los puntos mediante ciclos. El argumento funciona para todo tamaño.
Una implementación reconstruyó más de un millón de monomios.
Otra revisó 832 configuraciones del argumento con código propio.
[Demostración completa](local/TRES_CENTROS_UNIVERSAL.md) · [Control independiente](geometry/rev_universal_tres.log)

En otra familia, cada recta tiene como máximo tres puntos.
Podés darle cualquier peso a un punto y repartir otros dos pesos entre los demás.
Las cantidades de puntos y rectas son libres. [Demostración y controles](hall/FRONTERA_LIBRE_DOS_COLORES.md)

También hay un resultado con tres pesos y cualquier cantidad de puntos.
Cada recta larga debe ser triple, con tres pesos iguales o tres diferentes.
La prueba permite combinar ambas clases de rectas. [Demostración](hall/TRIPLES_HOMOGENEAS_O_ARCOIRIS.md)

Otro resultado permite tres multiplicidades y cualquier cantidad de puntos.
Cada recta con pesos distintos debe tener tres puntos y usar solamente dos pesos.
La demostración también contempla algunas configuraciones que reúnen los tres pesos en una recta.
[Hipótesis completas](hall/TRES_COLORES.md)

**Un intento que quedó descartado.** La primera investigación propuso usar siempre pilas con dominancia.
Una configuración de diez puntos impide esa construcción.
Dos programas recorren las decisiones posibles y obtienen el mismo fallo.
El ejemplo refuta esa conjetura auxiliar. La pregunta de Stanley sigue abierta.
[Prueba y registros](raiz/OBSTRUCCION_DOMINANCIA.md)

Otra propuesta permitía tres direcciones y fijaba el orden de borrado.
También falla. Cuatro puntos tendrían que usar cuatro ejes diferentes.
Hay una prueba escrita sin computadora. [Demostración](local/PALOMAR_CONJETURA_C.md)

**Dos configuraciones que se juntan.** Pueden compartir todos los puntos de una recta.
Cada punto conserva su peso individual.
El método exige certificados compatibles y rectas ordinarias entre ambos lados.
Dos programas comprobaron las fórmulas sobre espacios construidos por separado.
[Demostración y alcance](raiz/UNIR_IDEALES.md)

Otra construcción permite hasta tres conjuntos con un mismo núcleo.
El documento explica qué propiedades necesitan los certificados locales.
[Prueba y controles](hall/NUCLEO_COMUN_DE_TRES_BRAZOS.md)

En ciertos diseños regulares, todos los puntos de una recta admiten pesos distintos.
Los puntos restantes comparten un peso.
[Familia cubierta](geometry/RECTA_LIBRE_TRANSVERSAL.md)

**Cinco pesos distintos del fondo.** Los cinco puntos pueden formar triples entre sí.
La prueba necesita suficientes puntos comunes y limita cuántas parejas comunes usa cada especial.
Dos programas verificaron las 150 posibilidades de la enumeración.
También se comprobaron 150 espacios con incidencias concretas.
[Condiciones, demostración y registros](raiz/CINCO_CON_RESERVA.md)

**Qué falta.** El caso general permite combinar cualquier geometría con cualquier lista de pesos.
Falta demostrar que todas esas combinaciones admiten el conjunto de monomios requerido.
Tampoco se encontró una matroide que refute la conjetura de Stanley.

**Qué control tienen los resultados.** Algunas demostraciones sólo necesitan razonamiento matemático.
Otras dependen de enumeraciones finitas exhaustivas.
Los archivos distinguen ambos casos y permiten repetir sus controles.
Instancias distintas de IA revisaron resultados y escribieron programas propios.
Todavía falta revisión matemática humana.
