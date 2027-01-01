# Revisión independiente de Extremos alternados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Lectura del argumento

Revisé [Extremos alternados](EXTREMOS_ALTERNADOS.md), §§1–4, antes de leer el programa del autor.
La primera lectura resulta conforme.

- Para un paso de masa $M$ a $M+b$, reflejar los intervalos preserva la contención.
  En efecto, la ventana $[x,q+b]$ pasa a $[M-q,M-x+b]$.
  Esa es la ventana de la imagen antigua.
  También se conserva la igualdad exigida al heredar una esquina.
- La fila entrante es puntual incluso si termina el bloque saliente con edad positiva.
  La única posibilidad de perder una ventana es entre dos cortes consecutivos.
  Su longitud mínima es $b$, incluidos sus extremos.
  Por tanto el hueco que la contiene estrictamente mide al menos $b+2$.
  Los intervalos abiertos del §1 dan exactamente las posiciones puntuales prohibidas.
  La segunda condición comprueba las demás ventanas, incluso con edad positiva.
- Los extremos exteriores salientes dependen de un orden libre.
  El soporte saliente tiene posición independiente de ese orden.
  La llegada a la fila saliente tampoco depende del orden exterior.
  Por tanto alcanza decidir separadamente las transiciones, una vez fijados los soportes y listas internas.
  El recorrido de subconjuntos prueba exactamente la primera condición.
- El despliegue del §3 funciona incluso tras omitir la nueva letra.
  Entonces la segunda letra de cada pareja posterior cubre la zona prohibida.
  En la sustitución, el redondeo $v_i-1$ requiere masas enteras, como se supone.
- Para $Q$ y $D=c$, todo centro reservado tiene masa $r_i\ge3c/2$.
  En particular $0<H_i-r_i\le c/2$ y $r_i\ge H_i-b+c$.
  Se aplica directamente (2), sin pedir que el relleno alcance $b-c$.
  Las agrupaciones de sueltas pequeñas dejan un solo resto menor que $c/2$.
  Cada grupo elegido así pesa menos que $c$.
  Cada suelta grande pesa a lo sumo $c$.
  Esto verifica también el criterio de masa total.
- En el ciclo final, $i\mapsto3i$ permuta los residuos.
  Las cuatro parejas sucesivas pertenecen a ocho vértices distintos.
  Las ternas declaradas no repiten parejas.
  El primer centro recibe el despliegue desde una fila de sueltas.
  La conectividad del ciclo obliga a reunir los viejos en una parte fija.
  Con los pesos elegidos cada pareja pesa más que el máximo peso más uno.
  Todas las filas finales formarían entonces una sola racha de soporte excesivo.

## 2. Refuerzo por prefijos de una misma lista

Considere el objetivo suficiente de cubrir cada zona en un hueco exterior saliente.
Medimos desde el extremo de entrada.
Sean $s_i,H_i$ las posiciones iniciales y masas de los rayos entrantes pesados.
Se numeran en orden creciente de posición, $1\le i\le k$.
Entre ellos se admiten rayos ligeros arbitrarios.
Para $k=0$ no se necesita preparación.
Ponga $d_i=H_i-b\ge2$.

**Criterio exacto para este objetivo.**
Elija $k$ huecos exteriores distintos, con masas respectivas $r_i$.
Fije también un orden común de los demás huecos.
Defina
$$
 t_i=s_i-\sum_{j<i}r_j,\qquad L_i=r_i-d_i .
$$
Sea $p_i$ la masa del prefijo más largo de ese orden con masa $\le t_i$.
Se permite el prefijo vacío.
Los huecos elegidos admiten intercalación para cubrir sus respectivas zonas si y solo si
$$
                          p_i\ge t_i-L_i\quad(1\le i\le k).
$$
Para obtener todas las posibilidades basta variar estas elecciones.

En efecto, cada hueco exterior mide a lo sumo $b+1$.
Uno solo no puede cubrir dos zonas.
Necesitaría longitud al menos $d_i+b+d_{i+1}$ para dos consecutivas.
Por tanto los $k$ huecos que cubren las zonas son distintos y respetan su orden.
Antes del hueco $i$ debe ir algún prefijo de la lista restante.
Su masa $f_i$ cumple exactamente $t_i-L_i\le f_i\le t_i$ para cubrir la zona.
Por maximalidad debe servir también $p_i$ individualmente.
Además $t_1\ge0$ y
$$
                        t_{i+1}-t_i\ge H_i-r_i\ge1.
$$
Los prefijos máximos están anidados.
Intercalando cada hueco tras su prefijo se cumplen todas las exigencias simultáneamente.
En caso de empate se colocan los huecos elegidos en su orden prescrito.

**Reserva común.**
Sea $B\ge0$ entero con $B\le L_i$ para todos los índices.
Basta disponer, entre los demás huecos, de una reserva de masa $\ge t_k-B$.
Cada hueco de la reserva debe medir a lo sumo $B+1$.
Póngalos primero en la lista restante.
Si el prefijo máximo agota la reserva, $p_i\ge t_k-B\ge t_i-B$.
En otro caso la integralidad da $p_i\ge t_i-B$.
Esto permite usar una misma reserva en lugar de asignar rellenos separados.

## 3. Refuerzo con presupuestos variables

Fijemos nuevamente los huecos de masas $r_i$ que deben cubrir las zonas.
Elijamos enteros $0\le B_i\le L_i$.
Al llegar al hueco $i$ sea $e$ la posición $s_i$ menos la masa escrita.
Buscamos conservar $0\le e\le B_i$.
El hueco elegido cubre entonces la zona $i$.

Antes del primero basta una sublista de masa en $[s_1-B_1,s_1]$.
Para $i<k$ fijemos varias opciones de relleno, con conjunto de masas $F_i$.
No se reutilizan huecos salvo entre opciones de una misma etapa.
Pongamos $T_i=t_{i+1}-t_i$.
Basta la cobertura de enteros
$$
       [T_i,T_i+B_i]\cap\mathbb Z
               \ \subseteq\ \bigcup_{f\in F_i}[f,f+B_{i+1}].
$$
En efecto, elegimos $f$ tal que $e+T_i-f$ esté entre cero y $B_{i+1}$.
Ese es el nuevo déficit.
Después del último hueco anexamos el resto arbitrariamente.

Con opciones fijadas, calcule hacia atrás los mayores presupuestos para este criterio.
Empiece con $B_k=L_k$.
En cada etapa tome el mayor $B_i\le L_i$ que cumple la cobertura.
Si ninguno sirve, no hay presupuestos admisibles.
Aumentar $B_{i+1}$ solo facilita dicha cobertura.
Esto prueba por inducción la maximalidad simultánea de los presupuestos.
Al final compruebe el relleno inicial.

En particular, con presupuestos constantes y todos los rayos pesados se recupera (2).
El criterio variable admite algunas preparaciones adicionales con el orden fijado.
Por ejemplo, tome $b=4$, masas entrantes $(7,6)$ y huecos exteriores $(3,3,3)$.
Use $r_1=r_2=3$, presupuestos $(0,1)$ y relleno único de masa tres.
En (2) haría falta $D=0$ y un relleno de masa cuatro.
Estos datos aparecen con pesos $(3,3,3,4,4)$ y ternas $034,124$.
El ejemplo distingue únicamente estas reglas de sustitución, sin excluir el despliegue.

## 4. Control propio

El [programa](revision_extremos_alternados/control.py) requiere Python 3.10 o posterior con aserciones habilitadas.
El [registro](revision_extremos_alternados/control.log) se obtuvo antes de leer el código del autor.

Se recorrieron $1\le b\le4$, $1\le M\le7$ y todas las composiciones de $M+b$.
Se admitieron hasta cuatro huecos exteriores antiguos, con masas entre uno y $b+1$.
En el resto se ensayaron listas sin intervalos internos y con uno arbitrario.
Son datos formales que no necesitan provenir de una geometría.

Se verificaron 336.744 consultas en ambas orientaciones, con 307.559 compatibles.
Se compararon la decisión por subconjuntos y las ventanas directas sobre todas las permutaciones.
Se comprobaron 84.199 casos robustos, contando una vez cada exterior y destino para $b,M$ fijos.
Aquí robusto significa compatible con cualquier intervalo antiguo del resto.
La condición equivale a poder cubrir las zonas usando únicamente huecos exteriores.
Si alguna llega más allá de $Z$, puede fallar ya el corte de unión.
Si la zona comienza en $Z$ o después, tome un entero estrictamente interior.
Existe porque $d_i\ge2$ y resulta un corte posible en el resto.
En esos controles coincidió también el criterio exacto del §2.

Se ensayaron 144.979 elecciones de masas, opciones y presupuesto siguiente para el §3.
Se comparó cada máximo con pruebas directas de todos los déficits.
Para el caso $Q$ se probaron 30.910 estados en extremos de los rangos permitidos.
Se verificaron además 48.619 agrupaciones de sueltas, con $1\le c\le9$.

Por último se construyeron filas completas de tres geometrías de doce puntos.
Se comprobaron las dos orientaciones iniciales.
En las primeras dos use pesos consecutivos desde trece.
Las filas $8,9$ tienen respectivamente parejas $01,23$ y $45,67$.

- En la primera, las filas $10,11$ tienen parejas $12$ y $04,36$.
  Se pueden desplegar desde soportes disjuntos consecutivos.
- En la segunda use $14$ y $02,56$.
  Al entrar en $10$ se sustituye una pareja que involucra la letra antes emparejada $4$.

En ambas geometrías las parejas forman un camino sobre los ocho primeros puntos.
Por ello ninguna partición fija de [Rachas](RACHAS_INTERCALADAS.md) separa esos ocho.
Las cuatro últimas filas deberían estar en la misma racha.
Su soporte debería incluir además los centros $8,9,10$, lo cual resulta imposible.

La tercera usa $Q$ con pesos $(10,20,20,20,20)$ y centros de pesos $30,\ldots,36$.
En los centros de pesos $33,34,35$ se alternan emparejamientos perfectos de los cuatro veintes.
En cada transición entre ellos queda disponible la suelta de peso diez.
Cumple la condición del §4 de la nota principal por (2).

## 5. Segunda lectura

Releí los §§1–5 y revisé el programa del autor.
La hipótesis entera sobre $c$ permite usar $D=c$.
En el control formal se recorren 31.441 transiciones y se aceptan 19.029.
El control geométrico construye las filas completas de 841 sistemas.
El recuento directo por columnas de los primeros cuarenta incluye los divisores compartidos una vez.
La comparación de numeradores usa la igualdad de contadores de Python 3.10 o posterior.
Reproduje ambos registros con Python 3.12.16 sin diferencias.
No quedan objeciones.

## 6. Comprobación independiente de los refuerzos

El autor de la nota revisó los §§2 y 3 de este informe en dos vueltas, con un [programa independiente](control_reserva_compartida.py) escrito antes de leer el programa de la revisión.
Véase el [registro](reserva_compartida.log).
La primera lectura comprobó que $t_i$ crece incluso con masas exteriores de tamaño $b+1$.
Por eso elegir cada prefijo máximo no estorba a ninguno posterior.
También comprobó que aumentar el presupuesto de llegada solo amplía las opciones de cada presupuesto de salida.

En la segunda lectura se contrastaron los argumentos con el recorrido de todas las intercalaciones para órdenes fijos de las dos listas.
En 740.556 datos se obtuvo coincidencia.
En los 31.210 que satisfacían la condición de reserva común siempre hubo intercalación.
Se comprobaron también los máximos simultáneos para 8748 listas de tres presupuestos.

**Consecuencia del §2 para el conjunto inicial de la nota.**
En su §4 se puede sustituir la segunda condición para $k>0$ por la siguiente.
La masa total de las sueltas de $Q$ en la fila vieja debe ser al menos $(k-3)c/2$.
Use las parejas pesadas al principio y los mismos $k$ centros anteriores.
Se tiene $L_i\ge c$ y
$$
                  t_k=\sum_{i<k}(H_i-r_i)\le (k-1)c/2 .
$$
Con $B=c$ basta la reserva formada por las sueltas, pues ninguna supera $c$ y la masa total alcanza $t_k-c$.
En particular, si los pesos de $Q$ están en $[c/2,c]$, en (3) se puede sustituir $|Q|+1$ por $|Q|+3$.
Se controló la elección de prefijos de estas reservas en 8424 listas con parámetros, de las cuales 1850 no alcanzaban la masa mínima de los grupos separados.
