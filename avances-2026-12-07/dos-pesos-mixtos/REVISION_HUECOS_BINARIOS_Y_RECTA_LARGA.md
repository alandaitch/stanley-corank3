# Revisión independiente de Huecos binarios y recta larga

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Se examinó [Huecos binarios](HUECOS_BINARIOS_Y_RECTA_LARGA.md) en sus tres argumentos a mano.
Escribí y ejecuté un control independiente antes de consultar el código y registro del autor.

**Interpolación.**
Al recorrer hacia abajo los índices de columnas, cada mínimo de sufijo empieza en cero.
La lista antes de tomar mínimos tiene incrementos a lo sumo uno.
El nuevo estado permanece constante donde sube la columna actual.
Así la suma también es un estado.
La cota del ancho cuenta el primer hueco y todas las alturas salvo la última.
Para dividir una columna, las dependencias entre posiciones pendientes orientan aristas de un camino.
No pueden formar ciclos y siempre hay un aumento disponible.
Con ello es posible cualquier cuota parcial.

**Tres listas.**
Los tres tamaños máximos suman a lo sumo $n+3$.
Para suma de alturas $n-1$ verifiqué la unicidad de los niveles superiores a dos.
Hay a lo sumo un punto exterior a las tres rectas elegidas.
Las rectas secundarias de cada lista evitan su máxima y cortan las otras dos.
En suma $n$ ya no sobra ningún punto y las secundarias son parejas.
Si hay dos alturas uno basta repartir las unidades adicionales desde el final.
Para una altura uno se mantiene un prefijo válido incluso en la bajada final.
Si todas superan uno se pueden reunir las dos máximas de base común.
En el caso límite $h_3=2$, la segunda unidad de $M$ permite $M(r)\le r-2$ desde $r=3$.
Además $E$ tiene al menos $n/2$ ceros.
La obstrucción con tres bases distintas afecta solo al modelo indicado en el texto.

**Recta larga.**
La elección de $h$ puntos en $T$ por cada altura secundaria usa correctamente la intersección.
La condición $u\ge-1$ vale incluso si falta una de las dos clases.
En el caso $u=-1$ las igualdades $a=d$ y $b\ge2$ son necesarias.
Una repetición de $b=t-1\ge2$ exigiría $t=3$.
Entonces se agotarían las parejas de $T$ ya con $A,B,D$.
La bajada intermedia cancela la subida de la primera columna en la transición final.
Las columnas binarias adicionales terminan en cero y pueden prolongarse sin costo.

## 2. Mejora de la cota

La primera versión pedía $n\ge16t$.
Propuse usar $h+x\le t+1$ en el lote que contiene la máxima $x$.
Esta desigualdad vale por intersección con la máxima $h$ del lote siguiente.
Al retirar $x$ quedan más de $n-3t-1$ sitios usados en el lote.
Sin retirar una máxima se obtiene la misma cota.
Por (3) resulta entonces, para $n\ge13t$, la cota estricta
$$
           \frac{2(2t-1)(2u+3)}{10t-1}\le\frac{8u+12}{10}
$$
sobre la suma positiva de las nuevas máximas.
Para $u\ge1$ la derecha no supera $u+1$.
Para $u=0,-1$ es menor que dos y cada nueva máxima exigiría al menos dos.
La conclusión del §4 se conserva.
En §6 el cambio a $2+m/10$ deja al menos $m/3$ centros libres cuando $m\ge5$.
Además $F\ge t(K-t)\ge11t^2$.
Así alcanza el número de columnas de color uno.
El autor incorporó esta mejora.

## 3. Datos de control

Se usaron un [programa propio](revision_huecos_binarios_y_recta_larga/control.py) y su
[registro](revision_huecos_binarios_y_recta_larga/control.log).

- Con cuatro filas y cuatro columnas fijas, o cinco filas y tres columnas,
  se recorrieron las listas de estados que cumplen (1).
  Se verificaron las 744 interpolaciones y 1638 pasos unitarios de división binaria.
- Para el §3 se tomaron tres rectas máximas sobre un triángulo.
  Las alturas $a\le b\le c$ recorren $1\le a\le8$, $b\le9$, $c\le11$.
  Cada lista incluye parejas entre los puntos interiores de los otros dos lados.
  Se usa un emparejamiento de tamaño máximo entre estos dos conjuntos.
  Hubo once repartos por intervalos, 52 bajadas y 567 uniones de máximas.
- En la frontera $n=13t$ se ensayaron 59 casos de $u=-1$.
  Para $t=2$ se usan dos parejas marcadas y una terna sin centro.
  La recta principal tiene otro centro.
  Para $3\le t\le16$ se usaron $m=2,4,5,12$ y tamaños secundarios $t,3,3$.
  La primera secundaria usa $t-1$ puntos de $T$.
  Las otras dos usan el restante y sendos puntos distintos de la primera.
  Cada una incluye un punto diferente de la recta larga.
  Se marca solo la primera secundaria.
- Se probaron además 105 casos de $u\ge0$ con $t$ hasta 59.
  En unos ejemplos se unen las parejas de $T$ al punto de índice $i+j$.
  Este índice se toma sobre la recta larga.
  En otros se marcan emparejamientos entre $T$ y la recta larga, usando desplazamientos cíclicos.
  Se verificaron los prefijos, la cota binaria y la capacidad para las entradas marcadas.
  Se usaron hasta siete columnas especiales y hasta 59 columnas binarias.

## 4. Segunda vuelta

Revisé la versión definitiva con $n\ge13t$, incluido el apartado de controles.
Leí el programa del autor y comprobé la reproducción de ambos registros.
No quedaron objeciones.
