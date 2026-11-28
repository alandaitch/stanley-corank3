# Pesos excepcionales en el plano proyectivo ternario

**Teorema.** Elegí hasta ocho puntos de $PG(2,3)$ y asignales multiplicidades enteras positivas arbitrarias.
Los puntos restantes pueden tener cualquier multiplicidad común positiva.
El vector $h$ del dual es una O-sucesión pura.

Esta demostración utiliza certificados finitos de incidencia y desigualdades lineales racionales.
Supone el lema de apilamiento, demostrado en la sección 3 del manuscrito.
Recordamos su comprobación local.

En una etapa se elimina un centro $p$ de peso $w_p$.
Sus rectas particionan los puntos restantes en grupos.
Se ordenan esos grupos y se acumulan sus pesos, omitiendo el total final.
Cada suma parcial $c$ determina la esquina $(T-c-1,c-1)$ de una escalera.
Aquí $T$ es el peso de todos los grupos.
Esa escalera realiza el dual de la contracción de rango dos.
Se repite durante $w_p$ pisos.
La escalera siguiente, de peso total $T-w_{p'}$, queda contenida exactamente cuando

$$\forall c'\;\exists c\colon\quad c'\le c\le c'+w_{p'}.$$

En efecto, ambas coordenadas de la esquina superior deben caber en una esquina inferior.
En cada piso inferior, sus esquinas alcanzan el grado total al terminar la repetición.
La identidad de borrado y contracción suma los histogramas de estos pisos.
El procedimiento termina cuando los puntos restantes son colineales.
En esa etapa final, el centro forma un sumando directo de rango uno.
La escalera del residuo se repite exactamente $w_p$ veces.

**Comparación simultánea.** Fijamos $k$ puntos excepcionales y ordenamos sus $k$ pesos junto al común.
Llamamos $r(p)\in\{0,\ldots,k\}$ al rango asignado a $p$, del mayor al menor.
Las comparaciones estrictas bastan inicialmente.
Para cada $i$, escribimos $P_i=\{p:r(p)\le i\}$.
Definimos $d_i$ como la diferencia correspondiente de pesos consecutivos.
El último $d_i$ es el peso mínimo.
Para cualquier subconjunto $C$ se cumple

$$w(C)=\sum_i d_i |C\cap P_i|.$$

Por consiguiente, una ventana de cortes $A,B$ vale simultáneamente cuando

$$|B\cap P_i|\le |A\cap P_i|\le |(B\cup\{p'\})\cap P_i|\qquad(0\le i\le k).$$

Aquí $A$ es un corte inferior y $B$ uno superior.
El punto $p'$ ya fue quitado de $B$.
Junto a las incidencias, estas comparaciones certifican por separado cada pila universal.

**Recubrimiento exacto.** Usamos las trece ternas proyectivas normalizadas en orden lexicográfico.
Cuatro transformaciones lineales generan el grupo proyectivo utilizado.
El programa comprueba su orden, $5616$.
Se elige sucesivamente cada punto excepcional por órbitas del estabilizador de los anteriores.
En cada etapa se representan exactamente todas las posibilidades etiquetadas.
También se ensayan las $k+1$ posiciones posibles del peso común.
Los recuentos obtenidos son los siguientes.

| Excepcionales | Rangos etiquetados | Órbitas de órdenes | Pilas universales encontradas | Órbitas restantes |
|---:|---:|---:|---:|---:|
|6|8.648.640|1.540|1.540|0|
|7|69.189.120|12.320|12.169|151|
|8|467.026.560|83.160|75.063|8.097|

Las cuentas de rangos son $(k+1)13!/(13-k)!$ para $k$ excepcionales.
Para ocho excepcionales, `ordenes_8.cert` contiene las pilas universales.
Cada fila empieza por los trece rangos, escritos con las letras a hasta i.
Después aparecen la cantidad de etapas, sus centros y las máscaras de sus cortes.

Para cada órbita pendiente se suministran varias pilas diferentes.
Para una pila $S$, sea $V_S$ la conjunción de todas sus ventanas.
Cada ventana es una disyunción finita sobre los cortes inferiores disponibles.
Para cada uno de los órdenes pendientes se verifica la insatisfacibilidad racional de

$$d_i\ge1\quad(0\le i\le k),\qquad\bigwedge_S\neg V_S.$$

Las comparaciones son homogéneas.
El sistema descartaría exactamente los contraejemplos en el interior del cono.
Las dos partes de `parches_8_*.cert` contienen 24.721 y 24.667 pilas.
Para siete excepcionales, las cantidades respectivas fueron 541 y 489.
La cobertura incluye las fronteras, porque cada $V_S$ define un conjunto cerrado.
La unión es finita y contiene todo el interior.
Esto también cubre pesos repetidos y permite menos de ocho excepcionales.

**Reproducción.** El buscador usa C++17.
El recubrimiento residual requiere Python con el paquete `z3-solver`.
Los siguientes comandos se ejecutan dentro del directorio de esta nota.

```sh
g++ -O3 -std=c++17 todas_etiquetas.cpp -o todas_etiquetas
./todas_etiquetas 8 ordenes_8.cert
g++ -O3 -std=c++17 -fPIC -shared ventanas_especiales.cpp -o ventanas_especiales.so
python3 reparar_ordenes.py 8 0 2
python3 reparar_ordenes.py 8 1 2
```

**Ruta alternativa ensayada.** También probamos dos ensamblados cúbicos sucesivos.
Para dos excepcionales internos y tres externos, el cociente tiene dos parámetros.
Se examinaron 306 regiones por geometría.
Quedaron respectivamente cuatro, ocho y 306 regiones sin plantilla.
Los archivos `cinco_pg3.py` y `barrido_cinco_pg3.py` reproducen ese ensayo.
