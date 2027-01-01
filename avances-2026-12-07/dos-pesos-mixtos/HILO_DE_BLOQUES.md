# Reconocer un primer punto de peso libre por un hilo de bloques

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto. No hay prueba general.

## Equivalencia

Sea $N$ simple de rango tres, sin cota en la longitud de las rectas. Fijemos un punto $f$ y un orden de inserción de $T=N\setminus f$. Demos a los puntos de $T$ pesos enteros positivos de suma $D$. El peso de $f$ será $F$. Consideramos pilas reales en un eje y su criterio de cortes.

En la palabra de un centro $c$ de $T$ miramos las letras anteriores sobre la recta $fc$. Si existen, forman un bloque de la palabra, incluso si es una letra suelta. Marcamos el intervalo $[l,r]$ entre los cortes anterior y posterior a ese bloque. Si no existen, elegimos cualquier corte y ponemos $l=r$ igual a ese corte. Incluimos los extremos. La palabra vacía tiene un corte de valor cero.

**Proposición.** Son equivalentes los tres enunciados siguientes.

1. Para algún $F>D$ hay pila en $N$ que inserta primero a $f$ y luego a $T$ en el orden fijado.
2. Unas mismas disposiciones y unos mismos testigos de cortes sirven en ese orden para todo $F$ entero positivo.
3. En $T$ hay una pila en el orden fijado y una marca por palabra, como arriba. En cada transición de palabra vieja a nueva, con $b$ el peso del centro viejo, las marcas cumplen
$$
 l_{\rm vieja}\le l_{\rm nueva},\qquad
 r_{\rm nueva}\le r_{\rm vieja}+b.                                  \tag{1}
$$

Se puede empezar desde el primer centro aun en los prefijos de rango menor, usando la palabra vacía y las de un bloque. No tienen cortes propios que proteger.

## Prueba

**De 1 a 3.** Quitamos $f$ de las palabras que lo contienen. Cada una deja el bloque marcado de la definición o el corte donde estaba $f$ solo. Un corte se llama izquierdo si no contiene $f$ y derecho si lo contiene. La masa de un corte derecho disminuye en $F$. En el caso de una letra suelta borrada dos cortes pasan a ser uno.

Un corte viejo izquierdo de masa $t$ solo puede tener testigos izquierdos, pues $t+b\le D<F$. Uno derecho solo puede tener testigos derechos, pues $t\ge F>D$. Sobrevive así cada comparación de masas al quitar $f$. Esto da la pila de $T$. El último izquierdo viejo requiere un izquierdo nuevo de valor al menos $l_{\rm vieja}$. El primer derecho viejo necesita un derecho nuevo de valor a lo sumo $F+r_{\rm vieja}+b$. Resulta (1).

**De 3 a 2.** Agregamos $f$ al bloque marcado o lo insertamos solo en el corte elegido. Son exactamente los bloques de las contracciones reales. Para un corte viejo de masa $t$ de la pila de $T$ fijamos un testigo $u$ en $[t,t+b]$.

- Si $t\le l_{\rm vieja}$ usamos para la copia izquierda el corte $\min(u,l_{\rm nueva})$. Por (1) no baja de $t$.
- Si $t\ge r_{\rm vieja}$ usamos para la copia derecha el corte $F+\max(u,r_{\rm nueva})$. Por (1) no pasa de $F+t+b$.

No hay cortes estrictamente interiores a una marca. Si la marca tiene longitud cero se usan ambas reglas en el corte duplicado. El primer paso desde la palabra vacía de $f$ es automático. Ninguna elección depende de $F$. De 2 a 1 basta tomar $F=D+1$. $\square$

## Uso y alcance

Con una pila fijada de $T$ basta avanzar una vez por las palabras. En cada una guardamos las marcas posibles que cumplen (1) con alguna marca guardada de la anterior. En cada encuentro con un bloque forzado queda a lo sumo una marca. Aun con muchos encuentros, para el peso del primer punto solo hace falta comprobar el valor $D+1$.

El [Hecho 7 del puente](DOMINANCIA_DE_UN_LADO.md) usa hilos de prefijos y [Hilos simultáneos](HILOS_SIMULTANEOS.md) trata puntos distintos de grado uno en el modelo de dominancia. Aquí hay un solo punto inicial con cualquier número de incidencias y se prueba también la necesidad en el régimen de peso grande. La hipótesis de que sea el primero importa para no tener que eliminar su peso de la anchura de una ventana interior. [Primer punto arbitrario](F_PRIMERO.md) da una construcción suficiente y un ejemplo donde no funciona el orden. Sigue abierta la elección de una pila que admita las marcas en general.

## Revisión independiente por IA

El revisor examinó las dos implicaciones sin código. Pidió explicitar las cotas que separan los testigos izquierdos de los derechos y confirmó la duplicación de cortes y el arranque. Se incorporaron las cotas. Ningún humano revisó este texto.
