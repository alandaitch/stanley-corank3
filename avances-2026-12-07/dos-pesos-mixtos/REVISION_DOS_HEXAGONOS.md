# Revisión de Dos hexágonos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## Lectura local

Cada punto medio deja fija una coordenada entera y tiene las otras dos
semienteras no enteras. A distancia menor que uno y con la misma suma solo
puede elegir uno de los dos extremos. Los once puntos medios son distintos
y los diez extremos del ciclo agotan sus opciones. Esto da un defecto de Hall
de al menos uno, y enviar los puntos medios del ciclo al destino siguiente
da un emparejamiento de tamaño diez. El traslado de la cuerda al interior
tiene distancia uno y el destino nuevo no aparece en la lista previa.

Entre los cuatro puntos omitidos, la pareja de distancia uno tiene como
mínimo $(2,4,1)$ y el sucesor restante $(2,4,2)$ sí aparece. No faltan los
tres sucesores de ningún divisor de grado cuatro. La tabla de las doce
secciones de los sitios duplicados coincide con la reconstruida por cierre
bajo divisores. Sus coeficientes confirman la serie local de la nota.

## Regiones y duplicación

Las traslaciones mantienen regiones disjuntas, incluso al ampliar el ambiente
hasta suma de techos $n+1$. El argumento de los sucesores cubre el exterior
entero porque dos sucesores no pueden caer juntos en ninguna región,
ni en regiones distintas por la cota de la suma del máximo.

En la primera lectura señalé que la duplicación de los puntos medios sí
introduce divisores fuera de la dilatación del triángulo original. Por ejemplo,
cada punto medio duplicado tiene suma de techos $n+1$. La nueva versión
del §3 trata correctamente el ambiente ampliado. Un divisor adicional de
suma de techos $n+1$ debe tener los mismos techos que el sitio del que
procede y sigue en la región del sitio. Al trasladar los bloques se obtiene
la diferencia neta de series indicada. Esta diferencia no requiere inclusión
de los conjuntos de divisores. Los once puntos medios de cada región siguen
teniendo solo diez destinos a distancia menor que uno. Como los conjuntos
de partida no se intersectan, se suman las cotas de movimientos necesarios.

## Geometría y recuentos

Con $m=2k+2$ se tiene $m^2-4q=2k(k+1)\ge0$ y $n-3m=k+2$.
Dos coordenadas de una terna elegida determinan la otra por la suma modular.
Toda pareja está entonces en una recta única y la prueba de intercambio
vale incluso si las dos bases difieren en solo un elemento. En el grado
máximo solo las ternas seleccionadas modifican la cuenta del triángulo.
La razón entre $q$ y $T$ tiene límite $1/45$.

## Controles

[Programa independiente](revision_dos_hexagonos/prueba.py) y
[registro](revision_dos_hexagonos/prueba.log).
El programa genera sombras sucesivas y reconstruye los numeradores completos
por terceras diferencias. Los compara con las incidencias de las rectas
realizadas para $0\le k\le7$. Calcula también un emparejamiento máximo en
el grafo global de sitios vecinos y obtiene defecto exactamente $q$.
En cada prueba hay $22q$ divisores de suma de techos $n+1$ y todos quedan
en sus regiones. Revisé después el control original y reproduje su registro.
