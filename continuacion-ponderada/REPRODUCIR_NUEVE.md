# Auditoría de nueve clases sobre un fondo unitario

Ejecutar desde la carpeta que contiene hall, local y geometry.
Se requieren Python 3.10+, z3-solver, un compilador C++20, gzip y zlib de desarrollo.
Las rutas del programa independiente admiten z3-solver en un entorno Python convencional.

Las tres demostraciones enlazan los manuscritos previos OCHO_REGULARES_Y_FONDO.md y NUEVE_CON_DIEZ_TRIPLES.md.
También usan el lema de pegado y el caso simple del informe general.

## Hasta siete triples

Estos comandos revisan las tres partes de la prueba.

```sh
tmp=$(mktemp -d)
c++ -std=c++20 -O3 local/rev_nueve_por_extremos.cpp -o "$tmp/extremos"
"$tmp/extremos" 7
python3 local/rev_fano_dos_aislados.py
python3 local/rev_hexagono_nueve.py
```

Los siguientes comparan todos los coeficientes en extensiones geométricas concretas.

```sh
python3 hall/nueve_dispersos_incidencias.py
python3 hall/fano_dos_anclas_incidencias.py
python3 hall/siete_modulos_incidencias.py
```

Para regenerar las tablas por los procedimientos originales:

```sh
c++ -std=c++17 -O3 hall/dos_extremos_exhaustivo_9.cpp -o "$tmp/enum"
"$tmp/enum" 7 > "$tmp/residuos"
awk '$1=="NO" && $2==7' "$tmp/residuos" > "$tmp/siete.txt"
cmp "$tmp/siete.txt" hall/nueve_siete_pendientes.txt
c++ -std=c++17 -O3 hall/siete_modulos_liberados.cpp -o "$tmp/hex"
"$tmp/hex" < "$tmp/siete.txt" > "$tmp/hex.cert"
cmp "$tmp/hex.cert" hall/siete_modulos_liberados.cert
python3 hall/fano_dos_anclas.py > "$tmp/fano.log"
python3 hall/fano_dos_anclas_parches.py > "$tmp/fano-parches.cert"
```

El regenerador Fano escribe fano_dos_anclas.cert junto al programa.
Su segundo paso lee fano_dos_anclas.log, incluido en el paquete.
Los parches pueden variar según la versión de Z3; la auditoría comprueba los certificados concretos.

## Nueve clases con tres triples por clase

Las tres tablas compactas pesan conjuntamente unos 10,3 MiB.
El paso siguiente reconstruye los archivos extensos en una carpeta temporal.
Su auditor independiente vuelve a clasificar todos los espacios mediante cubrimiento exacto.

```sh
tmp=$(mktemp -d)
c++ -std=c++17 -O3 hall/expandir_regulares_9.cpp -o "$tmp/expandir"
c++ -std=c++17 -O3 geometry/rev_nueve_regulares.cpp -lz -o "$tmp/verificar"
for tipo in 3c3 c6c3 c9
do
    gzip -dc "hall/nueve_${tipo}_compacto.cert.gz" |
        "$tmp/expandir" | gzip -1 > "$tmp/nueve_${tipo}_vector.cert.gz"
done
"$tmp/verificar" "$tmp"
```

La salida esperada registra 73.920 sistemas y 37.847.040 decoraciones.
Si interesa regenerar las tablas desde cero, usar las siguientes órdenes.

```sh
c++ -std=c++17 -O3 hall/nueve_tres_regular.cpp -o "$tmp/buscar"
c++ -std=c++17 -O3 hall/compactar_regulares_9.cpp -o "$tmp/compactar"
for modo in 7 8 9
do
    "$tmp/buscar" "$modo" 0 1 | "$tmp/compactar" | gzip > "$tmp/modo_${modo}.cert.gz"
done
```

Los modos corresponden, respectivamente, a los restos 3+3+3, 6+3 y 9.
El registro expandir_regulares_9.log guarda los SHA-256 de cada flujo explícito sin comprimir.

También se puede ejecutar `python3 hall/revisar_nueve_compactos.py`.
El control por flujo evita almacenar las tres tablas expandidas.
