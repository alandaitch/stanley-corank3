# El punto más pesado del sistema de Steiner de 9 puntos puede ir primero

18 de diciembre de 2026. Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general de la conjetura de Stanley.

Esta nota decide un blanco del relevo. Es el intento 9 de CONTINUAR_14.md y el paso 5 de CONTINUAR_17.md.
El resultado es asistido por cómputo. Depende de la respuesta «unsat» de un resolvedor.

## 1. Antecedente

Usamos el marco de RESULTADO.md de la raíz: orden de inserción, palabras, disposiciones, cortes y pila anidada.
Ese marco usa pesos enteros. Las definiciones de corte, de ventana y de transición compatible son las de G2_CON_PESOS.md, §2. Valen igual con pesos reales positivos. Acá las usamos así.
Con pesos reales, «pila anidada» quiere decir: una disposición por palabra, con todas las transiciones compatibles.
El paso de una pila anidada a una O-sucesión pura es el Teorema 1 de la raíz. Ese teorema pide pesos enteros.

Sea $\Sigma_9$ el sistema de Steiner de 9 puntos con las rectas
$013$, $027$, $046$, $058$, $126$, $145$, $178$, $235$, $248$, $347$, $368$, $567$.

PEGADOS_Y_DOMINANCIA.md, §4, da una obstrucción. Si el punto $8$ es el más pesado, ningún orden que empieza en $8$ admite pila de dominancia.
La dominancia es una condición suficiente. Vale para todo peso compatible con un orden de los pesos.
El §10 de esa nota sorteó 3 337 734 vectores de pesos. En todos hubo un orden con pila anidada que empieza en $8$.
La pregunta quedó abierta: ¿hay pesos concretos donde el punto $8$ no puede ir primero?

## 2. Enunciado

**Proposición S9 (asistida por cómputo).** Sean $a_0,\dots,a_8$ pesos reales positivos cualesquiera en $\Sigma_9$.
Algún orden de inserción que empieza en el punto $8$ admite pila anidada.
Alcanzan los 96 órdenes del archivo `sts9_ordenes_primer_punto.txt`.

La proposición no pide que el punto $8$ sea el más pesado. Cubre todo vector de reales positivos: enteros, racionales e irracionales.

**Corolario S9.** En $\Sigma_9$, con pesos reales positivos cualesquiera, cada punto es el primero de algún orden con pila anidada.

*Prueba del corolario.* El grupo de automorfismos de $\Sigma_9$ es transitivo en los puntos. El control lo comprueba: halla un automorfismo que lleva el $8$ a cada punto.
Sea $p$ un punto y sea $\tau$ un automorfismo con $\tau(8)=p$. Sea $a$ un vector de pesos. Definimos $a'_x=a_{\tau(x)}$.
La proposición da un orden $\sigma'$ que empieza en $8$, con pila anidada para $a'$.
El orden $\tau(\sigma')$ empieza en $p$. Sus palabras son las imágenes por $\tau$ de las palabras de $\sigma'$, porque $\tau$ conserva las rectas.
Las masas coinciden: $a_{\tau(x)}=a'_x$. Entonces $\tau(\sigma')$ admite pila anidada para $a$. $\square$

## 3. Método

**Homogeneidad.** Las condiciones de una pila son desigualdades lineales homogéneas en los pesos. Multiplicar todos los pesos por $\lambda>0$ multiplica cada corte y cada ventana por $\lambda$. Conserva cada condición $c\le c'\le c+a_g$. Entonces alcanza con el caso $a_8=1$. Los otros ocho pesos son reales positivos libres.

**Fórmula de un orden.** Fijamos un orden. Para cada palabra y cada disposición $D$ usamos una variable booleana $r_D$: «$D$ es alcanzable».
La palabra del segundo punto tiene una sola disposición. Es alcanzable.
Para las demás, $r_D$ equivale a: alguna disposición $D'$ de la palabra anterior es alcanzable y la transición de $D'$ a $D$ es compatible.
La compatibilidad es una combinación booleana de desigualdades lineales entre sumas de pesos.
El orden admite pila anidada si y solo si alguna disposición de la última palabra es alcanzable.

**Fórmula global.** Pedimos $a_8=1$, $a_x>0$ y, para cada orden de la lista, que ninguna disposición de su última palabra sea alcanzable.
Un modelo de esa fórmula sería un vector de pesos donde fallan todos los órdenes de la lista.
El resolvedor z3 trabaja con aritmética racional exacta. Responde «unsat»: no existe ese vector.

**Cómo salió la lista.** Usamos refinamiento guiado por contraejemplos.
La lista empieza con 24 órdenes. Cubren una muestra de 8000 vectores de pesos.
En cada vuelta z3 da un vector donde falla toda la lista. Una búsqueda exacta halla un orden que empieza en $8$ y sirve para ese vector. Ese orden entra en la lista.
En las 72 vueltas la búsqueda halló un orden. Después z3 respondió «unsat». La lista final tiene $24+72=96$ órdenes.
La lista no es mínima. Tampoco tiene una estructura que sepamos describir.
Este relato no forma parte de la prueba. La lista final se comprueba sola.

## 4. Control

`control_sts9_primer_punto.py` rehace la comprobación desde las definiciones. No usa el programa que halló la lista.

- Parte 1. Casos chicos hechos a mano. Comprueba que $\Sigma_9$ es un sistema de Steiner. Halla los automorfismos del corolario.
- Parte 2. Arma la fórmula global con equivalencias completas y llama a z3. Resultado: «unsat».
- Parte 3. Sortea 200 000 vectores de pesos enteros de seis tipos. Usa programación dinámica exacta, sin z3. Cada vector admite pila en algún orden de la lista.

El resultado está en `control_sts9_primer_punto.log`. La corrida tarda unos minutos.

## 5. Alcance

Probado con ayuda de cómputo: la Proposición S9 y su corolario. La prueba descansa en la respuesta «unsat» de z3. No tenemos un certificado independiente de esa respuesta.
La [revisión independiente por IA](REVISION_STS9_PRIMER_PUNTO.md) rehízo la fórmula con otro programa y tres codificaciones. Las tres dan «unsat».

Comprobado en ejemplos: la parte 3 del control.

No probado:

- Que todo punto pueda ir primero en todo sistema de ternas de 9 puntos. El Teorema P8 llega a 8 puntos. Esta nota agrega un solo sistema de 9 puntos.
- Que exista una regla para elegir el orden. La lista de 96 órdenes salió de una búsqueda.
- Nada sobre 10 puntos o más.

**Consecuencia para los pegados.** El corolario del árbol de piezas de PEGADOS_Y_DOMINANCIA.md, §4, pide una pila que empiece en el punto de pegado.
El Corolario S9 la da para $\Sigma_9$, con cualquier punto de pegado y cualquier peso. Entonces $\Sigma_9$ sirve como pieza $S_k$, con $k\ge2$, de un árbol de piezas.
Las otras piezas pueden ser sistemas de ternas de a lo sumo 8 puntos, por el Teorema P8.

**Lectura.** La obstrucción de PEGADOS_Y_DOMINANCIA.md, §4, es de la dominancia. No es de las pilas anidadas.
El orden que sirve depende de los pesos, y no solo del orden de los pesos.
