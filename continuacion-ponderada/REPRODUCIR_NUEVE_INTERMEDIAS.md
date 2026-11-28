# Nueve clases ponderadas con ocho o nueve triples internas

Se necesitan Python 3.10+, g++, gzip y bash.
Ejecutá desde la carpeta que contiene `hall`, `geometry` y `local`.

## Reconstrucción del dominio

El enumerador elige triples en orden lexicográfico sin repetir ninguna pareja.
Su salida contiene todas las etiquetas donde falla el criterio de dos extremos.
El auditor compara esa salida con las etiquetas de las tablas entregadas.
La comparación exige igualdad de conjuntos y rechaza repeticiones.

```bash
set -euo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++20 hall/dos_extremos_exhaustivo_9.cpp -o "$tmp/extremos"
for t in 8 9; do
  "$tmp/extremos" "$t" "$t" | python3 hall/verificar_claves_nueve.py "$t"
done
```

Los representantes regulares con nueve triples requieren las tres tablas del manuscrito anterior.
Con ocho triples, el tipo 158 usa la demostración del ancla aislada.

## Auditoría de las desigualdades

El verificador de nueve triples interpreta directamente los diccionarios físicos.
Cada escalera se prueba para todos los pesos ordenados y cada máscara pertinente.

```bash
c++ -std=c++20 -O3 local/rev_nueve_intermedias.cpp -o "$tmp/nueve"
for f in hall/nueve_cruzado_*_dic.cert.gz; do
  gzip -dc "$f" | "$tmp/nueve"
done
c++ -std=c++20 -O3 -DEDGES=12 local/rev_nueve_intermedias.cpp -o "$tmp/ocho"
for f in hall/ocho_internas_*_dic.cert.gz; do
  gzip -dc "$f" | "$tmp/ocho"
done
```

Una segunda implementación compara las claves dentro de cada órbita.

```bash
for t in 8 9; do
  c++ -std=c++20 -O3 -DNTRIPLES="$t" local/rev_nueve_claves.cpp -o "$tmp/claves$t"
  if test "$t" = 9; then pref=nueve_cruzado; else pref=ocho_internas; fi
  for f in hall/"${pref}"_*_dic.cert.gz; do
    gzip -dc "$f" | "$tmp/claves$t"
  done
done
```

Los ensayos siguientes reconstruyen geometrías enteras y comparan sus polinomios.

```bash
python3 hall/incidencias_diccionario_nueve.py hall/*_dic.cert.gz
python3 hall/ocho_regular_aislado.py
python3 geometry/rev_ancla_aislada.py
```

## Regeneración de un diccionario

El generador admisible puede encontrar varias pilas válidas para una máscara.
La tabla entregada guarda centros y órdenes de partes, compatibles con una auditoría directa.
El orden de exploración sólo afecta qué prueba se guarda primero.
El ejemplo regenera el tipo 142 con nueve triples internas.

```bash
c++ -std=c++20 -O3 -DPAREJAS_LIBRES=9 hall/pilas_pendientes_nueve.cpp -o "$tmp/buscanueve"
c++ -std=c++20 -O3 hall/codificar_pilas_nueve.cpp -o "$tmp/cod"
c++ -std=c++20 -O3 hall/diccionario_pilas_nueve.cpp -o "$tmp/dic"
(cd hall && "$tmp/buscanueve" 142 0 1) | "$tmp/cod" 9 | "$tmp/dic" hall/sistemas_triples_9.txt 142 | gzip > "$tmp/tipo142.gz"
gzip -dc "$tmp/tipo142.gz" | "$tmp/nueve"
```

Para ocho triples, reemplazá 9 por 12 y usá el índice del inventario correspondiente.
El tipo 115 también admite el generador `nueve_ocho_general_poda.cpp` usado originalmente.

## Resultados anteriores

El caso con menos triples tiene sus [comandos independientes](REPRODUCIR_NUEVE.md).
Las diez, once y doce triples se tratan en [el manuscrito anterior](hall/NUEVE_CON_DIEZ_TRIPLES.md).
