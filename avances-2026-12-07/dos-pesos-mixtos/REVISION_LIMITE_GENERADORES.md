# Revisión del límite local de reconocimiento

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general de Stanley. Ningún humano revisó este texto.

## Primera vuelta

Leí [Límite local](LIMITE_GENERADORES.md) y comprobé la referencia a [Generadores locales](GENERADORES_LOCALES.md).
El ejemplo establece la necesidad del tamaño $2r-1$ para listas arbitrarias.
La afirmación no exige una raíz común ni una realización geométrica.

### Intervalos y registros

Después de omitir la última racha cuando corresponde, queda un número impar de rachas.
Cada racha conservada tiene final fijo y permite etiquetas anteriores de su misma paridad.
La racha opcional del final aporta exclusivamente etiquetas de la otra paridad.
Así se obtiene exactamente el intervalo dado.
Las contribuciones de los huecos inicial y final se compensan por paridad.

Una vez fijado el intervalo, los elementos de $F$ son obligatorios.
Faltan $h=r-|F|$ elementos opcionales.
Un registro fuerza los primeros $h-1$ y exige otro posterior.
Los demás anteriores quedan excluidos del soporte.
Esto determina un registro único para cada conjunto elegible.
La interpretación sigue válida con $h=1$ y con $Q$ vacío.

La suma alternada por registro vale $(-1)^r$.
Sobre los fallos vale $-(1-1)^{|Q|}$ porque $m$ es impar.
Así aparece el término adicional $(-1)^r$ precisamente si $Q$ es vacío.
Con un solo elemento adicional la cuenta ya coincide con la exigida.

### Segunda prueba de la partición en intervalos

Tomá el ciclo de $m$ vértices con aristas dirigidas $i\to i+1$ módulo $m$.
Elegí cualquier emparejamiento de aristas, sin extremos comunes.
Denotá por $L,F$ sus extremos iniciales y finales, respectivamente.
Llamá $D$ al conjunto de vértices restantes.

Como $m$ es impar, $D$ tiene tamaño impar y nunca está vacío.
Entre dos vértices consecutivos de $D$ quedan pares consecutivos de vértices cubiertos.
Así las distancias circulares entre vértices consecutivos de $D$ son impares.
Esto equivale a las paridades alternadas del §2 del manuscrito.
En efecto, la distancia de cierre también es impar porque los extremos tienen igual paridad.
Recíprocamente un $D$ así determina todas las aristas del emparejamiento.
En cada hueco emparejá consecutivamente a partir del primer vértice disponible.

En un hueco interior los extremos iniciales tienen la paridad del siguiente elemento de $D$.
Después del último elemento tienen la paridad opuesta a ese último.
Antes del primero tienen la paridad del primero, contando hacia atrás desde él.
Por tanto se recupera el mismo $L$ de la nota y además $|L|=|F|$.

Para cada $K\ne\varnothing$ hay un único emparejamiento con $D\subseteq K\subseteq D\cup L$.
En efecto, escribí $s_i$ para el indicador de la arista que comienza en $i$.
Las condiciones sobre $K$ equivalen a las reglas
$$
 s_{i-1}=0\quad(i\in K),\qquad
 s_{i-1}=1-s_i\quad(i\notin K).
$$
Todo vértice de $K$ prohíbe la arista entrante.
Fuera de $K$ se necesita exactamente una arista.
Empezá en cualquier vértice de $K$ y recorré el ciclo hacia atrás.
La primera regla fija el valor inicial y las restantes determinan los demás.
El cierre satisface automáticamente la primera regla.
No hay aristas incidentes simultáneas porque siempre $s_{i-1}+s_i\le1$.
Esta construcción prueba existencia y unicidad.

La cantidad de intervalos también se obtiene contando emparejamientos del ciclo.
Un camino de $j$ vértices tiene $F_{j+1}$ emparejamientos, incluyendo el vacío.
Usá los números de Fibonacci con $F_0=0,F_1=1$.
La recurrencia distingue si se usa o no la última arista del camino.
Al separar una arista del ciclo quedan $F_{m+1}+F_{m-1}$ posibilidades.
El primer término corresponde a excluirla y el segundo a incluirla.

## Segunda vuelta

Escribí el [control independiente](revision_limite_generadores/control.py) antes de leer el programa del autor.
Este [registro](revision_limite_generadores/control.log) usa Python 3.12 con aserciones activas.

~~~sh
python3 -B revision_limite_generadores/control.py
~~~

Enumeré los emparejamientos del ciclo y comprobé la reconstrucción hacia atrás para cada complemento.
Comparé además el conjunto $D$ con las últimas posiciones de las rachas.
Para generar registros usé orden decreciente de etiquetas opcionales.
Comprobé los reconocimientos para todos los subconjuntos en rangos dos a ocho.
Usé cero, uno y dos elementos adicionales.
Recuperé toda la tabla del manuscrito.

Después leí el programa del autor y reproduje su registro.
No quedan observaciones pendientes.
