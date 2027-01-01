# Revisión independiente de Asignar tres rayos a cada clase

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [ATRX1 y ATRX2](ASIGNAR_TRES_RAYOS.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano.
Usé [PPLX2](PARTICIONES_PLANAS.md) y [Polígonos truncados](POLIGONOS_TRUNCADOS.md), §§1–4.
No consulté el código ni el registro del autor.

## Primera vuelta

* El funcional de soporte evalúa los vértices en $W_p(X-x_p),W_p(Y-y_p),0$.
  Cada empate máximo doble excluye precisamente el índice del rayo.
  Cada centro aporta el triángulo entero.
  La envolvente superior da una sola altura sobre cada punto.
  Sus caras proyectadas se cortan en caras comunes.
* Al variar las masas positivas se conservan los conjuntos de índices maximizadores.
  La dimensión de la suma de caras depende de las direcciones presentes.
  Permanecen por tanto las mismas piezas, con otras longitudes.
  En una pieza, el triángulo aporta $w$ en cada lado inferior.
  Cada segmento de dirección $i$ prolonga ambos lados $i$ por su longitud.
  Las tres esquinas recortadas tienen interiores disjuntos.
  Así el área normalizada es $M^2-\sum_i d_i^2$.
  Dos segmentos paralelos cancelan su término mixto.
  Dos segmentos no paralelos lo conservan con coeficiente dos.
  Un triángulo y un segmento también lo conservan.
  El área total exige exactamente una contribución por pareja de centros.
* En un centro receptor, cada segmento corresponde a un solo punto.
  Las direcciones recibidas son distintas.
  Toda pareja de esos puntos pertenece por tanto a esa pieza.
  Análogamente se asignan las parejas con la clase central.
  La recta de la pieza absorbe todas las parejas internas de esa clase.
  Su contribución, sumada a los símbolos centrales, da el perfil de la pieza.
  Los otros perfiles se siguen de PPLX.
* Para dos caras adyacentes, sumar los funcionales selecciona la intersección.
  Esta misma selección opera en cada sumando.
  Solo cuentan los segmentos paralelos a la arista de contacto.
  Un triángulo solo puede aportar su lado inferior correspondiente.
  Así se obtiene el mismo conjunto de puntos sobre ambos lados.
  Pedí distinguir los cortes de lista y los vértices efectivos.
* En los nueve centros comprobé los cruces de (2).
  Para los hijos 2 y 3, los órdenes de PPLX concatenan
  $3,2$ en la dirección 1 y $2,3$ en las restantes.
  Así se obtiene la inversión requerida por inducción.
  Las igualdades de diferencias sobre las dos diagonales conectan todas las posiciones.
  Para $m=2$ solo se necesita la primera diagonal.
  Los cruces $012,035,245,346$ fuerzan $\lambda_0=-\lambda_0$.
  El cuerpo tiene característica tres, así que $\lambda_0=0$.
  La conexión de las clases anula las demás pendientes.
  El menor indicado vale dos, incluida la elección del signo.

## Segunda vuelta

El §4 revisado distingue los cortes de lista y los vértices efectivos.
En un cruce exterior cada corte de lista es un vértice del lado superior.
En un centro receptor ese lado solo tiene los extremos.
En un centro sin rayos recibidos no hay lado superior inicial positivo.
En el lado inferior vecino, los vértices propios forman un subconjunto de los cortes.
Por tanto ningún vértice subdivide un lado superior.
Esto resuelve la observación de la primera vuelta.

La versión final incorpora la otra observación.
La obstrucción de ATRX2 también excluye hojas colineales de PPLX2.
Por el rango tres la raíz no puede ser una hoja colineal.
Toda terna de una hoja queda monocolor para la coloración de la raíz.
El mismo núcleo de dimensión uno descarta esa raíz.
La obstrucción concierne a las incidencias y admite otros certificados de Stanley.

## Control independiente

Consultá el [programa](revision_asignar_tres_rayos/revision.py)
y el [registro](revision_asignar_tres_rayos/revision.log).
Enumeré los funcionales mediante intersecciones de las rectas de empate.
Reconstruí las caras y conté los pares de centros sin usar el argumento de áreas.
Proyecté las caras del ideal y fusioné las correspondientes a las ternas.
Verifiqué la cobertura exacta mediante triángulos unitarios.
Controlé los contactos, los perfiles, los sitios y todos los coeficientes del numerador.

* Recorrí los 466 subconjuntos de al menos tres centros de la cuadrícula $3\times3$.
  Probé clases individuales y una variante con tres puntos en la primera clase.
  Quedaron 290 instancias de rango tres admitidas por las reglas.
  Incluyen 285 instancias con centros receptores.
  Hubo 1 019 sitios en total.
* El primer recorrido no produjo cruces triples externos con rayos superpuestos.
  Agregué seis centros con dos rayos por dirección en el origen.
  Varié tres tamaños de clase de uno a cuatro.
  Los 64 ensayos dieron 1 688 sitios.
* Para ATRX2 construí las particiones con dos elecciones de pesos por tamaño.
  Con $1\le m\le12$ hubo 24 ensayos y 41 766 sitios.
  Además calculé el rango modular para $1\le m\le40$.
  Las 149 490 ternas dieron rango $9m-1$ en cada tamaño.

En total se controlaron 378 particiones y 44 473 sitios.
Las pruebas a mano no dependen de estos controles.
Reproducí el registro con Python 3.12 y aserciones activas.

~~~sh
python3 -B revision_asignar_tres_rayos/revision.py | diff - revision_asignar_tres_rayos/revision.log
~~~
