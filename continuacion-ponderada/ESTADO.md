# Qué sabemos sobre el corrango tres

La conjetura pide reproducir una lista de cantidades mediante un conjunto de monomios.
Los monomios deben contener todos sus divisores.
Todos los monomios maximales deben tener el mismo grado.

**Dual simple.** En este caso, cada punto del dibujo representa un único elemento.
Existe una construcción con demostración escrita para todos esos dibujos.
Otro argumento verifica que termina el algoritmo original.
Esta segunda demostración incluye dos controles enteros independientes. [Demostraciones](../continuacion-2026-11-27/informe.md)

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

Tres centros también admiten puntos repetidos en cantidades independientes.
Un caso probado permite seis puntos más, con cualquier peso.
Cada recta larga debe contener un centro y dos de esos puntos.
Dos programas recorrieron las comparaciones necesarias. [Prueba y controles](local/TRES_CENTROS_SEIS_EXTERIORES.md)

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

**Qué falta.** El caso general permite combinar cualquier geometría con cualquier lista de pesos.
Falta demostrar que todas esas combinaciones admiten el conjunto de monomios requerido.
Tampoco se encontró una matroide que refute la conjetura de Stanley.

**Qué control tienen los resultados.** Algunas demostraciones sólo necesitan razonamiento matemático.
Otras dependen de enumeraciones finitas exhaustivas.
Los archivos distinguen ambos casos y permiten repetir sus controles.
Instancias distintas de IA revisaron resultados y escribieron programas propios.
Todavía falta revisión matemática humana.
