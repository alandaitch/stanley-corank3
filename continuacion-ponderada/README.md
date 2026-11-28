# Continuación sobre clases paralelas

[Resumen para público general](ESTADO.md) · [Intentos descartados](INTENTOS.md)

Una clase paralela agrupa elementos equivalentes de la matroide dual.
Su peso cuenta cuántos elementos contiene.
Una recta puede reunir varias clases.
El objetivo permite cualquier incidencia y cualquier combinación de pesos.

La Conjetura B original queda refutada en una configuración de diez puntos.
La conjetura de Stanley sigue abierta para los pesos generales. [Prueba y recuentos](raiz/OBSTRUCCION_DOMINANCIA.md)

La Conjetura C también queda refutada en un orden prescrito.
Nueve puntos admiten una prueba sin computadora. Otra configuración pesa sólo 22.
Una rejilla también descarta borrar siempre el punto más pesado.
[Prueba por cuatro ejes](local/PALOMAR_CONJETURA_C.md) · [Ejemplo de peso 22](raiz/C_NUEVE.md) · [Rejillas racionales](raiz/REJILLA_DIRECCIONES.md)

Once pilas diferentes cubren todo el orden de pesos estudiado sobre trece puntos.
El certificado comprueba 384 combinaciones mediante aritmética entera. [Prueba de cobertura](geometry/CONO_PG13.md)

## Familias con demostración


- **Hasta tres clases dobles, con todas las demás unitarias**, quedan completamente cubiertas.
  [Las dos últimas masas](raiz/TRES_DOBLES_MASAS_INTERMEDIAS.md) · [Caso de dos dobles](local/DOS_CLASES_DOBLES.md)
- Con cuatro dobles bastan 397 unitarios, o una segunda masa hasta cinco o desde 24.
  [Masas hasta cinco](raiz/CUATRO_DOBLES_MASAS_CORTAS.md)
  [Cotas y doble enumeración](raiz/CUATRO_DOBLES_Y_RECTAS_PURAS.md)
- Una recta con cinco exteriores admite infinitas clases con pesos independientes.
  Hasta cuatro puntos de la recta pueden intervenir en secantes entre exteriores.
  [Prueba y certificados](local/CINCO_EXTERIORES_Y_CUATRO_ANCLAS.md)
- **Hasta nueve clases en toda la simplificación** admiten cualquier incidencia y pesos positivos independientes.
  [Clasificación y corolario](local/NUEVE_CON_CUATRO_COLINEALES.md)
- También pueden crecer simultáneamente las clases múltiples y las masas de recta.
  Con $t$ puntos antiguos, masa máxima $K$ y $r$ unidades restantes hay una cota explícita.
  Alcanza $r\ge2^{20}(t+1)(t+K^2)K^3$, sin restringir las incidencias.
  [Teorema uniforme](raiz/UMBRAL_UNIFORME_PARA_MUCHOS_PESOS.md)
  · [Fondo simple](hall/PISOS_INTACTOS.md) · [Rectas mixtas](geometry/PANALES_CON_RECTAS_MIXTAS.md)
- Todo núcleo ponderado admite suficientes puntos unitarios genéricos, incluso con pesos ausentes.
  Una construcción de monomios mediante hexágonos da un umbral explícito.
  [Prueba para pesos arbitrarios](hall/PANALES_GENERICOS.md)
- Con tres dobles, ahora basta una segunda masa desde once, hasta ocho, o $V\ge62$.
  Allí $V$ cuenta las clases unitarias. El resultado completo aparece arriba.
  [Cobertura mediante intervalos](raiz/SUBDIVISION_DE_DEMANDAS.md)
- Cualquier núcleo con los pesos $2,3,\ldots,M$ presentes admite suficientes unidades genéricas.
  El umbral es calculable. También se admiten algunos pesos ausentes.
  [Teorema y controles](raiz/UNIDADES_EN_POSICION_GENERAL.md)
- En un diseño transversal $TD(d+1,Q)$ con $d\mid Q$ podemos perforar cada grupo.
  Cada grupo admite hasta una supresión arbitraria. Se permiten dos pesos independientes.
  [Construcción y dos controles](geometry/PERFORACION_TOTAL_TRANSVERSAL.md)
- En redes latinas también pueden variar algunos pesos del tercer rayo.
  Hay otra construcción cuando dos unidades exteriores cubren todas las parejas especiales.
  [Símbolos especiales](local/SIMBOLOS_ESPECIALES_EN_REDES.md) · [Dos unidades exteriores](hall/DOS_UNIDADES_Y_ANCLAS.md)

- En cualquier cuadrado latino se admiten pesos independientes en dos rayos y el centro.
  El tercero tiene peso común, bajo la divisibilidad indicada en la prueba.
  [Redes latinas ponderadas](local/REDES_LATINAS_PONDERADAS.md)
- Se pueden devolver arbitrariamente muchos puntos a un rayo usando placas rectangulares.
  Si cada secante nueva contiene hasta cuatro puntos del exterior, existe una placa.
  También se admiten espesores distintos bajo condiciones explícitas sobre sus cortes.
  [Placas](local/PLACAS_DE_CUATRO_LONGITUDES.md) · [Espesores](local/RESTAURACION_CON_ESPESORES.md)
- Las franjas con suficientes rectas ordinarias admiten distintos anchos.
  Los diagramas plegados también cubren perforaciones sobre gráficas de Frobenius.
  [Presupuesto](hall/FRANJAS_CON_RECTAS_ORDINARIAS.md) · [Tandas](hall/TANDAS_REDONDEADAS.md) · [Techos](geometry/TECHOS_ENTRE_RAYOS.md)
- Se admiten numerosas clases con pesos independientes sobre una recta y fuera de ella.
  [Criterios para sus emparejamientos](hall/RECTA_Y_ANCLAS_EXTERIORES.md)
- Un criterio construye un espacio simple con el mismo vector que otro ponderado.
  Hay ejemplos racionales con rectas de masa doce.
  [Presupuesto de pares](raiz/LEVANTAR_A_UN_ESPACIO_SIMPLE.md) · [Ampliaciones](hall/AMPLIAR_CON_GRILLAS.md)
- Algunas construcciones permiten cortar un rectángulo entre dos núcleos.
  Otra decide si todas las placas de anchura y secantes acotadas existen.
  [Tres cilindros](local/TRES_CILINDROS_CON_CRUCES.md) · [Decisión rectangular](local/DECISION_RECTANGULAR_UNIFORME.md)

- Los rayos pueden tener cualquier divisor común cuya parte impar sea hasta quince.
  Las exteriores pueden medir hasta ese divisor más uno.
  También hay una prueba para ciertos rayos sin divisor común.
  [Residuos, diagramas y auditoría](hall/FRANJAS_IMPARES_HASTA_QUINCE.md) · [Anchos variables](geometry/FRANJAS_DE_ANCHOS_VARIABLES.md)
- Dos listas que cortan las rectas largas en intervalos admiten un criterio por alturas.
  También se admiten contactos entre tres grupos de puntos bajo condiciones sobre sus extremos.
  [Dos listas](hall/DOS_LISTAS_POR_ALTURAS.md) · [Tres grupos](hall/CONTACTOS_ENTRE_TRES_BRAZOS.md)
- Las marcas con igual peso pueden compartir las cantidades pedidas.
  También hay cancelaciones exactas para tres pesos distintos relacionados por una suma.
  [Prueba, dos separaciones racionales y cálculo por determinantes](local/COSTURAS_POR_PARTES.md)
- Una pila simple con caminos de casillas certificados admite varios pesos independientes.
  El criterio controla las partes visitadas y los cortes entre pisos consecutivos.
  [Prueba y controles independientes](raiz/COSTURAS_EN_UNA_RECTA.md)
- Un centro arbitrario admite ciertos rayos de tamaños divisibles por un entero $d$.
  Las exteriores miden hasta $d+1$. Para $d$ potencia de dos alcanza esa hipótesis.
  Para otros $d$ sirve una condición adicional sobre las cantidades de rectas.
  [Construcción recursiva y ensayos](geometry/FRANJAS_POR_MITADES.md)
- Se puede devolver una parte de un rayo mediante dos cilindros compatibles.
  En grillas racionales existe un criterio exacto para la placa de dos columnas.
  [Teorema de los cilindros](local/CILINDRO_DE_UN_RAYO.md) · [Clasificación completa de las placas](hall/RECTANGULO_DE_DOS_COLUMNAS.md)
- Si hay un solo peso excepcional, todo caso pendiente tiene longitudes del orden de $\sqrt W$.
  Aquí $W$ cuenta los otros puntos. La reducción incluye cotas absolutas en ambos sentidos.
  [Prueba, densidad necesaria y auditoría](geometry/ESCALA_CRITICA.md)
- La cota seis sólo hace falta sobre rectas que contienen algún punto con multiplicidad.
  Incluso se permiten ciertas rectas de masa siete y rectas exclusivamente unitarias arbitrarias.
  [Masa seis con fondo libre](geometry/FONDO_LIBRE_Y_MASA_SEIS.md) · [Una séptuple por doble](hall/UNA_SEPTUPLE_POR_DOBLE.md)
  · [Varios tamaños con reservas](hall/VARIOS_TAMANOS_EXCESIVOS.md)
- **Toda geometría de rango tres con masa lineal máxima seis** tiene un ideal puro dual.
  Las multiplicidades y las incidencias son arbitrarias dentro de esa cota.
  [Masa cinco](hall/MASA_LINEAL_CINCO.md) · [Masa seis y fondo homogéneo](local/MASA_SEIS_COMPLETA.md)
- Una clase de peso libre puede agregarse a cualquier núcleo de masa lineal hasta cinco.
  También se permiten varias rectas arbitrariamente pesadas por un mismo punto.
  [Hipótesis, construcción y controles](raiz/UN_LAPIZ_DE_RECTAS_PESADAS.md)
- Un núcleo certificado admite arbitrariamente muchos puntos con pesos independientes y conexiones mediante unitarios.
  [Cantidad de unitarios necesaria y demostración](hall/ANCLAS_CON_UNA_UNIDAD.md)
- Los diseños de pares y muchas de sus restricciones admiten pesos diferentes simultáneamente.
  El soporte ponderado puede incluir rectas completas.
  Hay cotas sobre cuántos puntos pesan más y cuánto exceso recibe cada recta.
  El subconjunto retenido puede elegirse arbitrariamente bajo el umbral de cardinalidad.
  [Criterio general, diseños y restricciones](raiz/DISENOS_Y_RESTRICCIONES_FIRMADAS.md)
- Un segundo grupo de centros colineales admite emparejamientos exteriores ilimitados.
  [Condiciones sobre los grupos restantes](local/RECTA_CON_LISTA_Y_PAREJAS.md)
- También sirven ciertos tableros cuyas longitudes iniciales corresponden a rayos ficticios.
  [Identidad de los tableros y dos verificaciones](geometry/TABLEROS_VIRTUALES_DE_RAYOS.md)
- Un centro tiene peso arbitrario si una recta incidente reúne tres séptimos de los demás puntos.
  Los demás puntos comparten una multiplicidad. Ninguna recta tiene longitud acotada.
  [Prueba, fracción exacta y ejemplos de frontera](geometry/RAYO_DE_TRES_SEPTIMOS.md)
- Un centro con peso libre admite cualquier geometría cuyo tercer rayo tenga hasta cinco exteriores.
  También se permiten terceros rayos arbitrarios bajo condiciones sobre las demás rectas.
  [Tercer rayo hasta cinco](geometry/TERCER_RAYO_CINCO.md) · [Longitudes separadas](geometry/LONGITUDES_EXTERIORES_SEPARADAS.md)
- Las cadenas con filas asignadas se caracterizan por capacidades y emparejamientos entre intervalos.
  [Criterio exacto y controles exhaustivos](local/PLANTILLAS_CON_PREFIJOS_SATURADOS.md)
- Si el tercer rayo contiene hasta $g$ exteriores, alcanza tener $W≥C(g+1)^2$ exteriores.
  La constante es absoluta y efectiva. Las dos mayores rectas por el centro quedan libres.
  [Construcción, cota cuadrática y controles](geometry/TERCER_RAYO_FIJO.md)
- En ciertos diseños transversales incompletos se permiten varias capas de pesos distintos.
  [Hipótesis completas y construcción](geometry/CAPAS_TRANSVERSALES.md)
- Hasta ocho puntos de peso común pueden quedar fuera de una recta.
  Cada clase sobre ella lleva cualquier peso positivo independiente. Las incidencias son arbitrarias.
  [Hasta siete](local/SEIS_EXTERIORES_COMUNES.md) · [Hasta ocho](local/OCHO_EXTERIORES_COMUNES.md)
- Tres clases dobles admiten segunda masa hasta ocho, o desde trece.
  También bastan 91 unitarios, sin condiciones sobre las rectas.
  Se verificaron directamente 96 ideales finales.
  [Histogramas y pruebas](raiz/HISTOGRAMAS_DE_TRES_DOBLES.md) · [Conteo de rondas](raiz/CRONOLOGIA_DE_TRES_DOBLES.md)
  En la etapa anterior alcanzaban 110 unitarios o una segunda recta de masa 14.
  En esta segunda condición también se admiten masas mayores.
  Para $t$ dobles cualesquiera alcanza una segunda recta de masa $16t+2$ o mayor.
  [Cota analítica](raiz/COTA_POR_NUMERO_DE_DOBLES.md) · [Reducción finita](raiz/TRES_DOBLES_REDUCCION.md) · [Mejora por prefijos](raiz/PREFIJOS_Y_PARES_TRES_DOBLES.md) · [Grados en tres rectas](raiz/GRADOS_EN_TRES_RECTAS.md)
- Una recta admite arbitrariamente muchos pesos independientes, con suficientes puntos de peso común.
  Para $k≥3$ exteriores de peso común bastan $1+\binom{k-1}2$ puntos comunes sobre la recta.
  Con pocos pesos independientes hay también una cota lineal en $k$.
  [Tablero y cotas](raiz/PARTES_DISTINGUIDAS_EN_RECTA.md) · [Umbral óptimo del tablero](local/UMBRAL_EN_LA_RECTA.md)
- Toda geometría ponderada es restricción de una ampliación con certificado.
  Las incidencias y los pesos originales se recuperan al quitar los puntos añadidos.
  [Construcción explícita y límites](raiz/EXTENSION_DE_CUALQUIER_GEOMETRIA.md)
- Un peso arbitrario funciona cuando el tercer mayor rayo tiene hasta cuatro puntos exteriores.
  También funciona si hasta siete rectas de al menos tres puntos evitan el centro.
  [Tercer rayo](geometry/TERCER_RAYO_CUATRO.md) · [Siete rectas](local/TABLERO_RAYOS_DOS_RONDAS.md)
- **Dos puntos dobles cualesquiera** admiten un ideal puro sobre cualquier geometría de rango tres.
  Las demás clases tienen peso uno. También se admite dilatación común.
  [Demostración](local/DOS_CLASES_DOBLES.md) · [Enumeración independiente](geometry/REVISION_DOS_DOBLES.md)
- Fijadas la masa exterior y una cota puntual sobre una recta, toda la familia es decidible.
  Puede haber arbitrariamente muchos puntos sobre esa recta.
  [Decisor por sombras y alcance](raiz/DECIDIR_CON_MASA_EXTERIOR_FIJA.md)
- Para tres o cuatro clases dobles quedan finitos casos efectivos.
  La geometría puede tener rectas de cualquier longitud.
  También se cubren dos rangos para cualquier cantidad de clases dobles.
  [Cotas, demostración y controles](raiz/REGIMENES_PARA_CLASES_DOBLES.md)
- **Nueve puntos con pesos independientes** admiten todas las incidencias entre ellos.
  Cada recta que toque uno debe contener hasta tres puntos. Los demás son unitarios.
  Las rectas exclusivamente unitarias tienen longitud libre.
  [Demostración del último caso y del conjunto](hall/NUEVE_OCHO_TRIPLES_Y_FONDO.md)
- Nueve pesos independientes también funcionan con exactamente nueve triples internas.
  Cada recta incidente en ellos contiene hasta tres puntos. Los demás puntos son unitarios.
  [Prueba, certificados y alcance](hall/NUEVE_TRIPLES_NO_REGULARES.md)
- Nueve pesos independientes también funcionan con hasta siete triples internas.
  Además funcionan cuando cada punto ponderado pertenece a exactamente tres triples internas.
  Las rectas incidentes en ellos tienen hasta tres puntos. Los restantes son unitarios.
  [Hasta siete triples](hall/NUEVE_CON_POCAS_TRIPLES.md) · [Regulares](hall/NUEVE_REGULARES_Y_FONDO.md)
  · [Reproducir ambas verificaciones](REPRODUCIR_NUEVE.md)
- Nueve pesos independientes funcionan cuando forman al menos diez triples internas.
  Cada recta incidente en alguno de esos puntos puede contener hasta tres puntos.
  El fondo unitario puede tener rectas de cualquier tamaño.
  [Prueba y verificaciones exhaustivas](hall/NUEVE_CON_DIEZ_TRIPLES.md)
- Se pueden concatenar arbitrariamente muchos bloques excepcionales sobre el mismo fondo unitario.
  Entre bloques, cada pareja excepcional determina una recta ordinaria.
  [Condiciones de los bloques y prueba](raiz/COMPONENTES_CON_FONDO_COMUN.md)

- **Quintuplicar un punto cualquiera** funciona sin restricciones de incidencia.
  Dos cálculos exactos llegaron a los mismos dos histogramas finales.
  Uno se realiza sobre el cuerpo de siete elementos.
  [Demostración, programas y registros](geometry/UNA_CLASE_QUINTUPLE.md)
- Un centro admite cualquier multiplicidad si una recta exterior contiene todos salvo diez puntos exteriores.
  [Reducción y dos verificaciones](local/PROLONGAR_MAXIMA.md)
- Se admiten pesos independientes en varias rectas designadas sobre un mismo fondo.
  Puede haber triples adicionales con dos puntos del fondo y una clase ponderada.
  [Bloques de rectas](local/BLOQUES_DE_RECTAS_PRIVADAS.md) · [Con un centro adicional](local/BLOQUES_CON_CENTRO.md)
- También hay construcciones para varias rectas completas en diseños Steiner.
  [Condiciones de incidencia y peso](hall/RECTAS_DISJUNTAS_EN_DISENOS.md)

- **Ocho clases de pesos arbitrarios sobre un fondo unitario ilimitado.**
  Cada recta que toca una clase excepcional tiene hasta tres puntos.
  Las demás rectas pueden tener cualquier longitud.
  [Demostración completa, certificados y revisiones](raiz/OCHO_PESOS_Y_FONDO.md)

- **Pesos libres sin límite de cantidad.** Las rectas tienen hasta tres puntos.
  Cada punto puede pertenecer a dos triples. Esto incluye todo grafo cúbico simple.
  También se admiten hasta seis clases excepcionales y un fondo unitario con incidencias más generales.
  [Prueba por los extremos y controles](raiz/DOS_GRUPOS_EXTREMOS.md)

- **Cuadruplicar un punto cualquiera** funciona sin restricciones sobre las incidencias.
  Dos enumeraciones independientes cerraron los 18 perfiles finales. [Prueba y registros](geometry/UNA_CLASE_CUADRUPLE.md)
- Para cada multiplicidad entera $a$, quedan sólo finitas geometrías con una clase de ese peso.
  Alcanza tener $256a^2$ puntos exteriores unitarios. [Prueba y revisión independiente](geometry/UN_PESO_Y_MUCHOS_PUNTOS.md)

- Siete puntos por recta exterior permiten cualquier multiplicidad en el punto elegido.
  Las rectas incidentes en él pueden tener cualquier tamaño.
  [Demostración y dos enumeraciones exhaustivas](hall/SIETE_EXTERIORES.md)
- Una recta completa admite pesos libres con fondo unitario y una secante exterior grande por centro.
  También se permiten secantes con dos puntos exteriores y rectas exteriores arbitrarias.
  El criterio incluye fondos mayores y pesos ligeros.
  [Prueba y controles](raiz/PESOS_EN_RECTA_CON_SECANTES.md)
- Al recuperar puntos exteriores, las triples pueden tocar cualquier cantidad de puntos recuperados.
  Basta estudiar hasta 21 puntos sobre las rectas exteriores de tamaño cuatro o mayor.
  Otra familia permite concurrencias exteriores dobles fuera de una recta máxima.
  [Reinserción](geometry/RESTAURAR_SECANTES.md) · [Prueba de dos rondas](local/RAYOS_CON_CONCURRENCIAS_DOBLES.md)
- En diseños Steiner se admiten pesos excepcionales sobre una recta completa y puntos exteriores adicionales.
  [Hipótesis y prueba](hall/RECTA_Y_EXTERIORES_EN_DISENOS.md)
- Reasignar puntos del mismo peso permite realizar incidencias mediante bosques o componentes con un ciclo.
  [Criterios y controles](local/DESPEGAR_INCIDENCIAS.md)

- **Un peso central arbitrario.** Alcanza que todas las rectas exteriores largas juntas cubran hasta 21 puntos.
  También alcanza tener hasta cinco de esas rectas, con cualquier cantidad de puntos.
  Otro criterio compara el tamaño del núcleo con la mayor longitud exterior.
  [Construcción y enumeraciones](raiz/TABLERO_DE_RAYOS.md) · [Reducción por cantidad de rectas](local/TABLERO_RAYOS_DOS_RONDAS.md)
- Dos familias pueden tener pesos internos arbitrarios cuando sus pares activos forman un grafo de Ferrers.
  [Demostración, ejemplo racional y controles](local/FERRERS.md)

- **Triplicar un punto cualquiera** también funciona sin restricciones de incidencia.
  Los demás pesos son iguales. [Prueba y controles](geometry/UNA_CLASE_TRIPLE.md)
- En cualquier diseño Steiner de pares, una colección sin tres puntos colineales admite pesos independientes.
  Los demás puntos comparten un peso. [Demostración y controles](hall/DISENOS_Y_CAPS.md)

- **Toda geometría con una clase doble.** Un punto cualquiera pesa el doble que los demás.
  Las incidencias y los tamaños de todas las rectas son libres.
  [Prueba analítica y controles independientes](raiz/UNA_CLASE_DOBLE.md)

- Cinco pesos excepcionales admiten triples entre sí sobre un fondo común suficientemente amplio.
  Hay cotas explícitas sobre las triples que involucran clases comunes. [Prueba y 150 certificados](raiz/CINCO_CON_RESERVA.md)

- Dos configuraciones ponderadas pueden compartir una recta completa.
  Las rectas cruzadas son ordinarias y los certificados deben satisfacer las proyecciones indicadas.
  También se pueden unir bloques disjuntos con órdenes independientes. [Construcción](raiz/UNIR_IDEALES.md)
- Hasta tres grupos pueden compartir un núcleo de rango tres con certificados compatibles.
  La construcción incluye seis pesos excepcionales libres bajo las hipótesis indicadas. [Prueba](hall/NUCLEO_COMUN_DE_TRES_BRAZOS.md)
- Sobre diseños transversales, una recta completa admite pesos individuales arbitrarios.
  Los demás puntos comparten un peso. [Hipótesis y prueba](geometry/RECTA_LIBRE_TRANSVERSAL.md)
- Muchos centros permiten pesos individuales cuando sus masas cumplen las cotas del teorema.
  [Demostración](local/MUCHOS_CENTROS.md)

- Tres centros independientes permiten cualquier cantidad de exteriores y cualquier peso en cada clase.
  Cada recta larga contiene un centro y una pareja exterior.
  La prueba es analítica. [Teorema y revisiones](local/TRES_CENTROS_UNIVERSAL.md)
- Cuatro clases tienen pesos arbitrarios sobre un fondo común.
  Cada recta que toca una de ellas contiene hasta tres puntos.
  Las demás rectas pueden tener cualquier longitud. [Demostración y controles](raiz/CUATRO_EXCEPCIONES.md)
- En sistemas de triples, se admiten arbitrariamente muchas excepciones cuando forman un conjunto en posición general.
  El fondo común debe alcanzar la cota indicada. [Prueba analítica](raiz/FONDO_ABUNDANTE.md)
- Tres centros con emparejamientos exteriores admiten hasta cinco pesos exteriores diferentes, sin límite de puntos.
  [Reducción analítica y certificado finito](local/CINCO_MASAS_COMPLETO.md)
- Una construcción por bandas permite rectas exteriores largas alrededor de una excepción.
  [Hipótesis y demostración](geometry/BANDA_DE_RAYOS.md)

- Tres centros independientes admiten hasta doce exteriores con pesos libres.
  Cada recta larga contiene un centro y dos exteriores. [Prueba por tres paredes](raiz/PILA_DE_TRES_PAREDES.md)
- Sin límite de exteriores, alcanzan tres pesos exteriores distintos en la misma geometría.
  Los centros mantienen pesos independientes. [Prueba por ciclos](local/TRES_MASAS_COMPLETO.md)
- Si una pared tiene saltos acotados, los exteriores admiten cualquier cantidad de pesos.
  [Desigualdad y construcción](raiz/MAYOR_Y_PAREJAS.md)
- Una recta admite cualquier número de intersecciones con secantes de exteriores en posición general.
  Dos puntos activos tienen pesos libres. Los restantes satisfacen cotas explícitas.
  [Construcción por dos listas](raiz/DOS_LISTAS_EN_UNA_RECTA.md)
- En geometrías con rectas de hasta tres puntos, un peso excepcional siempre acompaña dos pesos arbitrarios.
  [Prueba y extensión a varias excepciones](hall/FRONTERA_LIBRE_DOS_COLORES.md)
- La cantidad de rectas puede resultar insuficiente para generar un ideal monomial con ese vector.
  [Demostración y ejemplo del plano de orden tres](raiz/GENERADORES_Y_RECTAS.md)
- También se admiten cantidades ilimitadas de bloques de seis emparejados internamente por los tres centros.
  [Prueba conjunta para todos los pesos](local/BLOQUES_DE_SEIS.md)
- Tres pesos pueden aparecer en triples monocromáticas o con los tres pesos diferentes.
  La cantidad de puntos de cada peso es libre. [Demostración por pisos](hall/TRIPLES_HOMOGENEAS_O_ARCOIRIS.md)
- Cada geometría admite pesos suficientemente separados, independientemente de sus rectas.
  La primera clase elegida puede tener cualquier multiplicidad. [Cotas precisas](raiz/CONO_PARA_TODA_GEOMETRIA.md)
- Una cota sobre las rectas que evitan un punto amplía las familias con una sola excepción.
  [Argumento mediante matrices de incidencia](geometry/RECTAS_QUE_EVITAN_EL_CENTRO.md)

- Tres centros independientes admiten hasta seis exteriores con todos los pesos libres.
  Cada recta larga contiene un centro y una pareja exterior. [Prueba y enumeración completa](local/TRES_CENTROS_SEIS_EXTERIORES.md)
- Se admiten tres pesos distintos cuando las rectas mixtas son triples sin tres colores.
  Las rectas monocromáticas pueden ser arbitrarias. [Demostración y extensión con triples tricolores](hall/TRES_COLORES.md)
- También se permiten muchos pesos distintos cuando suficientes mínimos cubren todas las triples.
  [Condiciones exactas y demostración](hall/MINIMOS_EN_DOS_EXTREMOS.md)
- Dos familias de rectas concurrentes pueden cruzarse formando caminos arbitrariamente largos.
  [Cotas sobre los pesos y prueba](raiz/DOS_LAPICES_CAMINOS.md)
- Una clase excepcional admite diseños con dos longitudes exteriores consecutivas arbitrariamente grandes.
  [Condiciones sobre los rayos y construcción](geometry/CUADRADOS_CONSECUTIVOS.md)

- Hasta cinco rectas pueden contener tres puntos o más, con cualquier concurrencia.
  Todos los pesos son independientes. [Cinco rectas, demostración completa](raiz/HASTA_CINCO_RECTAS.md)
- También hay solución si dos rectas contienen todos los puntos salvo uno.
  No se limitan sus pesos ni las parejas determinadas por el punto exterior.
  [Construcción por parejas](raiz/DOS_RECTAS_COMPLETO.md)
- Tres centros admiten cualquier par de pesos exteriores cuando las rectas son de sus emparejamientos.
  [Caso binario](local/TRES_CENTROS_DOS_PESOS.md) · [Límite con tres pesos](local/TRES_MASAS_OBSTRUCCION.md)

- Todos los pesos son libres si las rectas largas concurren, salvo una transversal arbitraria.
  [Dos escaleras y prueba](raiz/LAPIZ_TRANSVERSAL.md)
- Si hasta cuatro rectas tienen tres puntos o más, todos los pesos son independientes.
  Tampoco se limita la cantidad de puntos por recta.
  [Prueba para cuatro rectas](hall/CUATRO_RECTAS.md) · [Crecimiento simultáneo en tres rectas](raiz/EXTENDER_TRES_RECTAS.md)
- Tres centros admiten dos pesos exteriores excepcionales sobre un fondo común.
  Los puntos que sólo generan rectas ordinarias pueden tener muchos pesos adicionales.
  [Dos excepciones](geometry/DOS_DESVIOS.md) · [Inserción de puntos](geometry/INSERTAR_PUNTOS_LIBRES.md)
- Otros órdenes con tres centros se verifican sumando los pesos de parejas todavía abiertas.
  [Teorema y condiciones](raiz/tres_ordenes.md)
- Se admiten anclas compartidas en secantes cuando cada punto agregado encuentra una designación anterior.
  [Hipótesis y prueba](local/UNA_CITA_POR_COLUMNA.md)

- Se admiten seis puntos por recta exterior, con peso libre en el centro.
  [Prueba y revisión independiente de ambos tramos](geometry/SEIS_EXTERIORES.md)
- Una recta exterior tiene longitud arbitraria. Las secundarias pueden tener hasta cinco puntos.
  El peso del centro es libre. Los demás comparten un peso.
  [Demostración y registros](raiz/EXCEPCION_CINCO.md)
- Todos los pesos son independientes en una familia con dos centros designados.
  Cada otra recta larga contiene un centro y dos puntos exteriores a la recta común.
  [Hipótesis precisas y prueba por ciclos](local/CICLOS_DE_DOS_CENTROS.md)
- Se permiten tres pesos arbitrarios cuando todas las triples contienen los tres colores.
  Las otras rectas son ordinarias. [Triples y testigos](raiz/TRIPLES_TRES_PESOS.md)
- Las aristas exteriores pueden formar caminos arbitrariamente largos después de quitar un recubrimiento parcial.
  El teorema precisa cuántos testigos mínimos hacen falta. [Testigos y caminos](hall/MINIMOS_Y_CAMINOS.md)
- Tres centros admiten pesos independientes si los dos mayores pesos exteriores cumplen cierta separación.
  [Desigualdad y prueba](geometry/TRES_PAREJAS.md)
- Si las triples tocan puntos mínimos, ciertas separaciones admiten todos los restantes pesos distintos.
  [Condición exacta utilizada](raiz/GRUPO_SIGUIENTE.md)
- Se pueden combinar componentes con distintos pesos exteriores, incluso fusionando rayos contiguos.
  [Hipótesis locales de pegado](geometry/PEGAR_MARCAS.md)
- Dos pesos admiten cuádruples mixtas en ambas orientaciones, tres contra uno.
  Las rectas monocromáticas tienen hasta cuatro puntos. [Demostración](hall/CUADRUPLES_OPUESTAS.md)

- Elegimos un centro de peso libre. Las rectas exteriores contienen hasta cinco puntos.
  Las rectas incidentes tienen longitud arbitraria. El resto comparte un peso positivo.
  [Demostración y dos verificaciones](raiz/EXTERIORES_CINCO.md)
- También pueden existir dos rectas exteriores arbitrariamente largas entre triples y rectas ordinarias.
  Un criterio de colocación permite además muchas rectas largas.
  [Triángulos en una fila](raiz/TRIANGULOS_CENTRO.md) · [Colocación plana](geometry/TRIANGULOS_DISJUNTOS.md)
- Sobre dos rectas y un punto exterior hay criterios verificables para todos sus pesos.
  Las rectas pueden compartir un punto. [Proyecciones](raiz/REJILLA_DOS_RECTAS.md) · [Órdenes alternativos](local/DOS_RECTAS_Y_UN_CENTRO.md)
- Se permiten pesos independientes sobre muchos puntos exteriores en posición general.
  Las secantes que comparten ancla pueden formar determinados conjuntos de caminos.
  [Condiciones y demostración](local/EVENTOS_DE_SECANTES.md) · [Dos anclas dobles](local/DOS_ANCLAS_DOBLES.md)
- Se admiten dos pesos cuando las cuádruples mixtas se reparten dos y dos.
  Las rectas pesadas contienen hasta cuatro puntos. Las livianas tienen longitud libre.
  [Demostración](hall/IMPARES_22.md)
- Con rectas de hasta cuatro puntos, un peso puede aparecer en hasta tres clases.
  El otro puede aparecer en cualquier cantidad. [Caso colineal](hall/TRES_LIVIANOS.md) · [Clases independientes](hall/CUBO_HASTA_CUATRO.md)


- Todos los pesos son libres si una recta contiene todos salvo cuatro puntos.
  [Certificados para cuatro exteriores](local/CUATRO_EXTERIORES.md)
- Para tres exteriores existe además una prueba directa.
  [Construcción por tres escaleras](local/MARCO_SIN_INTERIOR.md)
- Dos pesos cualesquiera admiten todas las rectas mixtas de hasta tres puntos.
  Las rectas monocromáticas pueden ser arbitrariamente largas. [Demostración](hall/DOS_PESOS_MIXTAS.md)
- Bajo condiciones explícitas, también pueden aparecer arbitrariamente muchos niveles de peso.
  [Condiciones sobre las rectas mixtas](hall/VARIOS_PESOS_MIXTOS.md)
- En el plano proyectivo ternario, ocho puntos pueden tener pesos independientes.
  Los restantes comparten un peso arbitrario. [Certificados y auditoría](geometry/PG3_EXCEPCIONALES.md)
- Una recta entera de cualquier plano proyectivo finito admite pesos independientes.
  Los puntos exteriores pueden compartir un peso arbitrario. [Demostración](geometry/COLINEALES.md)

- En el plano proyectivo ternario, podemos asignar tres pesos cualesquiera a todos sus puntos.
  Se verificaron 747.008 regiones mediante 4.764 pilas. [Certificados](hall/PG_TRES_VALORES.md)
- Los planos proyectivos de órdenes tres y cuatro admiten dos pesos cualesquiera.
  Se cubrieron todas las asignaciones posibles mediante certificados finitos. [Demostración](local/PG_TERNARIO_DOS_PESOS.md)
- Se admiten dos niveles de peso con ciertas restricciones sobre las rectas mixtas.
  Estas condiciones permiten arbitrariamente muchos puntos. [Condiciones exactas](local/DOS_NIVELES.md)
- Las rectas largas pueden distribuirse en bloques disjuntos internamente homogéneos.
  Distintos bloques admiten pesos diferentes. [Teorema de pegado](raiz/BLOQUES.md)

- Cada recta del dual suma hasta cuatro elementos. La cantidad de clases es ilimitada. [Prueba por paridades](local/RECTAS_PESO_CUATRO.md)
- Podemos añadir una clase de tamaño arbitrario a cualquiera de esos núcleos. También podemos multiplicar primero los pesos del núcleo por un mismo entero. [Prueba del pegado](local/PEGADO_RECTAS_PESO_CUATRO.md)
- Un criterio explícito permite aplicar D′ con pesos arbitrarios en ciertas incidencias. Puede comprobarse directamente con las rectas. [Criterio y prueba](hall/criterio_firmado.md)

- Hasta tres puntos independientes admiten pesos distintos arbitrarios sobre un núcleo de peso común.
  Cada recta que toca esos puntos puede contener hasta dos puntos del núcleo. [Pegado en tres coordenadas](raiz/CUBO.md)
- Una recta puede portar arbitrariamente muchas clases de pesos independientes.
  Las rectas desde esos puntos pueden cortar el núcleo exterior en hasta dos puntos.
  También se admiten bloques triples bajo las condiciones indicadas. [Teorema y condiciones](geometry/COLINEALES.md)
- Podemos agregar caminos de rectas entre puntos anteriores, incluso formando ciclos.
  Todas las multiplicidades pueden ser diferentes. [Teorema de caminos](geometry/CAMINOS.md)
- Varios criterios permiten una clase de peso libre sobre un núcleo de peso común.
  Uno permite rectas exteriores arbitrarias cuando los demás grupos incidentes tienen hasta tres puntos.
  Otro permite rectas incidentes arbitrarias y rectas exteriores de hasta cuatro puntos.
  Una extensión admite también una recta exterior arbitrariamente larga.
  Esta extensión depende de un certificado finito sobre 630.229 perfiles.
  [Paredes](local/PARED_EN_NUCLEO_SIMPLE.md) · [Rectas exteriores](hall/CUATRO_EXTERIORES.md) · [Excepción y certificado](local/EXCEPCION_CUATRO.md)
- Un criterio por diagonales permite también rectas secundarias largas bajo una desigualdad explícita.
  Los diseños uniformes admiten además otra construcción bajo una congruencia.
  [Diagonales](local/DIAGONALES.md) · [Construcción alternativa para diseños](hall/DISENOS.md)

- El pegado de hasta tres clases independientes también funciona cuando el núcleo sólo tiene rectas triples u ordinarias.
  Las clases especiales pueden pertenecer a muchas rectas triples del núcleo. [Prueba y controles](raiz/CUBO_TRIPLES.md)
- Podemos distribuir pesos distintos sobre muchas rectas por un centro bajo condiciones de incidencia.
  Hay un ejemplo racional de 21 clases, con una transversal que reúne tres pesos distintos.
  [Construcción y ejemplo](hall/RAYOS_PORTADORES.md)

- Tres puntos independientes admiten pesos libres cuando todas las rectas contienen hasta cuatro puntos.
  Los demás puntos tienen un peso común. [Demostración y máscaras](hall/CUBO_HASTA_CUATRO.md)

## Reducciones con demostración

- Dos cilindros pueden realizar cualquier peso del centro cuando sus marcas cumplen una igualdad.
  Las intersecciones quedan cubiertas incluso con peso central uno. [Prueba y controles](raiz/DOS_CILINDROS.md)
- Las restricciones concentradas en módulos pueden compartir una recta terminal.
  [Lema de unión](geometry/RECTA_MODULAR.md)
- Para una clase excepcional, mejoramos el umbral dependiente de la segunda recta exterior.
  [Cota y demostración](geometry/DISCREPANCIA.md)


- Basta demostrar la conjetura de pilas numéricas en ciertos espacios cíclicos.
  Los puntos excepcionales tienen diferencias dirigidas distintas y los otros pesan uno.
  [Incrustación y proyección de pilas](raiz/RESTRICCION_CICLICA.md)
- Dos bloques con pilas se pueden unir con pesos arbitrarios y rectas cruzadas ordinarias.
  También se admite un punto de articulación bajo una condición terminal. [Prueba](raiz/CONCATENAR.md)
- El pegado cúbico permite elegir los extremos por su peso.
  Fijar su identidad por incidencia puede impedir una solución. [Criterio y obstrucción](raiz/PAREDES_PONDERADAS.md)

- Cuando los pesos crecen sobre una recta o una base, la existencia termina estabilizándose.
  Se da una cota efectiva para el régimen estable. [Demostración](geometry/PENDIENTES.md)

- Fijada una geometría, existe un algoritmo que decide simultáneamente todos sus pesos. La construcción usa una cantidad finita de sistemas lineales enteros. Falta una respuesta afirmativa uniforme para todas las geometrías. [Prueba principal](geometry/SEMILINEAL.md) · [Revisión con otra descomposición de las cajas](hall/semilineal.md)
- Fijemos la geometría y los pesos exteriores a una clase. Un único certificado suficientemente lejano permite transportar todos los certificados grandes. La fórmula ofrece un umbral computable y una búsqueda finita inicial. [Teorema de estabilización](raiz/ESTABILIDAD.md)
- La compatibilidad con una contracción equivale a marcar casillas de una escalera. El histograma requerido se calcula directamente sobre las rectas. La existencia de marcas para alguna elección general sigue abierta. [Caracterización por distancias](raiz/MARCAS.md)
- Al relajar rectas, la diferencia de polinomios admite una descomposición positiva exacta. [Identidad y prueba](geometry/RELAJACION.md)

- Tres diagramas finitos deciden simultáneamente todas las multiplicidades suficientemente grandes.
  El umbral depende del mayor peso de recta que evita el centro.
  [Equivalencia exacta](raiz/ANCLA.md) · [Revisión del umbral](geometry/REVISION_CILINDROS.md)

- Para una clase excepcional, basta acotar la segunda mayor recta exterior.
  Con esa cota fija sólo quedan finitas geometrías por decidir.
  La reducción da un algoritmo, cuya enumeración general sigue pendiente. [Demostración](local/FINITUD_POR_LONGITUD.md)

## Intentos descartados

- Hay vectores ponderados que ningún dual simple puede reproducir mediante truncamiento. Estirar tres ejes separadamente también falla. Orientar cada maximal del certificado canónico tampoco alcanza. [Contraejemplos](local/LIMITES_DE_REDUCCION.md)
- Una regla por pares de puntos falla en los 5.040 órdenes de Fano. Dos implementaciones compararon los polinomios resultantes. [Análisis](geometry/RELAJACION.md) · [Comprobación entera](hall/revision_nbc.log)
- La asignación directa de alturas por parejas falla en los 48 órdenes ensayados de Fano. Reordenar internamente cada eje tampoco garantiza marcas sobre esquinas de bloques. [Controles por columnas](raiz/columnas.log) · [Búsqueda exhaustiva restringida](raiz/marcas_gruesas.log)
- Un registro con resultado `unknown` significa que venció el plazo del buscador. Cada certificado afirmativo publicado admite verificación directa. [Buscador](hall/marcas.py) · [Control independiente de los certificados guardados](raiz/revisar_marcas.py)

- Un espacio de diez puntos descarta todas las ordenaciones de un método por bandas.
  Para ese mismo espacio existen otras marcas explícitas. [Incidencias y certificado](hall/BANDAS.md)
- Dividir los anchos de un certificado dilatado puede producir colisiones inevitables.
  Esto ocurre para una configuración realizable sobre los racionales. [Obstrucción por redondeo](geometry/DESCENSO.md)

- Un plano proyectivo ponderado descarta las bandas incluso eligiendo libremente el centro.
  Otro certificado realiza su vector. Contiene 159.354 monomios. [Los trece centros](hall/BANDAS.md)

## Reproducción

Desde esta carpeta, con Python 3, un compilador C++20 y Z3 para Python:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install z3-solver==5.4.1.0 numpy
.venv/bin/python reproducir.py --extenso
```

Los controles reutilizan algunos programas de la primera entrega, incluidos en este repositorio.
Los archivos `.log` conservan los resultados de cada implementación.
La identidad de los certificados SAT puede variar con la versión del buscador.
Los tiempos máximos de cada ensayo también pueden cambiar sus resultados.
Todos los controles publicados fueron ejecutados por instancias de IA.
Falta revisión matemática humana y arbitraje externo.
La demostración para todas las matroides de corrango tres sigue pendiente.

- [Cinco exteriores y cinco anclas con cualquier peso](local/CINCO_ANCLAS_EFECTIVAS.md)
- [Puntos genéricos de peso común y tres excepciones independientes](hall/PAREDES_PARA_RESIDUOS.md)
- [Criterio exacto para repartos prefijados de filas](geometry/CAPACIDADES_FIJAS_POR_NIVEL.md)

- [Diez clases con todas las multiplicidades uno o dos](raiz/DIEZ_PESOS_UNO_Y_DOS.md)
