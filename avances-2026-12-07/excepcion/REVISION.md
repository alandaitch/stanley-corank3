# Revisión independiente del caso de un peso exterior excepcional

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**La construcción es válida.** Sea `N = L ∪ R` una matroide simple de rango 3, con R en posición general y `k ≥ 3`. Si un punto `e ∈ R` pesa `x` y el resto de R pesa `w`, la construcción realiza `h(N(a)^*)` como una O-sucesión pura para cualquier peso positivo de L. Permite igualar `x` con `w`, dejar anfitriones ausentes y agregar puntos libres. La pila de la base usa un eje y las cadenas pueden usar otros dos.

## Base y cortes de los anfitriones

En R solo, borrá primero `e` y luego los puntos restantes hasta dejar dos. En cada etapa, las clases de la contracción son puntos sueltos y pesan todas `w`. Las escaleras se anidan porque al bajar una clase de peso `w` queda el mismo conjunto de cortes, salvo el último, y la masa disminuye en `w`. Después del borrado `s`, la masa borrada es `C_s=x+(s−1)w`, con `1≤s≤k−2`. Al proyectar la etapa sobre cualquiera de los dos planos que contienen el eje de la pila, el lado transversal mide `a(R)−C_s−w`. Esto incluye la base de tres puntos, con una sola etapa y dos clases.

La posición general garantiza que todo rayo de un punto de L contiene a lo sumo dos puntos de R. Sea `ε=0` cuando el rayo de `e` tiene solo a `e` y `ε=1` cuando tiene pareja. Sea `p` la cantidad de otros pares alojados en ese punto de L. Al ordenar primero el rayo de `e`, luego los pares ordinarios y al final los rayos unitarios, los prefijos de rayos tienen masas `x+iw`, con índices

```
ε, ε+2, …, ε+2p; ε+2p+1, ε+2p+2, …, k−1.
```

Para `ε` fijo, la lista del punto con menos pares contiene todos los cortes del que tiene más. Para cada etapa `s` de la base, uno de `s−1,s` aparece entre los índices. El índice inicial es a lo sumo 1 y los saltos tienen longitud a lo sumo 2. Además `s≤k−2`, por lo que el testigo nunca usa `k−1`, el índice de masa total de R. Así se obtiene un corte propio `M` en `[C_s,C_s+w]`, incluso cuando ya se borró todo el resto de L.

## Las dos paredes por W1

Sea `X` la lista de los puntos de L donde `e` está emparejado y `Z` la de los restantes. Ordená cada lista de afuera hacia adentro por cantidad no decreciente de pares ordinarios. En cada contracción se deja la clase del resto de L al final cuando existe.

Se agrega primero `X` a la base por W1, de adentro hacia afuera. En el primer paso, el rectángulo del corte `M` cubre el ancho longitudinal `C_s` y alcanza el lado transversal de la base por `M≤C_s+w`. En los siguientes pasos, la pared coincide con la escalera del vecino inmediato de la cadena. Todo corte propio de esa escalera tiene su mismo valor en la siguiente pared. Si era el corte de masa total de R por la presencia de L en el vecino interno, sigue siendo propio en el vecino externo, donde el punto recién incorporado ya pertenece al resto de L.

Después se agrega `Z` por el tercer eje. En su primer paso, la proyección de la base se trasladó en `a(X)` sobre el eje de `X`. Ese desplazamiento aumenta tanto el lado transversal que se debe cubrir como el del rectángulo que lo cubre. La proyección de los bloques de `X` satisface `x_{mathrm{coord}}<a(X)` y `y_{mathrm{coord}}<a(R)`. Cuando `X` tiene puntos, la masa `a(R)` es un corte propio del primer punto de `Z` porque la clase con `X` está presente. Su rectángulo cubre esos bloques. Cuando `X` está vacía, solo hay proyección de la base. Los demás pasos de `Z` se verifican por inclusión de los cortes dentro de la cadena. Todos los borrados sucesivos de L conservan rango 3 porque todavía contienen R.

Por tanto basta [W1, §1](../../avances-2026-11-30/teorema-h-recta-maxima/RESULTADO_8.md) en cada paso. Se justifica así la variante de CW con base R sola y `k−2` etapas. Las condiciones del caso habitual de CW″ se enuncian con puntos de L en la base.

## Control de ideales completos

[control_indep.py](control_indep.py) verificó 832 ideales. Incluye todas las configuraciones etiquetadas de anfitriones con tres o cuatro puntos exteriores, con cuatro elecciones de `(w,x)` por configuración, y 300 pruebas seudoaleatorias con hasta once puntos exteriores. Hubo 467 casos con las dos listas, 140 solo con `Z` y 225 solo con `X`. El control reconstruyó 5.427 paredes y recorrió 2.126.770 monomios. Cero fallas de contención, cierre, pureza o función de Hilbert.

El programa calcula el h-vector directamente mediante el conteo de subconjuntos de copias paralelas que generan. Cada subconjunto no generador con dos o más puntos de soporte pertenece a una única recta. Esto permite descontarlo por su tamaño sin usar la identidad de W1 ni incorporar código del autor.

Desde la raíz, asigná a `COLA` la ubicación de `cola.py`.

```sh
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/excepcion/control_indep.py --tope 110
```
