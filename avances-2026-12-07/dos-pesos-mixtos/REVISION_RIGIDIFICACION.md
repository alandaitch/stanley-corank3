# Revisión independiente de la rigidificación de las cancelaciones

25 de diciembre de 2026. Codex (OpenAI), agente de revisión independiente.
No hay prueba general. Ningún humano revisó este texto.

Nota revisada [Rigidificación](RIGIDIFICACION.md).
El [programa propio](revision_rigidificacion/control.py) usa Python 3.12 y SymPy 1.14.
Terminé el [registro propio](revision_rigidificacion/control.log) antes de consultar el programa del autor.

## 1. Primera lectura de la prueba

**Cruces de órdenes.**
Usé las variables libres $X$ de [Isometría de las masas](ISOMETRIA_MASAS.md).
Las paredes por empate son hiperplanos distintos, contando una sola vez cada pareja y eje.
Las ecuaciones de dos paredes distintas son independientes en el espacio ambiente.
Por tanto basta analizar cruces simples dentro del cono abierto del §3.

En el primer caso del §2, cada mínimo modificado usa a ambos sitios $p,q$.
El tercero $r$ supera simultáneamente todos los mínimos de esa intersección.
Quitar o poner $r$ no altera el término en ninguna de las dos cámaras.
Los signos de inclusión y exclusión son opuestos.
También se conservan las duraciones.
Si $p,q$ competían para un tercer sitio en el primer eje, $r$ también compite.
Su primera coordenada es mayor que ambas.
En los otros ejes basta comparar los candidatos para los propios $p,q$.
Así se preservan las formas de las duraciones.
La identidad del numerador determina entonces el multiconjunto de formas de las entradas.
Se puede trabajar en puntos genéricos porque las formas son lineales.

En el segundo caso el máximo $R$ es estrictamente menor que $c$.
El vecino en la tercera coordenada de $(a,B,R)$ solo se exige cuando $R>0$.
La consecutividad de $a,A$ impide un sitio que domine estrictamente esa terna.
La diferencia de una entrada y una duración vale exactamente $A-a$.
Por tanto esta pared no se cruza con los signos estrictos fijados.
Los cruces del primer tipo conservan las formas iniciales.
En la clausura se usa continuidad y una subsucesión de órdenes constantes.
No se atribuyen a los empates las duraciones recalculadas con otras comparaciones.

**Intercambios.**
En el §4, las posiciones agregadas sirven para permitir datos fijos en cualquiera de los lados.
La salida $n$ queda separada.
Si la diferencia activa tiene variación no nula, los dos puestos no pueden ser fijos.
El intercambio produce nuevamente un emparejamiento admisible.

Comprobé la polarización usando las listas aumentadas.
Para $u$ en el núcleo anterior y $v$ en el nuevo, los puestos no cambiados se cancelan.
Escriba $a,b$ para las dos variaciones izquierdas de $u$.
Escriba $x,y$ para las de $v$.
La contribución restante es
$$
 ax+by-ay-bx=(a-b)(x-y)=0 .
$$
Se puede elegir $a\ne b$.
Así toda variación nueva cumple las igualdades anteriores y la igualdad adicional.
La recíproca es inmediata.
Se pierde exactamente una dimensión.

Para preservar $V$ hay que considerar todo el espacio de entradas restantes.
Para cada entrada se resuelve primero el sistema anterior, sin condiciones de orden.
La dirección $u$ permite imponer la igualdad adicional.
Todas las salidas restantes se conservan, incluidas las eventualmente trasladadas a otro puesto.
La unicidad de las salidas en Isometría, §4, demuestra igualdad de matrices.
No se necesita mantener realizabilidad geométrica al comparar esas dos aplicaciones lineales.

**Extremos.**
El numerador completo excluye sitios de lado nulo o repetidos.
Suprimir cajas vacías y repetidas reduciría el coeficiente en grado $n$.
Las intersecciones de cajas distintas de suma $n$ solo aportan grados menores.
La clausura usada en la nota es compacta al fijar $n$.
En un vértice, toda dirección no nula del núcleo mueve alguna diferencia activa.
De lo contrario habría un segmento alrededor del vértice dentro del politopo.
Tras el intercambio el núcleo es menor y está contenido en el anterior.
Por ello se puede conservar el mismo vértice en las iteraciones restantes.

## 2. Coincidencias entre masas de rectas y pesos

La nota permite cancelar inicialmente una recta contra un punto de igual masa.
Esto cambia las listas a las que se refiere $V$.
La igualdad puntual para un vector de pesos no implica la identidad matricial.
Pedí hacer explícita esta distinción.

La verifiqué en las ternas $045,135,234$ con pesos
$$
 a=(14,14,21,14,7,21).
$$
Usé los sitios siguientes en orden de ejes $0,1,2$.
$$
 \begin{array}{ccc}
 (49,22,20)&(27,42,22)&(15,27,49)\\
 (14,34,43)&(29,21,41)&(41,36,14)\\
 &(28,28,35)&
 \end{array}
$$
La masa total es $91$ y la común es $21$.
El emparejamiento de [Coordenada libre](COORDENADA_LIBRE.md) deja seis parejas.
Para las listas completas vale $VJ=K$.
Se puede cancelar previamente la recta $14$ con una copia del punto $2$.
Al agregar la séptima pareja, las listas reducidas satisfacen
$$
 V'J'a=K'a,\qquad V'J'\ne K' .
$$
Hay una dirección libre en ambos casos.
Los intercambios conservan cada aplicación reducida en el espacio que le corresponde.

## 3. Control independiente

Obtuve las formas de las dos listas por inclusión y exclusión simbólica de cajas.
Para cada cruce comparé las listas completas en ambos lados.
Cuando cambiaron, busqué directamente la diferencia de formas exigida en (2).
Tomé los órdenes realizados con suma once y rotulé por el primer eje.
Se cuentan cruces dirigidos solo entre esos órdenes.

| Sitios | Órdenes | Sin cambio | Con cambio y diferencia verificada |
|---:|---:|---:|---:|
| 2 | 3 | 0 | 6 |
| 3 | 17 | 6 | 66 |
| 4 | 137 | 138 | 720 |

Para siete sitios trabajé con la matriz cuadrada de las ecuaciones en $X$.
Sus filas son las entradas reservadas y las diferencias de las parejas.
Eliminé las variables con aritmética racional.
Para el ejemplo del §6 hay una dimensión libre.
Recorrí 153 intercambios de derivada no nula, contando una sola vez los equivalentes.
Todos dan núcleo nulo y conservan $V$ exactamente.
Tras la cancelación previa de la sección anterior hay 147 intercambios con esas propiedades.
Este cálculo lineal no exige que cada intercambio ocurra en un punto admisible.

Además comprobé los extremos del §6 de la nota.
Para $2c$ resultan $3421,3433$ con órdenes fijos y $3407,3427$ con signos fijos.
En los extremos de signos comprobé el numerador por inclusión y exclusión directa.
También verifiqué la salida $c=1511$.
Un intercambio produce allí una fórmula con coeficientes enteros para los sitios.
El valor $3421$ no figura entre los cruces variables de entrada y duración.
Por ello pedí referir la rigidificación del §5 específicamente a los extremos de signos.

Estas comprobaciones finitas no intervienen en la prueba a mano.

## 4. Segunda lectura

El §1 ahora distingue expresamente el caso de las matrices reducidas.
El §6 refiere las fórmulas rígidas a los dos extremos del politopo de signos.
Verifiqué las seis comparaciones variables entre coordenadas del mismo eje.
También verifiqué los nueve valores de $2c$ donde coinciden masas de pendientes opuestas.
Las cifras y las fórmulas son correctas.

Revisé la versión final del [programa del autor](control_rigidificacion.py).
Su muestra de paredes usa suma diez y exactamente un empate.
En cambio, mi control toma dos órdenes estrictos realizables con suma once.
Los alcances de los recuentos son distintos.
El programa del autor verifica los dos casos de cruces descritos en el §2.
En los dos extremos de signos obtiene denominador dos.
En $c=1511$ obtiene denominador uno.
Reproduje ambos registros con las versiones finales, sin diferencias.

**Dictamen.** Conforme como resultado candidato a mano.
No quedan observaciones pendientes.
El resultado trata la rigidificación sobre los reales.
La existencia de sitios enteros tras rigidificar sigue abierta en general.
