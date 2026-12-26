# Revisión de Centros de caminos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. El argumento de los centros

Consideré el lema de [Centros de caminos](CENTROS_DE_CAMINOS.md) para masas equilibradas, con el signo de cada vértice aplicado a la suma de sus aristas incidentes.
El argumento admite aristas paralelas si se cuenta el grado por incidencias.
Si $u=0$ todas las masas son cero.
En el resto de esta revisión divido los pesos por $u>0$ y escribo $r=v/u$ para el límite de resto normalizado.

Al cortar se conserva la contribución de todos los vértices originales.
El resto de un vértice de grado al menos tres recoge la suma firmada de todas las incidencias retiradas, incluidas las de doble corte.
En el extremo ficticio de una arista de corte simple el resto cancela el valor nominal y tiene magnitud a lo sumo $r$.
Los grados actuales son a lo sumo dos y todos los restos no nulos aparecen en extremos.
Los aislados de grado cero se pueden devolver al final.

Para cada camino oriente provisionalmente los extremos con restos $a,b$.
La suma firmada de sus vértices es $a+b$, pues las incidencias que permanecen se cancelan por arista.
Al intercalar las listas de valores absolutos de estas sumas por sus puntos medios, sea $s$ el saldo anterior al camino considerado.
Si $a+b$ es positivo, la coordenada del punto medio en la lista positiva menos la longitud consumida de la negativa vale $s+(a+b)/2$.
Esa longitud negativa consumida es un extremo más cercano de la partición negativa.
En efecto, por cada intervalo previo su punto medio ya pasó y el del siguiente aún no pasó.
Los empates permiten cualquiera de los extremos.
Con suma negativa la misma cuenta cambia el signo.
Cada intervalo mide a lo sumo $2r$, luego
$$
                         |s+(a+b)/2|\le r.
$$
Los caminos de suma nula colocados al comienzo también cumplen la cota.

Se tiene $|(a-b)/2|\le r$.
Por tanto
$$
        \min(|s+a|,|s+b|)
             =\left|\ |s+(a+b)/2|-|(a-b)/2|\ \right|\le r .
$$
Orientando según ese mínimo, cada prefijo propio no vacío del camino termina en el saldo elegido más una única incidencia de magnitud a lo sumo uno.
Los saldos en las juntas se acotan en magnitud por $2r\le1+r$.
Rotar la secuencia de todos los caminos al mínimo da el intervalo $[0,2+2r]$.

En cada ciclo se puede omitir mentalmente la última arista para seguir el saldo.
En todo prefijo propio no vacío queda la contribución fija del primer extremo de esa arista, más la del último extremo incluido sobre la arista que sale del prefijo.
Los saldos inicial y final cero también están a distancia a lo sumo uno de la contribución fija.
La oscilación de cada ciclo es por tanto a lo sumo dos.
Conviene rotarlo a su mínimo por separado antes de concatenar las partes de suma nula.
Al borrar los ficticios no se pierde ninguna cota porque sus contribuciones efectivas eran cero.

El ejemplo del §4 de la nota sí impide usar siquiera los dos positivos cuando el exceso negativo proviene de letras sin pareja.
La primera masa positiva es menor que cualquier cobro y la suma de las dos es superior a la capacidad.
Esto explica el uso de la misma lista de letras en las dos particiones del lema.

## 2. Control independiente

Escribí y ejecuté el [programa propio](revision_centros_de_caminos/prueba.py) antes de consultar el del autor.
El [registro](revision_centros_de_caminos/prueba.log) usa únicamente aritmética entera, guardando los puntos medios en unidades dobles.

- Sobre dos y tres vértices por lado, respectivamente, se consideraron las seis aristas posibles, ausentes o con pesos $1,2,3,4$ en cuartos de unidad.
  Con $r$ mínimo admisible a lo sumo uno quedaron 10 404 elecciones.
- Sobre tres vértices por lado se tomaron las nueve aristas posibles, ausentes o de peso medio o uno.
  Quedaron 9065 elecciones.
- Se añadieron 2048 multigrafos seudoaleatorios con ceros permitidos y una escala elegida para que el resto máximo admisible no supere la unidad.

Para cada grafo se comprueban los restos, el orden de puntos medios, los saldos en las juntas y los prefijos internos.
También se comprueba que los vértices reales de la lista final constituyen exactamente una permutación y que todos sus prefijos verifican la cota.

Conforme en las dos lecturas de los §§1–4.
También revisé el programa del autor.
Para una letra de corte simple, el resto del ficticio usa el signo de la punta conservada, pues es el contrario al signo de la punta ficticia.
El recorrido admite dos aristas entre el mismo par de vértices y usa las trazas de saldo cero antes de los puntos medios positivos.
Reproduje ambos registros sin diferencias.
