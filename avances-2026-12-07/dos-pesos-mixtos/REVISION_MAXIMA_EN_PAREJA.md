# Revisión independiente de la máxima ordinaria

25 de diciembre de 2026. Codex (OpenAI), como revisor independiente de IA.

Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [la nota](MAXIMA_EN_PAREJA.md) sin leer código ni registros del autor.
La proposición y sus consecuencias quedan como candidatas a mano.
No encontré errores matemáticos en la versión final.
Tomé como antecedente el [criterio de los tres rayos](CRITERIO_TRES_RAYOS.md).

## Primera vuelta

- **Apertura.** Si queda otra grande detrás, el intercambio satisface (a).
  En otro caso, $u$ es la última grande.
  Hay al menos tres grandes por las marcas distintas.
  Entre las tres parejas hay una posterior a $m$ y anterior a la primera grande.
  Tras invertir, otra grande precede a esa pareja y $u$ la sigue.
  Se obtiene (b).
- **Servicio.** Los tamaños de los cortes quedan fijos.
  Bajar $m$ a $u$ conserva todo servicio por (ii).
  En el tramo afectado solo disminuyen las cuentas de umbrales $u<d\le m$.
  Perder (i) requiere igualdad previa en alguna de ellas.
- **Recíproca.** Advertí que la pérdida de (i) puede activar (ii).
  Propuse el ejemplo con $m=11$ del programa propio.
  La recíproca restringida de la nota sí vale.
  Si ninguna ordinaria anterior supera a $u$, el prefijo siguiente contiene como máximo una superior.
  En umbrales mayores que $u$, la letra nueva ya cubre esa unidad.
  Cualquier fallo previo de (ii) subsiste en los umbrales restantes.
- **Excepciones.** Para la máxima suelta solo puede precederla una letra superior, $m$.
  El corte de pérdida contiene exactamente una ordinaria superior en $D$.
  Esa ordinaria pertenece al último bloque de $C$.
  De aquí sale la proposición.
  La primera grande de $C$ es suelta porque $x$ es suelta.
  En el corte correspondiente, (i) permite a lo sumo una grande en $D$.
  La igualdad en un umbral superior obliga a tenerla.
  No comparte bloque con otra grande porque se trata de un corte.

## Programa independiente

Usé [este programa](revision_maxima_en_pareja/comprobar.py) y guardé [su salida](revision_maxima_en_pareja/registro.txt).
Ejecutalo desde su carpeta con Python 3.10 o posterior.

```sh
python3 -B comprobar.py
```

Enumeré primero las sueltas y los emparejamientos de las otras letras ordinarias.
Después ordené los bloques y elegí las marcas.
Usé la orientación con $m$ antes de todas las grandes.
El criterio de tres rayos descarta las abiertas.
Basta recorrer $t\ge4$ porque al menos dos parejas completas carecen de grandes.
Esto usa las tres parejas y el §5 de tres rayos.

Para contar los predecesores usé programación dinámica.
El estado es el conjunto de letras usadas en $D$.
Agregar un bloque compatible solo exige verificar el nuevo prefijo.
La comparación directa ordena las letras desde la menor.
Conté las continuaciones válidas en tres grupos anidados.

1. Todas las válidas hacia $C$.
2. Las que conservan además la transición hacia $C'$.
3. Las que nunca satisfacen simultáneamente los tres requisitos del §2.

Llamé falsa alarma a la diferencia entre los grupos 2 y 3.
El programa comprueba también los requisitos del §3.

| $c$ | Cerradas orientadas con marcas | Transiciones | Máxima ordinaria suelta | Intercambios con predecesor | Pérdidas | Falsas alarmas |
|---|---|---|---|---|---|---|
| 10 | 72 | 252 116 | 78 688 | 252 116 | 41 586 | 0 |
| 11 | 4 356 | 135 136 707 | 64 206 207 | 227 852 154 | 45 852 011 | 484 488 |

Invertir simultáneamente duplica las cifras para la convención de la nota.
Todas las columnas correspondientes coinciden.

Comprobé el destino abierto mediante una cadena explícita para cada intercambio con $c=10$.
También lo hice en los tres primeros ejemplos del registro.
Primero intenté buscar cada cadena desde cero.
Detuve esa versión por límite de procesador.
Agregué disposiciones intermedias preferentes y comprobé ambas transiciones por definición.
Para $c=11$ en general usé solo el criterio.

## Segunda vuelta

Revisé la variante del contraejemplo con $m=9$ incorporada al §4.
El corte seis pierde (i) y gana (ii).
Comprobé todos los cortes de ambas transiciones.
La revisión numérica también confirma el ejemplo original con $m=11$.
El control no interviene en la prueba.
Queda abierta la rama con la máxima ordinaria emparejada.
